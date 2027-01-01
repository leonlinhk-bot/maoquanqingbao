#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2027-01 月度 AI 与保险科技扫描（2027-01-01 12:00）：插入 5 条 + 回写 insurtech last-check。

窗口：上次 insurtech 月度扫描 2026-12-15 → 2027-01-01 12:00
覆盖：保司 AI 产品/合作、Agentic AI 应用、InsurTech 融资
复核无新增：IA 沙盒名单（第二期未公布）、监管 AI 指引（GL8 修订版 12-30、HKMA AI 网络风险专责小组 12-30 已入库）
"""
import json

NOW = "2027-01-01T12:00:00+08:00"
LIVE = "data/live-items.json"
LC = "data/last-check.json"

CONTENT_ROLE = {
    "sc": "本站条目为导读与索引：摘要/动作卡由本站整理，不替代原文。请点「打开原文」核对。",
    "tc": "本站條目為導讀與索引：摘要／動作卡由本站整理，不替代原文。請點「打開原文」核對。",
}


def short(txt, n=110):
    return txt if len(txt) <= n else txt[:n] + "…"


NEW = [
    {
        "id": "strala-sompo-japan-ai-voice-fnol-20261222",
        "clusterCount": 1,
        "score": 74,
        "verifyStatus": "verified",
        "sourceTier": "pro",
        "sourceKey": "businesswire",
        "contentKind": "press",
        "title": {
            "sc": "损保日本（Sompo Japan）选用 Strala：AI 语音代理接手理赔报案入口　日语对话完成 FNOL 信息采集、灾后报案高峰可扩容",
            "tc": "損保日本（Sompo Japan）選用 Strala：AI 語音代理接手理賠報案入口　日語對話完成 FNOL 資訊採集、災後報案高峰可擴容",
        },
        "summary": {
            "sc": "Strala（旧金山，2024 年成立）12 月 22 日宣布与日本大型产险公司损保日本（Sompo Japan）达成战略合作，把 AI 语音技术引入理赔报案（claims intake）：第一阶段聚焦首次报案（FNOL），由 Strala 的 AI 语音代理以日语与保单持有人对话，通过情境追问采集并确认姓名、地址、保单资料与事故信息；目标是加快并统一首次回应、提升大范围灾害期间报案高峰的应变能力。二期将探索智能来电分流、重大事件后的主动外呼，以及接入损保日本下一代理赔平台。Strala 定位为「AI 原生第三方理赔管理人（TPA）」而非纯软件商，每个决定由资深理赔人员复核并留有完整审计轨迹；今年早前完成 5,130 万美元 A 轮融资。",
            "tc": "Strala（三藩市，2024 年成立）12 月 22 日宣布與日本大型產險公司損保日本（Sompo Japan）達成戰略合作，把 AI 語音技術引入理賠報案（claims intake）：第一階段聚焦首次報案（FNOL），由 Strala 的 AI 語音代理以日語與保單持有人對話，透過情境追問採集並確認姓名、地址、保單資料與事故資訊；目標是加快並統一首次回應、提升大範圍災害期間報案高峰的應變能力。二期將探索智能來電分流、重大事件後的主動外呼，以及接入損保日本下一代理賠平台。Strala 定位為「AI 原生第三方理賠管理人（TPA）」而非純軟件商，每個決定由資深理賠人員覆核並留有完整審計軌跡；今年早前完成 5,130 萬美元 A 輪融資。",
        },
        "why": {
            "sc": "这是「老牌保司把 AI 放进核心对外环节」的样本：AI 只做报案入口采集与追问，理赔决定仍在有牌理赔人手上并留审计轨迹——这条边界正是香港 GL8 修订版与 AI 治理框架下最该讲清的。对香港的参照意义：日语都能处理，粤语/普通话报案入口的技术门槛已不是问题，剩下的是合规与责任分配；灾后报案高峰的「弹性产能」是保险很实在的痛点，比「AI 客服」更有说服力。",
            "tc": "這是「老牌保司把 AI 放進核心對外環節」的樣本：AI 只做報案入口採集與追問，理賠決定仍在有牌理賠人手上並留審計軌跡——這條邊界正是香港 GL8 修訂版與 AI 治理框架下最該講清的。對香港的參照意義：日語都能處理，粵語／普通話報案入口的技術門檻已不是問題，剩下的是合規與責任分配；災後報案高峰的「彈性產能」是保險很實在的痛點，比「AI 客服」更有說服力。",
        },
        "actions": {
            "front": {
                "sc": "客户问「报案会不会只有机器人」：可讲这类结构——AI 做第一步采集与追问，理赔决定仍由有牌理赔人复核；不承诺任何保司已采用",
                "tc": "客戶問「報案會不會只有機器人」：可講這類結構——AI 做第一步採集與追問，理賠決定仍由有牌理賠人覆核；不承諾任何保司已採用",
            },
            "midback": {
                "sc": "理赔流程评估：把「报案入口（FNOL）AI 预采集＋人工复核」列为低风险切入点；要求供应商给出人工复核比例与审计轨迹样例",
                "tc": "理賠流程評估：把「報案入口（FNOL）AI 預採集＋人工覆核」列為低風險切入點；要求供應商給出人工覆核比例與審計軌跡樣例",
            },
            "lead": {
                "sc": "关注「AI 原生 TPA」这种外包形态（按结果收费）与传统 TPA 的成本对比",
                "tc": "關注「AI 原生 TPA」這種外包形態（按結果收費）與傳統 TPA 的成本對比",
            },
            "cross": {
                "sc": "香港若引入同类语音报案，须核对 GL8 修订版对数码渠道与 AI 应用的管治要求、以及录音与个人资料的保留规则",
                "tc": "香港若引入同類語音報案，須核對 GL8 修訂版對數碼渠道與 AI 應用的管治要求、以及錄音與個人資料的保留規則",
            },
        },
        "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
        "boards": ["tech", "insurer"],
        "themes": ["ai", "claims-automation", "insurtech"],
        "tags": {
            "sc": ["Strala", "损保日本", "Sompo Japan", "AI 语音代理", "FNOL", "理赔报案", "TPA", "日本"],
            "tc": ["Strala", "損保日本", "Sompo Japan", "AI 語音代理", "FNOL", "理賠報案", "TPA", "日本"],
        },
        "source": {
            "sc": "Strala 新闻稿（Business Wire，2026-12-22）",
            "tc": "Strala 新聞稿（Business Wire，2026-12-22）",
            "lang": "en",
            "name": "Business Wire / Strala",
            "date": "2026-12-22",
            "note": "Strala 2024 年成立、总部旧金山；今年早前 5,130 万美元 A 轮；Strala 自述为 AI 原生 TPA，理赔由资深理赔人复核",
        },
        "featured": False,
        "evergreen": False,
        "publishedAt": "2026-12-22",
        "originalUrl": "https://www.businesswire.com/news/home/20261222684284/en/",
    },
    {
        "id": "coforge-agentic-state-product-rollout-20261229",
        "clusterCount": 1,
        "score": 70,
        "verifyStatus": "verified",
        "sourceTier": "pro",
        "sourceKey": "coforge",
        "contentKind": "press",
        "title": {
            "sc": "Coforge 推「代理式州份与产品上线」方案　用 Agentic AI 做 P&C／ Specialty 保司的新州注册与新产品上线　监管知识图谱＋可溯源审批",
            "tc": "Coforge 推「代理式州份與產品上線」方案　用 Agentic AI 做 P&C／ Specialty 保司的新州註冊與新產品上線　監管知識圖譜＋可溯源審批",
        },
        "summary": {
            "sc": "Coforge（NSE: COFORGE）12 月 29 日发布「agentic state and product rollout」方案，面向财产险（P&C）与 Specialty 保险公司，用 Agentic AI 加速进入新州份及推出新产品、降低每次上线的成本，并强调「全程监管可控」。方案由两层组成：Coforge Nuuron AI 操作系统提供受治理的底座，让 AI 代理在保司自己的规则与控制内运作；NEXA 保险 Agentic AI 平台提供行业知识（保险知识图谱），结合监管与行业来源及公司二十多年保险交付经验。所有输出可溯源至来源、并由保司自己的专家审批；方案与保司现有核心平台兼容，由 Coforge 的前沿部署工程师（FDE）与客户团队共同交付。",
            "tc": "Coforge（NSE: COFORGE）12 月 29 日發布「agentic state and product rollout」方案，面向財產險（P&C）與 Specialty 保險公司，用 Agentic AI 加速進入新州份及推出新產品、降低每次上線的成本，並強調「全程監管可控」。方案由兩層組成：Coforge Nuuron AI 操作系統提供受治理的底座，讓 AI 代理在保司自己的規則與控制內運作；NEXA 保險 Agentic AI 平台提供行業知識（保險知識圖譜），結合監管與行業來源及公司二十多年保險交付經驗。所有輸出可溯源至來源、並由保司自己的專家審批；方案與保司現有核心平台兼容，由 Coforge 的前沿部署工程師（FDE）與客戶團隊共同交付。",
        },
        "why": {
            "sc": "Agentic AI 在保险的落地路径正在从「理赔／客服」扩到「产品与合规上线」这类重监管流程：卖点不是全自动，而是「知识图谱可溯源＋保司专家审批」。对香港的启示：新产品的监管申报与条款核对，是最适合「AI 起草、人签发」的场景；但与核保／理赔决定不同，它触碰的是产品合规，出错代价更高，必须先有可审计的审批链。",
            "tc": "Agentic AI 在保險的落地路徑正從「理賠／客服」擴到「產品與合規上線」這類重監管流程：賣點不是全自動，而是「知識圖譜可溯源＋保司專家審批」。對香港的啟示：新產品的監管申報與條款核對，是最適合「AI 起草、人簽發」的場景；但與核保／理賠決定不同，它觸碰的是產品合規，出錯代價更高，必須先有可審計的審批鏈。",
        },
        "actions": {
            "front": {
                "sc": "",
                "tc": "",
            },
            "midback": {
                "sc": "产品／合规团队参考：把「新产品上线前的监管比对」列为 AI 起草候选环节，但保留持牌人／合规负责人签批",
                "tc": "產品／合規團隊參考：把「新產品上線前的監管比對」列為 AI 起草候選環節，但保留持牌人／合規負責人簽批",
            },
            "lead": {
                "sc": "关注「AI 平台 + FDE 驻场」的交付模式（与保诚 × 阿里云同一路线）在香港保司的采用",
                "tc": "關注「AI 平台 + FDE 駐場」的交付模式（與保誠 × 阿里雲同一路線）在香港保司的採用",
            },
            "cross": {
                "sc": "内地／香港两地产品申报规则不同，若用同类工具须分市场校验，不把美国州份监管逻辑套用",
                "tc": "內地／香港兩地產品申報規則不同，若用同類工具須分市場校驗，不把美國州份監管邏輯套用",
            },
        },
        "rolesImpact": {"front": 0, "midback": 2, "lead": 2, "cross": 1},
        "boards": ["tech"],
        "themes": ["agentic-ai", "insurtech", "compliance"],
        "tags": {
            "sc": ["Coforge", "NEXA", "Agentic AI", "产品上线", "监管合规", "保险科技", "知识图谱"],
            "tc": ["Coforge", "NEXA", "Agentic AI", "產品上線", "監管合規", "保險科技", "知識圖譜"],
        },
        "source": {
            "sc": "Coforge 新闻稿（2026-12-29，美国新泽西／印度大诺伊达）",
            "tc": "Coforge 新聞稿（2026-12-29，美國新澤西／印度大諾伊達）",
            "lang": "en",
            "name": "Coforge",
            "date": "2026-12-29",
            "note": "Coforge 为 NSE 上市公司；方案属 NEXA Agentic AI Platform 的一部分，未披露客户名与定价",
        },
        "featured": False,
        "evergreen": False,
        "publishedAt": "2026-12-29",
        "originalUrl": "https://news.coforge.com/newsroom/press-release/coforge-launches-agentic-state-and-product-rollout-to-help-insurers-turn-new-markets-into-revenue-faster",
    },
    {
        "id": "fwc-200m-jpy-alpha-ai-native-life-agency-20261216",
        "clusterCount": 1,
        "score": 70,
        "verifyStatus": "pending",
        "sourceTier": "pro",
        "sourceKey": "techfront360",
        "contentKind": "news",
        "title": {
            "sc": "东京 AI 原生寿险代理 FwC 获 ALPHA 投资 2 亿日元　用 AI 做需求分析、多公司产品比较与合适性文件　不碰承保风险、走轻资本代理模式",
            "tc": "東京 AI 原生壽險代理 FwC 獲 ALPHA 投資 2 億日元　用 AI 做需求分析、多公司產品比較與合適性文件　不碰承保風險、走輕資本代理模式",
        },
        "summary": {
            "sc": "东京保险科技公司 FwC（FwC 株式会社）12 月 16 日经 PR TIMES 宣布，获 ALPHA 独家投资 2 亿日元（约 130 万美元）早期融资。FwC 以「AI 原生寿险代理」为定位：在日本持牌做寿险代理／分销（赚取保司佣金），而非自行承保，从而避开偿付资本与精算审批；平台把传统上由人工代理人花数小时完成的家庭需求分析、多公司产品比较与合适性（suitability）文件整理自动化，目标是降低每张保单的获客与服务成本。日媒分析指出，日本《保险业法》对「意向把握义务」与客观产品比较说明要求严格，AI 顾问的除外责任、等待期、退保价值等表述须可核实，复杂件仍需转交有牌人工顾问。",
            "tc": "東京保險科技公司 FwC（FwC 株式會社）12 月 16 日經 PR TIMES 宣布，獲 ALPHA 獨家投資 2 億日元（約 130 萬美元）早期融資。FwC 以「AI 原生壽險代理」為定位：在日本持牌做壽險代理／分銷（賺取保司佣金），而非自行承保，從而避開償付資本與精算審批；平台把傳統上由人工代理人花數小時完成的家庭需求分析、多公司產品比較與合適性（suitability）文件整理自動化，目標是降低每張保單的獲客與服務成本。日媒分析指出，日本《保險業法》對「意向把握義務」與客觀產品比較說明要求嚴格，AI 顧問的除外責任、等待期、退保價值等表述須可核實，複雜件仍需轉交有牌人工顧問。",
        },
        "why": {
            "sc": "「AI 原生代理」这条路第一次有日本持牌案例：不承保、只分销，资本要求低，所以把全部资源押在 AI 顾问引擎上。对香港中介的镜像是直接的——同样是佣金制、同样要满足合适性要求；但香港的「合适性」与建议记录要求，意味着 AI 只可做客户自评与初筛，最终建议仍须由持牌人给出并留纪录。融资额不大，重点不是估值而是模式可复制性。",
            "tc": "「AI 原生代理」這條路第一次有日本持牌案例：不承保、只分銷，資本要求低，所以把全部資源押在 AI 顧問引擎上。對香港中介的鏡像是直接的——同樣是佣金制、同樣要滿足合適性要求；但香港的「合適性」與建議紀錄要求，意味著 AI 只可做客戶自評與初篩，最終建議仍須由持牌人給出並留紀錄。融資額不大，重點不是估值而是模式可複製性。",
        },
        "actions": {
            "front": {
                "sc": "",
                "tc": "",
            },
            "midback": {
                "sc": "对标「需求分析＋多公司比较＋合适性文件」三段自动化；香港落地须保留持牌人的建议纪录与签批，AI 不作最终推荐",
                "tc": "對標「需求分析＋多公司比較＋合適性文件」三段自動化；香港落地須保留持牌人的建議紀錄與簽批，AI 不作最終推薦",
            },
            "lead": {
                "sc": "观察轻资本 AI 代理模式的单位经济（获客成本、13 个月保单持续率）能否跑通；若可行，评估自有团队的分工重构",
                "tc": "觀察輕資本 AI 代理模式的單位經濟（獲客成本、13 個月保單持續率）能否跑通；若可行，評估自有團隊的分工重構",
            },
            "cross": {
                "sc": "日本法定「意向把握义务」与香港的合适性／建议要求不可互换，跨境借鉴时须逐项翻译",
                "tc": "日本法定「意向把握義務」與香港的合適性／建議要求不可互換，跨境借鑑時須逐項翻譯",
            },
        },
        "rolesImpact": {"front": 0, "midback": 2, "lead": 2, "cross": 1},
        "boards": ["tech", "market"],
        "themes": ["insurtech", "funding", "distribution", "ai"],
        "tags": {
            "sc": ["FwC", "ALPHA", "AI 原生代理", "日本寿险", "合适性", "保险科技融资", "分销"],
            "tc": ["FwC", "ALPHA", "AI 原生代理", "日本壽險", "合適性", "保險科技融資", "分銷"],
        },
        "source": {
            "sc": "TechFront360（引 PR TIMES 2026-12-16 10:10 JST 公告）",
            "tc": "TechFront360（引 PR TIMES 2026-12-16 10:10 JST 公告）",
            "lang": "en",
            "name": "TechFront360 / PR TIMES",
            "date": "2026-12-16",
            "note": "FwC 为日本持牌寿险代理（非承保）；融资额 2 亿日元约 130 万美元，由 ALPHA 单一领投；尚无审计保单数与营收披露",
        },
        "featured": False,
        "evergreen": False,
        "publishedAt": "2026-12-16",
        "originalUrl": "https://techfront360.com/fwc-200m-jpy-funding-alpha-ai-native-life-insurance-agency-tokyo/",
    },
    {
        "id": "probus-65cr-pentara-ai-insurtech-20261215",
        "clusterCount": 1,
        "score": 66,
        "verifyStatus": "pending",
        "sourceTier": "media",
        "sourceKey": "hindubusinessline",
        "contentKind": "news",
        "title": {
            "sc": "印度保险经纪平台 Probus 获新加坡 Pentara 旗下基金投资 6.5 亿卢比　用途为 AI、自动化与数字化　后续可再投 15.5 亿卢比",
            "tc": "印度保險經紀平台 Probus 獲新加坡 Pentara 旗下基金投資 6.5 億盧比　用途為 AI、自動化與數字化　後續可再投 15.5 億盧比",
        },
        "summary": {
            "sc": "《The Hindu BusinessLine》12 月 15 日报道：印度保险科技平台 Probus（Probus Insurance Broker，2002 年成立、IRDAI 持牌经纪，经营寿险、健康险、车险、农村及商业保险）获新加坡 Pentara Capital 发起的 India Insurtech Fund 1 投资 6.5 亿卢比（约 700 万美元），该基金由 FundBridge Capital 管理，并可在后续阶段追加最多 15.5 亿卢比（须监管批准）。资金将用于强化人工智能、自动化与数字化能力，并支持向部分非保险产品与服务扩张。创办人 Rakesh Goyal 称目标是「用技术、AI 与自动化让分销更有生产力、客户旅程更简单、增长更可持续」。Probus 2021 年曾获 BlueOrchard 约 5 亿卢比投资。",
            "tc": "《The Hindu BusinessLine》12 月 15 日報道：印度保險科技平台 Probus（Probus Insurance Broker，2002 年成立、IRDAI 持牌經紀，經營壽險、健康險、車險、農村及商業保險）獲新加坡 Pentara Capital 發起的 India Insurtech Fund 1 投資 6.5 億盧比（約 700 萬美元），該基金由 FundBridge Capital 管理，並可在後續階段追加最多 15.5 億盧比（須監管批准）。資金將用於強化人工智能、自動化與數字化能力，並支持向部分非保險產品與服務擴張。創辦人 Rakesh Goyal 稱目標是「用技術、AI 與自動化讓分銷更有生產力、客戶旅程更簡單、增長更可持續」。Probus 2021 年曾獲 BlueOrchard 約 5 億盧比投資。",
        },
        "why": {
            "sc": "资金来自新加坡的印度主题保险科技基金，是亚洲资金在「保险分销数字化」上持续下注的又一例。对香港中介的参照：现代经纪的价值不再只是「卖保单」，而是把分销运营做成技术平台（多险种＋农村／商业长尾）；AI 的作用是让低客单产品也能有正的单位经济，这恰好对应香港低端保障产品的成本困局。",
            "tc": "資金來自新加坡的印度主題保險科技基金，是亞洲資金在「保險分銷數字化」上持續下注的又一例。對香港中介的參照：現代經紀的價值不再只是「賣保單」，而是把分銷營運做成技術平台（多險種＋農村／商業長尾）；AI 的作用是讓低客單產品也能有正的單位經濟，這恰好對應香港低端保障產品的成本困局。",
        },
        "actions": {
            "front": {
                "sc": "",
                "tc": "",
            },
            "midback": {
                "sc": "关注其「AI 让低客单分销可盈利」的公开指标；若成立，可作为团队对低成本保单渠道投入的论据",
                "tc": "關注其「AI 讓低客單分銷可盈利」的公開指標；若成立，可作為團隊對低成本保單渠道投入的論據",
            },
            "lead": {
                "sc": "亚洲保险科技融资动向：新加坡基金（Pentara / FundBridge）在印度分销环节的布局",
                "tc": "亞洲保險科技融資動向：新加坡基金（Pentara / FundBridge）在印度分銷環節的佈局",
            },
            "cross": {
                "sc": "",
                "tc": "",
            },
        },
        "rolesImpact": {"front": 0, "midback": 1, "lead": 2, "cross": 0},
        "boards": ["tech", "market"],
        "themes": ["insurtech", "funding", "distribution"],
        "tags": {
            "sc": ["Probus", "Pentara Capital", "保险经纪", "印度", "保险科技融资", "AI 自动化"],
            "tc": ["Probus", "Pentara Capital", "保險經紀", "印度", "保險科技融資", "AI 自動化"],
        },
        "source": {
            "sc": "The Hindu BusinessLine（2026-12-15）",
            "tc": "The Hindu BusinessLine（2026-12-15）",
            "lang": "en",
            "name": "The Hindu BusinessLine",
            "date": "2026-12-15",
            "note": "India Insurtech Fund 1 由 Pentara Capital 发起、FundBridge Capital 管理；后续追加额度须监管批准",
        },
        "featured": False,
        "evergreen": False,
        "publishedAt": "2026-12-15",
        "originalUrl": "https://www.thehindubusinessline.com/money-and-banking/insurtech-platform-probus-raises-65-crore-from-singapores-pentara-capital/article71817453.ece",
    },
    {
        "id": "superdial-series-b-38-5m-20261217",
        "clusterCount": 1,
        "score": 68,
        "verifyStatus": "pending",
        "sourceTier": "media",
        "sourceKey": "coverager",
        "contentKind": "news",
        "title": {
            "sc": "AI 代理通话平台 SuperDial 完成 3,850 万美元 B 轮　替医疗机构致电保险公司查核保障、预授权跟进、理赔查询　近三成已可「代理对代理」",
            "tc": "AI 代理通話平台 SuperDial 完成 3,850 萬美元 B 輪　替醫療機構致電保險公司查核保障、預授權跟進、理賠查詢　近三成已可「代理對代理」",
        },
        "summary": {
            "sc": "Coverager 报道：医疗 AI 初创 SuperDial（2021 年成立）完成 3,850 万美元 B 轮，由 N47 领投，SignalFire 参与、Customers Bank 提供风险债，累计融资逾 5,000 万美元。其 AI 代理自动化医疗机构与保险公司之间的沟通，涵盖保险资格核验、预授权跟进、理赔查询、拒赔处理与医护资格核证；流程为先查数字来源、必要时才致电。客户包括 Omega Healthcare、Riverside Healthcare 与 Guardian（用其向医疗提供者核实资料、减少人工呼叫中心依赖）。至今 AI 代理已完成逾 1,100 万通电话、覆盖 3,500 家付款方实体，跟进近 100 亿美元总账单；公司并正开发医疗机构 AI 代理与保险公司 AI 代理之间的直接通信，过去 30 天约 20% 成功完成的理赔状态查询已由代理对代理完成。",
            "tc": "Coverager 報道：醫療 AI 初創 SuperDial（2021 年成立）完成 3,850 萬美元 B 輪，由 N47 領投，SignalFire 參與、Customers Bank 提供風險債，累計融資逾 5,000 萬美元。其 AI 代理自動化醫療機構與保險公司之間的溝通，涵蓋保險資格核驗、預授權跟進、理賠查詢、拒賠處理與醫護資格核證；流程為先查數字來源、必要時才致電。客戶包括 Omega Healthcare、Riverside Healthcare 與 Guardian（用其向醫療提供者核實資料、減少人工呼叫中心依賴）。至今 AI 代理已完成逾 1,100 萬通電話、覆蓋 3,500 家付款方實體，跟進近 100 億美元總賬單；公司並正開發醫療機構 AI 代理與保險公司 AI 代理之間的直接通信，過去 30 天約 20% 成功完成的理賠狀態查詢已由代理對代理完成。",
        },
        "why": {
            "sc": "「代理对代理」第一次有了可核对的占比（20%）：这比「AI 客服」更接近保险后台的真实形态——两家机构的 AI 直接交换核验与理赔状态。对香港的联想：医院—保司之间的预授权与直付，若能走 A2A，效率收益最大；但跨机构数据交换与身份验证会成为监管焦点（对照 GL8 修订版与 AI 治理框架的第三方与数据要求）。",
            "tc": "「代理對代理」第一次有了可核對的佔比（20%）：這比「AI 客服」更接近保險後台的真實形態——兩家機構的 AI 直接交換核驗與理賠狀態。對香港的聯想：醫院—保司之間的預授權與直付，若能走 A2A，效率收益最大；但跨機構數據交換與身份驗證會成為監管焦點（對照 GL8 修訂版與 AI 治理框架的第三方與數據要求）。",
        },
        "actions": {
            "front": {
                "sc": "",
                "tc": "",
            },
            "midback": {
                "sc": "参考「先查数字来源、必要时才致电」的次序设计；谈自动化时把「代理对代理的身份与授权」写成要求",
                "tc": "參考「先查數字來源、必要時才致電」的次序設計；談自動化時把「代理對代理的身份與授權」寫成要求",
            },
            "lead": {
                "sc": "Agentic AI 从「对客户」转向「机构之间」；评估香港医院—保司直付链路的自动化空间",
                "tc": "Agentic AI 從「對客戶」轉向「機構之間」；評估香港醫院—保司直付鏈路的自動化空間",
            },
            "cross": {
                "sc": "美国 HIPAA 框架下的做法不可直接移植；跨境医疗数据交换须按两地规则另行评估",
                "tc": "美國 HIPAA 框架下的做法不可直接移植；跨境醫療數據交換須按兩地規則另行評估",
            },
        },
        "rolesImpact": {"front": 0, "midback": 2, "lead": 2, "cross": 1},
        "boards": ["tech"],
        "themes": ["agentic-ai", "insurtech", "funding", "claims-automation"],
        "tags": {
            "sc": ["SuperDial", "Agentic AI", "代理对代理", "预授权", "理赔查询", "保险科技融资", "医疗"],
            "tc": ["SuperDial", "Agentic AI", "代理對代理", "預授權", "理賠查詢", "保險科技融資", "醫療"],
        },
        "source": {
            "sc": "Coverager（2026-12-17）",
            "tc": "Coverager（2026-12-17）",
            "lang": "en",
            "name": "Coverager",
            "date": "2026-12-17",
            "note": "B 轮由 N47 领投，SignalFire 参与、Customers Bank 提供风险债；累计融资逾 5,000 万美元；数字均为公司自述",
        },
        "featured": False,
        "evergreen": False,
        "publishedAt": "2026-12-17",
        "originalUrl": "https://coverager.com/superdial-raises-38-5-million/",
    },
]

for it in NEW:
    it["contentRole"] = CONTENT_ROLE
    it["ingestedAt"] = NOW
    it["summaryShort"] = {
        "sc": short(it["summary"]["sc"]),
        "tc": short(it["summary"]["tc"]),
    }

INSURTECH_NOTE = (
    "2027-01-01 12:00 月度 AI 与保险科技扫描：新增5条（损保日本×Strala AI 语音报案、"
    "Coforge 代理式产品上线、FwC 2 亿日元 AI 原生寿险代理融资、Probus 6.5 亿卢比、SuperDial 3,850 万美元 B 轮）；"
    "监管侧窗口内无新增（GL8 修订版 12-30、HKMA AI 网络风险专责小组 12-30 已入库；IA 第二期沙盒名单未见公布）"
)


def main():
    with open(LIVE, encoding="utf-8") as f:
        data = json.load(f)
    items = data["items"]
    ids = {i.get("id") for i in items}
    urls = {i.get("originalUrl") for i in items}
    added = []
    for it in NEW:
        if it["id"] in ids:
            print("SKIP id:", it["id"])
            continue
        if it["originalUrl"] in urls:
            print("SKIP url:", it["id"])
            continue
        items.insert(0, it)
        added.append(it["id"])
    data["meta"]["itemCount"] = len(items)
    data["meta"]["generatedAt"] = NOW
    data["meta"]["windowNote"] = {
        "sc": f"本库{len(items)}条。",
        "tc": f"本庫{len(items)}條。",
    }
    with open(LIVE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("INSERTED", len(added), "total", len(items))
    for a in added:
        print(" +", a)

    with open(LC, encoding="utf-8") as f:
        lc = json.load(f)
    lc["lastCheck"] = NOW
    src = lc["sources"].setdefault("insurtech", {})
    src["last"] = NOW
    src["note"] = INSURTECH_NOTE
    with open(LC, "w", encoding="utf-8") as f:
        json.dump(lc, f, ensure_ascii=False, indent=1)
    print("last-check insurtech.last ->", NOW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
