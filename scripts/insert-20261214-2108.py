#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 21:08 轮次：入库 1 条 + 回写 last-check。

窗口：2026-12-14 18:14 → 2026-12-14 21:08（晚间 3 小时）
 1. 香港商報 18:13 ｜ 香港中資保險業協會五年規劃解讀報告會（張雲正、陳沛良 12/10 主講，media）
未录：
 · 信報 12/14 富衛 GBA 特刊（供稿性質，產品「非凡致富」為 2025 年推出，非新訊）
 · YesDaily 兩條「12/14」稿（中港保險通、太平港珠澳大橋跨境車險）均為舊聞回收，日期不可信，已剔除
 · AIA 董事 Khoo Shulamite 減持 6.76 萬股（12/14 19:43，金額約 505 萬港元，非主線）
"""
import json, datetime, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
now = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()

items_path = os.path.join(BASE, 'data', 'live-items.json')
d = json.load(open(items_path, encoding='utf-8'))
items = d['items']

new_items = [
{
 "id": "hkcd-20261214-hkcia-five-year-plan-briefing",
 "clusterCount": 1,
 "score": 66,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "hkcd",
 "contentKind": "speech",
 "title": {
  "sc": "中资保险业协会五年规划解读会：张云正称一般业务撑「四中心」、长期业务推跨境养老与医疗",
  "tc": "中資保險業協會五年規劃解讀會：張雲正稱一般業務撐「四中心」、長期業務推跨境養老與醫療"
 },
 "summary": {
  "sc": "香港中资保险业协会 12 月 10 日办五年规划解读会：保监局行政总监张云正指一般业务撑「四中心」、长期业务推跨境养老与医疗、强化区域总部；交流涉航运保险生态圈、大湾区互联互通、ILS 与北部都会区。",
  "tc": "香港中資保險業協會 12 月 10 日辦五年規劃解讀會：保監局行政總監張雲正指一般業務撐「四中心」、長期業務推跨境養老與醫療、強化區域總部；交流涉航運保險生態圈、大灣區互聯互通、ILS 與北部都會區。"
 },
 "why": {
  "sc": "这是保监局一把手直接讲「五年规划怎么落到保险业」的场合，把路线说清成两条：一般业务对「四中心」，长期业务对跨境养老与医疗——不是单讲在大湾区卖产品。对话环节点出的航运保险生态圈、大湾区互联互通、保险相连证券、北部都会区，是明年政策与产品机会的四个关键词。",
  "tc": "這是保監局一把手直接講「五年規劃怎麼落到保險業」的場合，把路線說清成兩條：一般業務對「四中心」，長期業務對跨境養老與醫療——不是單講在大灣區賣產品。對話環節點出的航運保險生態圈、大灣區互聯互通、保險相連證券、北部都會區，是明年政策與產品機會的四個關鍵詞。"
 },
 "actions": {
  "front": {
   "sc": "客户谈到跨境养老或北上就医时，可引用这是官方定下的方向（长期业务对接跨境养老与医疗），属政策口径而非产品推销说法。",
   "tc": "客戶談到跨境養老或北上就醫時，可引用這是官方定下的方向（長期業務對接跨境養老與醫療），屬政策口徑而非產品推銷說法。"
  },
  "midback": {
   "sc": "把「一般业务→四中心、长期业务→跨境养老医疗」两句放进团队早会材料，作为客户风险对话的框架。",
   "tc": "把「一般業務→四中心、長期業務→跨境養老醫療」兩句放進團隊早會材料，作為客戶風險對話的框架。"
  },
  "lead": {
   "sc": "留意协会与监管会否就航运保险专项、保险相连证券（ILS）出具体措施；北部都会区的保险配套可排入明年研究日程。",
   "tc": "留意協會與監管會否就航運保險專項、保險相連證券（ILS）出具體措施；北部都會區的保險配套可排入明年研究日程。"
  },
  "cross": {
   "sc": "与合规同事对齐：引用五年规划只讲公开讲话原文的方向性表述，不引申为产品回报或保证。",
   "tc": "與合規同事對齊：引用五年規劃只講公開講話原文的方向性表述，不引申為產品回報或保證。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 3, "cross": 1},
 "source": {"sc": "香港商報（2026-12-14 18:13 發布；報告會日期 2026-12-10）", "tc": "香港商報（2026-12-14 18:13 發布；報告會日期 2026-12-10）", "lang": "zh"},
 "boards": ["reg"],
 "themes": ["five-year-plan", "policy", "reg", "hong-kong"],
 "tags": {
  "sc": ["五年规划", "保监局", "张云正", "中资保险业协会", "航运保险", "北部都会区"],
  "tc": ["五年規劃", "保監局", "張雲正", "中資保險業協會", "航運保險", "北部都會區"]
 },
 "publishedAt": "2026-12-14T18:13:00+08:00",
 "originalUrl": "https://www.hkcd.com.hk/hkcdweb/content/2026/12/14/content_8790586.html"
}
]

for n in new_items:
    for k in ("sc", "tc"):
        L = len(n["summary"][k])
        print(f"  summary[{k}] len={L}")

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

N = {
 "ia_press": "2026-12-14 21:08 新闻稿页仍被 Cloudflare 拦截（不重试）；DS Fetch 该页只返回导航（列表为 JS 渲染，无条目）；insuraim 镜像最新仍为 12/12 宏利 MPF。无 12/14 晚间新稿线索。属页内无法核实，非「零新增」。",
 "ia_circular": "2026-12-14 21:08 ia-doc-watch：通函 2026 年 17 条、2025 年 20 条、指引 37 条，共 74 条，与基线一致无新增。",
 "hkma_press": "2026-12-14 21:08 列表页复核：最新仍为 12/14「Analytical Accounts of the Exchange Fund」（外汇基金账目，非保险）；12/11 FPS x UnionPay 支付类。无保险相关新稿。",
 "aia_news": "2026-12-14 21:08 新闻稿页复核：首屏最新仍为 11/21「启护您」癌症药物保障，无新稿。",
 "manulife_news": "2026-12-14 21:08 本机直连被 Akamai 挡（Access Denied），本轮未复核；18:08 轮页面可读、最新 2026/11/16 后偿债券，无 12 月新稿。",
 "prudential_news": "2026-12-14 21:08 新闻中心页为 JS 渲染，日期未解析出；18:08 轮最新为 12/10 粤语语音 AI 挑战赛（已入库），窗口内无新线索。",
 "axa_news": "2026-12-14 21:08 新闻中心复核：首屏最新仍为 12/07 基层及预防性医疗网络（已在库）；12/08 资讯安全事件已入库（axa-20261212-data-breach-80，HK01 12/14 13:01 更新口径一致）。",
 "sunlife_news": "2026-12-14 21:08 新闻室复核：12/14 夹心世代调查已入库；横幅 11/30 资讯安全事件已由 11/29–12/02 集群覆盖。无新增。",
 "insurance_asia": "2026-12-14 21:08 RSS 复核：最新仍为 12/14 10:00 HKT 奖项推广、01:00 UTC QBE（已入库）、12/13 22:15 Aon（已入库）；18:14 后无新条目。",
 "insurance_business": "2026-12-14 21:08 列表页复核：最新为 12/12 Rising Stars 2026（人物）与 Sompo 新 CEO（12/11 已覆盖），无 12/14 新稿。",
 "scmp_insurance": "2026-12-14 21:08 商业 RSS 复查：18:14 后新增 19:00「内地及香港富人流失（报告）」、19:32「中国手机出货跌」等，均非保险主线；无新保险稿。",
 "nfra": "2026-12-14 21:08 检索复核：窗口内无港险相关新稿（12/14 生猪保险通知为农业保险专项，上轮已记）。",
 "family_office": "2026-12-14 21:08 复核：无 12/14 晚间家办新政策；12/09 附带权益税制修订已在库。",
 "insurtech": "2026-12-14 21:08 以 ia-doc-watch 通函列表代检无新增；智能代理/AI 治理由 12/11 IB Asia 稿覆盖；无新增。",
 "insuranceasianews": "2026-12-14 21:08 WP-API：最新仍为 12/14 15:52 Lockton 入股日本协荣 33.4%（前轮已记，付费墙），窗口内无新条目。",
 "artemis": "2026-12-14 21:08 未复核（feed 通道 403，与前几轮一致，属站点反爬）。",
 "nfra_stats": "2026-12-14 21:08 无 12 月新统计发布。",
 "ia": "2026-12-14 21:08 同 ia_press：Cloudflare 拦截，镜像与媒体侧面均无新稿（最新 12/09 年报、12/11 GL36）。",
 "hkma": "2026-12-14 21:08 同 hkma_press：最新 12/14 外汇基金账目（非保险）。",
 "aia": "2026-12-14 21:08 最新 11/21，无新稿。",
 "manulife": "2026-12-14 21:08 直连被 Akamai 拦，本轮未复核（18:08 最新 11/16）。",
 "prudential": "2026-12-14 21:08 页面 JS 渲染未取到日期；18:08 最新 12/10 已入库。",
 "axa": "2026-12-14 21:08 新闻稿最新 12/07；12/08 安全事件已入库。",
 "sunlife": "2026-12-14 21:08 12/14 夹心世代已入库，无新增。",
 "insuranceasia": "2026-12-14 21:08 RSS 18:14 后无新条目。",
 "insurancebusinessmag": "2026-12-14 21:08 最新 12/12 Rising Stars，无新稿。",
 "scmp": "2026-12-14 21:08 商业 RSS 新稿为内地及香港富人流失报告、手机出货等，非保险主线。",
 "fstb": "2026-12-14 21:08 govhk/媒体复核：无 12/14 晚间保险或家办专项新稿。",
 "hkfi": "2026-12-14 21:08 未复核（/en/media-centre/press-release 仍 404）。",
 "fsc": "2026-12-14 21:08 未复核（台湾金管会无窗口内新稿线索）。",
 "govhk_press": "2026-12-14 21:08 公报 RSS 18:14 后新增 20:06 起数条（流感严重个案、财委会年结记者会、猴痘输入个案、楼宇大型维修专家小组、量子安全联络小组等），无保险或家办专项。",
 "insuraim": "2026-12-14 21:08 镜像最新仍为 12/12 宏利 MPF 推广，无 12/12 后新稿。",
 "hkcd": "2026-12-14 21:08 新增 18:13 香港中资保险业协会五年规划解读报告会（已入库 hkcd-20261214-hkcia-five-year-plan-briefing）；另 12/14 信报富卫 GBA 特刊为供稿性质、产品非新，未录。",
}
for k, v in N.items():
    if k in lc['sources']:
        lc['sources'][k]['last'] = now
        lc['sources'][k]['note'] = v
lc['sources'].setdefault('hkcd', {
    "url": "https://www.hkcd.com.hk/",
    "last": now,
    "note": N['hkcd'],
})
json.dump(lc, open(lc_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('last-check 已回写，时间:', now)
