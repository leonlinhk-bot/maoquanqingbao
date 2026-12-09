#!/usr/bin/env python3
"""2026-12-09 21:08 增量入库：6 条（家办税务宽减 / 寿险侧挂车 / 阿布扎比 ILS / Falcon 人事 / 慕再网攻 / 印度佣金上限）。"""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HKT = timezone(timedelta(hours=8))
NOW = datetime.now(HKT).replace(microsecond=0).isoformat()
DATA = REPO / 'data'

items = []

# 1) 香港立法会通过附带权益税务宽减（SCMP 全文已核）
items.append({
 "id": "scmp-20261209-carried-interest-tax-break",
 "clusterCount": 1,
 "score": 72,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "scmp",
 "contentKind": "news",
 "title": {
  "sc": "立法会通过附带权益税务宽减　基金与家办人员绩效酬金免薪俸税　追溯至 2025 年 4 月 [EN原文]",
  "tc": "立法會通過附帶權益稅務寬減　基金與家辦人員績效酬金免薪俸稅　追溯至 2025 年 4 月 [EN原文]"
 },
 "summary": {
  "sc": "香港立法会 12 月 9 日三读通过附带权益（carried interest）税务宽减法案：对冲基金、家族办公室等资产管理机构人员的绩效挂钩酬金，无须缴纳薪俸税，待行政长官签署后生效，并追溯至 2025 年 4 月。财经事务及库务局局长许正宇称，措施有助吸引更多基金与家办落户、把更多全球资本放在香港管理。法案 6 月首次刊宪，同时把税务豁免范围扩至黄金与数字资产。报道引波士顿咨询 5 月报告：香港去年跨境财富规模 2.95 万亿美元，以 0.01 万亿美元之差超越瑞士成全球最大跨境财富中心。罗兵咸永道（PwC）认为扩阔资产类别对家办尤具意义。",
  "tc": "香港立法會 12 月 9 日三讀通過附帶權益（carried interest）稅務寬減法案：對沖基金、家族辦公室等資產管理機構人員的績效掛鈎酬金，無須繳納薪俸稅，待行政長官簽署後生效，並追溯至 2025 年 4 月。財經事務及庫務局局長許正宇稱，措施有助吸引更多基金與家辦落戶、把更多全球資本放在香港管理。法案 6 月首次刊憲，同時把稅務豁免範圍擴至黃金與數字資產。報道引波士頓諮詢 5 月報告：香港去年跨境財富規模 2.95 萬億美元，以 0.01 萬億美元之差超越瑞士成全球最大跨境財富中心。羅兵咸永道（PwC）認為擴闊資產類別對家辦尤具意義。"
 },
 "why": {
  "sc": "这是香港抢家办与基金管理人的「税后到手」级筹码，不是宣传口号：绩效酬金免薪俸税，直接改变合伙人留在香港的成本。对做高客的 IFA，客户结构里基金合伙人、家办二代的比例会继续上升，而这类客户的决策顺序是「税务身份→资产架构→保险工具」，保险排在第三步。谁先把前两步的对话能力补上，谁才拿得到第三步的额度。",
  "tc": "這是香港搶家辦與基金管理人的「稅後到手」級籌碼，不是宣傳口號：績效酬金免薪俸稅，直接改變合夥人留在香港的成本。對做高客的 IFA，客戶結構裡基金合夥人、家辦二代的比重會繼續上升，而這類客戶的決策順序是「稅務身份→資產架構→保險工具」，保險排在第三步。誰先把前兩步的對話能力補上，誰才拿得到第三步的額度。"
 },
 "actions": {
  "front": {
   "sc": "见基金或家办背景客户时，先问「carried interest 是否已按新例处理、税务身份是否仍在港」，再谈保单持有人与受益人架构，别一开口讲产品。",
   "tc": "見基金或家辦背景客戶時，先問「carried interest 是否已按新例處理、稅務身份是否仍在港」，再談保單持有人與受益人架構，別一開口講產品。"
  },
  "midback": {
   "sc": "把此条与 BCG 财富中心数据一起做成一页「家办客户政策背景」，放进高客服务包，供前线统一口径使用。",
   "tc": "把此條與 BCG 財富中心數據一起做成一頁「家辦客戶政策背景」，放進高客服務包，供前線統一口径使用。"
  },
  "lead": {
   "sc": "留意行政长官签署时间与税务局后续指引；把「税、架构、传承」列为家办客户三类需求，纳入明年高客培训大纲。",
   "tc": "留意行政長官簽署時間與稅務局後續指引；把「稅、架構、傳承」列為家辦客戶三類需求，納入明年高客培訓大綱。"
  },
  "cross": {
   "sc": "与税所、律所伙伴对齐：以「税务宽减＋保险与信托架构」做联合提案，比单独卖保单更容易进家办的门。",
   "tc": "與稅所、律所夥伴對齊：以「稅務寬減＋保險與信託架構」做聯合提案，比單獨賣保單更容易進家辦的門。"
  }
 },
 "rolesImpact": {"front": 2, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "南华早报（2026-12-09）[EN原文]", "tc": "南華早報（2026-12-09）[EN原文]", "lang": "en"},
 "boards": ["family", "reg"],
 "themes": ["family-office", "taxation", "hong-kong"],
 "tags": {
  "sc": ["附带权益", "家族办公室", "税务宽减", "立法会", "跨境财富中心"],
  "tc": ["附帶權益", "家族辦公室", "稅務寬減", "立法會", "跨境財富中心"]
 },
 "publishedAt": "2026-12-09T19:00:00+08:00",
 "originalUrl": "https://www.scmp.com/business/banking-finance/article/3377456/hong-kong-passes-bill-give-fund-managers-tax-breaks-carried-interest",
 "summaryShort": {
  "sc": "香港立法会 12 月 9 日通过附带权益税务宽减法案，基金与家办人员的绩效酬金免薪俸税，追溯至 2025 年 4 月，待行政长官签署生效；豁免范围同时扩至黄金与数字资产。",
  "tc": "香港立法會 12 月 9 日通過附帶權益稅務寬減法案，基金與家辦人員的績效酬金免薪俸稅，追溯至 2025 年 4 月，待行政長官簽署生效；豁免範圍同時擴至黃金與數字資產。"
 }
})

# 2) 安联 Sconset Re II 寿险与年金侧挂车（Artemis 全文已核）
items.append({
 "id": "artemis-20261209-allianz-sconset-re-ii-231m",
 "clusterCount": 1,
 "score": 66,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "artemis",
 "contentKind": "news",
 "title": {
  "sc": "安联设第二只寿险与年金侧挂车 Sconset Re II　日本 T&D 承诺最多 2.31 亿美元 [EN原文]",
  "tc": "安聯設第二隻壽險與年金側掛車 Sconset Re II　日本 T&D 承諾最多 2.31 億美元 [EN原文]"
 },
 "summary": {
  "sc": "安联已在百慕大注册成立第二只寿险与年金再保侧挂车 Sconset Re II（Sconset Re II Ltd），承接安联北美寿险子公司 Allianz Life 分出的部分固定指数年金（FIA）业务；母公司为 Sconset Reinsurance II Holdings, L.P.。日本 T&D 控股全资子公司 T&D United Capital 已获董事会批准，最多出资 2.31 亿美元（约 371 亿日元），仍待监管批准。首只 Sconset Re 曾承接 40 亿美元 FIA 风险，并由安联旗下 PIMCO 等提供资产管理支持。报道指寿险侧挂车在全球持续扩张，成为再保人与机构资本对接的新通道。",
  "tc": "安聯已在百慕大註冊成立第二隻壽險與年金再保側掛車 Sconset Re II（Sconset Re II Ltd），承接安聯北美壽險子公司 Allianz Life 分出的部分固定指數年金（FIA）業務；母公司為 Sconset Reinsurance II Holdings, L.P.。日本 T&D 控股全資子公司 T&D United Capital 已獲董事會批准，最多出資 2.31 億美元（約 371 億日元），仍待監管批准。首隻 Sconset Re 曾承接 40 億美元 FIA 風險，並由安聯旗下 PIMCO 等提供資產管理支持。報道指壽險側掛車在全球持續擴張，成為再保人與機構資本對接的新通道。"
 },
 "why": {
  "sc": "ILS 不只有巨灾：寿险与年金的长寿、利率风险正在被做成可交易的侧挂车，日本保险集团的钱直接买这一层。对香港的含义是，ILS 生态若只盯巨灾债券，会错过寿险与年金这块更大的资产端需求；对 IFA 的含义是间接但真实——当保证结构与再保成本由第三方资本定价，产品端的「保证」会更贴近市场利率，而不是销售会议上的演示数字。",
  "tc": "ILS 不只有巨災：壽險與年金的長壽、利率風險正在被做成可交易的側掛車，日本保險集團的錢直接買這一層。對香港的含義是，ILS 生態若只盯巨災債券，會錯過壽險與年金這塊更大的資產端需求；對 IFA 的含義是間接但真實——當保證結構與再保成本由第三方資本定價，產品端的「保證」會更貼近市場利率，而不是銷售會議上的演示數字。"
 },
 "actions": {
  "front": {
   "sc": "客户问「保证从哪来」时，可以说清：保证背后是再保与资本安排，不是保司单方面承诺；谈分红与保证要分开讲。",
   "tc": "客戶問「保證從哪來」時，可以說清：保證背後是再保與資本安排，不是保司單方面承諾；談分紅與保證要分開講。"
  },
  "midback": {
   "sc": "产品比较表加一栏「再保安排/资本支持」，作为区分同类储蓄与年金产品的第二维度。",
   "tc": "產品比較表加一欄「再保安排/資本支持」，作為區分同類儲蓄與年金產品的第二維度。"
  },
  "lead": {
   "sc": "跟踪寿险侧挂车在亚洲的落地（日本、新加坡先动），评估香港保监局 ILS/PCC 咨询是否会纳入寿险风险。",
   "tc": "跟蹤壽險側掛車在亞洲的落地（日本、新加坡先動），評估香港保監局 ILS/PCC 諮詢是否會納入壽險風險。"
  },
  "cross": {
   "sc": "与精算/再保同事对齐：若寿险风险证券化提速，产品定价假设与资本占用会同步变化，需提前做敏感性分析。",
   "tc": "與精算/再保同事對齊：若壽險風險證券化提速，產品定價假設與資本佔用會同步變化，需提前做敏感性分析。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "Artemis（ILS 专业媒体，2026-12-09）[EN原文]", "tc": "Artemis（ILS 專業媒體，2026-12-09）[EN原文]", "lang": "en"},
 "boards": ["market", "insurer"],
 "themes": ["ils", "reinsurance", "capital"],
 "tags": {
  "sc": ["安联", "侧挂车", "寿险再保", "固定指数年金", "T&D"],
  "tc": ["安聯", "側掛車", "壽險再保", "固定指數年金", "T&D"]
 },
 "publishedAt": "2026-12-09T19:00:00+08:00",
 "originalUrl": "https://www.artemis.bm/news/allianz-gets-up-to-231m-investment-from-td-for-sconset-re-ii-life-reinsurance-sidecar/",
 "summaryShort": {
  "sc": "安联成立第二只寿险与年金再保侧挂车 Sconset Re II，承接北美固定指数年金风险；日本 T&D 旗下 T&D United Capital 获批最多出资 2.31 亿美元，待监管批准。",
  "tc": "安聯成立第二隻壽險與年金再保側掛車 Sconset Re II，承接北美固定指數年金風險；日本 T&D 旗下 T&D United Capital 獲批最多出資 2.31 億美元，待監管批准。"
 }
})

# 3) 阿布扎比 ADGM 推进本地 ILS 与「合成侧挂车」
items.append({
 "id": "artemis-20261209-adgm-synthetic-sidecar-ils",
 "clusterCount": 1,
 "score": 62,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "artemis",
 "contentKind": "news",
 "title": {
  "sc": "阿布扎比 ADGM 表态建本地 ILS 市场：合成侧挂车入规、下一步咨询巨灾债券 [EN原文]",
  "tc": "阿布扎比 ADGM 表態建本地 ILS 市場：合成側掛車入規、下一步諮詢巨災債券 [EN原文]"
 },
 "summary": {
  "sc": "阿布扎比全球市场（ADGM）金融服务监管局（FSRA）在最新咨询文件中重申发展本地保险相连证券（ILS）市场的承诺，将「合成侧挂车」（synthetic sidecar）保留在拟议框架内——该结构挂在保司自身资产负债表上、由第三方资本出资，监管方称可低成本转移风险、提升资本效率与资管容量。FSRA 采取分阶段修规，下一步将就涵盖巨灾债券等工具的更完整 ILS 制度另行咨询，并邀请市场就未来咨询议题提出意见。此前一年，FSRA 就保险与再保监管框架更新征集意见，回应普遍支持。",
  "tc": "阿布扎比全球市場（ADGM）金融服務監管局（FSRA）在最新諮詢文件中重申發展本地保險相連證券（ILS）市場的承諾，將「合成側掛車」（synthetic sidecar）保留在擬議框架內——該結構掛在保司自身資產負債表上、由第三方資本出資，監管方稱可低成本轉移風險、提升資本效率與資管容量。FSRA 採取分階段修規，下一步將就涵蓋巨災債券等工具的更完整 ILS 制度另行諮詢，並邀請市場就未來諮詢議題提出意見。此前一年，FSRA 就保險與再保監管框架更新徵集意見，回應普遍支持。"
 },
 "why": {
  "sc": "中东监管把 ILS 从「招商引资口号」推到「写进咨询文件的具体结构」，抢的是同一批发行人与机构资本。香港 2021 年起有 ILS 资助计划、资助期延至 2028，并研究专属自保与 PCC 架构；若阿布扎比先出完整制度（含巨灾债与合成侧挂车），区域发行人会多一个选项。对本地从业者，这是一个观察窗口：香港的 ILS 政策节奏能否跟上。",
  "tc": "中東監管把 ILS 從「招商引資口號」推到「寫進諮詢文件的具體結構」，搶的是同一批發行人與機構資本。香港 2021 年起有 ILS 資助計劃、資助期延至 2028，並研究專屬自保與 PCC 架構；若阿布扎比先出完整制度（含巨災債與合成側掛車），區域發行人會多一個選項。對本地從業者，這是一個觀察窗口：香港的 ILS 政策節奏能否跟上。"
 },
 "actions": {
  "front": {
   "sc": "客户问「香港做 ILS 有没有优势」时，答案要具体：资助计划、税制、司法与内地风险敞口，别只说「国际金融中心」。",
   "tc": "客戶問「香港做 ILS 有沒有優勢」時，答案要具體：資助計劃、稅制、司法與內地風險敞口，別只說「國際金融中心」。"
  },
  "midback": {
   "sc": "把中东、新加坡、香港三地 ILS 政策做成对照表，作为机构客户沟通的附件。",
   "tc": "把中東、新加坡、香港三地 ILS 政策做成對照表，作為機構客戶溝通的附件。"
  },
  "lead": {
   "sc": "关注香港保监局与财库局后续 ILS 咨询（PCC、保险相连证券资助），判断是否需要提前布局合作方。",
   "tc": "關注香港保監局與財庫局後續 ILS 諮詢（PCC、保險相連證券資助），判斷是否需要提前佈局合作方。"
  },
  "cross": {
   "sc": "与资本市场团队同步：合成侧挂车进入监管框架，意味着保司资产负债表可被第三方资本直接参与，资本管理策略要更新。",
   "tc": "與資本市場團隊同步：合成側掛車進入監管框架，意味著保司資產負債表可被第三方資本直接參與，資本管理策略要更新。"
  }
 },
 "rolesImpact": {"front": 0, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "Artemis（ILS 专业媒体，2026-12-09）[EN原文]", "tc": "Artemis（ILS 專業媒體，2026-12-09）[EN原文]", "lang": "en"},
 "boards": ["market", "reg"],
 "themes": ["ils", "regulation", "capital"],
 "tags": {
  "sc": ["阿布扎比", "ADGM", "ILS", "合成侧挂车", "巨灾债券"],
  "tc": ["阿布扎比", "ADGM", "ILS", "合成側掛車", "巨災債券"]
 },
 "publishedAt": "2026-12-09T20:30:00+08:00",
 "originalUrl": "https://www.artemis.bm/news/abu-dhabi-regulator-committed-to-development-of-local-insurance-linked-securities-market/",
 "summaryShort": {
  "sc": "阿布扎比 ADGM 的 FSRA 在最新咨询文件中重申建设本地 ILS 市场，保留「合成侧挂车」结构，并将就巨灾债券等更完整制度另行咨询。",
  "tc": "阿布扎比 ADGM 的 FSRA 在最新諮詢文件中重申建設本地 ILS 市場，保留「合成側掛車」結構，並將就巨災債券等更完整制度另行諮詢。"
 }
})

# 4) Falcon Insurance 任命 Thomas Yau 主管本地中介业务（副标题+摘要来自出版商 API；正文付费墙）
items.append({
 "id": "falcon-20261209-thomas-yau-distribution",
 "clusterCount": 1,
 "score": 62,
 "verifyStatus": "pending",
 "sourceTier": "media",
 "sourceKey": "insuranceasianews",
 "contentKind": "news",
 "title": {
  "sc": "Falcon Insurance 聘大新保险分销主管 Thomas Yau　统领本地分销、核保与业务发展　1 月 4 日履新 [EN原文]",
  "tc": "Falcon Insurance 聘大新保險分銷主管 Thomas Yau　統領本地分銷、核保與業務發展　1 月 4 日履新 [EN原文]"
 },
 "summary": {
  "sc": "据 InsuranceAsia News 12 月 9 日报道，Fairfax Financial Holdings 全资持有的 Falcon Insurance（香港）已任命 Thomas Yau 出任高级职位，负责分销、核保、业务发展及保单行政（原文摘要表述），2027 年 1 月 4 日履新。Yau 现任大新保险（Dah Sing Insurance）分销主管。原文正文需订阅，具体职衔与汇报线未公开。",
  "tc": "據 InsuranceAsia News 12 月 9 日報道，Fairfax Financial Holdings 全資持有的 Falcon Insurance（香港）已任命 Thomas Yau 出任高級職位，負責分銷、核保、業務發展及保單行政（原文摘要表述），2027 年 1 月 4 日履新。Yau 現任大新保險（Dah Sing Insurance）分銷主管。原文正文需訂閱，具體職銜與匯報線未公開。"
 },
 "why": {
  "sc": "中小型本地险企把分销、核保与业务发展收进同一人手上，是典型的「少层级、快决策」打法——目的通常是压缩产品上线与报价时间，抢 IFA 渠道的份额。对前线意味着对接人更集中，谈定制与额度的路径更短；风险是单点依赖，一旦人事再变，合作关系要重来。",
  "tc": "中小型本地險企把分銷、核保與業務發展收進同一人手上，是典型的「少層級、快決策」打法——目的通常是壓縮產品上線與報價時間，搶 IFA 渠道的份額。對前線意味著對接人更集中，談定制與額度的路徑更短；風險是單點依賴，一旦人事再變，合作關係要重來。"
 },
 "actions": {
  "front": {
   "sc": "与 Falcon 有往来的同事，1 月后确认新的对接人与报价路径，别沿用旧联络线。",
   "tc": "與 Falcon 有往來的同事，1 月後確認新的對接人與報價路徑，別沿用舊聯絡線。"
  },
  "midback": {
   "sc": "更新保司对接台账：把「分销+核保」合并的保司单独标注，便于判断报价与核保弹性。",
   "tc": "更新保司對接台賬：把「分銷+核保」合併的保司單獨標註，便於判斷報價與核保彈性。"
  },
  "lead": {
   "sc": "观察 Fairfax 系在港是否加码本地渠道投入（人手、产品、佣金结构），作为中小保司竞争强度的指标。",
   "tc": "觀察 Fairfax 系在港是否加碼本地渠道投入（人手、產品、佣金結構），作為中小保司競爭強度的指標。"
  },
  "cross": {
   "sc": "与产品部同步：中小保司人事集中常伴随产品节奏加快，留意是否有针对性 IFA 专供方案。",
   "tc": "與產品部同步：中小保司人事集中常伴隨產品節奏加快，留意是否有針對性 IFA 專供方案。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 1},
 "source": {"sc": "InsuranceAsia News（2026-12-09，正文付费）[EN原文]", "tc": "InsuranceAsia News（2026-12-09，正文付費）[EN原文]", "lang": "en"},
 "boards": ["insurer"],
 "themes": ["people", "distribution", "hong-kong"],
 "tags": {
  "sc": ["Falcon Insurance", "人事", "分销", "Fairfax", "香港"],
  "tc": ["Falcon Insurance", "人事", "分銷", "Fairfax", "香港"]
 },
 "publishedAt": "2026-12-09T06:00:00+08:00",
 "originalUrl": "https://insuranceasianews.com/hong-kongs-falcon-insurance-taps-thomas-yau-as-head-of-local-distribution/",
 "summaryShort": {
  "sc": "Fairfax 旗下 Falcon Insurance（香港）任命大新保险分销主管 Thomas Yau 主管本地分销、核保与业务发展，2027 年 1 月 4 日履新。",
  "tc": "Fairfax 旗下 Falcon Insurance（香港）任命大新保險分銷主管 Thomas Yau 主管本地分銷、核保與業務發展，2027 年 1 月 4 日履新。"
 }
})

# 5) 慕尼黑再保险遭网络攻击、正恢复线上服务（正文付费，仅标题级事实）
items.append({
 "id": "ian-20261209-munich-re-cyber-recovery",
 "clusterCount": 1,
 "score": 60,
 "verifyStatus": "pending",
 "sourceTier": "media",
 "sourceKey": "insuranceasianews",
 "contentKind": "news",
 "title": {
  "sc": "慕尼黑再保险遭网络攻击　正逐步恢复线上服务 [EN原文]",
  "tc": "慕尼黑再保險遭網絡攻擊　正逐步恢復線上服務 [EN原文]"
 },
 "summary": {
  "sc": "InsuranceAsia News 12 月 9 日报道，慕尼黑再保险（Munich Re）在遭受网络攻击后正恢复线上服务。原文正文需订阅，受影响系统范围、是否涉及客户或理赔数据、以及是否已通报监管机构等细节均未公开。此条仅按标题级事实记录，细节待补。",
  "tc": "InsuranceAsia News 12 月 9 日報道，慕尼黑再保險（Munich Re）在遭受網絡攻擊後正恢復線上服務。原文正文需訂閱，受影響系統範圍、是否涉及客戶或理賠數據、以及是否已通報監管機構等細節均未公開。此條僅按標題級事實記錄，細節待補。"
 },
 "why": {
  "sc": "保监局行政总监张云正 12 月 2 日才在 Insurtech Insights Asia 公开说行业网络韧性落后、要加快整改；一周后全球最大再保之一被攻，说明这不是中小机构的问题。对本地 IFA 的直接提醒：客户资料、建议书与电子签名平台大多外包给第三方，供应链风险必须写进年度检视，而不是只做内部员工培训。",
  "tc": "保監局行政總監張雲正 12 月 2 日才在 Insurtech Insights Asia 公開說行業網絡韌性落後、要加快整改；一週後全球最大再保之一被攻，說明這不是中小機構的問題。對本地 IFA 的直接提醒：客戶資料、建議書與電子簽名平台大多外包給第三方，供應鏈風險必須寫進年度檢視，而不是只做內部員工培訓。"
 },
 "actions": {
  "front": {
   "sc": "检查自己用什么工具存客户资料（云端、WhatsApp、第三方建议书系统），列出哪几项一旦断线就做不了生意。",
   "tc": "檢查自己用什麼工具存客戶資料（雲端、WhatsApp、第三方建議書系統），列出哪幾項一旦斷線就做不了生意。"
  },
  "midback": {
   "sc": "把平台供应商纳入年度风险评估：有无事件通报机制、备份与恢复时间、是否在香港有数据驻留。",
   "tc": "把平台供應商納入年度風險評估：有無事件通報機制、備份與恢復時間、是否在香港有數據駐留。"
  },
  "lead": {
   "sc": "按保监局 GL20（网络安全）与网络韧性通函自查，把第三方供应商条款补进合同。",
   "tc": "按保監局 GL20（網絡安全）與網絡韌性通函自查，把第三方供應商條款補進合同。"
  },
  "cross": {
   "sc": "与 IT/合规同步：再保层级被攻会拖慢理赔与再保对账，前线要预留解释口径给客户。",
   "tc": "與 IT/合規同步：再保層級被攻會拖慢理賠與再保對賬，前線要預留解釋口径給客戶。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "InsuranceAsia News（2026-12-09，正文付费）[EN原文]", "tc": "InsuranceAsia News（2026-12-09，正文付費）[EN原文]", "lang": "en"},
 "boards": ["tech"],
 "themes": ["cyber", "reinsurance", "governance"],
 "tags": {
  "sc": ["慕尼黑再保险", "网络攻击", "网络韧性", "第三方风险"],
  "tc": ["慕尼黑再保險", "網絡攻擊", "網絡韌性", "第三方風險"]
 },
 "publishedAt": "2026-12-09T07:56:00+08:00",
 "originalUrl": "https://insuranceasianews.com/munich-re-restoring-online-services-after-cyber-attacks/",
 "summaryShort": {
  "sc": "InsuranceAsia News 报道，慕尼黑再保险在遭受网络攻击后正恢复线上服务；受影响范围与是否涉及客户数据未公开，细节待补。",
  "tc": "InsuranceAsia News 報道，慕尼黑再保險在遭受網絡攻擊後正恢復線上服務；受影響範圍與是否涉及客戶數據未公開，細節待補。"
 }
})

# 6) 印度 IRDAI 拟放宽分销改革、提高佣金上限并分阶段推行（正文付费，标题级事实）
items.append({
 "id": "ian-20261209-irdai-commission-caps-phased",
 "clusterCount": 1,
 "score": 58,
 "verifyStatus": "pending",
 "sourceTier": "media",
 "sourceKey": "insuranceasianews",
 "contentKind": "news",
 "title": {
  "sc": "印度 IRDAI 传放宽分销改革：拟提高佣金上限、改分阶段推行 [EN原文]",
  "tc": "印度 IRDAI 傳放寬分銷改革：擬提高佣金上限、改分階段推行 [EN原文]"
 },
 "summary": {
  "sc": "InsuranceAsia News 12 月 9 日引述报道称，印度保险监管及发展局（IRDAI）正考虑稀释其分销改革方案，包括提高佣金上限、并把推行改为分阶段。原文正文需订阅，具体上限水平、生效时间与受影响的渠道类别均未公开，此条按标题级事实记录。",
  "tc": "InsuranceAsia News 12 月 9 日引述報道稱，印度保險監管及發展局（IRDAI）正考慮稀釋其分銷改革方案，包括提高佣金上限、並把推行改為分階段。原文正文需訂閱，具體上限水平、生效時間與受影響的渠道類別均未公開，此條按標題級事實記錄。"
 },
 "why": {
  "sc": "亚洲主要市场对佣金的态度，是香港 IFA 佣金讨论的外部参照。若印度从「压佣金」转向「提高上限＋分阶段」，说明监管更在意渠道生存能力与落地可行性，而不是单纯压价。对本地团队的实际用处：讨论佣金与费用披露时，可以拿区域案例说明「透明化」与「归零」不是同一件事。",
  "tc": "亞洲主要市場對佣金的態度，是香港 IFA 佣金討論的外部參照。若印度從「壓佣金」轉向「提高上限＋分階段」，說明監管更在意渠道生存能力與落地可行性，而不是單純壓價。對本地團隊的實際用處：討論佣金與費用披露時，可以拿區域案例說明「透明化」與「歸零」不是同一件事。"
 },
 "actions": {
  "front": {
   "sc": "客户问「佣金会不会被取消」时，用区域案例回应：多地做法是提高披露与透明度，而不是一律归零。",
   "tc": "客戶問「佣金會不會被取消」時，用區域案例回應：多地做法是提高披露與透明度，而不是一律歸零。"
  },
  "midback": {
   "sc": "把印度、新加坡、香港三地佣金与披露要求列成对照表，作为合规培训素材。",
   "tc": "把印度、新加坡、香港三地佣金與披露要求列成對照表，作為合規培訓素材。"
  },
  "lead": {
   "sc": "跟踪 IRDAI 最终定案与实施时间表；若分阶段落地，观察是否引发渠道产能与产品结构变化。",
   "tc": "跟蹤 IRDAI 最終定案與實施時間表；若分階段落地，觀察是否引發渠道產能與產品結構變化。"
  },
  "cross": {
   "sc": "与合规同步：佣金议题的对外表述统一用「披露与透明」，避免承诺具体费率走向。",
   "tc": "與合規同步：佣金議題的對外表述統一用「披露與透明」，避免承諾具體費率走向。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 1},
 "source": {"sc": "InsuranceAsia News（2026-12-09，正文付费）[EN原文]", "tc": "InsuranceAsia News（2026-12-09，正文付費）[EN原文]", "lang": "en"},
 "boards": ["reg"],
 "themes": ["distribution", "regulation", "asia"],
 "tags": {
  "sc": ["IRDAI", "印度", "佣金上限", "分销改革", "监管"],
  "tc": ["IRDAI", "印度", "佣金上限", "分銷改革", "監管"]
 },
 "publishedAt": "2026-12-09T17:45:00+08:00",
 "originalUrl": "https://insuranceasianews.com/irdai-considering-diluting-distribution-overhaul-proposal-including-higher-commission-caps-phased-rollout-report/",
 "summaryShort": {
  "sc": "据 InsuranceAsia News 引述报道，印度 IRDAI 正考虑放宽分销改革，包括提高佣金上限并改为分阶段推行；具体上限与时间表未公开。",
  "tc": "據 InsuranceAsia News 引述報道，印度 IRDAI 正考慮放寬分銷改革，包括提高佣金上限並改為分階段推行；具體上限與時間表未公開。"
 }
})

path = DATA / 'live-items.json'
doc = json.loads(path.read_text(encoding='utf-8'))
existing = {i['id'] for i in doc['items']}
existing_urls = {i.get('originalUrl') for i in doc['items']}
new = []
for it in items:
    if it['id'] in existing or it.get('originalUrl') in existing_urls:
        print('skip dup', it['id'])
        continue
    new.append(it)
new.sort(key=lambda x: x['publishedAt'], reverse=True)
doc['items'] = new + doc['items']
doc['meta']['generatedAt'] = NOW
doc['meta']['itemCount'] = len(doc['items'])
path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'inserted {len(new)} → total {len(doc["items"])}')

# last-check 回写
lc_path = DATA / 'last-check.json'
lc = json.loads(lc_path.read_text(encoding='utf-8'))
lc['lastCheck'] = NOW
for k, v in lc['sources'].items():
    v['last'] = NOW
lc['sources']['ia_press']['note'] = (
    '2026-12-09 21:08 ia-doc-watch（通函/指引 73 条无新增）；新闻稿 HTML 仍 CF 拦截，19:08 已入库 9/12 年报与 8/12 精神健康研究；本窗口无新稿')
lc['sources']['ia_circular']['note'] = lc['sources']['ia_press']['note']
lc['sources']['ia']['note'] = lc['sources']['ia_press']['note']
lc['sources']['artemis']['note'] = '2026-12-09 21:08 RSS：新增 20:30 阿布扎比 ADGM ILS、19:00 安联 Sconset Re II，均已入库'
lc['sources']['insuranceasianews']['note'] = '2026-12-09 21:08 WP-API：新增 Falcon 人事、慕再网攻、IRDAI 佣金上限（均付费正文，标 pending）'
lc['sources']['scmp']['note'] = '2026-12-09 21:08 RSS：附带权益税务宽减已入库；Fitch 保费融资稿与 12-08 已入库条目同事件，未重复'
lc['sources']['insurancebusinessmag']['note'] = '2026-12-09 21:08 列表页：最新三条（FWD Private、精神健康、655k 追讨）均已在库'
lc['sources']['aia']['note'] = '2026-12-09 21:08 新闻稿页无新稿（最新仍为 11 月）'
lc['sources']['prudential']['note'] = '2026-12-09 21:08 新闻室无 12 月新稿'
lc['sources']['axa']['note'] = '2026-12-09 21:08 新闻室最新为 12/07 基层医疗网络，已在库'
lc['sources']['sunlife']['note'] = '2026-12-09 21:08 新闻室返回 403，本轮未能核对'
lc['sources']['manulife']['note'] = '2026-12-09 21:08 新闻室返回 403，本轮未能核对；最近一条仍为 11/2026'
lc['sources']['hkma']['note'] = '2026-12-09 21:08 新闻稿列表已抓取 352 条链接，无保险相关新稿'
lc['sources']['hkfi']['note'] = '2026-12-09 21:08 /en/media-centre/press-release 仍 404，站点改版待修 URL'
lc_path.write_text(json.dumps(lc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('last-check updated', NOW)
