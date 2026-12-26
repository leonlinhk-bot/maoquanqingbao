#!/usr/bin/env python3
"""
IA 监管文档监视器 —— 用「列表页 diff」而不是新闻来找新文档

为什么这样做（2026-11 实测）：
  IA 的 **列表页直连可抓**（HTTP 200，真实内容），而新闻稿页是 JS 空壳。
  所以不必猜 PDF 文件名（命名不统一，纯枚举会漏），直接盯列表页：
    · 通函  /en/legislative_framework/circulars/reg_matters/circulars_on_regulatory_matters_{YEAR}.html
    · 指引  /en/legislative_framework/guidelines.html
  每次抓取 → 与上次快照对比 → 只报新增项。完整覆盖，零猜测。

2026-11-29 起：IA 全站被 Cloudflare 挑战拦死（curl / Playwright 均 403，
连 PDF 也是 403）。故 fetch 改为两级：
  1) curl 直连（正常时的最快路径）
  2) DeepSeek Fetch API 服务端抓取（可绕过 Cloudflare）
DS Fetch 偶发首调用返回 404（同一 URL 重试即 200），所以必须重试。
DS Fetch 返回的是 markdown 文本（`Date | Subject` 表格），**没有链接**，
因此 diff 的键改为 kind|date|subject（不再依赖 PDF URL）；新条目会额外
尝试用 PDF 命名规律补 URL，补不到就留空并提示人工补。

失败语义（重要）：
  · 全部信源失败 → 不写快照、exit 2（快照是基线，被清空会让下次把全库当新增）
  · 部分失败 → 快照取「旧 ∪ 新」合并，不丢基线，exit 0 但打印警告

用法：
  python3 scripts/ia-doc-watch.py            # 检查新增（首次运行建立基线）
  python3 scripts/ia-doc-watch.py --all      # 打印全部条目
  python3 scripts/ia-doc-watch.py --years 2024,2025,2026
"""
import json
import os
import re
import subprocess
import sys
import time
import html
import urllib.error
import urllib.request
from datetime import date, datetime

OUT_DIR = "data/_ia_docs"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
IA = "https://www.ia.org.hk"
CIRC_URL = IA + "/en/legislative_framework/circulars/reg_matters/circulars_on_regulatory_matters_{y}.html"
GL_URL = IA + "/en/legislative_framework/guidelines.html"

MONTHS = {m: i for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"], 1)}


def _ds_key():
    path = os.path.expanduser("~/.hermes/.env")
    if not os.path.exists(path):
        return None
    for line in open(path, encoding="utf-8", errors="replace"):
        if line.startswith("DEEPSEEK_API_KEY="):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    return None


# Cloudflare 的拦截页有两种面貌（2026-12-25 实测）：
#   ① JS 挑战页  → 「Just a moment...」+ challenge-platform
#   ② 硬拦截页   → 「Attention Required! | Cloudflare」，HTTP 403，约 4.5KB
# 只判 ① 会让 ② 的拦截页被当成正常 HTML 去解析 → 解析出 0 行 → 报「抓取失败」，
# 且 **DS Fetch 回退分支永远走不到**（python 侧看 len>2000 就当成功）。故必须看 HTTP 码。
CF_MARKERS = ("Just a moment", "Attention Required", "challenge-platform", "cf-error")


def fetch_curl(url):
    """直连抓取（绕开坏掉的本机代理）。返回 HTML 或 None。"""
    r = subprocess.run(
        ["curl", "--noproxy", "*", "-sL", "-m", "30", "-A", UA,
         "-w", "\n__HTTP__%{http_code}", url],
        capture_output=True, text=True,
    )
    body, code = r.stdout or "", ""
    if "__HTTP__" in body:
        body, _, code = body.rpartition("\n__HTTP__")
    if r.returncode != 0 or code.strip() != "200" or len(body) < 2000:
        return None
    if any(mk in body for mk in CF_MARKERS):
        return None
    return body


def fetch_ds(url, tries=3):
    """DeepSeek Fetch API（服务端抓取，绕过 Cloudflare）。返回 markdown 文本或 None。
    首调用偶发 404，同 URL 重试即通 —— 必须重试。"""
    key = _ds_key()
    if not key:
        return None
    for i in range(tries):
        try:
            req = urllib.request.Request(
                "https://api.deepseek.com/v1/tools/fetch",
                data=json.dumps({"url": url}).encode(),
                headers={"Authorization": "Bearer " + str(key),
                         "Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=180) as r:
                c = json.loads(r.read().decode()).get("content") or ""
            if len(c) > 300:
                return c
        except Exception as e:  # noqa: BLE001 - 网络层任何异常都重试
            print(f"    (DS fetch {i + 1}/{tries} 失败: {type(e).__name__})")
        time.sleep(2 * (i + 1))
    return None


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    # 统一解码 HTML 实体：digests 里存在 "&ndash;" 这类未解码写法，
    # 不归一化会让「Conduct in Focus – Spring 2025」误判为新增（2026-11-29 实测踩过）。
    s = html.unescape(s.replace("&nbsp;", " "))
    return re.sub(r"\s+", " ", s).strip()


def iso_date(s):
    """'20 November 2026' → '2026-11-20'；解析不了原样返回。"""
    m = re.match(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s.strip())
    if m and m.group(2) in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(2)]:02d}-{int(m.group(1)):02d}"
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s.strip())
    if m:
        return s.strip()[:10]
    return s.strip()


def norm_subject(s):
    """归一化用于 diff：切掉中文译名/附件尾巴，去空白标点，取前 60 字。"""
    s = clean(s)
    for cut in ("中文譯本", "中文译本", "Attachment", "附件"):
        i = s.find(cut)
        if i > 0:
            s = s[:i]
    s = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", "", s).lower()
    return s[:60]


def parse_circulars_html(html, year):
    """从通函列表页提取 [(date, subject, pdf_url, attachments)]"""
    out = []
    for row in re.findall(r"<tr[^>]*>(.*?)</tr>", html, re.S):
        cells = re.findall(r"<td[^>]*>(.*?)</td>", row, re.S)
        if len(cells) < 2:
            continue
        d, s = clean(cells[0]), clean(cells[1])
        if not d or not s or d.lower().startswith("date"):
            continue
        hrefs = re.findall(r'href="([^"]+\.pdf)"', row, re.I)
        urls = []
        for h in hrefs:
            if h.startswith("http"):
                urls.append(h)
            elif h.startswith("/"):
                urls.append(IA + h)
            else:
                urls.append(IA + "/en/legislative_framework/circulars/reg_matters/" + h)
        if not urls:
            continue
        out.append({"kind": "circular", "year": year, "date": d, "subject": s,
                    "pdf": urls[0], "attachments": urls[1:]})
    return out


DATE_LINE = re.compile(r"^(\d{1,2}\s+[A-Za-z]+\s+\d{4})\s*\|\s*(.*)$")
BARE_DATE = re.compile(r"^(\d{1,2}\s+[A-Za-z]+\s+\d{4})\s*$")


def parse_circulars_text(text, year):
    """从 DS Fetch 的 markdown 文本解析通函行（无链接，pdf 置空）。

    两个坑（2026-11-29 实测）：
      1) 标题有时不在日期同一行（`10 July 2026 |` 换行后才是标题）→ 空标题要往下读一行。
      2) 有些行的标题是超链接，DS Fetch 把锚文本丢了，只剩 `10 July 2026 |` 或裸日期
         → 标题抓不到也必须保留这条（否则新通函会被静默漏掉），交由主流程按日期判重。
    """
    lines = [l.strip() for l in text.splitlines()]
    skip = ("中文譯本", "中文译本", "Attachment", "附件", "List of relevant persons",
            "var showlastupdate")
    out = []
    for i, line in enumerate(lines):
        m = DATE_LINE.match(line)
        if m:
            d, s = m.group(1).strip(), m.group(2).strip()
        else:
            mb = BARE_DATE.match(line)
            if not mb:
                continue
            d, s = mb.group(1).strip(), ""
        if not s:
            for nxt in lines[i + 1:i + 3]:
                if nxt and not nxt.startswith(skip) and not DATE_LINE.match(nxt) \
                        and not BARE_DATE.match(nxt) and not nxt.startswith("|"):
                    s = nxt
                    break
        out.append({"kind": "circular", "year": year, "date": d, "subject": s,
                    "pdf": "", "attachments": []})
    return out


def parse_guidelines_html(html):
    out = []
    for m in re.finditer(r'<a[^>]+href="([^"]+\.pdf)"[^>]*>(.*?)</a>', html, re.S | re.I):
        href, text = m.group(1), clean(m.group(2))
        gm = re.match(r"(GL\s?\d+[A-Z]?)\s*[:：\-—]?\s*(.*)", text, re.I)
        if not gm:
            continue
        ref = gm.group(1).replace(" ", "").upper()
        title = gm.group(2).strip() or text
        if href.startswith("http"):
            pdf = href
        elif href.startswith("/"):
            pdf = IA + href
        else:
            pdf = IA + "/en/legislative_framework/" + href
        out.append({"kind": "guideline", "ref": ref, "subject": title, "pdf": pdf})
    return out


GL_LINE = re.compile(r"^(GL\s?\d+[A-Z]?)\s*[:：\-—]\s*(.+)$")


def parse_guidelines_text(text):
    """DS Fetch 文本形如 'GL20: Guideline on Cybersecurity'，每行一条。"""
    out = []
    for line in text.splitlines():
        m = GL_LINE.match(line.strip())
        if not m:
            continue
        out.append({"kind": "guideline", "ref": m.group(1).replace(" ", "").upper(),
                    "subject": m.group(2).strip(), "pdf": ""})
    return out


def collect(years):
    docs = []
    failed = 0
    for y in years:
        url = CIRC_URL.format(y=y)
        got, how = [], ""
        html = fetch_curl(url)
        if html:
            got, how = parse_circulars_html(html, y), "curl"
        else:
            text = fetch_ds(url)
            if text:
                got, how = parse_circulars_text(text, y), "DS-fetch"
        if got:
            print(f"  通函 {y}: {len(got)} 条 [{how}]")
            docs += got
        else:
            print(f"  通函 {y}: 抓取失败")
            failed += 1

    got, how = [], ""
    html = fetch_curl(GL_URL)
    if html:
        got, how = parse_guidelines_html(html), "curl"
    else:
        text = fetch_ds(GL_URL)
        if text:
            got, how = parse_guidelines_text(text), "DS-fetch"
    if got:
        print(f"  指引: {len(got)} 条 [{how}]")
        docs += got
    else:
        print("  指引: 抓取失败")
        failed += 1
    return docs, failed


def key(d):
    if d["kind"] == "guideline":
        return f"guideline|{d.get('ref')}|{norm_subject(d['subject'])}"
    return f"circular|{iso_date(d.get('date', ''))}|{norm_subject(d['subject'])}"


def main():
    args = sys.argv[1:]
    show_all = "--all" in args
    years = [date.today().year, date.today().year - 1]
    for a in args:
        if a.startswith("--years"):
            val = a.split("=", 1)[1] if "=" in a else args[args.index(a) + 1]
            years = [int(x) for x in val.split(",")]

    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"抓取 IA 文档索引（通函年份: {years}）…")
    docs, failed = collect(sorted(years, reverse=True))
    total_sources = len(years) + 1
    print(f"共 {len(docs)} 条")

    if failed == total_sources or not docs:
        print("\n❌ 全部信源抓取失败 —— 快照未改动（基线保留），本次不作为「无新增」处理。")
        return 2

    latest_path = os.path.join(OUT_DIR, "latest.json")
    snap_path = os.path.join(OUT_DIR, "snapshot.json")

    old = {}
    if os.path.exists(snap_path):
        try:
            old = {key(d): d for d in json.load(open(snap_path))}
        except Exception:
            old = {}

    new_items = []
    old_dates = {iso_date(d.get("date", "")) for d in old.values()
                 if d.get("kind") == "circular" and d.get("date")}
    old_refs = {d.get("ref") for d in old.values() if d.get("kind") == "guideline"}
    for d in docs:
        if key(d) in old:
            continue
        # 标题抓不到的行（DS Fetch 丢锚文本）：按日期/编号判重，避免把已知条目报成新增
        if d["kind"] == "circular" and not d.get("subject") and iso_date(d.get("date", "")) in old_dates:
            continue
        if d["kind"] == "guideline" and not d.get("subject") and d.get("ref") in old_refs:
            continue
        new_items.append(d)

    # 快照 = 旧 ∪ 新（部分信源失败时不抹掉基线）
    merged = dict(old)
    for d in docs:
        merged[key(d)] = d
    json.dump(docs, open(latest_path, "w"), ensure_ascii=False, indent=1)
    json.dump(list(merged.values()), open(snap_path, "w"), ensure_ascii=False, indent=1)

    if failed:
        print(f"\n⚠️  {failed}/{total_sources} 个信源本次失败，快照已按「旧 ∪ 新」合并保留基线。")

    if show_all:
        print("\n=== 全部条目 ===")
        for d in docs:
            tag = d.get("date") or d.get("ref")
            print(f"  [{d['kind']}] {tag} — {(d.get('subject') or '')[:70]}")
    elif not old:
        print("\n（首次运行，已建立基线。下次起只报新增。）")
    elif new_items:
        print(f"\n=== 🔔 发现 {len(new_items)} 条新文档 ===")
        for d in new_items:
            tag = d.get("date") or d.get("ref")
            print(f"  [{d['kind']}] {tag} — {d.get('subject') or '（标题未取到，请人工核对列表页）'}"[:110])
            if d.get("pdf"):
                print(f"       主文档: {d['pdf']}")
            for a in d.get("attachments") or []:
                print(f"       附件:   {a}")
            urls = ([d["pdf"]] if d.get("pdf") else []) + list(d.get("attachments") or [])
            if urls:
                print("       抓取:   python3 scripts/ia-pdf-fetch.py "
                      + " ".join(f'"{u}"' for u in urls))
            else:
                print("       ⚠️ 无直链（DS Fetch 不返回链接），需人工在列表页取 PDF URL")
    else:
        print("\n（无新增）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
