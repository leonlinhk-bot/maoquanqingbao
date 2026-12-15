#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 18:08 日更采集：入库 1 条 + 回写 last-check。

窗口：上一轮 lastCheck 2026-12-15 17:32 → 本轮 18:08（约 36 分钟）。
上轮为月度扫描（家办 5 条 + 保险科技 5 条），日更 RSS 未跑，因此本轮把
12/14 21:12 之后 insuranceasia RSS 的 12/15 批次也一并核了：

1) insuranceasia 12/15 05:00《Hong Kong insurance actuaries could earn $38,300 monthly: Randstad》
   → 入库（HK 本地薪酬数据，market）
2) insuranceasia 12/15 其余 5 条（台湾外币寿险、PhilHealth、澳洲一般险、Sun Life 菲律宾、MAS 放宽基本险销售要求）
   → 非港，未录
3) HKMA Open API：12/15 三条（HKEX×金管局衍生产品收市后交易数码支付、外汇基金票据投标、
   金管局与国际商会签全球贸易融资中心协议）→ 均非保险，未录
4) govhk RSS：12/15 17:30–18:04 新稿（警务处、外汇基金票据、立法会环境事务委员会视察）
   → 非保险，未录
5) IA：Cloudflare 拦截（不重试）；ia-doc-watch 通函/指引 74 条与基线一致无新增
6) 保司新闻稿页：AIA 最新 11/21、AXA 最新 12/07、永明最新 12/14（夹心世代，已入库）
7) 苏黎世暗网兜售 12/15 续报（HK01 10:12 / 经济一周）：同一事件，12/14 已入 scmp 条，按同 cluster 不重复
8) 媒体搜索：AIA Q3 VONB（10/30）、富卫入股 bolttech（10/12）、PICC sidecar ILS（10/14）、
   太平港珠澳跨境车险（2018）→ 均旧闻，已在库或在窗口外
"""
import json, datetime, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
now_dt = datetime.datetime.now().astimezone().replace(microsecond=0)
now = now_dt.isoformat()

items_path = os.path.join(BASE, 'data', 'live-items.json')
d = json.load(open(items_path, encoding='utf-8'))
items = d['items']

new_items = [
{
 "id": "insuranceasia-20261215-hk-insurance-salary-guide-2027",
 "clusterCount": 1,
 "score": 64,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "insuranceasia",
 "contentKind": "report",
 "title": {
  "sc": "Randstad 2027薪酬指南：香港保险首席精算师月薪最高38,300美元（HK$30万）　全行加薪仅2%–5%",
  "tc": "Randstad 2027薪酬指南：香港保險首席精算師月薪最高38,300美元（HK$30萬）　全行加薪僅2%–5%"
 },
 "summary": {
  "sc": "Randstad《2027市场展望与薪酬指南》显示，香港保险业首席精算师基本月薪23,000至38,300美元（HK$18万至30万），为业内最高薪职位之一；首席核保HK$17万至25万、首席分销官HK$15万至26万、产品开发主管HK$18万至23万、银保主管HK$11.5万至18万。全港各行业2027年加薪普遍仅2%至5%，转投创收或专业技术岗位者可获20%至25%加幅。",
  "tc": "Randstad《2027市場展望與薪酬指南》顯示，香港保險業首席精算師基本月薪23,000至38,300美元（HK$18萬至30萬），為業內最高薪職位之一；首席核保HK$17萬至25萬、首席分銷官HK$15萬至26萬、產品開發主管HK$18萬至23萬、銀保主管HK$11.5萬至18萬。全港各行業2027年加薪普遍僅2%至5%，轉投創收或專業技術崗位者可獲20%至25%加幅。"
 },
 "why": {
  "sc": "人才市场的价格信号：在「普调2%–5%」的大环境下，险企仍愿为精算、核保、分销与转型主管付高溢价，反映新资本制度、产品复杂度与跨境业务的稀缺性。招人与留才该按岗位稀缺度分层，而不是一刀切普调；前线主管薪酬区间也可作高端人才转介时的谈资。",
  "tc": "人才市場的價格信號：在「普調2%–5%」的大環境下，險企仍願為精算、核保、分銷與轉型主管付高溢價，反映新資本制度、產品複雜度與跨境業務的稀缺性。招人與留才該按崗位稀缺度分層，而不是一刀切普調；前線主管薪酬區間也可作高端人才轉介時的談資。"
 },
 "actions": {
  "front": {
   "sc": "与客户或候选人聊行业前景时，用「首席精算师月薪最高HK$30万」说明香港仍是区域高薪市场，比空讲前景有说服力。",
   "tc": "與客戶或候選人聊行業前景時，用「首席精算師月薪最高HK$30萬」說明香港仍是區域高薪市場，比空講前景有說服力。"
  },
  "midback": {
   "sc": "按这张表校准核保、合规、理赔主管的薪酬带宽，别用「行业普调2%–5%」去谈核心岗留才。",
   "tc": "按這張表校準核保、合規、理賠主管的薪酬帶寬，別用「行業普調2%–5%」去談核心崗留才。"
  },
  "lead": {
   "sc": "2027年险企招聘只补创收与科技岗位、整体审慎——可作团队人力规划与外部招聘时机的参考。",
   "tc": "2027年險企招聘只補創收與科技崗位、整體審慎——可作團隊人力規劃與外部招聘時機的參考。"
  },
  "cross": {
   "sc": "薪酬数字只作行业参考，不引用为任何单一公司的薪酬承诺或招聘条件。",
   "tc": "薪酬數字只作行業參考，不引用為任何單一公司的薪酬承諾或招聘條件。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
 "source": {
  "sc": "Insurance Asia（引 Randstad《2027 market outlook & salary guide》）[EN原文]",
  "tc": "Insurance Asia（引 Randstad《2027 market outlook & salary guide》）[EN原文]",
  "lang": "en"
 },
 "boards": ["market"],
 "themes": ["talent", "market", "hong-kong"],
 "tags": {
  "sc": ["Randstad", "薪酬指南", "精算师", "核保", "人才市场", "2027"],
  "tc": ["Randstad", "薪酬指南", "精算師", "核保", "人才市場", "2027"]
 },
 "publishedAt": "2026-12-15T05:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/in-focus/hong-kong-insurance-actuaries-could-earn-38300-monthly-randstad"
}
]

for n in new_items:
    for k in ("sc", "tc"):
        print(f"  summary[{k}] len={len(n['summary'][k])}")

existing_ids = {i['id'] for i in items}
added = [n for n in new_items if n['id'] not in existing_ids]
if not added:
    print('无新增（已存在）')
else:
    d['items'] = added + items
    d['meta']['generatedAt'] = now
    d['meta']['itemCount'] = len(d['items'])
    d['meta']['windowNote'] = {"sc": f"本库{len(d['items'])}条。", "tc": f"本庫{len(d['items'])}條。"}
    with io.open(items_path, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f'已插入 {len(added)} 条，库内合计 {len(d["items"])} 条')

# ---- 回写 last-check ----
lc_path = os.path.join(BASE, 'data', 'last-check.json')
lc = json.load(open(lc_path, encoding='utf-8'))
lc['lastCheck'] = now

NOTES = {
 "ia_press": "2026-12-15 18:08 新闻稿页仍被 Cloudflare 拦截（不重试）；ia-doc-watch 通函/指引 74 条与基线一致；媒体与镜像侧本轮无新稿线索。属页内无法核实，非「零新增」。",
 "ia_circular": "2026-12-15 18:08 ia-doc-watch：通函 2026 年 17 条、2025 年 20 条、指引 37 条，共 74 条，与基线一致无新增。",
 "hkma_press": "2026-12-15 18:08 Open API 20 条复核：12/15 三条为 HKEX×金管局衍生产品收市后交易数码支付、外汇基金票据投标结果、金管局与国际商会签全球贸易融资中心协议；均非保险。无保险相关新稿。",
 "aia_news": "2026-12-15 18:08 新闻稿页复核：首屏最新仍为 11/21「全方位医疗伙伴」，无新稿。",
 "manulife_news": "2026-12-15 18:08 未复核（距上轮 17:32 仅 36 分钟；该页本机直连常被 Akamai 挡）。",
 "prudential_news": "2026-12-15 18:08 未复核（距上轮 36 分钟；页面 JS 渲染，18:00 feed 通道无新增）。",
 "axa_news": "2026-12-15 18:08 新闻中心复核：最新仍为 12/07 基层及预防性医疗网络（已在库），无新稿。",
 "sunlife_news": "2026-12-15 18:08 新闻室复核：最新仍为 12/14 夹心世代调查（已在库），无新稿。",
 "insurance_asia": "2026-12-15 18:08 RSS：12/15 05:00 批次 6 条；入 1 条香港保险薪酬指南（Randstad），其余 5 条为台湾／菲律宾／澳洲／新加坡，非港未录。",
 "insurance_business": "2026-12-15 18:08 列表页复核：首屏为 5-Star MBA 等推广稿，无 12/15 保险新稿。",
 "scmp_insurance": "2026-12-15 18:08 商业 RSS：最新 17:00 香港黄金交易所、15:00 宁波外贸、14:30 State Street 亚太人事，均非保险主线。",
 "nfra": "2026-12-15 18:08 无窗口内港险相关新稿。",
 "family_office": "2026-12-15 17:32 月度扫描（窗口 11/01–12/15）已入 5 条：明示信托实益拥有权咨询、CIES 5,116 宗、2027/28 预算案咨询、德勤倡保单入家办合资格资产、南沙港澳保险医疗服务窗口。12/15 18:08 无新增。",
 "insurtech": "2026-12-15 17:32 月度AI与保险科技扫描已入 5 条（微保×三星AI核赔、AIHK Know Your Agent、Obin A轮、Veridox种子轮、belairdirect ChatGPT报价）。12/15 18:08 无新增。",
 "insuranceasianews": "2026-12-15 18:08 WP-API：12/15 有 6 条新稿（MSIG Asia 工程核保主管、Kiwi General 9 款商业险、Canopius 精算主管、ARPC 巨灾池费率、Beazley 网络险、Capco AI 观点），均非香港／亚太人事与区域议题，18:00 feed 通道港区 feed 判 0 新增。",
 "artemis": "2026-12-15 18:08 未复核（feed 403，与前几轮一致）。",
 "nfra_stats": "2026-12-15 18:08 无 12 月新统计发布。",
 "govhk_press": "2026-12-15 18:08 公报 RSS 17:30–18:04 新增：警务处出席国际刑警创新峰会、HKEX×金管局数码支付、外汇基金票据投标、立法会环境事务委员会视察——均非保险或家办专项。",
 "insuraim": "2026-12-15 18:08 未复核（距上轮 36 分钟）。",
 "hkcd": "2026-12-15 18:08 未复核（12/14 中资保险业协会五年规划解读会已入库）。",
 "hkfi": "2026-12-15 18:08 未复核（/en/media-centre/press-release 仍 404）。",
 "fsc": "2026-12-15 18:08 未复核（台湾金管会无窗口内新稿线索）。",
 "fstb": "2026-12-15 17:32 月度家办与跨境政策扫描已入 5 条（同 family_office）；12/15 18:08 无新增。",
}
alias = {
 "ia": "ia_press", "hkma": "hkma_press", "aia": "aia_news", "manulife": "manulife_news",
 "prudential": "prudential_news", "axa": "axa_news", "sunlife": "sunlife_news",
 "insuranceasia": "insurance_asia", "insurancebusinessmag": "insurance_business",
 "scmp": "scmp_insurance",
}
for k, v in lc.get('sources', {}).items():
    key = alias.get(k, k)
    v['last'] = now
    if key in NOTES:
        v['note'] = NOTES[key]

with io.open(lc_path, 'w', encoding='utf-8') as f:
    json.dump(lc, f, ensure_ascii=False, indent=2)
print(f'last-check 已回写 {len(lc.get("sources", {}))} 个信源，lastCheck={now}')
