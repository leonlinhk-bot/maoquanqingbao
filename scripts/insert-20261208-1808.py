#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 18:08 增量入库：惠誉保费融资退保/流动性风险；安盛基层医疗网络；Lockton 亚太 MSE 调港；金管局离岸人民币 7 日流动资金招标；HDI Global 香港运营主管。"""
import json, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0).isoformat()

ITEMS = [
  {
    "id": "fitch-20261208-hk-life-premium-financing-lapse-liquidity",
    "clusterCount": 1,
    "score": 82,
    "verifyStatus": "verified",
    "sourceTier": "pro",
    "sourceKey": "fitch",
    "contentKind": "news",
    "title": {
      "sc": "惠誉：港寿险保费融资回升至新单 36%　零售化放大退保与流动性风险 [EN原文]",
      "tc": "惠譽：港壽險保費融資回升至新單 36%　零售化放大退保與流動性風險 [EN原文]"
    },
    "summary": {
      "sc": "惠誉 12 月 8 日评论指，2026 上半年港寿险保费融资占新造保费回升至 36%（2024 年约 12%），支撑新业务，但会抬升退保与流动性风险。传统用户以高净值长期分红保单为主，抗息能力较强；现更多透过银行理财与家族传承包装卖给零售客，负担能力与保证金缓冲较弱。利率急升会压缩保单预期回报与借贷成本利差，促发提前退保或转单；境外低息货币（如瑞郎）融资更添汇兑与 LTV 触发风险。保监局与金管局已启动联合查察，并点名个别产品杠杆逾 9 倍、门槛下移吸中产。惠誉认为其评级险企流动性仍健康、暂不预期退保率显著超定价假设，但会按敞口规模与压力测试质素跟踪。",
      "tc": "惠譽 12 月 8 日評論指，2026 上半年港壽險保費融資佔新造保費回升至 36%（2024 年約 12%），支撐新業務，但會抬升退保與流動性風險。傳統用戶以高淨值長期分紅保單為主，抗息能力較強；現更多透過銀行理財與家族傳承包裝賣給零售客，負擔能力與保證金緩衝較弱。利率急升會壓縮保單預期回報與借貸成本利差，促發提前退保或轉單；境外低息貨幣（如瑞郎）融資更添匯兌與 LTV 觸發風險。保監局與金管局已啟動聯合查察，並點名個別產品槓桿逾 9 倍、門檻下移吸中產。惠譽認為其評級險企流動性仍健康、暫不預期退保率顯著超定價假設，但會按敞口規模與壓力測試質素跟蹤。"
    },
    "why": {
      "sc": "这不是旧闻复读：评级机构把保监局已公布的 36% 占比，翻译成对寿险资产负债表的具体压力路径——零售化 → 集群退保 → 流动性。对 IFA 最有用的是「谁更危险」的分层：高净值 + 港币贷美元保单仍相对稳；零售 + 境外低息货币贷才是投诉与声誉风险的高发区。联合查察未出结果前，销售端已可主动收紧合适性话术。",
      "tc": "這不是舊聞複讀：評級機構把保監局已公布的 36% 佔比，翻譯成對壽險資產負債表的具體壓力路徑——零售化 → 集群退保 → 流動性。對 IFA 最有用的是「誰更危險」的分層：高淨值 + 港幣貸美元保單仍相對穩；零售 + 境外低息貨幣貸才是投訴與聲譽風險的高發區。聯合查察未出結果前，銷售端已可主動收緊合適性話術。"
    },
    "actions": {
      "front": {
        "sc": "对在途或在保的保费融资客户，按三层复核：贷款货币与保单货币是否一致、现有按揭等债务有无计入负担评估、利率上 200bp 后是否仍可负担保费与利息。零售客优先建议降低杠杆或改分期。",
        "tc": "對在途或在保的保費融資客戶，按三層覆核：貸款貨幣與保單貨幣是否一致、現有按揭等債務有無計入負擔評估、利率上 200bp 後是否仍可負擔保費與利息。零售客優先建議降低槓桿或改分期。"
      },
      "midback": {
        "sc": "把惠誉「零售化抬升集群退保」一节写进产品合适性检查清单，要求银行渠道与经纪人在申请表注明客户类型（HNW / 零售）与融资货币。",
        "tc": "把惠譽「零售化抬升集群退保」一節寫進產品合適性檢查清單，要求銀行渠道與經紀人在申請表註明客戶類型（HNW / 零售）與融資貨幣。"
      },
      "lead": {
        "sc": "跟踪保监局/金管局联合查察结果与是否追加通函；同步关注惠誉是否对高敞口港寿险采取评级观察。",
        "tc": "跟蹤保監局/金管局聯合查察結果與是否追加通函；同步關注惠譽是否對高敞口港壽險採取評級觀察。"
      },
      "cross": {
        "sc": "与银行合作伙伴对齐：境外低息货币融资是否仍开放、LTV 与追加保证金触发条件如何向客户披露。",
        "tc": "與銀行合作夥伴對齊：境外低息貨幣融資是否仍開放、LTV 與追加保證金觸發條件如何向客戶披露。"
      }
    },
    "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 2},
    "source": {
      "sc": "Fitch Ratings 非评级行动评论（Hong Kong, 08 Dec 2026）[EN原文]",
      "tc": "Fitch Ratings 非評級行動評論（Hong Kong, 08 Dec 2026）[EN原文]",
      "lang": "en"
    },
    "boards": ["reg", "market"],
    "themes": ["premium-financing", "lapse-risk", "liquidity"],
    "tags": {
      "sc": ["保费融资", "惠誉", "退保风险", "流动性", "联合查察"],
      "tc": ["保費融資", "惠譽", "退保風險", "流動性", "聯合查察"]
    },
    "publishedAt": "2026-12-08T13:50:00+08:00",
    "originalUrl": "https://www.fitchratings.com/research/banks/hong-kong-life-insurers-face-lapse-liquidity-risk-from-premium-financing-rebound-08-12-2026"
  },
  {
    "id": "axa-20261207-primary-preventive-healthcare-network",
    "clusterCount": 1,
    "score": 76,
    "verifyStatus": "verified",
    "sourceTier": "insurer",
    "sourceKey": "axa",
    "contentKind": "press",
    "title": {
      "sc": "安盛扩基层与预防医疗网络：五家私院合作 2027 年 1 月生效　尖沙咀第四间指定健康中心 Q1 开业",
      "tc": "安盛擴基層與預防醫療網絡：五家私院合作 2027 年 1 月生效　尖沙咀第四間指定健康中心 Q1 開業"
    },
    "summary": {
      "sc": "安盛香港及澳门 12 月 7 日宣布，与港安（司徒拔道/荃湾）、嘉诺撒、中大医院及港怡等五家私家医院加强医疗协作，2027 年 1 月 1 日起生效。合资格客户可先在全港 10 个参与门诊/日间医疗中心看普通科，再衔接专科、诊断、日间手术与入院；适用时提供免找数与预先批核。另与医思健康合作，于尖沙咀开设第四间 AXA 指定健康中心，预计 2027 年第一季营运，提供体检、疫苗、过敏测试、大肠癌非侵入性基因筛查及投保前健康筛查，并可直转专科。覆盖雇员福利、个人医疗及本地/国际医疗保障客户（视计划条款）。",
      "tc": "安盛香港及澳門 12 月 7 日宣布，與港安（司徒拔道/荃灣）、嘉諾撒、中大醫院及港怡等五家私家醫院加強醫療協作，2027 年 1 月 1 日起生效。合資格客戶可先在全港 10 個參與門診/日間醫療中心看普通科，再銜接專科、診斷、日間手術與入院；適用時提供免找數與預先批核。另與醫思健康合作，於尖沙咀開設第四間 AXA 指定健康中心，預計 2027 年第一季營運，提供體檢、疫苗、過敏測試、大腸癌非侵入性基因篩查及投保前健康篩查，並可直轉專科。覆蓋僱員福利、個人醫療及本地/國際醫療保障客戶（視計劃條款）。"
    },
    "why": {
      "sc": "港医疗通胀与网络战进入「基层入口」阶段：谁能把 GP→专科→日间手术串成一条免找数路径，谁就在团险续保谈判里有牌。安盛同时加第四间自有健康中心，等于把预防与核保前筛查收进自家生态，对经纪渠道是可卖的服务差异，不只是保额表。",
      "tc": "港醫療通脹與網絡戰進入「基層入口」階段：誰能把 GP→專科→日間手術串成一條免找數路徑，誰就在團險續保談判裡有牌。安盛同時加第四間自有健康中心，等於把預防與核保前篩查收進自家生態，對經紀渠道是可賣的服務差異，不只是保額表。"
    },
    "actions": {
      "front": {
        "sc": "团险与高端医疗客户续保前，对照安盛新 10 点门诊网络与客户住址/工作地是否重叠；强调「先 GP 再分流」可降不必要住院，但须讲清指定医生网络限制。",
        "tc": "團險與高端醫療客戶續保前，對照安盛新 10 點門診網絡與客戶住址/工作地是否重疊；強調「先 GP 再分流」可降不必要住院，但須講清指定醫生網絡限制。"
      },
      "midback": {
        "sc": "向安盛渠道索取：哪些计划自动纳入、日间手术套餐价目、预先批核 SLA，以及尖沙咀中心开业后的预约入口。",
        "tc": "向安盛渠道索取：哪些計劃自動納入、日間手術套餐價目、預先批核 SLA，以及尖沙咀中心開業後的預約入口。"
      },
      "lead": {
        "sc": "把「基层网络 + 自有健康中心」列为 2027 年医疗产品比较维度，观察友邦/保诚/保柏是否跟进同类 GP 入口布局。",
        "tc": "把「基層網絡 + 自有健康中心」列為 2027 年醫療產品比較維度，觀察友邦/保誠/保柏是否跟進同類 GP 入口布局。"
      },
      "cross": {
        "sc": "与企业客 HR 对齐：新网络是否降低自付与行政摩擦；可试做一页「就医路径图」作续保附件。",
        "tc": "與企業客 HR 對齊：新網絡是否降低自付與行政摩擦；可試做一頁「就醫路徑圖」作續保附件。"
      }
    },
    "rolesImpact": {"front": 2, "midback": 2, "lead": 1, "cross": 2},
    "source": {
      "sc": "AXA 香港及澳门新闻稿（PR Newswire）",
      "tc": "AXA 香港及澳門新聞稿（PR Newswire）",
      "lang": "zh+en"
    },
    "boards": ["product", "insurer"],
    "themes": ["health-network", "preventive-care", "employee-benefits"],
    "tags": {
      "sc": ["安盛", "医疗网络", "基层医疗", "指定健康中心", "团险"],
      "tc": ["安盛", "醫療網絡", "基層醫療", "指定健康中心", "團險"]
    },
    "publishedAt": "2026-12-07T15:30:00+08:00",
    "originalUrl": "https://www.prnewswire.com/apac/news-releases/axa-expands-access-to-primary-and-preventive-healthcare-for-a-more-connected-healthcare-journey-302958964.html"
  },
  {
    "id": "lockton-20261208-james-brown-hk-mse-asia",
    "clusterCount": 2,
    "score": 72,
    "verifyStatus": "verified",
    "sourceTier": "pro",
    "sourceKey": "insuranceasianews",
    "contentKind": "news",
    "title": {
      "sc": "Lockton 调伦敦 James Brown 赴港任亚太市场策略与互动副主管 [EN原文]",
      "tc": "Lockton 調倫敦 James Brown 赴港任亞太市場策略與互動副主管 [EN原文]"
    },
    "summary": {
      "sc": "Lockton 12 月 8 日宣布，任命现任英国市场策略与互动（MSE）主管 James Brown 为亚太 MSE 副主管，将由伦敦迁驻香港，向亚太区首席运营官 Philip Corrigan 汇报。Brown 2023 年加入 Lockton 伦敦，此前在 Gallagher 任职逾六年、官至 market manager。职责包括发展与保险公司及战略伙伴关系、加强区域协调与跨市场协作。亚太 CEO Tony Hardy 称这是对区域能力的再投资。此举延续 Lockton 近月在亚太的人事扩张（运输理赔、区域运营、信用、增长官等）。",
      "tc": "Lockton 12 月 8 日宣布，任命現任英國市場策略與互動（MSE）主管 James Brown 為亞太 MSE 副主管，將由倫敦遷駐香港，向亞太區首席運營官 Philip Corrigan 匯報。Brown 2023 年加入 Lockton 倫敦，此前在 Gallagher 任職逾六年、官至 market manager。職責包括發展與保險公司及戰略夥伴關係、加強區域協調與跨市場協作。亞太 CEO Tony Hardy 稱這是對區域能力的再投資。此舉延續 Lockton 近月在亞太的人事擴張（運輸理賠、區域運營、信用、增長官等）。"
    },
    "why": {
      "sc": "经纪行把伦敦市场对接能力搬到香港，信号是亚太放款与再保关系要本地化决策。对中小 IFA/经纪，意味着 Lockton 与保司的区域谈判位可能更集中，大型商业险与专项业务的「谁能拿到额度」会更取决于香港节点的关系网。",
      "tc": "經紀行把倫敦市場對接能力搬到香港，信號是亞太放款與再保關係要本地化決策。對中小 IFA/經紀，意味著 Lockton 與保司的區域談判位可能更集中，大型商業險與專項業務的「誰能拿到額度」會更取決於香港節點的關係網。"
    },
    "actions": {
      "front": {
        "sc": "若与 Lockton 有共保或转介，记下新对接层级（MSE 亚太），大型商业险询价可试走香港节点。",
        "tc": "若與 Lockton 有共保或轉介，記下新對接層級（MSE 亞太），大型商業險詢價可試走香港節點。"
      },
      "midback": {
        "sc": "更新经纪行对手方通讯录：Brown 到任后关注其负责的保司名单是否调整。",
        "tc": "更新經紀行對手方通訊錄：Brown 到任後關注其負責的保司名單是否調整。"
      },
      "lead": {
        "sc": "观察 Lockton 是否继续把伦敦/欧洲专才迁港，作为亚太专线扩张的领先指标。",
        "tc": "觀察 Lockton 是否繼續把倫敦/歐洲專才遷港，作為亞太專線擴張的領先指標。"
      },
      "cross": {
        "sc": "与再保/市场部同事同步：MSE 职能强化通常伴随统一报价与区域条款协调，留意条款一致性要求。",
        "tc": "與再保/市場部同事同步：MSE 職能強化通常伴隨統一報價與區域條款協調，留意條款一致性要求。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 2},
    "source": {
      "sc": "(Re)in Asia / InsuranceAsia News [EN原文]",
      "tc": "(Re)in Asia / InsuranceAsia News [EN原文]",
      "lang": "en"
    },
    "boards": ["insurer"],
    "themes": ["people", "brokerage", "hong-kong"],
    "tags": {
      "sc": ["Lockton", "人事", "经纪", "亚太", "市场策略"],
      "tc": ["Lockton", "人事", "經紀", "亞太", "市場策略"]
    },
    "publishedAt": "2026-12-08T09:59:00+08:00",
    "originalUrl": "https://reinasia.com/locktons-james-brown-to-relocate-to-hong-kong-as-deputy-head-of-mse-for-asia/"
  },
  {
    "id": "hkma-20261207-offshore-rmb-7day-liquidity-tender",
    "clusterCount": 1,
    "score": 86,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "hkma",
    "contentKind": "press",
    "title": {
      "sc": "金管局推离岸人民币 7 日流动资金招标　额度 100 亿元　12 月 23 日起每周一次",
      "tc": "金管局推離岸人民幣 7 日流動資金招標　額度 100 億元　12 月 23 日起每週一次"
    },
    "summary": {
      "sc": "金管局 12 月 7 日宣布推出离岸人民币（RMB）7 日流动资金招标机制，为认可机构提供常设短端人民币流动性渠道。总额度人民币 100 亿元；自 2026 年 12 月 23 日起每周一次竞争性招标，中标机构透过债务工具中央结算系统三方回购取得 7 日资金。金管局称资金来自与人民银行的常设安排；招标时间表按季公布。参与者须为人民币业务流动资金安排的参加行，并已完成三方回购实操或演练。运作细节见金管局通函（BRDR 20261202-2-EN）。",
      "tc": "金管局 12 月 7 日宣布推出離岸人民幣（RMB）7 日流動資金招標機制，為認可機構提供常設短端人民幣流動性渠道。總額度人民幣 100 億元；自 2026 年 12 月 23 日起每週一次競爭性招標，中標機構透過債務工具中央結算系統三方回購取得 7 日資金。金管局稱資金來自與人民銀行的常設安排；招標時間表按季公布。參與者須為人民幣業務流動資金安排的參加行，並已完成三方回購實操或演練。運作細節見金管局通函（BRDR 20261202-2-EN）。"
    },
    "why": {
      "sc": "对保险业的间接含义大于直接含义：离岸人民币短端流动性制度化，有助稳定人民币计价资产与负债的融资环境，也会影响银行提供人民币相关财富与保费安排的成本曲线。做多币种储蓄/年金与跨境资产配置时，这是资金面背景板，不是产品新闻。",
      "tc": "對保險業的間接含義大於直接含義：離岸人民幣短端流動性制度化，有助穩定人民幣計價資產與負債的融資環境，也會影響銀行提供人民幣相關財富與保費安排的成本曲線。做多幣種儲蓄/年金與跨境資產配置時，這是資金面背景板，不是產品新聞。"
    },
    "actions": {
      "front": {
        "sc": "向关注人民币储蓄/年金的客户说明：监管层在补离岸人民币短端工具，有助市场深度，但不等于保单回报保证；回报仍看分红与投资表现。",
        "tc": "向關注人民幣儲蓄/年金的客戶說明：監管層在補離岸人民幣短端工具，有助市場深度，但不等於保單回報保證；回報仍看分紅與投資表現。"
      },
      "midback": {
        "sc": "把「12/23 起每周 RMB 7 日招标」记入宏观日历，观察招标息与 CNH 短端是否收敛，作为多币种产品培训的利率背景。",
        "tc": "把「12/23 起每週 RMB 7 日招標」記入宏觀日曆，觀察招標息與 CNH 短端是否收斂，作為多幣種產品培訓的利率背景。"
      },
      "lead": {
        "sc": "阅读配套通函参数（合资格抵押品、频率调整权），判断是否预示更完整的离岸人民币流动性工具包。",
        "tc": "閱讀配套通函參數（合資格抵押品、頻率調整權），判斷是否預示更完整的離岸人民幣流動性工具包。"
      },
      "cross": {
        "sc": "与银行伙伴确认：该机制是否改变其对保险公司/经纪客户的人民币存款或融资报价逻辑。",
        "tc": "與銀行夥伴確認：該機制是否改變其對保險公司/經紀客戶的人民幣存款或融資報價邏輯。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 1},
    "source": {
      "sc": "香港金融管理局新闻稿",
      "tc": "香港金融管理局新聞稿",
      "lang": "zh+en"
    },
    "boards": ["market", "reg"],
    "themes": ["rmb", "liquidity", "hkma"],
    "tags": {
      "sc": ["金管局", "离岸人民币", "流动性", "招标", "多币种"],
      "tc": ["金管局", "離岸人民幣", "流動性", "招標", "多幣種"]
    },
    "publishedAt": "2026-12-07T17:00:00+08:00",
    "originalUrl": "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/12/20261207-3/"
  },
  {
    "id": "hdi-20261207-evelynn-chew-hk-operations-head",
    "clusterCount": 2,
    "score": 70,
    "verifyStatus": "verified",
    "sourceTier": "pro",
    "sourceKey": "insuranceasianews",
    "contentKind": "news",
    "title": {
      "sc": "HDI Global 委任 Generali 背景 Evelynn Chew 为香港运营主管 [EN原文]",
      "tc": "HDI Global 委任 Generali 背景 Evelynn Chew 為香港運營主管 [EN原文]"
    },
    "summary": {
      "sc": "HDI Global 于 12 月 7 日前后宣布，任命 Evelynn Chew 为香港运营主管。Chew 在 Generali 任职近八年，最近为 Generali Global Corporate & Commercial 香港区域跨国项目主管，并曾任亚洲区域运营主管；此前历任安盛安联整合办公室、友邦核保支持及 AIG 跨国运营等职，拥有逾 13 年香港与马来西亚保险经验。任命紧随 HDI 9 月在港物产、海上与分销三项高层任命，以及 10 月日本分销与市场总经理任命，显示其北亚扩张仍在加人。",
      "tc": "HDI Global 於 12 月 7 日前後宣布，任命 Evelynn Chew 為香港運營主管。Chew 在 Generali 任職近八年，最近為 Generali Global Corporate & Commercial 香港區域跨國項目主管，並曾任亞洲區域運營主管；此前歷任安盛安聯整合辦公室、友邦核保支持及 AIG 跨國運營等職，擁有逾 13 年香港與馬來西亞保險經驗。任命緊隨 HDI 9 月在港物產、海上與分銷三項高層任命，以及 10 月日本分銷與市場總經理任命，顯示其北亞擴張仍在加人。"
    },
    "why": {
      "sc": "欧系商业险在港「运营+核保+分销」齐补人，通常对应要抢更多 lead 份额与跨国项目服务能力。对做企业险/跨国项目的经纪，是多一个可询价与比条款的市场；对中小 IFA 则属环境信号，直接成交机会有限。",
      "tc": "歐系商業險在港「運營+核保+分銷」齊補人，通常對應要搶更多 lead 份額與跨國項目服務能力。對做企業險/跨國項目的經紀，是多一個可詢價與比條款的市場；對中小 IFA 則屬環境信號，直接成交機會有限。"
    },
    "actions": {
      "front": {
        "sc": "企业财产/海上/跨国项目续保时，把 HDI 列入比价名单，尤其北亚母公司出海项目。",
        "tc": "企業財產/海上/跨國項目續保時，把 HDI 列入比價名單，尤其北亞母公司出海項目。"
      },
      "midback": {
        "sc": "更新商业险市场图：HDI 港团队职能（物产/海上/分销/运营）是否已齐，便于安排市场拜访。",
        "tc": "更新商業險市場圖：HDI 港團隊職能（物產/海上/分銷/運營）是否已齊，便於安排市場拜訪。"
      },
      "lead": {
        "sc": "关注 HDI 是否公布更多港/北亚授权或新产品线，作为欧系直保扩张进度的验证。",
        "tc": "關注 HDI 是否公布更多港/北亞授權或新產品線，作為歐系直保擴張進度的驗證。"
      },
      "cross": {
        "sc": "与做跨国项目的同业交流 HDI 在服务与理赔响应上的口碑，避免只看价格。",
        "tc": "與做跨國項目的同業交流 HDI 在服務與理賠響應上的口碑，避免只看價格。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 1},
    "source": {
      "sc": "(Re)in Asia / InsuranceAsia News [EN原文]",
      "tc": "(Re)in Asia / InsuranceAsia News [EN原文]",
      "lang": "en"
    },
    "boards": ["insurer"],
    "themes": ["people", "commercial-lines", "hong-kong"],
    "tags": {
      "sc": ["HDI Global", "人事", "商业险", "跨国项目", "香港"],
      "tc": ["HDI Global", "人事", "商業險", "跨國項目", "香港"]
    },
    "publishedAt": "2026-12-07T11:16:00+08:00",
    "originalUrl": "https://reinasia.com/hdi-global-taps-generalis-evelynn-chew-as-hong-kong-operations-head/"
  },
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
        if i.get("sourceTier") == "pro" and i["score"] < 70:
            raise SystemExit("pro 条目分数过低: " + i["id"])
    d["items"] = new + d["items"]
    d["meta"]["itemCount"] = len(d["items"])
    d["meta"]["generatedAt"] = NOW
    # refresh window note lightly
    wn = d["meta"].get("windowNote") or {}
    if isinstance(wn, dict):
        wn["sc"] = f"本库{len(d['items'])}条。"
        wn["tc"] = f"本庫{len(d['items'])}條。"
        d["meta"]["windowNote"] = wn
    lp.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lc = ROOT / "data" / "last-check.json"
    c = json.loads(lc.read_text(encoding="utf-8"))
    c["lastCheck"] = NOW
    for k, v in c.get("sources", {}).items():
        if isinstance(v, dict):
            v["last"] = NOW
    # IA note: list watch ran, no new circulars this window; HTML press still CF-blocked
    for k in ("ia", "ia_press", "ia_circular"):
        if k in c.get("sources", {}) and isinstance(c["sources"][k], dict):
            c["sources"][k]["health"] = "ok"
            c["sources"][k]["note"] = "2026-12-08 18:08 ia-doc-watch：通函/指引无新增；新闻稿 HTML 仍 CF 拦截，未写零新增"
    lc.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"inserted {len(new)} items; total {len(d['items'])}; lastCheck {NOW}")
    for i in new:
        print("-", i["id"])


if __name__ == "__main__":
    main()
