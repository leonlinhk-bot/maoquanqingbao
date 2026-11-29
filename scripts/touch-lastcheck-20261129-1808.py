import json, datetime
P = '/Users/leonliang/maoquanqingbao/data/last-check.json'
d = json.load(open(P, encoding='utf-8'))
now = '2026-11-29T18:08:00+08:00'
d['lastCheck'] = now
for k, v in d.get('sources', {}).items():
    v['last'] = now
json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('updated', len(d['sources']), 'sources at', d['lastCheck'])
