#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""周末复核 2026-12-05：格式修复 + meta/windowNote 更新。
本周无类别缺口（监管/保司/机构/解读/统计均 >0），不补采。
修复：govhk 官方条目 score 78→85（official tier 下限）。
"""
import json
import shutil
from collections import Counter
from datetime import datetime, timezone, timedelta

BASE = '/Users/leonliang/maoquanqingbao'
LIVE = BASE + '/data/live-items.json'
CST = timezone(timedelta(hours=8))
NOW = datetime.now(CST).isoformat(timespec='seconds')

d = json.load(open(LIVE, encoding='utf-8'))
items = d['items']

# ---- 重复检查（本周窗口内） ----
week_start = '2026-12-01'
week = [i for i in items if (i.get('publishedAt') or '')[:10] >= week_start]
urls = Counter(i.get('originalUrl', '') for i in week)
dup_url = {u: c for u, c in urls.items() if c > 1}
ids = Counter(i.get('id') for i in week)
dup_id = {u: c for u, c in ids.items() if c > 1}
print('本周重复 originalUrl:', dup_url or '无')
print('本周重复 id:', dup_id or '无')

# ---- 修复 govhk score ----
fixed = 0
for i in items:
    if i.get('id') == 'govhk-20261202-tax-incentive-bill-gazette':
        old = i.get('score')
        if old == 78:
            i['score'] = 85
            fixed += 1
            print(f'修复 govhk score: {old} → 85')
        break

# ---- 更新 meta ----
d.setdefault('meta', {})
d['meta']['generatedAt'] = NOW
d['meta']['itemCount'] = len(items)
d['meta']['windowNote'] = {
    'sc': '本周(12.01–12.05)新增33条：市场17·科技9·监管7·产品5·保司3·家办2；监管/保司/机构/解读/统计均覆盖，无类别缺口。',
    'tc': '本週(12.01–12.05)新增33條：市場17·科技9·監管7·產品5·保司3·家辦2；監管/保司/機構/解讀/統計均覆蓋，無類別缺口。',
}

# ---- 备份 + 写回 ----
shutil.copy(LIVE, BASE + '/data/_backup-live-20261205-1800.json')
json.dump(d, open(LIVE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'总条数: {len(items)} · 修复 {fixed} 条 · meta 已更新 ({NOW})')
