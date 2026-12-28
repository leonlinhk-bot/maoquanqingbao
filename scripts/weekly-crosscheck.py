#!/usr/bin/env python3
"""
周更交叉核对：AITW（ima 附件）× 猫圈站内条目

用途：智见本周先读 ima 的 AITW，再用本脚本与猫圈同周条目交叉比对，
      输出「共同覆盖 / AITW 独占 / 猫圈独占」三栏，作为两刊分工与补项的依据。

用法：
  python3 scripts/weekly-crosscheck.py --aitw ~/.hermes/attachments/AITW_2026-12-13.md \
      --from 2026-12-07 --to 2026-12-13

输出：终端表格 + 追加到 data/_crosscheck/<date>.json

判定方式：以「专有实体」匹配（机构缩写、公司名、编号），不靠人眼扫全文。
实体清单随业务增长，直接改 ENTITIES。
"""
import argparse
import json
import os
import re
from datetime import date

# 用于匹配的专有实体：中文名 / 英文缩写 / 通函编号
ENTITIES = {
    "GL36": [r"GL\s*36"],
    "GL8": [r"GL\s*8", r"Guideline\s*8"],
    "精神健康研究": [r"精神健康", r"mental health"],
    "年报": [r"年报", r"Annual Report"],
    "保费融资": [r"保费融资", r"premium financing"],
    "HIBOR": [r"HIBOR"],
    "基本利率": [r"基本利率", r"base rate"],
    "强积金": [r"强积金", r"MPF"],
    "全自由行": [r"全自由行"],
    "日内瓦协会": [r"日内瓦协会", r"Geneva Association"],
    "英伟达": [r"英伟达", r"Nvidia", r"NVIDIA"],
    "PwC": [r"PwC", r"普华永道"],
    "AI责任险": [r"AI\s*责任险", r"AI liability", r"agentic.*insurance"],
    "智能体": [r"智能体", r"agentic", r"agent"],
    "资料外泄": [r"外泄", r"泄露", r"資料外泄", r"未授[權权]存取", r"遭入侵", r"资料事故",
                 r"資料事故", r"data breach", r"网络安全事件", r"網絡安全事件"],
    "宏利": [r"宏利", r"Manulife"],
    "保诚": [r"保诚", r"Prudential"],
    "永明": [r"永明", r"Sun Life", r"SunLife"],
    "安盛": [r"安盛", r"AXA"],
    "友邦": [r"友邦", r"AIA"],
    "中介结构": [r"经纪公司", r"个人代理", r"持牌中介"],
    "J-ICS": [r"J-ICS"],
    "第一生命": [r"第一生命", r"Dai-ichi"],
    "InsurTech融资": [r"InsurTech", r"Brain Co", r"Obin", r"Corgi", r"Antidote"],
    "私隐条例": [r"私隐条例", r"私隱條例", r"PDPO", r"私隐专员", r"私隱專員", r"48\s*小时.{0,4}通报"],
    "LMA条款": [r"LMA\s*\d{3,4}", r"Lloyd's Market Association", r"劳合社市场协会"],
    "OPC专属险": [r"渝创保", r"OPC", r"一人公司"],
    "后量子密码": [r"后量子", r"後量子", r"\bPQC\b"],
    "虚拟资产": [r"虚拟资产", r"稳定币"],
    "资本规则": [r"估值及资本规则", r"RBC", r"资本规则"],
    "巨灾债": [r"巨灾债", r"catastrophe bond", r"ILS"],
    "FOMC": [r"FOMC", r"美联储", r"加息"],
}


def load_aitw(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    # 抽「主题一~八」+「核心洞察」的标题行，作为可读标签
    heads = re.findall(r"\*\*主题[一二三四五六七八九十]+｜([^*]{4,80})\*\*", txt)
    insights = re.findall(r"\*\*洞察[一二三四五六七八九十]+｜([^*]{4,80})\*\*", txt)
    return txt, [h.strip() for h in heads], [i.strip() for i in insights]


def load_items(lo, hi):
    d = json.load(open("data/live-items.json", encoding="utf-8"))
    out = []
    for x in d["items"]:
        p = str(x.get("publishedAt", ""))[:10]
        if lo <= p <= hi:
            t = x.get("title")
            t = t.get("sc") if isinstance(t, dict) else str(t)
            out.append({"title": t, "score": x.get("score") or 0, "tier": x.get("sourceTier"),
                        "date": p, "id": x.get("id")})
    return out


def hits(text, patterns):
    return any(re.search(p, text, re.I) for p in patterns)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--aitw", required=True)
    ap.add_argument("--from", dest="lo", required=True)
    ap.add_argument("--to", dest="hi", required=True)
    args = ap.parse_args()

    aitw_txt, heads, insights = load_aitw(args.aitw)
    items = load_items(args.lo, args.hi)
    joined_items = "\n".join(f"{i['title']}" for i in items)

    both, aitw_only, site_only = [], [], []
    for label, pats in ENTITIES.items():
        in_aitw = hits(aitw_txt, pats)
        matched = [i for i in items if hits(i["title"], pats)]
        if in_aitw and matched:
            both.append((label, len(matched), max(i["score"] for i in matched)))
        elif in_aitw and not matched:
            aitw_only.append(label)
        elif matched and not in_aitw:
            site_only.append((label, len(matched), max(i["score"] for i in matched)))

    print(f"AITW：{os.path.basename(args.aitw)}")
    print(f"猫圈：{args.lo} ~ {args.hi}，{len(items)} 条")
    print()
    print(f"【共同覆盖 {len(both)}】— 同一事件两边都有，需分角度")
    for l, n, s in sorted(both, key=lambda x: -x[2]):
        print(f"  · {l:<12} 站内 {n} 条（最高 {s} 分）")
    print()
    print(f"【AITW 独占 {len(aitw_only)}】— 猫圈无，需核源后才考虑补")
    for l in aitw_only:
        print(f"  · {l}")
    print()
    print(f"【猫圈独占 {len(site_only)}】— AITW 盲区，本站自采优势")
    for l, n, s in sorted(site_only, key=lambda x: -x[2])[:12]:
        print(f"  · {l:<12} {n} 条（最高 {s} 分）")
    print()

    os.makedirs("data/_crosscheck", exist_ok=True)
    out = os.path.join("data/_crosscheck", f"{date.today().isoformat()}.json")
    json.dump({
        "aitw": os.path.basename(args.aitw),
        "window": [args.lo, args.hi],
        "site_items": len(items),
        "aitw_headers": heads,
        "aitw_insights": insights,
        "both": [{"entity": l, "site_count": n, "top_score": s} for l, n, s in both],
        "aitw_only": aitw_only,
        "site_only": [{"entity": l, "site_count": n, "top_score": s} for l, n, s in site_only],
    }, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"已存 {out}")


if __name__ == "__main__":
    main()
