#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-26 19:00 周度竞品扫描（经纪行）：入库 1 条。

名单：资遇 ziyu / 安柏 amg / 湾区 bay / 新湾 nw / 滔元 taoyuen / 铸博 / 财阜 / 鹰宇
窗口：2026-12-19 ~ 12-26（上周扫描 12-15）

入库：
 · 滔元保险 12-14 与裕承科金（00279.HK）签战略合作协议，做「保险＋家族办公室」平台
   → 补录（上周 12-15 扫描漏掉，真实日期 12-14，不标今天）

未录（本周复核无新增）：
 · 资遇 ziyu 官网最新动态仍为 2026-07-24 CEO 公开信（已在库）；公众号搜索无 12 月新推文
 · 安柏 amg 最新仍 12-04 港安医疗/DrConnect（已在库）
 · 湾区 bay 最新仍 11-15 MDRT TOT 全球第 22（已在库）
 · 新湾 nw 官网新闻最新 12-18 国寿海外 Elite Partner（已在库）
 · 铸博 bibhk 官网最新消息停在 2017 年声明，无新增
 · 鹰宇 keeneagle 資訊智庫最新 2026-11-30（行业科普文，非新闻）
 · 财阜 公开检索无 12 月新稿（两轮查询均无命中）
"""
import json, datetime, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
now = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()

items_path = os.path.join(BASE, 'data', 'live-items.json')
d = json.load(open(items_path, encoding='utf-8'))
items = d['items']

new_items = [
{
 "id": "taoyuen-arta-techfin-family-office-20261214",
 "clusterCount": 1,
 "score": 76,
 "verifyStatus": "verified",
 "sourceTier": "broker",
 "sourceKey": "taoyuen",
 "contentKind": "press",
 "title": {
  "sc": "滔元保险与裕承科金（00279.HK）签战略合作：把「保险＋家族办公室」做成一条服务线",
  "tc": "滔元保險與裕承科金（00279.HK）簽戰略合作：把「保險＋家族辦公室」做成一條服務線"
 },
 "summary": {
  "sc": "2026 年 12 月 14 日，滔元保险与港股上市公司裕承科金（00279.HK）签战略合作协议，由其高净值客户事业部对接 SFC 1/4/6/9 类持牌资源，做资产配置与家族信托架构咨询。",
  "tc": "2026 年 12 月 14 日，滔元保險與港股上市公司裕承科金（00279.HK）簽戰略合作協議，由其高淨值客戶事業部對接 SFC 1/4/6/9 類持牌資源，做資產配置與家族信託架構諮詢。"
 },
 "why": {
  "sc": "第三梯队经纪行（牌照 FB1673，港深西安青岛四地）不再只拼保司渠道与佣金，改走「找持牌金融集团结盟补齐家办能力」的路径：保险只做入口，资产配置、信托、IPO 前服务由结盟方承接。对同业：高客竞争的对手不再只是隔壁经纪行，而是能把证牌与保牌打通的组合体。",
  "tc": "第三梯隊經紀行（牌照 FB1673，港深西安青島四地）不再只拼保司渠道與佣金，改走「找持牌金融集團結盟補齊家辦能力」的路徑：保險只做入口，資產配置、信託、IPO 前服務由結盟方承接。對同業：高客競爭的對手不再只是隔壁經紀行，而是能把證牌與保牌打通的組合體。"
 },
 "actions": {
  "front": {
   "sc": "客户问「家办能不能连同保险一起做」时，先说清边界：我们做保障与保单服务，资产配置与信托由持牌机构承接，我们只做转介与协同。",
   "tc": "客戶問「家辦能不能連同保險一起做」時，先說清邊界：我們做保障與保單服務，資產配置與信託由持牌機構承接，我們只做轉介與協同。"
  },
  "midback": {
   "sc": "把团队现有可协作的家办／信托／税务伙伴列一张清单（谁持什么牌、能接什么需求、怎么转介），高客来问时不临场找人对。",
   "tc": "把團隊現有可協作的家辦／信託／稅務夥伴列一張清單（誰持什麼牌、能接什麼需求、怎麼轉介），高客來問時不臨場找人對。"
  },
  "lead": {
   "sc": "留意这类「经纪行 × 上市金融平台」结盟的后续落地（是否有联合产品、共同活动、客户互导），评估要不要给团队补一条家办协作线。",
   "tc": "留意這類「經紀行 × 上市金融平台」結盟的後續落地（是否有聯合產品、共同活動、客戶互導），評估要不要給團隊補一條家辦協作線。"
  },
  "cross": {
   "sc": "涉及资产配置、信托架构、跨境传承一律不作投资建议或收益承诺，转介持牌专业人士并留书面记录。",
   "tc": "涉及資產配置、信託架構、跨境傳承一律不作投資建議或收益承諾，轉介持牌專業人士並留書面記錄。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 3, "cross": 2},
 "source": {
  "sc": "滔元集团官网新闻动态 · 事件 2026年12月14日",
  "tc": "滔元集團官網新聞動態 · 事件 2026年12月14日",
  "lang": "zh",
  "name": "taoyuan.hk · 2026-12-14",
  "date": "2026-12-14",
  "note": "官网为单页站，文章内嵌于新闻动态区（无独立文章 URL），链接指向该页；publishedAt 取签约事件日"
 },
 "boards": ["market"],
 "themes": ["partnership", "family-office", "hnw"],
 "tags": {
  "sc": ["滔元保险", "裕承科金", "00279.HK", "保险+家族办公室", "战略合作"],
  "tc": ["滔元保險", "裕承科金", "00279.HK", "保險+家族辦公室", "戰略合作"]
 },
 "publishedAt": "2026-12-14",
 "originalUrl": "https://taoyuan.hk/"
}
]

for n in new_items:
    for k in ("sc", "tc"):
        for fld in ("title", "summary", "why"):
            L = len(n[fld][k])
            flag = ""
            if fld == "summary" and not (50 <= L <= 100):
                flag = "  <-- 需调整"
            print(f"  {fld}[{k}] len={L}{flag}")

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

# 检查点：记录本周竞品扫描时刻
lc_path = os.path.join(BASE, 'data', 'last-check.json')
lc = json.load(open(lc_path, encoding='utf-8'))
lc.setdefault('sources', {})['broker_weekly'] = {
    "url": "8 家香港保险经纪行官网 + 公众号 + 媒体检索",
    "last": now,
    "note": "2026-12-26 19:00 周度竞品扫描：资遇/安柏/湾区/新湾 无新增（最新均已入库）；"
            "滔元 12-14 裕承科金战略合作 补录入库；铸博/财阜/鹰宇 无新增"
}
json.dump(lc, open(lc_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('last-check 已写 broker_weekly 检查点')
