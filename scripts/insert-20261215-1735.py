#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-15 17:35 周度竞品扫描（经纪行）：入库 1 条。

名单：资遇 ziyu / 安柏 amg / 湾区 bay / 新湾 nw / 滔元 / 铸博 / 财阜 / 鹰宇
 1. 新湾国际 12-12《「湾行万里」发布 + 2027 战略目标》→ 入库（broker）
未录：
 · 新湾 12-03《明日出道》人物志 Vol.04（人才宣传系列，非情报）
 · 鹰宇官网最新仍为 10-28「鹰宇 × 国寿海外合规交流」（旧闻，早于本窗口）
 · 安柏 12-04 港安医疗/DrConnect 合作已在库（amg 条）
 · 资遇官网最新动态仍停在 2026-07-24 CEO 公开信，无 12 月新稿
 · 湾区 12 月无新公开稿（11 月 MDRT TOT 排名已在库）
"""
import json, datetime, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
now = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()

items_path = os.path.join(BASE, 'data', 'live-items.json')
d = json.load(open(items_path, encoding='utf-8'))
items = d['items']

new_items = [
{
 "id": "bayunion-gba-enterprise-go-global-20261212",
 "clusterCount": 1,
 "score": 74,
 "verifyStatus": "verified",
 "sourceTier": "broker",
 "sourceKey": "nw",
 "contentKind": "press",
 "title": {
  "sc": "新湾国际发「湾行万里」跨境医疗产品，并定 2027 年战略：服务中资企业出海",
  "tc": "新灣國際發「灣行萬里」跨境醫療產品，並定 2027 年戰略：服務中資企業出海"
 },
 "summary": {
  "sc": "2026 年 12 月 10–11 日，新湾国际联合 MSH China 与中银集团保险在深圳办「中资企业出海综合解决方案发布会」，发布跨境医疗产品「湾行万里」，CEO Alex 同场公布 2027 年战略目标：服务中资企业出海。",
  "tc": "2026 年 12 月 10–11 日，新灣國際聯合 MSH China 與中銀集團保險在深圳辦「中資企業出海綜合解決方案發布會」，發布跨境醫療產品「灣行萬里」，CEO Alex 同場公布 2027 年戰略目標：服務中資企業出海。"
 },
 "why": {
  "sc": "第二梯队经纪行把明年主轴押在「中资企业出海」：团体医疗 + 董责险 + 税务 + 信托打包卖给企业主，并向企业家个人/高管延伸。对同业：对手不再只抢 IFA，而是在抢企业客户入口——员工跨境医疗、外派保障一次配齐，个人保单自然跟着进来。",
  "tc": "第二梯隊經紀行把明年主軸押在「中資企業出海」：團體醫療 + 董責險 + 稅務 + 信託打包賣給企業主，並向企業家個人／高管延伸。對同業：對手不再只搶 IFA，而是在搶企業客戶入口——員工跨境醫療、外派保障一次配齊，個人保單自然跟著進來。"
 },
 "actions": {
  "front": {
   "sc": "遇到做跨境生意的客户企业，先问「外派员工的跨境医疗与董责险现在谁在管」，这是从企业切入家庭保单的入口。",
   "tc": "遇到做跨境生意的客戶企業，先問「外派員工的跨境醫療與董責險現在誰在管」，這是從企業切入家庭保單的入口。"
  },
  "midback": {
   "sc": "把企业客户常用外部伙伴列成清单：团体医疗（如 MSH）、董责险核保、跨境税务、离岸信托，避免临场找不到对接人。",
   "tc": "把企業客戶常用外部伙伴列成清單：團體醫療（如 MSH）、董責險核保、跨境稅務、離岸信託，避免臨場找不到對接人。"
  },
  "lead": {
   "sc": "留意对手以「企业出海」为主题的全年活动与伙伴名单；评估团队是否值得设一条企业客户专线，而非只做个人保单。",
   "tc": "留意對手以「企業出海」為主題的全年活動與伙伴名單；評估團隊是否值得設一條企業客戶專線，而非只做個人保單。"
  },
  "cross": {
   "sc": "涉及跨境税务、信托、身份规划只作转介，不在保险建议书内替代专业意见或承诺结果。",
   "tc": "涉及跨境稅務、信託、身份規劃只作轉介，不在保險建議書內替代專業意見或承諾結果。"
  }
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 3, "cross": 2},
 "source": {
  "sc": "新湾国际官网新闻稿 · 事件 2026年12月10–11日、发布 12月12日",
  "tc": "新灣國際官網新聞稿 · 事件 2026年12月10–11日、發布 12月12日",
  "lang": "zh",
  "name": "bay-union.com.hk · 2026-12-12",
  "date": "2026-12-12",
  "note": "publishedAt 取稿件发布日期"
 },
 "boards": ["market"],
 "themes": ["distribution", "cross-border", "health"],
 "tags": {
  "sc": ["新湾国际", "湾行万里", "企业出海", "2027战略", "MSH", "中银集团保险"],
  "tc": ["新灣國際", "灣行萬里", "企業出海", "2027戰略", "MSH", "中銀集團保險"]
 },
 "publishedAt": "2026-12-12",
 "originalUrl": "https://www.bay-union.com.hk/news/40000035204"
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
