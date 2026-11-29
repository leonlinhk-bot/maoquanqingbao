#!/usr/bin/env python3
"""为监管文档库生成单份文档的 JSON 端点。

为什么要拆成每份一个文件：
  docs.json 是 73KB 的全量包。agent 想问「保监局网络韧性通函要求做什么」时，
  不该为了 71 份文档里的 1 份付 73KB。拆开后单份 1-2KB，并且每份有稳定 URL，
  AI 可以直接引用某个具体端点（引用粒度决定被引用的概率）。

产物：
  data/doc/<id>.json      单份文档（含 demand / 场景 / 角色影响 / 原文链接）
  data/doc/index.json     索引（id + 标题 + 机构 + 日期 + 一句话需求），约 15KB

用法：
  python3 scripts/build-doc-endpoints.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "data", "docs.json")
OUT_DIR = os.path.join(ROOT, "data", "doc")
BASE = "https://hkmaoquanqingbao.com"
HALFLIFE_LABEL = {
    "very-long": "10 年以上（条例级）",
    "long": "3–5 年（指引级）",
    "mid": "1–3 年（通函级）",
    "short": "3–12 个月",
}


def main():
    with open(SRC, encoding="utf-8") as f:
        data = json.load(f)
    docs = data.get("docs") or []
    scenarios = data.get("scenarios") or {}
    meta = data.get("meta") or {}

    os.makedirs(OUT_DIR, exist_ok=True)

    seen_ids = set()
    index = []
    written = 0

    for d in docs:
        did = d.get("id")
        if not did or did in seen_ids:
            print(f"[skip] 重复或缺失 id: {did}", file=sys.stderr)
            continue
        seen_ids.add(did)

        sc_list = d.get("scenario") or []
        payload = {
            "id": did,
            "title": d.get("title"),
            "org": d.get("org"),
            "orgName": {"ia": "保险业监管局", "hkma": "香港金融管理局", "pcpd": "个人资料私隐专员公署"}.get(d.get("org"), d.get("org")),
            "type": d.get("type"),
            "ref": d.get("ref"),
            "publishedAt": d.get("publishedAt"),
            "status": d.get("status"),
            # 这份文档最值钱的两个字段：要做什么 / 什么时候用
            "demand": d.get("demand"),
            "scenario": [
                {"code": s, "name": (scenarios.get(s) or {}).get("name", s)}
                for s in sc_list
            ],
            "topics": d.get("topics"),
            "halflife": d.get("halflife"),
            "halflifeNote": HALFLIFE_LABEL.get(d.get("halflife"), d.get("halflife")),
            "rolesImpact": d.get("rolesImpact"),
            "replaces": d.get("replaces"),
            "supersededBy": d.get("supersededBy"),
            # 溯源：引用务必回原文
            "sourceUrl": d.get("sourceUrl"),
            "attachments": d.get("attachments") or [],
            "provenance": {
                "publisher": "监管机构原文",
                "indexedBy": "猫圈儿港险情报站",
                "note": "title 与 demand 为本站中文导读，非监管原文；引用数字与条文前请打开 sourceUrl 核对。",
            },
            "selfUrl": f"{BASE}/data/doc/{did}.json",
            "collectionUrl": f"{BASE}/data/docs.json",
        }

        path = os.path.join(OUT_DIR, f"{did}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
        written += 1

        index.append({
            "id": did,
            "t": (d.get("title") or {}).get("sc"),
            "org": d.get("org"),
            "type": d.get("type"),
            "ref": d.get("ref"),
            "d": (d.get("publishedAt") or "")[:10],
            "scenario": sc_list,
            "status": d.get("status"),
            "what": (d.get("demand") or {}).get("sc", "")[:60],
            "u": f"{BASE}/data/doc/{did}.json",
        })

    # 索引按发布日期倒序，替代「按 id 猜」
    index.sort(key=lambda x: x.get("d") or "", reverse=True)

    index_payload = {
        "site": "猫圈儿港险情报站",
        "what": "监管文档库单份端点索引。每条 u 是该文档的独立 JSON。",
        "howto": "先用本索引找到要哪份，再拉对应的 u（单份 1-2KB）。不需要全量时别拉 data/docs.json（约 73KB）。",
        "updatedAt": meta.get("updatedAt"),
        "count": len(index),
        "disclaimer": meta.get("disclaimer"),
        "docs": index,
    }
    with open(os.path.join(OUT_DIR, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index_payload, f, ensure_ascii=False, separators=(",", ":"))

    size_index = os.path.getsize(os.path.join(OUT_DIR, "index.json"))
    sizes = [os.path.getsize(os.path.join(OUT_DIR, f"{i['id']}.json")) for i in index[:10]]
    print(f"[doc-endpoints] {written} 份单文档 + index.json（{size_index/1024:.1f}KB）")
    if sizes:
        print(f"  单份平均 {sum(sizes)/len(sizes)/1024:.1f}KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
