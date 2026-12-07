#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-07 21:08 增量入库：永明香港/大中华区高层任命；日本网络事故创新高与第一生命AI漏洞侦测。"""
import json, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0).isoformat()

ITEMS = [
 {
  "id": "sunlife-20261207-ceo-greater-china-appointments",
  "clusterCount": 2,
  "score": 78,
  "verifyStatus": "verified",
  "sourceTier": "insurer",
  "sourceKey": "sunlife",
  "contentKind": "press",
  "title": {
   "sc": "永明高层调动：林嘉言升大中华区 CEO　杨娟接任香港永明金融 CEO",
   "tc": "永明高層調動：林嘉言升大中華區 CEO　楊娟接任香港永明金融 CEO"
  },
  "summary": {
   "sc": "香港永明金融 12 月 7 日宣布，现任香港 CEO 林嘉言出任大中华区行政总裁兼亚洲区策略及业务发展总监，香港 CEO 由人寿及康健业务副行政总裁杨娟博士接任，任命待监管机构批准。公司称林任内 2025 年新造业务创历来新高、跻身全港五大非银行保险公司；杨娟 2022 年加入，任内巩固经纪渠道领先地位。据保监局临时统计，2026 上半年永明经纪渠道 APE 50.31 亿元、按年升 34%，非银行险企中排第一，占其新造业务约 69%；整体新造 APE 73 亿元、升 44%。",
   "tc": "香港永明金融 12 月 7 日宣布，現任香港 CEO 林嘉言出任大中華區行政總裁兼亞洲區策略及業務發展總監，香港 CEO 由人壽及康健業務副行政總裁楊娟博士接任，任命待監管機構批准。公司稱林任內 2025 年新造業務創歷來新高、躋身全港五大非銀行保險公司；楊娟 2022 年加入，任內鞏固經紀渠道領先地位。據保監局臨時統計，2026 上半年永明經紀渠道 APE 50.31 億元、按年升 34%，非銀行險企中排第一，佔其新造業務約 69%；整體新造 APE 73 億元、升 44%。"
  },
  "why": {
   "sc": "这是一次结构信号而非人事花边：把一位以经纪渠道见长的高管放上香港 CEO，等于承认经纪已是这家公司的主要增长引擎——上半年经纪渠道贡献约 69% 新造业务、按年升 34%，市场整体只升约 10%。对做 IFA 的前线，含义有三：其一，头部公司的资源与产品节奏会继续向经纪侧倾斜；其二，大中华区业务被收进同一个平台，跨境（内地客）产品与服务的协同会在 2027 年加速；其三，新 CEO 的 KPI 已写在公开数据里，谈判时你有可引用的数字。",
   "tc": "這是一次結構信號而非人事花邊：把一位以經紀渠道見長的高管放上香港 CEO，等於承認經紀已是這家公司的主要增長引擎——上半年經紀渠道貢獻約 69% 新造業務、按年升 34%，市場整體只升約 10%。對做 IFA 的前線，含義有三：其一，頭部公司的資源與產品節奏會繼續向經紀側傾斜；其二，大中華區業務被收進同一個平台，跨境（內地客）產品與服務的協同會在 2027 年加速；其三，新 CEO 的 KPI 已寫在公開數據裡，談判時你有可引用的數字。"
  },
  "actions": {
   "front": {
    "sc": "手上若有永明保單客戶，可在下次見面時順帶交代人事變動，重點放在「香港業務照常、大中華區整合代表跨境服務會更順」，避免客戶誤讀為產品或理賠政策要變。",
    "tc": "手上若有永明保單客戶，可在下次見面時順帶交代人事變動，重點放在「香港業務照常、大中華區整合代表跨境服務會更順」，避免客戶誤讀為產品或理賠政策要變。"
   },
   "midback": {
    "sc": "把「經紀渠道佔 69% 新造、按年升 34%」寫進 2027 年對保司的渠道簡報：這是要求更快的核保時效、更清楚的產品培訓與更好的經紀支援時，最有說服力的一組數字。",
    "tc": "把「經紀渠道佔 69% 新造、按年升 34%」寫進 2027 年對保司的渠道簡報：這是要求更快的核保時效、更清楚的產品培訓與更好的經紀支援時，最有說服力的一組數字。"
   },
   "lead": {
    "sc": "跟進兩點：監管機構批准時間，以及大中華區整合後會否出現跨境產品／服務的統一安排（尤其內地客核保與售後）。若成事，其他大型險企大概率跟進。",
    "tc": "跟進兩點：監管機構批准時間，以及大中華區整合後會否出現跨境產品／服務的統一安排（尤其內地客核保與售後）。若成事，其他大型險企大概率跟進。"
   },
   "cross": {
    "sc": "與永明的渠道對接人約一次 2027 年計劃溝通，直接問三件事：經紀專屬產品路線圖、核保與理賠 SLA、大中華區整合後內地客的服務接口。",
    "tc": "與永明的渠道對接人約一次 2027 年計劃溝通，直接問三件事：經紀專屬產品路線圖、核保與理賠 SLA、大中華區整合後內地客的服務接口。"
   }
  },
  "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
  "source": {"sc": "香港永明金融新聞稿（美通社轉發）；經紀渠道數據引 Insurance Business Asia 引保監局臨時統計", "tc": "香港永明金融新聞稿（美通社轉發）；經紀渠道數據引 Insurance Business Asia 引保監局臨時統計", "lang": "zh"},
  "boards": ["insurer"],
  "themes": ["people", "distribution", "hong-kong"],
  "tags": {
   "sc": ["永明金融", "人事任命", "經紀渠道", "大中華區", "新造業務"],
   "tc": ["永明金融", "人事任命", "經紀渠道", "大中華區", "新造業務"]
  },
  "publishedAt": "2026-12-07T11:15:00+08:00",
  "originalUrl": "https://www.prnewswire.com/apac/zh/news-releases/sunlife-302958784.html"
 },
 {
  "id": "insurancebusinessmag-20261207-japan-cyber-record-daiichi-ai",
  "clusterCount": 1,
  "score": 68,
  "verifyStatus": "verified",
  "sourceTier": "media",
  "sourceKey": "insurancebusinessmag",
  "contentKind": "news",
  "title": {
   "sc": "日本 10 月網絡事故 233 宗創紀錄　第一生命將用 AI 掃漏洞、涉 3,650 萬客戶系統 [EN原文]",
   "tc": "日本 10 月網絡事故 233 宗創紀錄　第一生命將用 AI 掃漏洞、涉 3,650 萬客戶系統 [EN原文]"
  },
  "summary": {
   "sc": "Insurance Business Asia 引 Trend Micro 與 TV Asahi 數據指，日本 2026 年 10 月公開披露網絡事故 233 宗，約為前月度紀錄 2.4 倍；MM Research 估計該月事故涉約 1.85 億筆個人資料，接近 2025 全年四倍。第一生命將於最快 2027 年 2 月，在涵蓋約 3,650 萬名保單持有人醫療及聯絡資料的系統部署 AI 漏洞偵測模型（Anthropic 的 Claude Mythos），為首家獲批使用該模型的日本險企。Aflac 日本披露 438 萬客戶及 4 萬間保險代理資料外洩。東京海上 10 月網絡險理賠通報達平常三倍、SOMPO 2.5 倍；日本中小企網絡險投保率僅 8.8%。",
   "tc": "Insurance Business Asia 引 Trend Micro 與 TV Asahi 數據指，日本 2026 年 10 月公開披露網絡事故 233 宗，約為前月度紀錄 2.4 倍；MM Research 估計該月事故涉約 1.85 億筆個人資料，接近 2025 全年四倍。第一生命將於最快 2027 年 2 月，在涵蓋約 3,650 萬名保單持有人醫療及聯絡資料的系統部署 AI 漏洞偵測模型（Anthropic 的 Claude Mythos），為首家獲批使用該模型的日本險企。Aflac 日本披露 438 萬客戶及 4 萬間保險代理資料外洩。東京海上 10 月網絡險理賠通報達平常三倍、SOMPO 2.5 倍；日本中小企網絡險投保率僅 8.8%。"
  },
  "why": {
   "sc": "香港 11 月以來的險企資料外洩潮，在日本是同一個劇本的放大版：事故量創紀錄、理賠倍增、投保率卻仍低。值得留意的轉折是「AI 從風險變成工具」——第一生命用 AI 主動掃漏洞，若成為核保與監管的常規期待，往後企業客的網絡險條款會開始問「你有沒有做主動偵測」，而非只問「有沒有買保險」。對前線，這是把網絡險從「買限額」推向「買風險管理閉環」的話術支點。",
   "tc": "香港 11 月以來的險企資料外洩潮，在日本是同一個劇本的放大版：事故量創紀錄、理賠倍增、投保率卻仍低。值得留意的轉折是「AI 從風險變成工具」——第一生命用 AI 主動掃漏洞，若成為核保與監管的常規期待，往後企業客的網絡險條款會開始問「你有沒有做主動偵測」，而非只問「有沒有買保險」。對前線，這是把網絡險從「買限額」推向「買風險管理閉環」的話術支點。"
  },
  "actions": {
   "front": {
    "sc": "續保前對企業客問三條：現有保額是否按 2026 年後的實際暴露重估？第三方（醫院、雲端、IT 外判）接口有無納入保單責任？有無可出示的漏洞掃描或監測紀錄？第三條往往是爭取較好條件的關鍵。",
    "tc": "續保前對企業客問三條：現有保額是否按 2026 年後的實際暴露重估？第三方（醫院、雲端、IT 外判）接口有無納入保單責任？有無可出示的漏洞掃描或監測紀錄？第三條往往是爭取較好條件的關鍵。"
   },
   "midback": {
    "sc": "把「日本 10 月 233 宗、1.85 億筆資料」這組數字加入企業客網絡險簡報，作為香港 11 月外洩潮的區域佐證，說明這不是本地偶發事件。",
    "tc": "把「日本 10 月 233 宗、1.85 億筆資料」這組數字加入企業客網絡險簡報，作為香港 11 月外洩潮的區域佐證，說明這不是本地偶發事件。"
   },
   "lead": {
    "sc": "留意兩件事：保監局在 11 月外洩潮後是否把「主動漏洞偵測」寫入網絡防禦評估框架的下一版；以及本地險企是否跟隨日本同業引入 AI 掃描並在核保時要求客戶提供同類證明。",
    "tc": "留意兩件事：保監局在 11 月外洩潮後是否把「主動漏洞偵測」寫入網絡防禦評估框架的下一版；以及本地險企是否跟隨日本同業引入 AI 掃描並在核保時要求客戶提供同類證明。"
   },
   "cross": {
    "sc": "與核保及 IT 夥伴試做一份「網絡險續保資料包」模板（暴露清單＋第三方接口＋偵測紀錄），先在 2–3 個企業客身上試用，再標準化。",
    "tc": "與核保及 IT 夥伴試做一份「網絡險續保資料包」模板（暴露清單＋第三方接口＋偵測紀錄），先在 2–3 個企業客身上試用，再標準化。"
   }
  },
  "rolesImpact": {"front": 2, "midback": 1, "lead": 1, "cross": 2},
  "source": {"sc": "Insurance Business Asia（引 Trend Micro、TV Asahi、MM Research、日經）[EN原文]", "tc": "Insurance Business Asia（引 Trend Micro、TV Asahi、MM Research、日經）[EN原文]", "lang": "en"},
  "boards": ["tech", "market"],
  "themes": ["cyber", "ai", "japan"],
  "tags": {
   "sc": ["網絡保險", "日本", "第一生命", "AI漏洞偵測", "資料外洩"],
   "tc": ["網絡保險", "日本", "第一生命", "AI漏洞偵測", "資料外洩"]
  },
  "publishedAt": "2026-12-07",
  "originalUrl": "https://www.insurancebusinessmag.com/asia/news/technology/japan-cyber-incidents-hit-record-high-as-insurer-deploys-ai-detection-600117.aspx"
 }
]


def main():
    lp = ROOT / "data" / "live-items.json"
    d = json.loads(lp.read_text(encoding="utf-8"))
    existing = {i["id"] for i in d["items"]}
    urls = {i.get("originalUrl") for i in d["items"]}
    new = [i for i in ITEMS if i["id"] not in existing and i.get("originalUrl") not in urls]
    for i in new:
        if not i.get("themes") or len(i["themes"]) < 2:
            raise SystemExit("条目缺 themes: " + i["id"])
        if not i.get("boards"):
            raise SystemExit("条目缺 boards: " + i["id"])
        if i.get("sourceTier") == "official" and i["score"] < 85:
            raise SystemExit("official 条目分数过低: " + i["id"])
        if i.get("sourceTier") == "media" and i["score"] < 60:
            raise SystemExit("media 条目分数过低: " + i["id"])
        if i.get("sourceTier") == "insurer" and i["score"] < 75:
            raise SystemExit("insurer 条目分数过低: " + i["id"])
    d["items"] = new + d["items"]
    d["meta"]["itemCount"] = len(d["items"])
    d["meta"]["generatedAt"] = NOW
    lp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lc = ROOT / "data" / "last-check.json"
    c = json.loads(lc.read_text(encoding="utf-8"))
    c["lastCheck"] = NOW
    for k, v in c.get("sources", {}).items():
        if isinstance(v, dict):
            v["last"] = NOW
    lc.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"inserted {len(new)} items; total {len(d['items'])}; lastCheck {NOW}")


if __name__ == "__main__":
    main()
