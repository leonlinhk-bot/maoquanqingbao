#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-17 21:08 日更采集（第二时段）：入库 1 条 + 回写 last-check。

窗口：上一轮 lastCheck 2026-12-17T18:12:22+08:00 → 本轮 2026-12-17 21:08（约 3 小时）。

入库（insurer / press / verified）：
  恒生保險「恒·賞息」人壽保險計劃 —— 12/17 19:13 匯港通訊（infocast）发布，
  官方产品页已核：終身非保證每月入息最快第 13 個月結日起派發、保證獎賞（第 5 個保單週年日起共 10 次）、
  指定收益人／無限次更改受保人等傳承安排、毋須驗身保證受保至 80 歲、劃一保費率。

未录（已核为重复 / 非港 / 旧闻）：
- HKMA Open API：最新 2026-12-16（香港年金×乐善堂），已在库；无 12/17 新增保险稿
- govhk RSS 18:12–21:08 六条（发展局广州深圳访问、氢能源小组、政务司观塘社区客厅、海关内河船走私、
  哈萨克斯坦免签修订、乐龄科技博览）→ 非保险，未录
- insuranceasia RSS：窗口内 0 条（最新仍 12/16 22:30 UTC）
- InsuranceAsiaNews WP：窗口内 2 条（韩国 Register×Hyundai Marine×Beazley 海运网络险 MOU；
  Takaful Malaysia 新 CEO）→ 非港
- SCMP topics/insurance：最新仍 12/11（理大×GUM 团体医疗索赔），无新稿
- insurancebusinessmag：列表页最新 12/16，无 12/17 新稿
- IA：新闻稿页 Cloudflare 仍拦（不重试）；ia-doc-watch 通函/指引 74 条与基线一致，无新增
- 财联社/云锋 YF Life Private/积金局减费六招 → 均已在库（18:08 轮已入）
- Clyde & Co 12/17 稿（香港首家本地 P&I 协会获批）→ 库内已有该议题条目
- yesdaily 多条（中港保险通、顾培德掌友邦港澳、预算案扣税）→ 旧闻重发，弃用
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
 "id": "hangseng-20261217-harvest-power-lifetime-monthly-income",
 "clusterCount": 1,
 "score": 76,
 "verifyStatus": "verified",
 "sourceTier": "insurer",
 "sourceKey": "hangseng",
 "contentKind": "press",
 "title": {
  "sc": "恒生保险推「恒·赏息」终身入息计划　最快第 13 个月结日起派非保证每月入息、第 5 个保单周年日起派 10 次保证奖赏",
  "tc": "恒生保險推「恒·賞息」終身入息計劃　最快第 13 個月結日起派非保證每月入息、第 5 個保單週年日起派 10 次保證獎賞"
 },
 "summary": {
  "sc": "恒生保险 12 月 17 日推出「恒·赏息」人寿保险计划，属终身储蓄型：每个保单月结日派发非保证每月入息，最快第 13 个月结日起开始（所选入息开始年期为第 2 个保单年度），无需等保费供款期结束；并于保证奖赏期内每个保单周年日派发保证奖赏（最快第 5 个保单周年日起、共 10 次），另设非保证特别红利。传承安排包括指定收益人收取每月入息与保证奖赏、特定人生事件可预支未来保证奖赏、无限次更换受保人及身故保障分期支付选项。投保毋须验身、保证受保至 80 岁，划一保费率不受年龄与性别影响。恒生保险行政总裁程思韵称产品配合健康增值服务。",
  "tc": "恒生保險 12 月 17 日推出「恒·賞息」人壽保險計劃，屬終身儲蓄型：每個保單月結日派發非保證每月入息，最快第 13 個月結日起開始（所選入息開始年期為第 2 個保單年度），無需等保費供款期結束；並於保證獎賞期內每個保單週年日派發保證獎賞（最快第 5 個保單週年日起、共 10 次），另設非保證特別紅利。傳承安排包括指定收益人收取每月入息與保證獎賞、特定人生事件可預支未來保證獎賞、無限次更換受保人及身故保障分期支付選項。投保毋須驗身、保證受保至 80 歲，劃一保費率不受年齡與性別影響。恒生保險行政總裁程思韻稱產品配合健康增值服務。"
 },
 "why": {
  "sc": "银行系保司的入息型储蓄正面进攻：把「开始收钱」的时间压到投保后一年多（第 13 个月结日），打的正是近年「现金分派型」储蓄险的痛点。对 IFA 的含义是三个分水岭要跟客户讲清楚——① 每月入息是「非保证」；② 保证的是第 5 个保单周年日起那 10 次保证奖赏；③ 官方举例（2 年缴、年缴 25 万美元、按 4.7% p.a. 预计非保证每月入息率）得出约 1,958 美元/月，属演示值不是承诺。同业比价重点也应从「预期回报几厘」移到「几时开始派、哪部分是保证」。",
  "tc": "銀行系保司的入息型儲蓄正面進攻：把「開始收錢」的時間壓到投保後一年多（第 13 個月結日），打的正是近年「現金分派型」儲蓄險的痛點。對 IFA 的含義是三個分水嶺要跟客戶講清楚——① 每月入息是「非保證」；② 保證的是第 5 個保單週年日起那 10 次保證獎賞；③ 官方舉例（2 年繳、年繳 25 萬美元、按 4.7% p.a. 預計非保證每月入息率）得出約 1,958 美元／月，屬演示值不是承諾。同業比價重點也應從「預期回報幾厘」移到「幾時開始派、哪部分是保證」。"
 },
 "actions": {
  "front": {
   "sc": "见客先画两列：「保证」写第 5 个保单周年日起的 10 次保证奖赏，「非保证」写每月入息与特别红利——演示数字一律口头加一句「非保证、可为零」。",
   "tc": "見客先畫兩列：「保證」寫第 5 個保單周年日起的 10 次保證獎賞，「非保證」寫每月入息與特別紅利——演示數字一律口頭加一句「非保證、可為零」。"
  },
  "midback": {
   "sc": "做一张「入息型储蓄对照表」：几时开始派、保证部分是什么、有没有保证奖赏期——把本产品与友邦「優悅年金」、宏利等同类放同一张纸。",
   "tc": "做一張「入息型儲蓄對照表」：幾時開始派、保證部分是什麼、有沒有保證獎賞期——把本產品與友邦「優悅年金」、宏利等同類放同一張紙。"
  },
  "lead": {
   "sc": "留意银行系保司用分行网络卖「即期入息」对 IFA 客户的分流效应，尤其储蓄客群的二次转化。",
   "tc": "留意銀行系保司用分行網絡賣「即期入息」對 IFA 客戶的分流效應，尤其儲蓄客群的二次轉化。"
  },
  "cross": {
   "sc": "引用时不得把 4.7% 或任何预计非保证入息率写成回报承诺；须注明为非保证演示值、视乎所选入息开始年期与保费供款期。",
   "tc": "引用時不得把 4.7% 或任何預計非保證入息率寫成回報承諾；須註明為非保證演示值、視乎所選入息開始年期與保費供款期。"
  }
 },
 "rolesImpact": {"front": 3, "midback": 2, "lead": 1, "cross": 1},
 "source": {
  "sc": "恒生银行官网「恒．赏息」产品页（已核）；匯港通訊 infocast，2026-12-17 19:13",
  "tc": "恒生銀行官網「恒．賞息」產品頁（已核）；匯港通訊 infocast，2026-12-17 19:13",
  "lang": "zh"
 },
 "boards": ["product", "insurer"],
 "themes": ["product", "savings", "income", "wealth-transfer", "hong-kong"],
 "tags": {
  "sc": ["恒生保险", "恒·赏息", "终身入息", "非保证每月入息", "保证奖赏", "储蓄险"],
  "tc": ["恒生保險", "恒·賞息", "終身入息", "非保證每月入息", "保證獎賞", "儲蓄險"]
 },
 "publishedAt": "2026-12-17T19:13:00+08:00",
 "originalUrl": "https://www.hangseng.com/zh-hk/personal/insurance-mpf/retirement-wealth-education/harvest-power/"
},
]

for n in new_items:
    for k in ("sc", "tc"):
        print(f"  summary[{k}] len={len(n['summary'][k])} id={n['id']}")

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
 "ia_press": "2026-12-17 21:08 新闻稿页仍被 Cloudflare 拦截（不重试）；ia-doc-watch 通函/指引 74 条与基线一致，无新增；本轮搜索无 IA 新稿线索。属页内无法核实，非「零新增」。",
 "ia_circular": "2026-12-17 21:08 ia-doc-watch：通函 2026 年 17 条、2025 年 20 条、指引 37 条，共 74 条，与基线一致无新增。",
 "hkma_press": "2026-12-17 21:08 Open API：最新仍为 12/16 香港年金×乐善堂（已在库）；无 12/17 新增保险稿。",
 "aia_news": "2026-12-17 21:08 未复核（3 小时短窗口；feed 通道无新增）。",
 "manulife_news": "2026-12-17 21:08 未复核（该页本机直连常被 Akamai 挡；feed 通道无新增）。",
 "prudential_news": "2026-12-17 21:08 未复核（页面 JS 渲染，feed 通道无新增）。",
 "axa_news": "2026-12-17 21:08 未复核（3 小时短窗口；feed 通道无新增）。",
 "sunlife_news": "2026-12-17 21:08 未复核（3 小时短窗口；feed 通道无新增）。",
 "insurance_asia": "2026-12-17 21:08 RSS：窗口内 0 条，最新仍 12/16 22:30 UTC（12/17 06:30 HKT）。",
 "insurance_business": "2026-12-17 21:08 列表页最新 12/16，无 12/17 香港保险新稿。",
 "scmp_insurance": "2026-12-17 21:08 topics/insurance 最新仍为 12/11 理大×GUM 团体医疗索赔；无新稿。",
 "nfra": "2026-12-17 21:08 无窗口内港险相关新稿。",
 "family_office": "2026-12-17 21:08 无窗口内新增（云锋 YF Life Private 已在库）。",
 "insurtech": "2026-12-17 21:08 无窗口内新增（暖哇科技已在库）。",
 "insuranceasianews": "2026-12-17 21:08 WP-API 窗口内 2 条：韩国 Register×Hyundai Marine×Beazley 海运网络险 MOU、Takaful Malaysia 新 CEO —— 均非港；feed 判 0 新增。",
 "artemis": "2026-12-17 21:08 拉取失败 403（与前几轮一致）。",
 "nfra_stats": "2026-12-17 21:08 无 12 月新统计发布。",
 "govhk_press": "2026-12-17 21:08 公报 RSS 18:12–21:08 六条：发展局广州深圳访问、氢能源工作小组、观塘社区客厅、海关内河船走私、哈萨克斯坦免签修订、乐龄科技博览 —— 非保险，未录。",
 "insuraim": "2026-12-17 21:08 未复核（3 小时短窗口）。",
 "hkcd": "2026-12-17 21:08 未复核（3 小时短窗口）。",
 "hkfi": "2026-12-17 21:08 未复核（/en/media-centre/press-release 仍 404）。",
 "fsc": "2026-12-17 21:08 未复核（台湾金管会无窗口内新稿线索）。",
 "fstb": "2026-12-17 21:08 无新增（12/15 月度扫描 5 条已在库）。",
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
