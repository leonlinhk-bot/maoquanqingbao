# -*- coding: utf-8 -*-
"""Insert 2026-12-01 21:08 collected items into data/live-items.json (front insert, sorted position)."""
import json
from datetime import datetime

PATH = 'data/live-items.json'
now = '2026-12-01T21:15:00+08:00'

items = [
 {
  "id": "sunlife-hk-legacy-gap-survey-20261201",
  "clusterCount": 1,
  "score": 72,
  "verifyStatus": "verified",
  "sourceTier": "media",
  "sourceKey": "insuranceasia",
  "contentKind": "news",
  "title": {
    "sc": "永明调查：85% 港人有意传承、仅 10% 已与继承人谈妥　缺口在「准备度」不在意愿",
    "tc": "永明調查：85% 港人有意傳承、僅 10% 已與繼承人談妥　缺口在「準備度」不在意願"
  },
  "summary": {
    "sc": "永明亚洲调查显示，85% 受访港人有意把财富传给下一代，但仅 10% 已完成传承计划并与继承人讨论；45% 只做了一半，完全无计划的由 2025 年 49% 降至 29%。家族企业中 88% 称下一代愿意接手，仅 33% 完成接任安排。透过理财顾问谈传承的升至 39%（2025 年 11%），高净值受访者 63% 曾寻专业意见。",
    "tc": "永明亞洲調查顯示，85% 受訪港人有意把財富傳給下一代，但僅 10% 已完成傳承計劃並與繼承人討論；45% 只做了一半，完全無計劃的由 2025 年 49% 降至 29%。家族企業中 88% 稱下一代願意接手，僅 33% 完成接任安排。透過理財顧問談傳承的升至 39%（2025 年 11%），高淨值受訪者 63% 曾尋專業意見。"
  },
  "summaryShort": {
    "sc": "85% 受访港人有意传承，仅 10% 已与继承人谈妥；45% 做了一半，无计划者由 49% 降至 29%。家族企业 88% 愿接、仅 33% 谈妥。",
    "tc": "85% 受訪港人有意傳承，僅 10% 已與繼承人談妥；45% 做了一半，無計劃者由 49% 降至 29%。家族企業 88% 願接、僅 33% 談妥。"
  },
  "why": {
    "sc": "「想传」和「传得成」是两件事：85% 有意、10% 谈妥，中间那 75 个百分点就是生意。真正的杠杆不在产品，而在把继承人拉进对话——顾问参与率一年从 11% 跳到 39%，说明客户自己要人陪，这正是 IFA 的位置，而不是等客户拿着定好的保单来问价。",
    "tc": "「想傳」和「傳得成」是兩件事：85% 有意、10% 談妥，中間那 75 個百分點就是生意。真正的槓桿不在產品，而在把繼承人拉進對話——顧問參與率一年從 11% 跳到 39%，說明客戶自己要人陪，這正是 IFA 的位置，而不是等客戶拿著定好的保單來問價。"
  },
  "actions": {
    "front": {
      "sc": "见 50+ 客户先问一句：你和子女谈过「谁接、接什么、什么时候接」吗？没谈过的，先做对话、不做方案。",
      "tc": "見 50+ 客戶先問一句：你和子女談過「誰接、接什麼、什麼時候接」嗎？沒談過的，先做對話、不做方案。"
    },
    "midback": {
      "sc": "把「传承准备度」做成三档清单（无计划 / 半计划 / 已谈妥），跟进节奏按档走，别用统一话术。",
      "tc": "把「傳承準備度」做成三檔清單（無計劃 / 半計劃 / 已談妥），跟進節奏按檔走，別用統一話術。"
    },
    "lead": {
      "sc": "团队培训用「88% 愿意接、33% 谈妥」这组数字，讲清家企传承的断点在哪一环。",
      "tc": "團隊培訓用「88% 願意接、33% 談妥」這組數字，講清家企傳承的斷點在哪一環。"
    },
    "cross": {
      "sc": "与家办、税务顾问交叉转介：客户缺的往往是法律与税务那一段，保险只解其中一块。",
      "tc": "與家辦、稅務顧問交叉轉介：客戶缺的往往是法律與稅務那一段，保險只解其中一塊。"
    }
  },
  "rolesImpact": {"front": 3, "midback": 1, "lead": 2, "cross": 2},
  "source": {"sc": "Insurance Asia（引永明亚洲调查）", "tc": "Insurance Asia（引永明亞洲調查）", "lang": "en"},
  "boards": ["family", "product"],
  "themes": ["wealth-transfer", "succession", "hni"],
  "tags": {
    "sc": ["永明", "传承", "家族企业", "家办", "高净值"],
    "tc": ["永明", "傳承", "家族企業", "家辦", "高淨值"]
  },
  "publishedAt": "2026-12-01T11:30:00+08:00",
  "originalUrl": "https://insuranceasia.com/insurance/expert-opinion/how-can-hong-kong-insurers-turn-wealth-transfers-growth"
 },
 {
  "id": "aon-asia-data-centre-facility-20261201",
  "clusterCount": 1,
  "score": 74,
  "verifyStatus": "pending",
  "sourceTier": "pro",
  "sourceKey": "insuranceasianews",
  "contentKind": "news",
  "title": {
    "sc": "怡安推亚洲数据中心专属承保安排　预先锁定最高 10 亿美元容量、由建造期接至营运首年",
    "tc": "怡安推亞洲數據中心專屬承保安排　預先鎖定最高 10 億美元容量、由建造期接至營運首年"
  },
  "summary": {
    "sc": "怡安（Aon）推出面向亚洲的数据中心保险安排，预先锁定最高 10 亿美元承保容量（仍须经核保与保司接受）。方案以建造期为主：承保建筑工程一切险与延迟启用损失，并在移交后延伸至首年营运的财产损失、营业中断与第三者责任。",
    "tc": "怡安（Aon）推出面向亞洲的數據中心保險安排，預先鎖定最高 10 億美元承保容量（仍須經核保與保司接受）。方案以建造期為主：承保建築工程一切險與延遲啟用損失，並在移交後延伸至首年營運的財產損失、營業中斷與第三者責任。"
  },
  "summaryShort": {
    "sc": "怡安推出亚洲数据中心承保安排，预锁最高 10 亿美元容量，覆盖建造期工程险与延迟启用，移交后延伸至首年营运财产、营业中断与第三者责任。",
    "tc": "怡安推出亞洲數據中心承保安排，預鎖最高 10 億美元容量，覆蓋建造期工程險與延遲啟用，移交後延伸至首年營運財產、營業中斷與第三者責任。"
  },
  "why": {
    "sc": "数据中心是这两年亚洲最集中的资本支出赛道，但保单一直被拆成工程险、财产险、营业中断三段，客户最怕「移交那一刻没人管」。这个安排把建造期到营运首年接起来，对做企业险的经纪是现成的话术与比较基准；对只做个人险的同事，也是讲清「企业风险不是一张保单能盖」的好例子。",
    "tc": "數據中心是這兩年亞洲最集中的資本支出賽道，但保單一直被拆成工程險、財產險、營業中斷三段，客戶最怕「移交那一刻沒人管」。這個安排把建造期到營運首年接起來，對做企業險的經紀是現成的話術與比較基準；對只做個人險的同事，也是講清「企業風險不是一張保單能蓋」的好例子。"
  },
  "actions": {
    "front": {
      "sc": "企业客户有机房或数据中心扩建的，问一句：延迟启用这段时间的损失，你现在的保单赔不赔？",
      "tc": "企業客戶有機房或數據中心擴建的，問一句：延遲啟用這段時間的損失，你現在的保單賠不賠？"
    },
    "midback": {
      "sc": "把「建造期—移交—营运首年」三段责任画成一张时间轴，缺口一眼可见。",
      "tc": "把「建造期—移交—營運首年」三段責任畫成一張時間軸，缺口一眼可見。"
    },
    "lead": {
      "sc": "培训案例：为什么大型项目要用「一揽子设施（facility）」而不是逐张保单拼。",
      "tc": "培訓案例：為什麼大型項目要用「一攬子設施（facility）」而不是逐張保單拼。"
    },
    "cross": {
      "sc": "与工程险、财产险团队对齐口径，避免同一客户被不同经纪给出互相矛盾的方案。",
      "tc": "與工程險、財產險團隊對齊口徑，避免同一客戶被不同經紀給出互相矛盾的方案。"
    }
  },
  "rolesImpact": {"front": 1, "midback": 3, "lead": 2, "cross": 2},
  "source": {"sc": "InsuranceAsia News（引怡安）", "tc": "InsuranceAsia News（引怡安）", "lang": "en"},
  "boards": ["product", "market"],
  "themes": ["data-centre", "commercial", "capacity"],
  "tags": {
    "sc": ["怡安", "数据中心", "建筑工程一切险", "延迟启用", "承保容量"],
    "tc": ["怡安", "數據中心", "建築工程一切險", "延遲啟用", "承保容量"]
  },
  "publishedAt": "2026-12-01T10:53:00+08:00",
  "originalUrl": "https://insuranceasianews.com/aon-launches-asia-data-centre-facility-with-up-to-us1bn-of-pre-agreed-capacity/"
 },
 {
  "id": "axaxl-asia-cyber-ai-frequency-20261201",
  "clusterCount": 1,
  "score": 78,
  "verifyStatus": "pending",
  "sourceTier": "pro",
  "sourceKey": "insuranceasianews",
  "contentKind": "news",
  "title": {
    "sc": "安盛 XL：亚洲网络险未来 6 至 12 个月或现「纠偏」　代理式 AI 推高攻击频率、严重度仍滞后",
    "tc": "安盛 XL：亞洲網絡險未來 6 至 12 個月或現「糾偏」　代理式 AI 推高攻擊頻率、嚴重度仍滯後"
  },
  "summary": {
    "sc": "安盛 XL 亚洲及中东网络险主管 Sam Bye 在 InsuranceAsia News 播客表示，代理式 AI（agentic AI）、供应商集中度与非勒索型破坏攻击正形成新一波网络风险。若事故严重度开始追上近期激增的攻击频率，亚洲网络险市场未来 6 至 12 个月可能出现「纠偏」与竞争格局变化。",
    "tc": "安盛 XL 亞洲及中東網絡險主管 Sam Bye 在 InsuranceAsia News 播客表示，代理式 AI（agentic AI）、供應商集中度與非勒索型破壞攻擊正形成新一波網絡風險。若事故嚴重度開始追上近期激增的攻擊頻率，亞洲網絡險市場未來 6 至 12 個月可能出現「糾偏」與競爭格局變化。"
  },
  "summaryShort": {
    "sc": "安盛 XL 亚洲网络险主管 Sam Bye：代理式 AI、供应商集中度与非勒索破坏攻击形成新风险；若严重度追上攻击频率，未来 6 至 12 个月市场或现纠偏。",
    "tc": "安盛 XL 亞洲網絡險主管 Sam Bye：代理式 AI、供應商集中度與非勒索破壞攻擊形成新風險；若嚴重度追上攻擊頻率，未來 6 至 12 個月市場或現糾偏。"
  },
  "why": {
    "sc": "「频率涨了、严重度还没涨」是网络险最典型的定价错觉：保费按过去的损失定，风险按未来的攻击方式走。这句话对前线很实用——客户觉得「我们没出过事」时，正好用「频率已变、严重度滞后」解释为什么承保条件在收紧、为什么现在买而不是等等看。",
    "tc": "「頻率漲了、嚴重度還沒漲」是網絡險最典型的定價錯覺：保費按過去的損失定，風險按未來的攻擊方式走。這句話對前線很實用——客戶覺得「我們沒出過事」時，正好用「頻率已變、嚴重度滯後」解釋為什麼承保條件在收緊、為什麼現在買而不是等等看。"
  },
  "actions": {
    "front": {
      "sc": "客户说「我们没被黑过」时，用「频率已升、严重度滞后」解释网络险为何要提前买。",
      "tc": "客戶說「我們沒被黑過」時，用「頻率已升、嚴重度滯後」解釋網絡險為何要提前買。"
    },
    "midback": {
      "sc": "续保前重做一次风险问卷：供应商集中度、AI 工具使用、备份与响应演练，这三项最影响核保。",
      "tc": "續保前重做一次風險問卷：供應商集中度、AI 工具使用、備份與響應演練，這三項最影響核保。"
    },
    "lead": {
      "sc": "培训补一节「代理式 AI」：能自己调用工具、连续执行任务的 AI，攻击面与传统钓鱼完全不同。",
      "tc": "培訓補一節「代理式 AI」：能自己調用工具、連續執行任務的 AI，攻擊面與傳統釣魚完全不同。"
    },
    "cross": {
      "sc": "提醒科技与外包客户：供应商集中度是共同风险，单家合规不等于整条链条安全。",
      "tc": "提醒科技與外包客戶：供應商集中度是共同風險，單家合規不等於整條鏈條安全。"
    }
  },
  "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 2},
  "source": {"sc": "InsuranceAsia News（播客，引安盛 XL）", "tc": "InsuranceAsia News（播客，引安盛 XL）", "lang": "en"},
  "boards": ["tech", "market"],
  "themes": ["cyber", "ai", "asia"],
  "tags": {
    "sc": ["安盛XL", "网络险", "代理式AI", "承保周期", "亚洲"],
    "tc": ["安盛XL", "網絡險", "代理式AI", "承保週期", "亞洲"]
  },
  "publishedAt": "2026-12-01T07:30:00+08:00",
  "originalUrl": "https://insuranceasianews.com/asia-cyber-frequency-surges-on-ai-experiments-though-severity-lags-axa-xls-sam-bye/"
 },
 {
  "id": "swissre-sigma-outlook-2027-2028-20261201",
  "clusterCount": 1,
  "score": 74,
  "verifyStatus": "verified",
  "sourceTier": "media",
  "sourceKey": "insuranceasia",
  "contentKind": "stats",
  "title": {
    "sc": "瑞再 sigma：2027 年非寿险保费实增仅 1%、ROE 由 12.7% 回落至 10.3%　价格战开始吃掉承保利润",
    "tc": "瑞再 sigma：2027 年非壽險保費實增僅 1%、ROE 由 12.7% 回落至 10.3%　價格戰開始吃掉承保利潤"
  },
  "summary": {
    "sc": "瑞再研究院《Searching for Resilience》展望：全球非寿险保费 2027 年实质增长 1%（2026 年估 0.5%），2028 年升至 2%；非寿险 ROE 由 2026 年 12.7% 降至 2027 年 10.3%，中期趋近约 7.3% 的资本成本。承保利润转弱，靠投资收益支撑。2019 年底以来美国建造成本升 43%、德国 54%，推高赔款。寿险 2027–28 年均实质增长 2.1%。",
    "tc": "瑞再研究院《Searching for Resilience》展望：全球非壽險保費 2027 年實質增長 1%（2026 年估 0.5%），2028 年升至 2%；非壽險 ROE 由 2026 年 12.7% 降至 2027 年 10.3%，中期趨近約 7.3% 的資本成本。承保利潤轉弱，靠投資收益支撐。2019 年底以來美國建造成本升 43%、德國 54%，推高賠款。壽險 2027–28 年均實質增長 2.1%。"
  },
  "summaryShort": {
    "sc": "瑞再 sigma：非寿险保费 2027 实增 1%、2028 升 2%；ROE 由 12.7% 降至 10.3%，中期趋近 7.3% 资本成本。寿险 2027–28 年均实增 2.1%。",
    "tc": "瑞再 sigma：非壽險保費 2027 實增 1%、2028 升 2%；ROE 由 12.7% 降至 10.3%，中期趨近 7.3% 資本成本。壽險 2027–28 年均實增 2.1%。"
  },
  "why": {
    "sc": "过去两年「涨价 + 高利率」同时撑住了承保利润，这份展望说两边都在退潮：2027 年 ROE 掉 2.4 个百分点，只剩投资收益补。对经纪的实用含义是——现在客户谈价容易，但保司在挑风险、把容量留给「数据讲得清」的客户；一旦投资收益回调，承保纪律会一次性收紧回来。",
    "tc": "過去兩年「漲價 + 高利率」同時撐住了承保利潤，這份展望說兩邊都在退潮：2027 年 ROE 掉 2.4 個百分點，只剩投資收益補。對經紀的實用含義是——現在客戶談價容易，但保司在挑風險、把容量留給「數據講得清」的客戶；一旦投資收益回調，承保紀律會一次性收緊回來。"
  },
  "actions": {
    "front": {
      "sc": "续保前用「价格下行期」跟客户讲：现在是谈条款、加保额的窗口，不是等更便宜。",
      "tc": "續保前用「價格下行期」跟客戶講：現在是談條款、加保額的窗口，不是等更便宜。"
    },
    "midback": {
      "sc": "把客户的风险数据整理成「可核保」的语言，价格宽松期正是争取更好条款的时机。",
      "tc": "把客戶的風險數據整理成「可核保」的語言，價格寬鬆期正是爭取更好條款的時機。"
    },
    "lead": {
      "sc": "培训讲清 ROE 与资本成本：保司不是慈善，利润薄了只会从条款和核保补回来。",
      "tc": "培訓講清 ROE 與資本成本：保司不是慈善，利潤薄了只會從條款和核保補回來。"
    },
    "cross": {
      "sc": "对工程与财产险客户提示：美国建造成本 +43%、德国 +54%，会传导到保额与共保条件。",
      "tc": "對工程與財產險客戶提示：美國建造成本 +43%、德國 +54%，會傳導到保額與共保條件。"
    }
  },
  "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 1},
  "source": {"sc": "Insurance Asia（引瑞再研究院 sigma）", "tc": "Insurance Asia（引瑞再研究院 sigma）", "lang": "en"},
  "boards": ["market"],
  "themes": ["pricing", "outlook", "reinsurance"],
  "tags": {
    "sc": ["瑞再", "sigma", "非寿险", "ROE", "定价"],
    "tc": ["瑞再", "sigma", "非壽險", "ROE", "定價"]
  },
  "publishedAt": "2026-12-01T05:15:00+08:00",
  "originalUrl": "https://insuranceasia.com/insurance/news/non-life-insurance-profitability-weaken-pricing-falls-swiss-re"
 },
 {
  "id": "munichre-apac-typhoon-losses-20261130",
  "clusterCount": 1,
  "score": 76,
  "verifyStatus": "pending",
  "sourceTier": "pro",
  "sourceKey": "insuranceasianews",
  "contentKind": "stats",
  "title": {
    "sc": "慕再：2026 年亚太占全球热带气旋损失近 70%　台风「海豚」损失逾 48 亿美元、仅五分之一有保险",
    "tc": "慕再：2026 年亞太佔全球熱帶氣旋損失近 70%　颱風「海豚」損失逾 48 億美元、僅五分之一有保險"
  },
  "summary": {
    "sc": "慕尼黑再保险报告指出，2026 年亚太区占全球热带气旋损失近 70%；台风「海豚」造成逾 48 亿美元损失，其中仅五分之一已投保，是北半球 2026 年损失最高的热带气旋。报告把亚太的高暴露与低投保率并列，指向区内巨灾保障缺口的规模。",
    "tc": "慕尼黑再保險報告指出，2026 年亞太區佔全球熱帶氣旋損失近 70%；颱風「海豚」造成逾 48 億美元損失，其中僅五分之一已投保，是北半球 2026 年損失最高的熱帶氣旋。報告把亞太的高暴露與低投保率並列，指向區內巨災保障缺口的規模。"
  },
  "summaryShort": {
    "sc": "慕再：2026 年亚太占全球热带气旋损失近 70%；台风「海豚」损失逾 48 亿美元，仅五分之一有保险，为北半球最贵风灾。",
    "tc": "慕再：2026 年亞太佔全球熱帶氣旋損失近 70%；颱風「海豚」損失逾 48 億美元，僅五分之一有保險，為北半球最貴風災。"
  },
  "why": {
    "sc": "保障缺口不是抽象概念：48 亿美元损失只有五分之一有保险，剩下约 38 亿多是自留的。这类数字最适合拿来讲巨灾与参数型保障的必要性——但也提醒一句，客户常以为「买了财产险就够」，实际决定赔多少的是巨灾条款、免赔额与次限额。",
    "tc": "保障缺口不是抽象概念：48 億美元損失只有五分之一有保險，剩下約 38 億多是自留的。這類數字最適合拿來講巨災與參數型保障的必要性——但也提醒一句，客戶常以為「買了財產險就夠」，實際決定賠多少的是巨災條款、免賠額與次限額。"
  },
  "actions": {
    "front": {
      "sc": "跟企业客户复盘时用「五分之一」这个比例：不是问「有没有保险」，是问「赔得到多少」。",
      "tc": "跟企業客戶復盤時用「五分之一」這個比例：不是問「有沒有保險」，是問「賠得到多少」。"
    },
    "midback": {
      "sc": "检查财产险的巨灾附加条款、免赔额与次限额，别只看主险保额。",
      "tc": "檢查財產險的巨災附加條款、免賠額與次限額，別只看主險保額。"
    },
    "lead": {
      "sc": "培训用台风案例讲清「保额 ≠ 赔偿」，把免赔与限额列为必修。",
      "tc": "培訓用颱風案例講清「保額 ≠ 賠償」，把免賠與限額列為必修。"
    },
    "cross": {
      "sc": "与再保、经纪团队对齐：亚太巨灾定价上行会先反映在再保费率，再传导到客户续保。",
      "tc": "與再保、經紀團隊對齊：亞太巨災定價上行會先反映在再保費率，再傳導到客戶續保。"
    }
  },
  "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
  "source": {"sc": "InsuranceAsia News（引慕尼黑再保险）", "tc": "InsuranceAsia News（引慕尼黑再保險）", "lang": "en"},
  "boards": ["market"],
  "themes": ["cat-risk", "typhoon", "asia"],
  "tags": {
    "sc": ["慕再", "台风", "巨灾", "保障缺口", "亚太"],
    "tc": ["慕再", "颱風", "巨災", "保障缺口", "亞太"]
  },
  "publishedAt": "2026-11-30T22:55:00+08:00",
  "originalUrl": "https://insuranceasianews.com/asia-pacific-accounted-for-nearly-70-of-2026-tropical-cyclone-losses-munich-re-says/"
 }
]

d = json.load(open(PATH))
live = d['items']
existing_ids = {i['id'] for i in live}
existing_urls = {i.get('originalUrl', '').rstrip('/') for i in live}

new = [i for i in items if i['id'] not in existing_ids and i.get('originalUrl', '').rstrip('/') not in existing_urls]
print('to insert:', len(new))

# global sortedness check (desc by publishedAt string)
def key(i):
    return i['publishedAt']

sorted_flag = all(key(live[i]) >= key(live[i+1]) for i in range(len(live)-1))
print('live-items sorted desc:', sorted_flag)

for it in new:
    idx = len(live)
    if sorted_flag:
        for j, x in enumerate(live):
            if key(x) <= key(it):
                idx = j
                break
    live.insert(idx, it)
    print('inserted at', idx, it['id'], it['publishedAt'])

json.dump(d, open(PATH, 'w'), ensure_ascii=False, indent=1)
print('total now:', len(live))
