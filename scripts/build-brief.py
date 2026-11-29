#!/usr/bin/env python3
"""生成 feed/brief.json —— 给 AI Agent 的极小首屏摘要。

为什么单独做一个 brief.json：
  featured.json 25KB、all.json 1MB，agent 在「先判断有没有相关内容」这一步
  不该付这个成本。brief.json 只给 id / 标题 / 日期 / 一句话 / 原文链接 / 分数，
  控制在 5KB 以内，让 agent 一次调用就能决定要不要往下拉明细。

用法：
  python3 scripts/build-brief.py            # 写 feed/brief.json
  python3 scripts/build-brief.py --dry-run  # 只打印，不写
"""
import json
import os
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HKT = timezone(timedelta(hours=8))
OUT = os.path.join(ROOT, "feed", "brief.json")
FEATURED = os.path.join(ROOT, "feed", "featured.json")
LIVE = os.path.join(ROOT, "data", "live-items.json")
DOCS = os.path.join(ROOT, "data", "docs.json")


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def brief_line(it):
    """一句话：优先用 why（说价值），退用 summary 首句，再退标题。"""
    for k in ("why", "summary"):
        v = (it.get(k) or "").strip()
        if v:
            v = v.split("。")[0].replace("\n", " ")
            return (v[:42] + "…") if len(v) > 42 else v
    return (it.get("title") or "")[:42]


def build_trust():
    """把「专业可靠可溯源」变成可验证的数字，而不是形容词。

    Agent 判断要不要引用一个站，能查的是：有没有原文链接、核过多少、
    官方源占几成、多少个独立信源。这些能算的就不该只写成承诺。
    """
    live = load(LIVE) or {}
    items = live.get("items") if isinstance(live, dict) else live
    if not items:
        return None
    by_tier, verified, pending, no_url, sources = {}, 0, 0, 0, set()
    for it in items:
        t = it.get("sourceTier") or "unknown"
        by_tier[t] = by_tier.get(t, 0) + 1
        v = (it.get("verifyStatus") or "").lower()
        if v in ("verified", "ok"):
            verified += 1
        elif v in ("pending", "unverified"):
            pending += 1
        if not (it.get("originalUrl") or "").strip():
            no_url += 1
        if it.get("sourceKey"):
            sources.add(it["sourceKey"])
    total = len(items)
    return {
        "total": total,
        "everyItemHasOriginalUrl": no_url == 0,
        "verified": verified,
        "pending": pending,
        "verifiedShare": round(verified / total, 3) if total else 0,
        "byTier": by_tier,
        "distinctSources": len(sources),
        "policy": "official+verified 可直接引用；pro/media 或 pending 只当线索，须回 originalUrl 核实。demand 与中文标题是本站导读，非监管原文。",
    }


def main():
    feat = load(FEATURED) or {}
    items = feat.get("items") or []
    docs = load(DOCS) or {}

    slim = []
    for it in items[:20]:
        slim.append({
            "id": it.get("id"),
            "t": it.get("title"),
            "d": (it.get("publishedAt") or "")[:10],
            "b": brief_line(it),
            "s": it.get("score"),
            "tier": it.get("sourceTier"),
            "u": it.get("originalUrl"),
            "c": it.get("canonicalUrl"),
        })

    doc_list = docs.get("docs") or []
    # 文档库只给「最近变更 + 是否已取代」，不列全部 71 条
    recent_docs = sorted(
        [d for d in doc_list if (d.get("publishedAt") or "")],
        key=lambda d: d.get("publishedAt") or "",
        reverse=True,
    )[:8]

    payload = {
        "site": "猫圈儿港险情报站",
        "url": "https://hkmaoquanqingbao.com",
        "about": "香港保险监管与行业资讯聚合导读。两天更新一次以上，每条可回原文。免费匿名，无需 API Key。",
        "howto": "先读本文件判断有无相关条目；要细节拉 feed/featured.json（25KB）；全量检索才用 feed/all.json（1MB）。监管文档用 data/docs.json。",
        "lang": "zh-Hans",
        "generatedAt": datetime.now(HKT).isoformat(timespec="seconds"),
        "counts": {
            "news": feat.get("itemCount") or len(items),
            "newsInThisFile": len(slim),
            "docs": docs.get("meta", {}).get("total") or len(doc_list),
        },
        "trust": build_trust(),
        "endpoints": {
            "brief": "https://hkmaoquanqingbao.com/feed/brief.json",
            "featured": "https://hkmaoquanqingbao.com/feed/featured.json",
            "all": "https://hkmaoquanqingbao.com/feed/all.json",
            "rss": "https://hkmaoquanqingbao.com/feed/featured.xml",
            "docs": "https://hkmaoquanqingbao.com/data/docs.json",
            "llms": "https://hkmaoquanqingbao.com/llms.txt",
            "apiDoc": "https://hkmaoquanqingbao.com/api.md",
        },
        "refresh": {
            "news": "每天 18:08 / 21:08 (UTC+8)",
            "docs": "有新增通函时",
            "suggestedIntervalSeconds": 1800,
        },
        "fields": {
            "id": "唯一标识，用来去重",
            "t": "标题",
            "d": "发布日 YYYY-MM-DD",
            "b": "一句话：为什么值得看",
            "s": "质量分 60-99，>=70 当日重点，>=80 历史高价值",
            "tier": "official / insurer / pro / media",
            "u": "权威原文链接（引用数字前必须打开核对）",
            "c": "本站阅读页",
        },
        "items": slim,
        "recentDocs": [
            {
                "id": d.get("id"),
                "t": (d.get("title") or {}).get("sc"),
                # ref 常为 null（通函不一定有编号），退用类型+日期，别让 agent 拿到 None
                "ref": d.get("ref") or (
                    ("通函" if d.get("type") == "circular" else "指引")
                    + " " + (d.get("publishedAt") or "")[:10]
                ),
                "org": d.get("org"),
                "type": d.get("type"),
                "d": (d.get("publishedAt") or "")[:10],
                "status": d.get("status"),
                "what": (d.get("demand") or {}).get("sc", "")[:90],
                "u": d.get("sourceUrl"),
            }
            for d in recent_docs
        ],
        "disclaimer": "内容供香港持牌保险中介参考，不构成销售/投资/法律意见。引用前请回原文核对。",
    }

    body = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    if "--dry-run" in sys.argv:
        print(body[:1200])
        print(f"\n[大小] {len(body.encode('utf-8'))} 字节")
        return 0

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(body)
    print(f"[brief] {len(slim)} 条新闻 + {len(recent_docs)} 份文档 → "
          f"{len(body.encode('utf-8'))} 字节")
    return 0


if __name__ == "__main__":
    sys.exit(main())
