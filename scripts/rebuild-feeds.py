#!/usr/bin/env python3
"""Rebuild feed JSON + RSS from live-items.json. Run after each data update."""
import json
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent
LIVE = ROOT / 'data/live-items.json'
FEED = ROOT / 'feed'; FEED.mkdir(parents=True, exist_ok=True)
now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def tx(obj):
    if not obj: return ''
    if isinstance(obj, dict): return obj.get('sc','') or obj.get('tc','') or ''
    return str(obj)
def esc(s): return str(s or '').replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')

data = json.loads(LIVE.read_text(encoding='utf-8'))
items = data['items']

def light(it):
    return {'id':it['id'],'title':tx(it.get('title')),'summary':tx(it.get('summary')),
            'why':tx(it.get('why')),'sourceLabel':tx(it.get('source','')),
            'sourceTier':it.get('sourceTier',''),
            'tags':(it.get('tags',{}).get('sc',[]) if isinstance(it.get('tags'),dict) else (it.get('tags') or [])),
            'themes':it.get('themes',[]),'publishedAt':it.get('publishedAt',''),
            'effectiveAt':it.get('effectiveAt',''),'score':it.get('score',0),
            'originalUrl':it.get('originalUrl',''),
            'canonicalUrl':f"https://hkmaoquanqingbao.com/#item={it['id']}",
            'verifyStatus':it.get('verifyStatus','pending'),'rolesImpact':it.get('rolesImpact',{})}

feat = [i for i in items if i.get('featured')][:20]
# ↑ 旧逻辑：只取手动打 featured 标记的条目，取前 20。
#   问题一：2026-07-28 之后没人再打标，featured.json 四个月内容没变。
#   问题二：纯按分数排，当天新增的低分条目（如 66/70 分的现场新闻）永远进不来，
#           结果「精选」全是高分的旧分析，agent 与 RSS 订阅者看不到「今天发生了什么」。
#   改为：最新 10 条（保时效）+ 近 14 天高价值（保质量）+ 手动置顶 + 历史高分兜底。
from datetime import datetime as _dt, timedelta as _td, timezone as _tz
_HKT = _tz(_td(hours=8))
_cut14 = (_dt.now(_HKT) - _td(days=14)).isoformat()
_latest = sorted(items, key=lambda x: x.get('publishedAt') or '', reverse=True)[:10]
_recent_hi = sorted(
    [i for i in items if (i.get('publishedAt') or '') >= _cut14 and (i.get('score') or 0) >= 70],
    key=lambda x: (-(x.get('score') or 0), x.get('publishedAt') or ''))
_hist_hi = sorted(
    [i for i in items if (i.get('score') or 0) >= 88],
    key=lambda x: (x.get('publishedAt') or ''), reverse=True)
_manual = [i for i in items if i.get('featured')]
_seen, feat = set(), []
for _i in _latest + _recent_hi + _manual + _hist_hi:
    if _i.get('id') in _seen:
        continue
    _seen.add(_i.get('id'))
    feat.append(_i)
    if len(feat) >= 20:
        break
FEED.joinpath('featured.json').write_text(json.dumps({
    'feed':'featured','title':'猫圈儿港险情报站 · 精选','generatedAt':now,'itemCount':len(feat),'items':[light(i) for i in feat]
},ensure_ascii=False,indent=2),encoding='utf-8')

FEED.joinpath('all.json').write_text(json.dumps({
    'feed':'all','title':'猫圈儿港险情报站 · 全部动态索引','generatedAt':now,'itemCount':len(items),
    'items':[{'id':it['id'],'title':tx(it.get('title',{})),'sourceTier':it.get('sourceTier',''),
             'themes':it.get('themes',[]),'publishedAt':it.get('publishedAt',''),
             'score':it.get('score',0),'canonicalUrl':f"https://hkmaoquanqingbao.com/#item={it['id']}",
             'originalUrl':it.get('originalUrl','')} for it in items]
},ensure_ascii=False,indent=2),encoding='utf-8')

rss_body = [f"""    <item>
      <title>{esc(tx(it.get('title',{})))}</title>
      <link>{esc(it.get('originalUrl','') or f'https://hkmaoquanqingbao.com/#item={it["id"]}')}</link>
      <guid isPermaLink="false">{it['id']}@hkmaoquanqingbao</guid>
      <pubDate>{it.get('publishedAt','')}</pubDate>
      <description><![CDATA[{tx(it.get('summary',''))}<br/><br/><strong>为什么重要：</strong>{tx(it.get('why',''))}]]></description>
    </item>""" for it in feat[:20]]
FEED.joinpath('featured.xml').write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>猫圈儿港险情报站 · 精选 RSS</title>
    <link>https://hkmaoquanqingbao.com</link>
    <description>香港保险监管与行业资讯聚合导读 · 每条可回追原文</description>
    <language>zh-Hant</language>
    <lastBuildDate>{now}</lastBuildDate>
    <atom:link href="https://hkmaoquanqingbao.com/feed/featured.xml" rel="self" type="application/rss+xml"/>
{chr(10).join(rss_body)}
  </channel>
</rss>""",encoding='utf-8')

# --- Auto-sync: update meta.windowNote + app.js embedded DATA ---
n = len(items)
data['meta']['windowNote'] = {'sc': f'本库{n}条。', 'tc': f'本庫{n}條。'}
data['meta']['itemCount'] = n
# Future-date guard: 手动入库可能误把文章内部引用的日期当作发布时间
from datetime import datetime as _dt, timezone as _tz
_now = _dt.now(_tz.utc)
_future_ids = []
for _i in items:
    _s = (_i.get('publishedAt') or '').replace('Z', '+00:00')
    if not _s:
        continue
    try:
        _d = _dt.fromisoformat(_s)
        if _d.tzinfo is None:
            _d = _d.replace(tzinfo=_tz.utc)
        if _d > _now:
            _future_ids.append(_i['id'])
    except Exception:
        pass
if _future_ids:
    print(f'[guard] future-dated items: {_future_ids}')
# tags 格式守卫：tags.sc/tc 必须是数组。曾出现 cron 写入字符串 "A|B|C" →
# 前端 (tags.sc).slice(0,3).map(...) 抛 TypeError → 整个列表渲染崩溃、页面空白
_tags_fixed = []
for _i in items:
    _t = _i.get('tags')
    if isinstance(_t, dict):
        for _k in ('sc', 'tc'):
            _v = _t.get(_k)
            if isinstance(_v, str):
                _t[_k] = [x.strip() for x in _v.split('|') if x.strip()]
                _tags_fixed.append(f"{_i.get('id')}.{_k}")
    elif isinstance(_t, list):
        _i['tags'] = {'sc': _t, 'tc': _t}
        _tags_fixed.append(f"{_i.get('id')}(list->dict)")
if _tags_fixed:
    print(f"[guard] tags 格式自动修复 {len(_tags_fixed)} 处: {_tags_fixed[:5]}")
# Auto-refresh stats.intelligence from real data (keep other stats blocks untouched)
try:
    inte = data.setdefault('stats', {}).setdefault('intelligence', {})
    from collections import Counter as _C
    tiers = _C(i.get('sourceTier', '?') for i in items)
    tier_labels = {'official': '监管一手', 'insurer': '保司公告', 'broker': '经纪行',
                   'media': '媒体报道', 'pro': '专业解读', 'research': '机构研究'}
    inte['totalItems'] = n
    inte['subtitle'] = {'sc': f'自动从 {n} 条资讯聚合 · sourceKey 标准化完成',
                        'tc': f'自動從 {n} 條資訊聚合 · sourceKey 標準化完成'}
    inte['sourceTiers'] = [{'tier': t, 'count': tiers.get(t, 0), 'label': tier_labels.get(t, t)}
                           for t in ('official', 'insurer', 'broker', 'media', 'pro', 'research') if tiers.get(t)]
    themes = _C()
    for i in items:
        for t in (i.get('themes') or []):
            themes[t] += 1
    theme_labels = {'market': '市场', 'reg': '监管', 'compliance': '合规', 'firm': '保司',
                    'offshore': '跨境', 'macro': '宏观', 'product': '产品', 'channel': '渠道',
                    'tech': '科技', 'family-office': '家办', 'par': '分红', 'uw': '核保理赔',
                    'career': '职业', 'identity-planning': '身份规划', 'global-allocation': '全球配置',
                    'reinsurance': '再保险', 'cross-border': '跨境', 'health': '健康医疗',
                    'insurtech': '保险科技', 'taxation': '税务', 'results': '业绩',
                    'retirement': '退休养老', 'benchmark': '对标', 'esg': 'ESG',
                    'captive': '专属自保', 'ai': '人工智能', 'cyber': '网络风险',
                    'annuity': '年金', 'global-wealth': '全球财富', 'ils': '保险相连证券'}
    inte['topThemes'] = [{'theme': t, 'count': c, 'label': theme_labels.get(t, t)}
                         for t, c in themes.most_common(10)]
    dates = sorted(i.get('publishedAt', '') for i in items if i.get('publishedAt'))
    if dates:
        inte['dateRange'] = {'sc': f"{dates[0][:10]} ~ {dates[-1][:10]}",
                             'tc': f"{dates[0][:10]} ~ {dates[-1][:10]}"}
except Exception as e:
    print(f'[warn] intelligence auto-refresh failed: {e}')

# --- Auto-sync: digests 自动补桶（daily/weekly/monthly/yearly 跟随时段最新日期） ---
# 历史 digests 是手动构建的静态数据（曾停在 2026-07-30 不随每日更新）。
# 规则：按 publishedAt 归入对应日/周/月/年桶；已有桶的 key 不重建（保留 itemIds 语义），只补缺的桶。
try:
    from datetime import datetime as _dts, timedelta as _td
    _dig = data.setdefault('digests', {})
    _have_d = set(x.get('key') for x in _dig.get('daily', []))
    _have_w = set(x.get('key') for x in _dig.get('weekly', []))
    _have_m = set(x.get('key') for x in _dig.get('monthly', []))
    _have_y = set(x.get('key') for x in _dig.get('yearly', []))
    # 只对「当日之前」的条目建桶，防止未来日期污染
    _today = _dt.now(_tz.utc).strftime('%Y-%m-%d')
    _bk_d, _bk_w, _bk_m, _bk_y = {}, {}, {}, {}
    for _i in items:
        _s = (_i.get('publishedAt') or '')[:10]
        if not _s or _s > _today:
            continue
        try:
            _dd = _dt.strptime(_s, '%Y-%m-%d')
        except Exception:
            continue
        # ISO 周号（与历史 2026-W31 格式一致）
        _iso = _dd.isocalendar()
        _wk = f"{_iso[0]}-W{_iso[1]:02d}"
        _bk_d.setdefault(_s, []).append(_i['id'])
        _bk_w.setdefault(_wk, []).append(_i['id'])
        _bk_m.setdefault(_s[:7], []).append(_i['id'])
        _bk_y.setdefault(_s[:4], []).append(_i['id'])
    def _mk(key, ids, suffix=''):
        return {'key': key, 'label': {'sc': key + suffix, 'tc': key + suffix},
                'itemCount': len(ids), 'itemIds': ids}
    # 各粒度：新桶 + 已有桶合并，按 key 倒序统一排序（无条件执行，幂等修正历史乱序）
    def _merged(existing, newmap, newkeys, suffix=''):
        # ⚠️ 2026-10-13 修复：原先「已有 key 不重建」→ 同一周/月里**后续新增的条目永远不计入**
        # 实测后果：W41 记录 28 条 / 实际 168 条，W39 记录 13 / 实际 162，W40 记录 23 / 实际 123。
        # 现改为：凡当前数据里有条目的桶，一律重算 itemIds/itemCount（幂等且准确）；
        # 只有「当前已无数据」的旧桶才原样保留（不丢历史）。
        out = [_mk(k, newmap[k], suffix) for k in newmap]
        keep = [x for x in (existing or []) if x.get('key') not in newmap]
        return sorted(out + keep, key=lambda x: x.get('key', ''), reverse=True)
    _new_d = sorted((k for k in _bk_d if k not in _have_d), reverse=True)
    _dig['daily'] = _merged(_dig.get('daily', []), _bk_d, _new_d)
    _new_w = sorted((k for k in _bk_w if k not in _have_w), reverse=True)
    _dig['weekly'] = _merged(_dig.get('weekly', []), _bk_w, _new_w)
    _new_m = sorted((k for k in _bk_m if k not in _have_m), reverse=True)
    _dig['monthly'] = _merged(_dig.get('monthly', []), _bk_m, _new_m)
    _new_y = sorted((k for k in _bk_y if k not in _have_y), reverse=True)
    _dig['yearly'] = _merged(_dig.get('yearly', []), _bk_y, _new_y, suffix=' 年')
    if _new_d or _new_w or _new_m or _new_y:
        print(f"[digests] 补桶 daily+{len(_new_d)} weekly+{len(_new_w)} monthly+{len(_new_m)} yearly+{len(_new_y)}")
except Exception as e:
    print(f'[warn] digests auto-fill failed: {e}')

LIVE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')

# ── 数据外链：生成 data/core.json（首屏子集）+ data/items.json（全量）──
# 取代过去把全量数据内嵌进 app.js 的做法（app.js 只剩逻辑 ~85KB，
# 首屏只等 core.json，全量 items 后台静默加载后刷新）。
from datetime import datetime as _dt2, timezone as _tz2, timedelta as _td2
_items_all = data.get('items', [])
_today2 = _dt2.now(_tz2.utc)

# 首屏子集：近 14 天（按 score 降序）+ score≥80 高分（今日脉搏用），上限 140 条
_cut14 = (_today2 - _td2(days=14)).strftime('%Y-%m-%d')
_first = {}
for _i in sorted(_items_all, key=lambda x: -(x.get('score') or 0)):
    _p = (_i.get('publishedAt') or '')[:10]
    if _p >= _cut14 or (_i.get('score') or 0) >= 80:
        _first[_i['id']] = _i
    if len(_first) >= 140:
        break
_core = {k: v for k, v in data.items() if k != 'items'}
_core['items'] = list(_first.values())
_core['__partial'] = True                      # 标记：这是首屏子集
_core['__fullCount'] = len(_items_all)

DATA_DIR = ROOT / 'data'
DATA_DIR.joinpath('core.json').write_text(
    json.dumps(_core, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
DATA_DIR.joinpath('items.json').write_text(
    json.dumps({'generatedAt': now, 'itemCount': len(_items_all), 'items': _items_all},
               ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print(f"[data] core.json: {len(_core['items'])}/{len(_items_all)} 条 · "
      f"items.json: {len(_items_all)} 条")

app_path = ROOT / 'app.js'

# 更新 index.html 的 app.js 版本号（cache-busting，避免浏览器缓存旧版）
# 版本号 = 条数 + 构建时间戳：改 app.js 逻辑但条数不变时，时间戳变化照样强制浏览器拉新版
import re as _re, time as _time
_idx_path = ROOT / 'index.html'
if _idx_path.exists():
    _idx = _idx_path.read_text(encoding='utf-8')
    _ver = f"{n}.{int(_time.time())}"
    # ⚠️ 只替换 <script src="app.js..."> 标签内的版本号——早期用的宽松正则
    # `app\.js(\?v=[^"]*)?` 会连注释/文案里的 "app.js" 一起替换，破坏 HTML（曾导致线上白屏）
    _idx_new = _re.sub(r'(<script src=")app\.js(?:\?v=[^"]*)?(")', rf'\1app.js?v={_ver}\2', _idx)
    # 同步数据版本号（core.json / items.json 用它做缓存失效）
    _idx_new = _re.sub(r'window\.HKII_VER\s*=\s*"[^"]*"', f'window.HKII_VER = "{_ver}"', _idx_new)
    # styles.css 也要带版本号——否则改了 CSS 用户刷新也看不到（与 app.js 当年同一类缓存坑）
    _idx_new = _re.sub(r'(<link rel="stylesheet" href=")styles\.css(?:\?v=[^"]*)?(")',
                       rf'\1styles.css?v={_ver}\2', _idx_new)
    if _idx_new != _idx:
        _idx_path.write_text(_idx_new, encoding='utf-8')

print(f"OK featured={len(feat)} all={n} windowNote=synced app.js=rebuilt")
# --- Closure check ---
checks = []
try:
    import json
    # 1. live-items.json
    live = json.loads(LIVE.read_text(encoding='utf-8'))
    live_n = len(live.get('items',[]))
    checks.append(f"live-items: {live_n}")
    # 2. feed/all.json
    allf = json.loads(FEED.joinpath('all.json').read_text(encoding='utf-8'))
    checks.append(f"feed/all: {allf.get('itemCount','?')}")
    # 3. feed/featured.json
    featf = json.loads(FEED.joinpath('featured.json').read_text(encoding='utf-8'))
    checks.append(f"feed/featured: {featf.get('itemCount','?')}") 
    # 4. 外链数据：data/items.json 全量 + data/core.json 首屏子集
    _items_json = json.loads((ROOT/'data'/'items.json').read_text(encoding='utf-8'))
    checks.append(f"data/items: {_items_json.get('itemCount','?')}")
    _core_json = json.loads((ROOT/'data'/'core.json').read_text(encoding='utf-8'))
    checks.append(f"data/core: {len(_core_json.get('items',[]))}条(首屏)")
    # 5. digests
    dig = live.get('digests',{})
    for p in ['daily','weekly','monthly','yearly']:
        checks.append(f"digests-{p}: {len(dig.get(p,[]))}")
    # 6. windowNote
    wn = live.get('meta',{}).get('windowNote',{})
    checks.append(f"windowNote: {wn.get('sc','?')}")
    # 7. agent.html (check if item count is embedded)
    agent_path = ROOT / 'agent.html'
    if agent_path.exists():
        agent_content = agent_path.read_text(encoding='utf-8')
        checks.append("agent.html: exists")
    # 8. sync stats.json from live-items stats
    stats_path = ROOT / 'data' / 'stats.json'
    if stats_path.exists():
        import json as _j2
        st = _j2.loads(stats_path.read_text(encoding='utf-8'))
        si = live.get('stats', {}).get('intelligence', {})
        st['intelligence'] = si
        stats_path.write_text(_j2.dumps(st, ensure_ascii=False, indent=2), encoding='utf-8')
        checks.append("stats.json: synced")
    print("  closure: " + " | ".join(checks))
except Exception as e:
    print(f"  closure check failed: {e}")
