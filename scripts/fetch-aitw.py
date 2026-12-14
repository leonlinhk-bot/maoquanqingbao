#!/usr/bin/env python3
"""
从 ima 知识库「Bwb aibox › 内容 › 大水哥ai说 › AITW周日报」拉取最新 AITW 周报。

用途：智见周报的固定数据源。ima 是原始发布地，Downloads 只是用户手动导出的副本，
两者可能不同步，本脚本以 ima 为准。

用法：
  python3 scripts/fetch-aitw.py            # 拉最新一期到本地（已存在则跳过）
  python3 scripts/fetch-aitw.py --list 4   # 只看最近 4 期，不下载

输出：~/Downloads/AITW_<tag>.md + ~/.hermes/attachments/AITW_<tag>.md
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

SKILL_DIR = os.path.expanduser("~/.hermes/skills/note-taking/ima")
IMA_API = os.path.join(SKILL_DIR, "ima_api.cjs")
KB_ID = "ima_kb_pHldJqek"            # Bwb aibox（个人知识库）
FOLDER_ID = "folder_7475223918045455"  # 内容 › 大水哥ai说 › AITW周日报
DL_DIR = os.path.expanduser("~/Downloads")
ATTACH_DIR = os.path.expanduser("~/.hermes/attachments")


def _opts():
    cid = open(os.path.expanduser("~/.config/ima/client_id")).read().strip()
    key = open(os.path.expanduser("~/.config/ima/api_key")).read().strip()
    return json.dumps({"clientId": cid, "apiKey": key})


def ima(path, body):
    """调用 ima openapi，返回解析后的 data；失败退出。"""
    r = subprocess.run(
        ["node", IMA_API, path, json.dumps(body), _opts()],
        capture_output=True, text=True, timeout=120,
    )
    if r.returncode != 0:
        sys.exit(f"[ima] 调用失败 {path}: {r.stderr.strip()[:300]}")
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        sys.exit(f"[ima] 返回非 JSON: {r.stdout[:300]}")
    if d.get("code") != 0:
        sys.exit(f"[ima] {path} 业务错误 code={d.get('code')} msg={d.get('msg')}")
    return d.get("data") or {}


def title_date(title):
    """统一抽成可比较的 YYYY-MM-DD，兼容三种命名：
    AITW周报_2026-12-13.md / AITW周报_2026w41_1011.md / AITW周报_2026w41.md
    """
    m = re.search(r"(\d{4})-(\d{2})-(\d{2})", title)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    # 带 MMDD 后缀：_2026w41_1011 → 2026-10-11
    m = re.search(r"(\d{4})w\d+[_-](\d{2})(\d{2})", title, re.I)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    # 只有周号：_2026w41 → ISO 周转该周周一
    m = re.search(r"(\d{4})w(\d{2})", title, re.I)
    if m:
        import datetime
        try:
            d = datetime.date.fromisocalendar(int(m.group(1)), int(m.group(2)), 1)
            return d.isoformat()
        except ValueError:
            return f"{m.group(1)}-01-01"
    return "0000-01-01"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", type=int, default=0, help="只列出最近 N 期，不下载")
    args = ap.parse_args()

    data = ima("openapi/wiki/v1/get_knowledge_list",
               {"knowledge_base_id": KB_ID, "folder_id": FOLDER_ID,
                "cursor": "", "limit": 30})
    files = [x for x in (data.get("knowledge_list") or [])
             if str(x.get("title", "")).lower().endswith(".md")
             and "AITW" in str(x.get("title", ""))]
    if not files:
        sys.exit("[aitw] 文件夹里没有 .md 周报，检查路径或权限")

    files.sort(key=lambda x: title_date(x["title"]), reverse=True)

    if args.list:
        print(f"[aitw] 最近 {min(args.list, len(files))} 期：")
        for f in files[:args.list]:
            print(f"  {title_date(f['title']):<12} {f['title']}")
        return

    latest = files[0]
    title = latest["title"]
    date_key = title_date(title)
    # 命名统一：AITW_<日期>.md（周号格式时用 wNN）
    if "-W" in date_key:
        yr, wk = date_key.split("-W")
        out_name = f"AITW_{yr}{wk}.md"
    else:
        out_name = f"AITW_{date_key}.md"

    os.makedirs(ATTACH_DIR, exist_ok=True)

    # 已下载且非空则跳过（内容以 ima 为准，但避免重复拉大文件）
    targets = [os.path.join(DL_DIR, out_name), os.path.join(ATTACH_DIR, out_name)]
    if all(os.path.exists(p) and os.path.getsize(p) > 1000 for p in targets):
        print(f"[aitw] 已是最新：{out_name}（{os.path.getsize(targets[0])} bytes）")
        return

    info = ima("openapi/wiki/v1/get_media_info", {"media_id": latest["media_id"]})
    url = (info.get("url_info") or {}).get("url")
    if not url:
        sys.exit("[aitw] get_media_info 没返回下载链接，请用 ima 客户端查看原文")

    tmp = os.path.join(ATTACH_DIR, f".{out_name}.tmp")
    r = subprocess.run(
        ["curl", "-sL", "-m", "90", "--noproxy", "*", url, "-o", tmp],
        capture_output=True, text=True,
    )
    if r.returncode != 0 or not os.path.exists(tmp) or os.path.getsize(tmp) < 1000:
        sys.exit(f"[aitw] 下载失败: {r.stderr.strip()[:200]}")

    for p in targets:
        shutil.copyfile(tmp, p)
    os.remove(tmp)
    size = os.path.getsize(targets[0])
    head = open(targets[0], encoding="utf-8", errors="replace").readline().strip()
    print(f"[aitw] 已下载 {out_name}（{size} bytes）")
    print(f"  标题：{head[:90]}")
    print(f"  位置：{targets[0]}")
    print(f"        {targets[1]}")


if __name__ == "__main__":
    main()
