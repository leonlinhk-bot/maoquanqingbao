#!/usr/bin/env python3
"""2026-12-12 18:08 增量入库：7 条
（金管局基本利率 4.5% / 保诚粤语语音 AI / 日本自保制度草案 / 鼎睿瑞士分支 A- /
  晨星 DBRS 2027 再保续保 / Hiscox 最大巨灾债券 / 台湾五大寿险 Q3）。
窗口 2026-12-10 ~ 12-12；12-10、12-11 两天缺跑，本轮补齐。
"""
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
HKT = timezone(timedelta(hours=8))
NOW = datetime.now(HKT).replace(microsecond=0).isoformat()
DATA = REPO / 'data'

items = []

# 1) 金管局上调基本利率至 4.5%（美联储 12 月加息 25 基点）
items.append({
 "id": "hkma-20261210-base-rate-4-5-fed-hike",
 "clusterCount": 1,
 "score": 88,
 "verifyStatus": "verified",
 "sourceTier": "official",
 "sourceKey": "hkma",
 "contentKind": "press",
 "title": {
  "sc": "金管局上调基本利率至 4.5%：美联储 12 月再加息 25 基点　HIBOR 五日移动平均仍为 3.14% [EN原文]",
  "tc": "金管局上調基本利率至 4.5%：美聯儲 12 月再加息 25 基點　HIBOR 五日移動平均仍為 3.14% [EN原文]"
 },
 "summary": {
  "sc": "金管局 12 月 10 日按预设公式把基本利率由 4.25% 上调 25 基点至 4.5%，跟随美联储 12 月 9 日（美国时间）上调联邦基金目标区间。按公式，基本利率取「联邦基金目标区间下限加 50 基点」（4.5%）与「隔夜及 1 个月 HIBOR 五日移动平均」（3.14%）两者较高者。即银行同业拆息与基准利率之间仍有约 136 基点差距，本地资金面尚未同步收紧。",
  "tc": "金管局 12 月 10 日按預設公式把基本利率由 4.25% 上調 25 基點至 4.5%，跟隨美聯儲 12 月 9 日（美國時間）上調聯邦基金目標區間。按公式，基本利率取「聯邦基金目標區間下限加 50 基點」（4.5%）與「隔夜及 1 個月 HIBOR 五日移動平均」（3.14%）兩者較高者。即銀行同業拆息與基準利率之間仍有約 136 基點差距，本地資金面尚未同步收緊。"
 },
 "why": {
  "sc": "联系汇率下香港利率被动跟美，但 HIBOR 没同步，说明本地资金仍偏松。对 IFA 有三条直接传导：一是保费融资的浮动利率成本继续抬升，而上半年这类业务已占新单保费 36%，惠誉 12 月 8 日才警告零售化放大会放大退保与流动性风险；二是分红险非保证利益在利率上行期更难「演示即实现」，客户会追问实现率；三是资金转做定存与短债的诱因增加，储蓄险的对话要更早介入。",
  "tc": "聯繫匯率下香港利率被動跟美，但 HIBOR 沒同步，說明本地資金仍偏鬆。對 IFA 有三條直接傳導：一是保費融資的浮動利率成本繼續抬升，而上半年這類業務已佔新單保費 36%，惠譽 12 月 8 日才警告零售化放大會放大退保與流動性風險；二是分紅險非保證利益在利率上行期更難「演示即實現」，客戶會追問實現率；三是資金轉做定存與短債的誘因增加，儲蓄險的對話要更早介入。"
 },
 "actions": {
  "front": {
   "sc": "见保费融资客户，先算「利率再升 50 基点后的月供与退保临界点」，再谈保单回报；不要只讲首年优惠利率。",
   "tc": "見保費融資客戶，先算「利率再升 50 基點後的月供與退保臨界點」，再談保單回報；不要只講首年優惠利率。"
  },
  "midback": {
   "sc": "把 HIBOR 与基准利率的价差做成月度跟踪表，写进产品与销售材料的风险提示触发条件。",
   "tc": "把 HIBOR 與基準利率的價差做成月度跟蹤表，寫進產品與銷售材料的風險提示觸發條件。"
  },
  "lead": {
   "sc": "团队培训加「利率上行三问」：贷款成本、保单非保证利益、替代资产收益率，三问都答不上就别促单。",
   "tc": "團隊培訓加「利率上行三問」：貸款成本、保單非保證利益、替代資產收益率，三問都答不上就別促單。"
  },
  "cross": {
   "sc": "与家办客户谈港元／美元现金管理时，用 136 基点利差解释为何短债与存款现阶段更有竞争力，再谈长期保单的位置。",
   "tc": "與家辦客戶談港元／美元現金管理時，用 136 基點利差解釋為何短債與存款現階段更有競爭力，再談長期保單的位置。"
  }
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "香港金管局新闻稿（2026-12-10）[EN原文]", "tc": "香港金管局新聞稿（2026-12-10）[EN原文]", "lang": "en"},
 "boards": ["market"],
 "themes": ["interest-rate", "premium-financing"],
 "tags": {
  "sc": ["基本利率", "美联储", "HIBOR", "保费融资", "利率风险"],
  "tc": ["基本利率", "美聯儲", "HIBOR", "保費融資", "利率風險"]
 },
 "publishedAt": "2026-12-10",
 "originalUrl": "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/12/20261210-3/",
 "summaryShort": {
  "sc": "金管局 12 月 10 日按公式上调基本利率 25 基点至 4.5%，跟随美联储加息；HIBOR 五日移动平均仍为 3.14%，与基准利率差约 136 基点。",
  "tc": "金管局 12 月 10 日按公式上調基本利率 25 基點至 4.5%，跟隨美聯儲加息；HIBOR 五日移動平均仍為 3.14%，與基準利率差約 136 基點。"
 }
})

# 2) 保诚 x 数码港「粤语语音 AI 挑战赛」收官
items.append({
 "id": "prudential-20261210-cantonese-voice-ai-challenge",
 "clusterCount": 1,
 "score": 76,
 "verifyStatus": "verified",
 "sourceTier": "insurer",
 "sourceKey": "prudential",
 "contentKind": "press",
 "title": {
  "sc": "保诚与数码港「粤语语音 AI 挑战赛」收官　CreateCol 实时语音代理「Oak」夺冠　将进概念验证",
  "tc": "保誠與數碼港「粵語語音 AI 挑戰賽」收官　CreateCol 實時語音代理「Oak」奪冠　將進概念驗證"
 },
 "summary": {
  "sc": "保诚与数码港 12 月 10 日公布 6 月合办的「粤语语音 AI 挑战赛」结果：近 100 支队伍报名、30 余支进入网上赛、6 支晋身 11 月底现场总决赛；CreateCol Limited 的「Oak」夺冠并获现场观众票选「最受欢迎粤语 AI 语音奖」，方案结合语音识别、大语言模型与文字转语音做实时粤语互动。另有五家获优异奖，奖项于 Insurtech Insights Asia 2026 颁发。保诚为保监局「人工智能促进计划」核心参与保司之一。",
  "tc": "保誠與數碼港 12 月 10 日公佈 6 月合辦的「粵語語音 AI 挑戰賽」結果：近 100 支隊伍報名、30 餘支進入網上賽、6 支晉身 11 月底現場總決賽；CreateCol Limited 的「Oak」奪冠並獲現場觀眾票選「最受歡迎粵語 AI 語音獎」，方案結合語音識別、大型語言模型與文字轉語音做實時粵語互動。另有五家獲優異獎，獎項於 Insurtech Insights Asia 2026 頒發。保誠為保監局「人工智能促進計劃」核心參與保司之一。"
 },
 "why": {
  "sc": "粤语语音是离前线最近的 AI 落地点：核保问答、销售录音质检、客服分流都靠它。但比赛冠军不等于可上线产品，官方口径也是「参与概念验证、探索商业合作」。对 IFA 的实际含义在未来 12 个月：保司若把粤语语音用在销售过程留痕与质检，团队的话术与录音规范要先立起来，而不是等系统上线才补。",
  "tc": "粵語語音是離前線最近的 AI 落腳點：核保問答、銷售錄音質檢、客服分流都靠它。但比賽冠軍不等於可上線產品，官方口径也是「參與概念驗證、探索商業合作」。對 IFA 的實際含義在未來 12 個月：保司若把粵語語音用在銷售過程留痕與質檢，團隊的話術與錄音規範要先立起來，而不是等系統上線才補。"
 },
 "actions": {
  "front": {
   "sc": "把「销售过程会被录音与 AI 质检」当成既定前提，面谈时按 GL30 的要求把风险披露讲完整，别靠事后补录音。",
   "tc": "把「銷售過程會被錄音與 AI 質檢」當成既定前提，面談時按 GL30 的要求把風險披露講完整，別靠事後補錄音。"
  },
  "midback": {
   "sc": "把保司 AI 工具的合规边界列入供应商评估：语音数据存放地、保留期、可否用于模型训练。",
   "tc": "把保司 AI 工具的合規邊界列入供應商評估：語音數據存放地、保留期、可否用於模型訓練。"
  },
  "lead": {
   "sc": "关注挑战赛六强后续 PoC 落地在哪个环节（核保／客服／质检），据此判断明年培训重点。",
   "tc": "關注挑戰賽六強後續 PoC 落地在哪個環節（核保／客服／質檢），據此判斷明年培訓重點。"
  },
  "cross": {
   "sc": "与科技团队共享：粤语语音方案可复用到跨境客户的普通话／粤语双语服务，但需先解决口音与专业术语识别。",
   "tc": "與科技團隊共享：粵語語音方案可復用到跨境客戶的普通話／粵語雙語服務，但需先解決口音與專業術語識別。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 1},
 "source": {"sc": "保诚香港新闻稿（2026-12-10）", "tc": "保誠香港新聞稿（2026-12-10）", "lang": "zh"},
 "boards": ["tech", "insurer"],
 "themes": ["ai", "insurtech", "hong-kong"],
 "tags": {
  "sc": ["保诚", "数码港", "粤语语音AI", "Insurtech Insights", "概念验证"],
  "tc": ["保誠", "數碼港", "粵語語音AI", "Insurtech Insights", "概念驗證"]
 },
 "publishedAt": "2026-12-10",
 "originalUrl": "https://www.prudential.com.hk/tc/about-us/newsroom/prudential-and-cyberport-announce-winners/",
 "summaryShort": {
  "sc": "保诚与数码港公布「粤语语音 AI 挑战赛」结果，近 100 队参赛，CreateCol 的实时粤语语音代理「Oak」夺冠，六强将进入概念验证。",
  "tc": "保誠與數碼港公佈「粵語語音 AI 挑戰賽」結果，近 100 隊參賽，CreateCol 的實時粵語語音代理「Oak」奪冠，六強將進入概念驗證。"
 }
})

# 3) 日本 FSA 再保险自保制度草案（正文付费，标题+周报事实）
items.append({
 "id": "ian-20261210-japan-fsa-captive-regime",
 "clusterCount": 1,
 "score": 66,
 "verifyStatus": "pending",
 "sourceTier": "media",
 "sourceKey": "insuranceasianews",
 "contentKind": "news",
 "title": {
  "sc": "日本 FSA 拟设「轻监管」再保险自保制度　最低资本 1,000 万日元（约 6.2 万美元）[EN原文]",
  "tc": "日本 FSA 擬設「輕監管」再保險自保制度　最低資本 1,000 萬日元（約 6.2 萬美元）[EN原文]"
 },
 "summary": {
  "sc": "InsuranceAsia News 12 月 10 日报道，日本金融厅（FSA）公布再保险专属自保（captive）制度草案，采「轻监管」取向，最低资本要求定为 1,000 万日元（约 6.2 万美元）；据该媒体 12 月 12 日周报，相关法案拟于明年 1 月国会常会提交。原文正文需订阅，资本计量细则、可承保风险范围与税务处理均未公开。",
  "tc": "InsuranceAsia News 12 月 10 日報道，日本金融廳（FSA）公佈再保險專屬自保（captive）制度草案，採「輕監管」取向，最低資本要求定為 1,000 萬日元（約 6.2 萬美元）；據該媒體 12 月 12 日週報，相關法案擬於明年 1 月國會常會提交。原文正文需訂閱，資本計量細則、可承保風險範圍與稅務處理均未公開。"
 },
 "why": {
  "sc": "亚洲主要市场正把专属自保做成「制度产品」。香港这边数目仍在个位数，保监局行政总监张云正 11 月才说「很快到双位数」；日本若以 6 万美元级门槛开闸，中小企与家办系企业的自保需求会被邻近市场先接走。对做跨境架构的同事，这是把日本与香港门槛、税务与资本要求放在同一张表上比较的时点。",
  "tc": "亞洲主要市場正把專屬自保做成「制度產品」。香港這邊數目仍在個位數，保監局行政總監張雲正 11 月才說「很快到雙位數」；日本若以 6 萬美元級門檻開閘，中小企與家辦系企業的自保需求會被鄰近市場先接走。對做跨境架構的同事，這是把日本與香港門檻、稅務與資本要求放在同一張表上比較的時點。"
 },
 "actions": {
  "front": {
   "sc": "客户问「自己开保险公司划不划算」时，先区分自保与专属自保：前者多为大型企业，后者中小企业也可用，门槛看属地监管。",
   "tc": "客戶問「自己開保險公司划不划算」時，先區分自保與專屬自保：前者多為大型企業，後者中小企業也可用，門檻看屬地監管。"
  },
  "midback": {
   "sc": "把香港、新加坡、日本三地自保制度做成对照表（最低资本、税务、可承保风险），作为机构客户材料。",
   "tc": "把香港、新加坡、日本三地自保制度做成對照表（最低資本、稅務、可承保風險），作為機構客戶材料。"
  },
  "lead": {
   "sc": "跟进日本法案 1 月提交进度；若通过，评估是否需要与日本当地伙伴建立转介合作。",
   "tc": "跟進日本法案 1 月提交進度；若通過，評估是否需要與日本當地夥伴建立轉介合作。"
  },
  "cross": {
   "sc": "与家办客户谈「企业风险自留」时，用日本草案说明区域监管在放松门槛，香港若跟进则架构可留在本地。",
   "tc": "與家辦客戶談「企業風險自留」時，用日本草案說明區域監管在放鬆門檻，香港若跟進則架構可留在本地。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "InsuranceAsia News（2026-12-10，正文付费）[EN原文]", "tc": "InsuranceAsia News（2026-12-10，正文付費）[EN原文]", "lang": "en"},
 "boards": ["reg", "family"],
 "themes": ["captive", "regulation", "asia"],
 "tags": {
  "sc": ["日本", "金融厅", "专属自保", "captive", "最低资本"],
  "tc": ["日本", "金融廳", "專屬自保", "captive", "最低資本"]
 },
 "publishedAt": "2026-12-10",
 "originalUrl": "https://insuranceasianews.com/japans-fsa-draft-proposes-us62000-minimum-capital-for-reinsurance-captives/",
 "summaryShort": {
  "sc": "日本金融厅公布再保险专属自保制度草案，采轻监管、最低资本 1,000 万日元（约 6.2 万美元），法案拟明年 1 月提交国会。",
  "tc": "日本金融廳公佈再保險專屬自保制度草案，採輕監管、最低資本 1,000 萬日元（約 6.2 萬美元），法案擬明年 1 月提交國會。"
 }
})

# 4) 鼎睿瑞士分支获标普 A-
items.append({
 "id": "ian-20261210-peak-re-swiss-arm-sp-a-minus",
 "clusterCount": 1,
 "score": 68,
 "verifyStatus": "pending",
 "sourceTier": "media",
 "sourceKey": "insuranceasianews",
 "contentKind": "news",
 "title": {
  "sc": "鼎睿再保险瑞士分支获标普 A- 评级　全球扩张推进 [EN原文]",
  "tc": "鼎睿再保險瑞士分支獲標普 A- 評級　全球擴張推進 [EN原文]"
 },
 "summary": {
  "sc": "InsuranceAsia News 12 月 10 日报道，标普全球评级向鼎睿再保险（Peak Re）的瑞士分支 Peak Reinsurance AG 授予 A- 评级，背景是公司推进全球扩张。原文正文需订阅，评级展望、资本支持安排与业务组合细节未公开。鼎睿总部在香港，由复星国际发起设立，是本地培育的全球再保人之一。",
  "tc": "InsuranceAsia News 12 月 10 日報道，標普全球評級向鼎睿再保險（Peak Re）的瑞士分支 Peak Reinsurance AG 授予 A- 評級，背景是公司推進全球擴張。原文正文需訂閱，評級展望、資本支持安排與業務組合細節未公開。鼎睿總部在香港，由復星國際發起設立，是本地培育的全球再保人之一。"
 },
 "why": {
  "sc": "香港要做区域再保中心，不能只有外来分支，要有「总部在港、评级在身」的本土再保人。瑞士分支拿到 A- 意味着它在欧洲与跨境业务上可用同一张评级名片投标。对前线是间接指标：本地再保生态越厚，保司在承保容量与产品条款上的弹性越大。另需留意，鼎睿联合创办人 Eckart Roth 12 月初离世，管理层与战略延续性值得跟踪。",
  "tc": "香港要做區域再保中心，不能只有外來分支，要有「總部在港、評級在身」的本土再保人。瑞士分支拿到 A- 意味著它在歐洲與跨境業務上可用同一張評級名片投標。對前線是間接指標：本地再保生態越厚，保司在承保容量與產品條款上的彈性越大。另需留意，鼎睿聯合創辦人 Eckart Roth 12 月初離世，管理層與戰略延續性值得跟蹤。"
 },
 "actions": {
  "front": {
   "sc": "客户问「再保是谁」时，讲清再保人评级与地域分散，比讲公司规模更有说服力。",
   "tc": "客戶問「再保是誰」時，講清再保人評級與地域分散，比講公司規模更有說服力。"
  },
  "midback": {
   "sc": "在保司尽调表里加入「再保人评级与属地」一栏，尤其对分红与万用寿险的长期履约能力。",
   "tc": "在保司盡調表裡加入「再保人評級與屬地」一欄，尤其對分紅與萬用壽險的長期履約能力。"
  },
  "lead": {
   "sc": "跟踪鼎睿在港业务扩张与管理层变动，作为香港再保生态成熟度的观察点。",
   "tc": "跟蹤鼎睿在港業務擴張與管理層變動，作為香港再保生態成熟度的觀察點。"
  },
  "cross": {
   "sc": "与再保／精算同事同步：瑞士分支评级到位后，跨境分保结构可选路径增加。",
   "tc": "與再保／精算同事同步：瑞士分支評級到位後，跨境分保結構可選路徑增加。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 1},
 "source": {"sc": "InsuranceAsia News（2026-12-10，正文付费）[EN原文]", "tc": "InsuranceAsia News（2026-12-10，正文付費）[EN原文]", "lang": "en"},
 "boards": ["insurer", "market"],
 "themes": ["ratings", "reinsurance", "hong-kong"],
 "tags": {
  "sc": ["鼎睿再保险", "Peak Re", "标普", "评级", "香港再保"],
  "tc": ["鼎睿再保險", "Peak Re", "標普", "評級", "香港再保"]
 },
 "publishedAt": "2026-12-10",
 "originalUrl": "https://insuranceasianews.com/peak-res-swiss-arm-assigned-a-rating-by-sp-as-global-expansion-push-gains-momentum/",
 "summaryShort": {
  "sc": "标普向鼎睿再保险瑞士分支 Peak Reinsurance AG 授予 A- 评级，配合其全球扩张；鼎睿总部在香港，是本地培育的全球再保人。",
  "tc": "標普向鼎睿再保險瑞士分支 Peak Reinsurance AG 授予 A- 評級，配合其全球擴張；鼎睿總部在香港，是本地培育的全球再保人。"
 }
})

# 5) 晨星 DBRS：2027 年 1 月再保续保料再降至少 10%
items.append({
 "id": "artemis-20261210-morningstar-dbrs-2027-renewals",
 "clusterCount": 1,
 "score": 72,
 "verifyStatus": "verified",
 "sourceTier": "pro",
 "sourceKey": "artemis",
 "contentKind": "news",
 "title": {
  "sc": "晨星 DBRS：2027 年 1 月再保续保料再降至少 10%　守住附件点、把峰值风险交给第三方资本 [EN原文]",
  "tc": "晨星 DBRS：2027 年 1 月再保續保料再降至少 10%　守住附件點、把峰值風險交給第三方資本 [EN原文]"
 },
 "summary": {
  "sc": "评级机构 Morningstar DBRS 12 月 10 日的市场展望判断，2027 年考验再保人的盈利能力而非资本实力：2026 年首三季全球巨灾保险损失约 920 亿美元，为 2019 年以来同期最低；单一事件损失超 100 亿美元已连续六个季度未出现，次生灾害（欧美强对流）占损失逾半。在 2026 年 1 月与年中分别降价约 12% 与 20% 后，预计 2027 年 1 月续保再降至少 10%，回到 2022 年水平。全球再保资本 2026 上半年创 6,880 亿美元纪录，第三方资本升 9% 至 1,470 亿美元。",
  "tc": "評級機構 Morningstar DBRS 12 月 10 日的市場展望判斷，2027 年考驗再保人的盈利能力而非資本實力：2026 年首三季全球巨災保險損失約 920 億美元，為 2019 年以來同期最低；單一事件損失超 100 億美元已連續六個季度未出現，次生災害（歐美強對流）佔損失逾半。在 2026 年 1 月與年中分別降價約 12% 與 20% 後，預計 2027 年 1 月續保再降至少 10%，回到 2022 年水平。全球再保資本 2026 上半年創 6,880 億美元紀錄，第三方資本升 9% 至 1,470 億美元。"
 },
 "why": {
  "sc": "再保价格连续三年下行，短期对保司是成本利好，但也意味着条款在松动：低层与聚合保障的条件已自 2026 年年中起放宽。报告的建议是守住附件点、把峰值风险转给第三方资本。对产品端，巨灾与极端天气相关保障的定价与承保条件在 2027 年有松动空间；对风险端，条款松动期签下的保障，续保时必须重新核对，别把「今年保得到」当成「明年还在」。",
  "tc": "再保價格連續三年下行，短期對保司是成本利好，但也意味著條款在鬆動：低層與聚合保障的條件已自 2026 年年中起放寬。報告的建議是守住附件點、把峰值風險轉給第三方資本。對產品端，巨災與極端天氣相關保障的定價與承保條件在 2027 年有鬆動空間；對風險端，條款鬆動期簽下的保障，續保時必須重新核對，別把「今年保得到」當成「明年還在」。"
 },
 "actions": {
  "front": {
   "sc": "企业客户续保前，把去年条款与今年报价逐项对照（附件点、聚合限额、除外责任），降价不等于保障一样。",
   "tc": "企業客戶續保前，把去年條款與今年報價逐項對照（附件點、聚合限額、除外責任），降價不等於保障一樣。"
  },
  "midback": {
   "sc": "把再保价格与条款变化纳入年度产品审视，特别是财产与工程类附加保障的可承保范围。",
   "tc": "把再保價格與條款變化納入年度產品審視，特別是財產與工程類附加保障的可承保範圍。"
  },
  "lead": {
   "sc": "关注 2027 年 1 月 1 日续保结果，判断 2027 年产品定价与佣金结构是否需要调整。",
   "tc": "關注 2027 年 1 月 1 日續保結果，判斷 2027 年產品定價與佣金結構是否需要調整。"
  },
  "cross": {
   "sc": "与家办客户谈气候风险敞口时，用「再保条款在松动」提醒他们复核资产与企业的保障缺口。",
   "tc": "與家辦客戶談氣候風險敞口時，用「再保條款在鬆動」提醒他們覆核資產與企業的保障缺口。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "Artemis 引 Morningstar DBRS 报告（2026-12-10）[EN原文]", "tc": "Artemis 引 Morningstar DBRS 報告（2026-12-10）[EN原文]", "lang": "en"},
 "boards": ["market", "insurer"],
 "themes": ["reinsurance", "pricing", "capital"],
 "tags": {
  "sc": ["再保险", "续保", "晨星DBRS", "第三方资本", "巨灾损失"],
  "tc": ["再保險", "續保", "晨星DBRS", "第三方資本", "巨災損失"]
 },
 "publishedAt": "2026-12-10",
 "originalUrl": "https://www.artemis.bm/news/attachment-discipline-third-party-capital-key-to-protecting-2027-reinsurer-profits-morningstar-dbrs/",
 "summaryShort": {
  "sc": "晨星 DBRS 预期 2027 年 1 月再保续保再降至少 10%、回到 2022 年水平；建议守住附件点、把峰值风险交给第三方资本，条款松动需留意。",
  "tc": "晨星 DBRS 預期 2027 年 1 月再保續保再降至少 10%、回到 2022 年水平；建議守住附件點、把峰值風險交給第三方資本，條款鬆動需留意。"
 }
})

# 6) Hiscox 历来最大巨灾债券 Ocelot Re 2027-1
items.append({
 "id": "artemis-20261211-hiscox-ocelot-re-425m",
 "clusterCount": 1,
 "score": 62,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "artemis",
 "contentKind": "news",
 "title": {
  "sc": "Hiscox 拟发 4.25 亿美元 Ocelot Re 2027-1　历来最大巨灾债券、四档覆盖峰值风险临时再保 [EN原文]",
  "tc": "Hiscox 擬發 4.25 億美元 Ocelot Re 2027-1　歷來最大巨災債券、四檔覆蓋峰值風險臨時再保 [EN原文]"
 },
 "summary": {
  "sc": "Artemis 12 月 11 日报道，Hiscox 重回巨灾债券市场，目标 4.25 亿美元，经百慕大特殊目的保险人 Ocelot Re Ltd.（2027-1）发行，覆盖美国与加拿大命名风暴及地震的临时再保（retrocession），为该公司历来规模最大、结构最宽的一笔。四档票据分别提供年度聚合、单次事件、第三及后续事件保障，期限四年至 2030 年底，采用加权 PCS 行业损失指数触发，覆盖百慕大承保实体与劳合社 33、6104 组合。2023-1 的 1.25 亿美元保障今年底到期，本笔属替换加扩容。",
  "tc": "Artemis 12 月 11 日報道，Hiscox 重回巨災債券市場，目標 4.25 億美元，經百慕大特殊目的保險人 Ocelot Re Ltd.（2027-1）發行，覆蓋美國與加拿大命名風暴及地震的臨時再保（retrocession），為該公司歷來規模最大、結構最寬的一筆。四檔票據分別提供年度聚合、單次事件、第三及後續事件保障，期限四年至 2030 年底，採用加權 PCS 行業損失指數觸發，覆蓋百慕大承保實體與勞合社 33、6104 組合。2023-1 的 1.25 億美元保障今年底到期，本筆屬替換加擴容。"
 },
 "why": {
  "sc": "指数触发、多档结构、四年期，这是巨灾债券从「巨灾基金专属」变成主流再保采购工具的写法。香港 2021 年起有 ILS 制度、10 月首宗侧挂车上线、资助计划延至 2028；理解这类交易的结构与定价逻辑，才谈得上判断香港能不能做区域 ILS 发行中心，而不是停留在「欢迎来发债」。",
  "tc": "指數觸發、多檔結構、四年期，這是巨災債券從「巨災基金專屬」變成主流再保採購工具的寫法。香港 2021 年起有 ILS 制度、10 月首宗側掛車上線、資助計劃延至 2028；理解這類交易的結構與定價邏輯，才談得上判斷香港能不能做區域 ILS 發行中心，而不是停留在「歡迎來發債」。"
 },
 "actions": {
  "front": {
   "sc": "客户问「巨灾债和保险有什么关系」时，用一句话解释：保司把地震台风风险打包卖给资本市场，换回承保容量。",
   "tc": "客戶問「巨災債和保險有什麼關係」時，用一句話解釋：保司把地震颱風風險打包賣給資本市場，換回承保容量。"
  },
  "midback": {
   "sc": "把 ILS 交易结构（指数触发 vs  indemnity、SPI 注册地、期限）整理成一页说明，用于机构客户沟通。",
   "tc": "把 ILS 交易結構（指數觸發 vs indemnity、SPI 註冊地、期限）整理成一頁說明，用於機構客戶溝通。"
  },
  "lead": {
   "sc": "跟踪香港 ILS 资助计划与 PCC 咨询进展，判断本地发行窗口何时打开。",
   "tc": "跟蹤香港 ILS 資助計劃與 PCC 諮詢進展，判斷本地發行窗口何時打開。"
  },
  "cross": {
   "sc": "与资本市场同事同步：亚洲巨灾风险（台风、地震）是 ILS 的天然标的，可留意区域发行人的意向。",
   "tc": "與資本市場同事同步：亞洲巨災風險（颱風、地震）是 ILS 的天然標的，可留意區域發行人的意向。"
  }
 },
 "rolesImpact": {"front": 0, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "Artemis（ILS 专业媒体，2026-12-11）[EN原文]", "tc": "Artemis（ILS 專業媒體，2026-12-11）[EN原文]", "lang": "en"},
 "boards": ["market"],
 "themes": ["cat", "ils", "reinsurance"],
 "tags": {
  "sc": ["Hiscox", "巨灾债券", "Ocelot Re", "临时再保", "ILS"],
  "tc": ["Hiscox", "巨災債券", "Ocelot Re", "臨時再保", "ILS"]
 },
 "publishedAt": "2026-12-11",
 "originalUrl": "https://www.artemis.bm/news/hiscox-targets-its-largest-cat-bond-sponsorship-yet-with-425m-ocelot-re-2027-1/",
 "summaryShort": {
  "sc": "Hiscox 拟经百慕大 Ocelot Re 发行 4.25 亿美元巨灾债券，四档覆盖美加风暴地震临时再保，期限四年，为其历来最大一笔。",
  "tc": "Hiscox 擬經百慕大 Ocelot Re 發行 4.25 億美元巨災債券，四檔覆蓋美加風暴地震臨時再保，期限四年，為其歷來最大一筆。"
 }
})

# 7) 台湾五大寿险 Q3 综合损益大幅回落
items.append({
 "id": "iaasia-20261211-taiwan-life-q3-comprehensive-income",
 "clusterCount": 1,
 "score": 60,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "insuranceasia",
 "contentKind": "news",
 "title": {
  "sc": "台湾五大寿险 Q3 综合损益大幅回落　债券评价损失、权益未实现利益缩水 [EN原文]",
  "tc": "台灣五大壽險 Q3 綜合損益大幅回落　債券評價損失、權益未實現利益縮水 [EN原文]"
 },
 "summary": {
  "sc": "InsuranceAsia 引 CreditSights 报告《TW Lifers 3Q26》称，国泰、富邦、南山、新光、台湾人寿五家第三季综合损益按季大幅下滑：权益投资收益回归常态，美国利率上行带来债券评价损失并实现投资亏损。高毛利传统寿险销售减少，拖累新业务 CSM 增长，但 CSM 释放大致稳定。净值比继续改善；FVOCI 项下权益未实现利益在 10 至 11 月股市回调后明显缩水，公司称 11 月底仍为正数。CreditSights 预期 2027 年再投资收益上升可支撑经常性收益，但美台利差扩大会推高避险成本。",
  "tc": "InsuranceAsia 引 CreditSights 報告《TW Lifers 3Q26》稱，國泰、富邦、南山、新光、台灣人壽五家第三季綜合損益按季大幅下滑：權益投資收益回歸常態，美國利率上行帶來債券評價損失並實現投資虧損。高毛利傳統壽險銷售減少，拖累新業務 CSM 增長，但 CSM 釋放大致穩定。淨值比繼續改善；FVOCI 項下權益未實現利益在 10 至 11 月股市回調後明顯縮水，公司稱 11 月底仍為正數。CreditSights 預期 2027 年再投資收益上升可支撐經常性收益，但美台利差擴大會推高避險成本。"
 },
 "why": {
  "sc": "台湾寿险是「高保证、长久期、重仓海外债」的典型，它的 Q3 报表就是香港分红险在利率上行期的压力测试预演：负债对本地利率敏感，资产对美息敏感。对 IFA 的用处是给客户一个不点名的旁证——保证与分红不是无限承诺，演示利率背后是资产端实打实的评价损益；也提醒团队，谈非保证利益时先讲资产端发生了什么。",
  "tc": "台灣壽險是「高保證、長久期、重倉海外債」的典型，它的 Q3 報表就是香港分紅險在利率上行期的壓力測試預演：負債對本地利率敏感，資產對美息敏感。對 IFA 的用處是給客戶一個不點名的旁證——保證與分紅不是無限承諾，演示利率背後是資產端實打實的評價損益；也提醒團隊，談非保證利益時先講資產端發生了什麼。"
 },
 "actions": {
  "front": {
   "sc": "客户质疑「分红为什么没达到演示」时，用资产端利率与股市波动的因果讲，不要用「公司会努力」搪塞。",
   "tc": "客戶質疑「分紅為什麼沒達到演示」時，用資產端利率與股市波動的因果講，不要用「公司會努力」搪塞。"
  },
  "midback": {
   "sc": "把区域寿险同业（台湾、韩国、日本）的季度损益与净值比列入月度市场简报，作为分红沟通的背景材料。",
   "tc": "把區域壽險同業（台灣、韓國、日本）的季度損益與淨值比列入月度市場簡報，作為分紅溝通的背景材料。"
  },
  "lead": {
   "sc": "留意 2027 年美台／美港利差与避险成本变化，作为评估分红险与万用寿险吸引力的外部指标。",
   "tc": "留意 2027 年美台／美港利差與避險成本變化，作為評估分紅險與萬用壽險吸引力的外部指標。"
  },
  "cross": {
   "sc": "与产品部同步：区域同业若因资本压力调整保证结构，香港同类产品的「保证水平」会成为比较焦点。",
   "tc": "與產品部同步：區域同業若因資本壓力調整保證結構，香港同類產品的「保證水平」會成為比較焦點。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 1},
 "source": {"sc": "InsuranceAsia（引 CreditSights，2026-12-10）[EN原文]", "tc": "InsuranceAsia（引 CreditSights，2026-12-10）[EN原文]", "lang": "en"},
 "boards": ["market", "insurer"],
 "themes": ["earnings", "rates", "asia"],
 "tags": {
  "sc": ["台湾寿险", "综合损益", "债券评价", "CSM", "利率风险"],
  "tc": ["台灣壽險", "綜合損益", "債券評價", "CSM", "利率風險"]
 },
 "publishedAt": "2026-12-11T06:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/taiwans-five-major-life-insurers-suffer-comprehensive-income-slump",
 "summaryShort": {
  "sc": "台湾五大寿险 Q3 综合损益按季大幅回落，美国利率上行带来债券评价损失；净值比改善但权益未实现利益缩水，2027 年避险成本或上升。",
  "tc": "台灣五大壽險 Q3 綜合損益按季大幅回落，美國利率上行帶來債券評價損失；淨值比改善但權益未實現利益縮水，2027 年避險成本或上升。"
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
doc['meta']['windowNote'] = {'sc': f'本库{len(doc["items"])}条。', 'tc': f'本庫{len(doc["items"])}條。'}
path.write_text(json.dumps(doc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print(f'inserted {len(new)} → total {len(doc["items"])}')

# last-check 回写
lc_path = DATA / 'last-check.json'
lc = json.loads(lc_path.read_text(encoding='utf-8'))
lc['lastCheck'] = NOW
for k, v in lc['sources'].items():
    v['last'] = NOW
ia_note = ('2026-12-12 18:08 DS-fetch 新闻稿列表：最新仍为 9/12 年报，本窗口无新稿；'
           '通函/指引 ia-doc-watch 74 条无新增（11/12 GL36 已于 09:30 入库）')
for k in ('ia_press', 'ia_circular', 'ia'):
    if k in lc['sources']:
        lc['sources'][k]['note'] = ia_note
        lc['sources'][k]['health'] = 'ok'
lc['sources']['hkma']['note'] = '2026-12-12 18:08 列表页：10/12 基本利率上调至 4.5%（已入库）；11/12 FPS x UnionPay 支付类，与保险无关未录'
lc['sources']['aia']['note'] = '2026-12-12 18:08 新闻稿页最新仍为 11/21 全方位医疗伙伴，无新稿'
lc['sources']['manulife']['note'] = '2026-12-12 18:08 新闻室连上（不再 403），最新仍为 11/16 后偿债券，无保险新稿'
lc['sources']['prudential']['note'] = '2026-12-12 18:08 新闻室：12/10 数码港粤语语音 AI 挑战赛得奖名单（已入库）'
lc['sources']['axa']['note'] = '2026-12-12 18:08 新闻室最新为 12/07 基层及预防性医疗网络，已在库；InsuranceAsia 10/12 英文版同事件未重复'
lc['sources']['sunlife']['note'] = '2026-12-12 18:08 新闻室：12/10 135 周年庆典属企业宣传未录；12/07 高层任命已在库；11/30 资讯安全事件已于 12-02 入库'
lc['sources']['insuranceasia']['note'] = '2026-12-12 18:08 RSS：入库台湾五大寿险 Q3；AXA 医疗网络同 12/07 已入库事件、FWD Private 同 12/08 已入库、保监年报细读稿同 12/09 年报，均未重复'
lc['sources']['insuranceasianews']['note'] = '2026-12-12 18:08 WP-API：入库日本自保制度草案、鼎睿瑞士分支 A-（付费正文，标 pending）；人事周报各条已在库，未重复'
lc['sources']['artemis']['note'] = '2026-12-12 18:08 RSS：入库晨星 DBRS 2027 续保展望、Hiscox 4.25 亿美元 Ocelot Re；其余同日巨灾债券（TD/Pelagos/Lancashire/AmFam）未逐条录'
lc['sources']['scmp']['note'] = '2026-12-12 18:08 RSS：NY 市长加税集会／港附带权益稿与 12-09 已入库立法会法案同事件，未重复'
lc['sources']['insurancebusinessmag']['note'] = '2026-12-12 18:08 未取新稿（本轮以 InsuranceAsia/IAN RSS 覆盖）；无待补条目'
lc['sources']['hkfi']['note'] = '2026-12-12 18:08 /en/media-centre/press-release 仍 404，站点改版待修 URL'
lc['sources']['govhk_press']['note'] = '2026-12-12 18:08 info.gov.hk RSS：12/11-12/12 公报无保险／家办相关'
lc['sources']['fstb']['note'] = '2026-12-12 18:08 由 govhk RSS 代检，无保险／家办新稿'
lc_path.write_text(json.dumps(lc, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
print('last-check updated', NOW)
