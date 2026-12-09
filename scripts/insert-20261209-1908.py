#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-09 19:08 增量入库：保监局 2025-26 年报；保监局精神健康与保险专题研究；Blue GoWealthGuaranteed 趸缴储蓄；FWD Private 新加坡家办；太保香港追讨 65.5 万判例；MS Amlin 首只巨灾债券。"""
import json, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NOW = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).replace(microsecond=0).isoformat()

ITEMS = [
  {
    "id": "ia-20261209-annual-report-2025-26",
    "clusterCount": 1,
    "score": 88,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "ia",
    "contentKind": "press",
    "title": {
      "sc": "保监局发表 2025-26 年报：主题「巩固市场韧性 化为竞争优势」　来年以行为与文化为优先",
      "tc": "保監局發表 2025-26 年報：主題「鞏固市場韌性 化為競爭優勢」　來年以行為與文化為優先"
    },
    "summary": {
      "sc": "保监局 12 月 9 日发表《2025-26 年报》，主题为「巩固市场韧性 化为竞争优势」，称在宏观经济与地缘政治逆风下，透过审慎监管、行为监管、调查与纪律处分、市场推广及内部能力建设推动市场发展。主席姚建华指国家「十五五」规划把香港定位为国际金融、航运、贸易及创新科技中心，并须以高质人才枢纽为依托，推进「四中心一枢纽」。行政总监张云正表示，来年「行为与文化」应列优先——香港排名上升、吸引区域内客户，保司须推动有价值的产品设计，中介须与保单持有人建立终身关系。年报全文、摘要及动画版已上载官网。",
      "tc": "保監局 12 月 9 日發表《2025-26 年報》，主題為「鞏固市場韌性 化為競爭優勢」，稱在宏觀經濟與地緣政治逆風下，透過審慎監管、行為監管、調查與紀律處分、市場推廣及內部能力建設推動市場發展。主席姚建華指國家「十五五」規劃把香港定位為國際金融、航運、貿易及創新科技中心，並須以高質人才樞紐為依託，推進「四中心一樞紐」。行政總監張雲正表示，來年「行為與文化」應列優先——香港排名上升、吸引區域內客戶，保司須推動有價值的產品設計，中介須與保單持有人建立終身關係。年報全文、摘要及動畫版已上載官網。"
    },
    "why": {
      "sc": "年报是全年监管取向的官方定调，比单条通函更能预示下一年的检查重点。今年把「行为与文化」写在最前，并点名「有价值的产品设计」与「中介与客户的终身关系」，意味着销售流程留痕、售后回访、产品价值审查会比往年更受关注。对 IFA 的直接含义：把「卖完就走」转成「可复查的长期服务」会是硬要求。",
      "tc": "年報是全年監管取向的官方定調，比單條通函更能預示下一年的檢查重點。今年把「行為與文化」寫在最前，並點名「有價值的產品設計」與「中介與客戶的終身關係」，意味著銷售流程留痕、售後回訪、產品價值審查會比往年更受關注。對 IFA 的直接含義：把「賣完就走」轉成「可複查的長期服務」會是硬要求。"
    },
    "actions": {
      "front": {
        "sc": "把「行为与文化」落成三个可查动作：销售过程文件与录音完整、保单生效后 30 天内主动回访并留痕、转保/退保个案写清原因。对高客讲产品价值与保障缺口，不只讲演示回报。",
        "tc": "把「行為與文化」落成三個可查動作：銷售過程文件與錄音完整、保單生效後 30 天內主動回訪並留痕、轉保/退保個案寫清原因。對高客講產品價值與保障缺口，不只講演示回報。"
      },
      "midback": {
        "sc": "用年报主题做 2027 年合规培训主线，把行为与文化指标与投诉率、13 个月续保率、转保率放进同一张复盘表。",
        "tc": "用年報主題做 2027 年合規培訓主線，把行為與文化指標與投訴率、13 個月續保率、轉保率放進同一張覆盤表。"
      },
      "lead": {
        "sc": "研读年报的执法与纪律处分章节，梳理 2027 年可能加码的检查项；留意保监局是否随年报发布新的指引或通函。",
        "tc": "研讀年報的執法與紀律處分章節，梳理 2027 年可能加碼的檢查項；留意保監局是否隨年報發布新的指引或通函。"
      },
      "cross": {
        "sc": "与产品/精算对齐：年报强调有价值的产品设计，产品比较表应突出保障缺口与真实需要，而不是把演示回报放第一位。",
        "tc": "與產品/精算對齊：年報強調有價值的產品設計，產品比較表應突出保障缺口與真實需要，而不是把演示回報放第一位。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
    "source": {
      "sc": "保险业监管局新闻稿（2026-12-09）[EN原文]",
      "tc": "保險業監管局新聞稿（2026-12-09）[EN原文]",
      "lang": "en"
    },
    "boards": ["reg", "market"],
    "themes": ["conduct-culture", "annual-report", "supervision"],
    "tags": {
      "sc": ["保监局", "年报", "行为与文化", "十五五", "监管取向"],
      "tc": ["保監局", "年報", "行為與文化", "十五五", "監管取向"]
    },
    "publishedAt": "2026-12-09",
    "originalUrl": "https://www.ia.org.hk/en/infocenter/press_releases/20261209.html"
  },
  {
    "id": "ia-20261208-mental-health-thematic-study",
    "clusterCount": 2,
    "score": 90,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "ia",
    "contentKind": "press",
    "title": {
      "sc": "保监局发表《香港精神健康与保险》专题研究：门诊保障非标准　点名中介销售点口头拒保",
      "tc": "保監局發表《香港精神健康與保險》專題研究：門診保障非標準　點名中介銷售點口頭拒保"
    },
    "summary": {
      "sc": "保监局 12 月 8 日发表精神健康与保险专题研究，检视 18 家寿险及一般保险公司的 221 份个人医疗保险，覆盖 2025 年个人医疗毛保费约九成。市场以住院精神科为主：自愿医保标准计划住院精神治疗年限额 3 万港元，非自愿医保产品多为 3 万至 8 万、最常见为每年 30 日；门诊精神科并非标准保障。团体医疗方面，仅约 30% 雇主提供门诊、24% 提供住院精神科保障。研究亦记录中介在销售点以口头方式拒绝有精神健康病史的客户、且无书面理由，与保司「个案审理」立场不一致；建议提升核保透明度，并把基础精神健康纳入中介 CPD（两项均属建议、无强制时限）。",
      "tc": "保監局 12 月 8 日發表精神健康與保險專題研究，檢視 18 家壽險及一般保險公司的 221 份個人醫療保險，覆蓋 2025 年個人醫療毛保費約九成。市場以住院精神科為主：自願醫保標準計劃住院精神治療年限額 3 萬港元，非自願醫保產品多為 3 萬至 8 萬、最常見為每年 30 日；門診精神科並非標準保障。團體醫療方面，僅約 30% 僱主提供門診、24% 提供住院精神科保障。研究亦記錄中介在銷售點以口頭方式拒絕有精神健康病史的客戶、且無書面理由，與保司「個案審理」立場不一致；建議提升核保透明度，並把基礎精神健康納入中介 CPD（兩項均屬建議、無強制時限）。"
    },
    "why": {
      "sc": "这是保监局首次把精神健康做成专题研究，并直接点名分销层（中介）行为落差——等于给前线一个明确信号：口头劝退、「唔使报」这类做法属行为风险，且是保司立场之外的自行筛选。同时，门诊精神科保障缺口是明年产品差异化的现成切入点。",
      "tc": "這是保監局首次把精神健康做成專題研究，並直接點名分銷層（中介）行為落差——等於給前線一個明確信號：口頭勸退、「唔使報」這類做法屬行為風險，且是保司立場之外的自行篩選。同時，門診精神科保障缺口是明年產品差異化的現成切入點。"
    },
    "actions": {
      "front": {
        "sc": "客户申报精神健康病史时，一律书面记录并转核保，不得口头劝退或劝客户「先不要报」；向客户说明可个案审理，不要自行判断「一定拒保」。",
        "tc": "客戶申報精神健康病史時，一律書面記錄並轉核保，不得口頭勸退或勸客戶「先不要報」；向客戶說明可個案審理，不要自行判斷「一定拒保」。"
      },
      "midback": {
        "sc": "把精神健康申报流程写进核保问答卡，统一「必须呈交、不得口头筛选」口径；安排一次内部培训，覆盖常见诊断、用药与核保问询。",
        "tc": "把精神健康申報流程寫進核保問答卡，統一「必須呈交、不得口頭篩選」口徑；安排一次內部培訓，覆蓋常見診斷、用藥與核保問詢。"
      },
      "lead": {
        "sc": "跟踪保监局是否把建议转为强制 CPD 要求或正式指引；评估门诊精神科保障是否纳入明年产品比较维度。",
        "tc": "跟蹤保監局是否把建議轉為強制 CPD 要求或正式指引；評估門診精神科保障是否納入明年產品比較維度。"
      },
      "cross": {
        "sc": "与医疗网络/健管伙伴对齐：门诊精神科与心理治疗转介资源，作为医疗计划的增值服务卖点。",
        "tc": "與醫療網絡/健管夥伴對齊：門診精神科與心理治療轉介資源，作為醫療計劃的增值服務賣點。"
      }
    },
    "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 1},
    "source": {
      "sc": "保险业监管局新闻稿（2026-12-08）；研究细节见 Insurance Business Asia 报道 [EN原文]",
      "tc": "保險業監管局新聞稿（2026-12-08）；研究細節見 Insurance Business Asia 報道 [EN原文]",
      "lang": "en"
    },
    "boards": ["product", "reg"],
    "themes": ["mental-health", "health-insurance", "conduct", "cpd"],
    "tags": {
      "sc": ["精神健康", "保监局", "专题研究", "门诊保障", "核保透明度"],
      "tc": ["精神健康", "保監局", "專題研究", "門診保障", "核保透明度"]
    },
    "publishedAt": "2026-12-08",
    "originalUrl": "https://www.ia.org.hk/en/infocenter/press_releases/20261208.html"
  },
  {
    "id": "blue-20261209-gowealth-guaranteed-savings",
    "clusterCount": 1,
    "score": 76,
    "verifyStatus": "verified",
    "sourceTier": "insurer",
    "sourceKey": "insuranceasia",
    "contentKind": "news",
    "title": {
      "sc": "Blue 推 GoWealthGuaranteed 趸缴储蓄：25 年期现金价值全期保证、无非保证红利　主打经纪渠道",
      "tc": "Blue 推 GoWealthGuaranteed 躉繳儲蓄：25 年期現金價值全期保證、無非保證紅利　主打經紀渠道"
    },
    "summary": {
      "sc": "香港虚拟保险公司 Blue 12 月 9 日推出 GoWealthGuaranteed 储蓄保险计划（简称 GoGuaranteed），25 年保单期、单笔趸缴，全期现金价值固定于合约内、不设非保证红利，另设更换受保人/持有人、指定后备受保人及分拆保单等传承弹性（须审批）。同场推出八周年客户推广，并优化原有遗留讯息服务。Blue 经纪及合作分销主管 Mark Wong 表示，新计划强化公司的经纪分销渠道。实际保证水平以保单条款及建议书为准。",
      "tc": "香港虛擬保險公司 Blue 12 月 9 日推出 GoWealthGuaranteed 儲蓄保險計劃（簡稱 GoGuaranteed），25 年保單期、單筆躉繳，全期現金價值固定於合約內、不設非保證紅利，另設更換受保人/持有人、指定後備受保人及分拆保單等傳承彈性（須審批）。同場推出八周年客戶推廣，並優化原有遺留訊息服務。Blue 經紀及合作分銷主管 Mark Wong 表示，新計劃強化公司的經紀分銷渠道。實際保證水平以保單條款及建議書為準。"
    },
    "why": {
      "sc": "虚拟险企开始做「全保证、长年期、趸缴」的类定存产品，并明确走经纪渠道——这是对传统保司分红险在「确定性」维度上的正面竞争。对 IFA 的用处：客户在「保证 vs 非保证」之间犹豫时，多了一个可量化参照；但 25 年锁定与提早退保的现金价值折让必须先讲清，否则日后投诉的风险落在中介身上。",
      "tc": "虛擬險企開始做「全保證、長年期、躉繳」的類定存產品，並明確走經紀渠道——這是對傳統保司分紅險在「確定性」維度上的正面競爭。對 IFA 的用處：客戶在「保證 vs 非保證」之間猶豫時，多了一個可量化參照；但 25 年鎖定與提早退保的現金價值折讓必須先講清，否則日後投訴的風險落在中介身上。"
    },
    "actions": {
      "front": {
        "sc": "面对偏好确定性的客户，可用此产品做「保证 vs 分红」对照，但先讲清 25 年期限与提早退保的现金价值折让，再谈回报，避免单比数字。",
        "tc": "面對偏好確定性的客戶，可用此產品做「保證 vs 分紅」對照，但先講清 25 年期限與提早退保的現金價值折讓，再談回報，避免單比數字。"
      },
      "midback": {
        "sc": "向 Blue 索取经纪渠道准入条件、佣金结构与财务需要审查要求，确认前线是否需额外培训或考试。",
        "tc": "向 Blue 索取經紀渠道准入條件、佣金結構與財務需要審查要求，確認前線是否需額外培訓或考試。"
      },
      "lead": {
        "sc": "观察其他虚拟险企（Bowtie、OneDegree、ZA）是否跟进趸缴保证型产品，判断是否形成新的价格带。",
        "tc": "觀察其他虛擬險企（Bowtie、OneDegree、ZA）是否跟進躉繳保證型產品，判斷是否形成新的價格帶。"
      },
      "cross": {
        "sc": "与银行/独立理财顾问对齐比较口径：保证内部回报率、流动性（退保价值）、传承弹性三项并列，不用单一指标定优劣。",
        "tc": "與銀行/獨立理財顧問對齊比較口徑：保證內部回報率、流動性（退保價值）、傳承彈性三項並列，不用單一指標定優劣。"
      }
    },
    "rolesImpact": {"front": 2, "midback": 1, "lead": 1, "cross": 1},
    "source": {
      "sc": "Insurance Asia（引 Blue 产品公布）[EN原文]",
      "tc": "Insurance Asia（引 Blue 產品公布）[EN原文]",
      "lang": "en"
    },
    "boards": ["product", "insurer"],
    "themes": ["savings", "guaranteed-returns", "virtual-insurer", "broker-channel"],
    "tags": {
      "sc": ["Blue", "储蓄保险", "保证回报", "虚拟保险", "经纪渠道"],
      "tc": ["Blue", "儲蓄保險", "保證回報", "虛擬保險", "經紀渠道"]
    },
    "publishedAt": "2026-12-09T05:45:00+08:00",
    "originalUrl": "https://insuranceasia.com/insurance/news/blue-expands-savings-insurance-portfolio-guaranteed-returns"
  },
  {
    "id": "fwd-private-20261208-singapore-family-office",
    "clusterCount": 1,
    "score": 72,
    "verifyStatus": "verified",
    "sourceTier": "media",
    "sourceKey": "insurancebusinessmag",
    "contentKind": "news",
    "title": {
      "sc": "FWD Private 瞄准新加坡家办客：家办五年增五倍　亚洲高净值仅 15-20% 把寿险纳入财富规划 [EN原文]",
      "tc": "FWD Private 瞄準新加坡家辦客：家辦五年增五倍　亞洲高淨值僅 15-20% 把壽險納入財富規劃 [EN原文]"
    },
    "summary": {
      "sc": "FWD Private 计划 2027 年深化与新加坡服务高净值客户的独立经纪及理财顾问合作。新加坡单一家办数目由 2020 年约 400 间增至 2025 年底逾 2,000 间（金管局书面答复），麦肯锡 2026 年 8 月报告则指仅 15-20% 亚洲高净值人士把寿险纳入财富规划。关键变数是金管局正检讨是否把保险产品纳入家办税务优惠计划的指定投资清单（2025 年 2 月时不合资格，未公布时间表）。FWD Private 新加坡分行现有 Imperial Fortune (SG) 与 Imperial Wealth (SG) 两款指数型万能寿险；集团百慕大业务曾签发 3.18 亿美元单一保单创健力士纪录。",
      "tc": "FWD Private 計劃 2027 年深化與新加坡服務高淨值客戶的獨立經紀及理財顧問合作。新加坡單一家辦數目由 2020 年約 400 間增至 2025 年底逾 2,000 間（金管局書面答覆），麥肯錫 2026 年 8 月報告則指僅 15-20% 亞洲高淨值人士把壽險納入財富規劃。關鍵變數是金管局正檢討是否把保險產品納入家辦稅務優惠計劃的指定投資清單（2025 年 2 月時不合資格，未公布時間表）。FWD Private 新加坡分行現有 Imperial Fortune (SG) 與 Imperial Wealth (SG) 兩款指數型萬能壽險；集團百慕大業務曾簽發 3.18 億美元單一保單創健力士紀錄。"
    },
    "why": {
      "sc": "家办赛道正从「投资管理」转向「财富传承 + 寿险」，且明确以经纪/IFA 为分销载体。若金管局把保险纳入家办税务优惠的指定投资清单，港新两地高客的架构设计会出现新的可比方案——对做跨境高客的 IFA 是提前布局窗口，而不是等政策落地才补课。",
      "tc": "家辦賽道正從「投資管理」轉向「財富傳承 + 壽險」，且明確以經紀/IFA 為分銷載體。若金管局把保險納入家辦稅務優惠的指定投資清單，港新兩地高客的架構設計會出現新的可比方案——對做跨境高客的 IFA 是提前布局窗口，而不是等政策落地才補課。"
    },
    "actions": {
      "front": {
        "sc": "对已有或拟设家办的客户，先做需求再谈产品：寿险在传承架构中的角色（受益人安排、保单拆分、流动性）比回报率更关键。",
        "tc": "對已有或擬設家辦的客戶，先做需求再談產品：壽險在傳承架構中的角色（受益人安排、保單拆分、流動性）比回報率更關鍵。"
      },
      "midback": {
        "sc": "建立家办客服务包：与信托/税务顾问的协作清单、所需文件、跨境申报要点，形成可复用流程。",
        "tc": "建立家辦客服務包：與信託/稅務顧問的協作清單、所需文件、跨境申報要點，形成可複用流程。"
      },
      "lead": {
        "sc": "跟踪金管局指定投资清单检讨结果，评估对香港家办政策（新资本投资者入境计划）竞争力与产品设计的影响。",
        "tc": "跟蹤金管局指定投資清單檢討結果，評估對香港家辦政策（新資本投資者入境計劃）競爭力與產品設計的影響。"
      },
      "cross": {
        "sc": "与新加坡/百慕大平台伙伴对齐：同一客户在两地投保的合规、税务申报与理赔服务差异。",
        "tc": "與新加坡/百慕大平台夥伴對齊：同一客戶在兩地投保的合規、稅務申報與理賠服務差異。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
    "source": {
      "sc": "Insurance Business Asia [EN原文]",
      "tc": "Insurance Business Asia [EN原文]",
      "lang": "en"
    },
    "boards": ["family", "insurer"],
    "themes": ["family-office", "hnw", "life-insurance", "cross-border"],
    "tags": {
      "sc": ["FWD Private", "家族办公室", "高净值", "指数型万能寿险", "新加坡"],
      "tc": ["FWD Private", "家族辦公室", "高淨值", "指數型萬能壽險", "新加坡"]
    },
    "publishedAt": "2026-12-08T21:55:00+08:00",
    "originalUrl": "https://www.insurancebusinessmag.com/asia/news/life-insurance/fwd-private-courts-singapore-hnw-brokers-as-family-office-life-insurance-market-accelerates-600305.aspx"
  },
  {
    "id": "cpihk-20261204-silent-driver-clawback",
    "clusterCount": 1,
    "score": 66,
    "verifyStatus": "verified",
    "sourceTier": "media",
    "sourceKey": "insurancebusinessmag",
    "contentKind": "news",
    "title": {
      "sc": "太保香港获判追回 65.5 万：车主撞车认罪却不报保险　通知条款属先决条件 [EN原文]",
      "tc": "太保香港獲判追回 65.5 萬：車主撞車認罪卻不報保險　通知條款屬先決條件 [EN原文]"
    },
    "summary": {
      "sc": "香港区域法院 12 月 4 日判令一名车主向中国太平洋保险（香港）偿还 655,463 港元。案情：2021 年 3 月沙田火炭路私家车切线撞的士，车主在警署警诫下承认不小心驾驶、其后在裁判法院认罪，但从未通知保险公司，保司 18 个月后才由对方律师信得知。保单第 18(b) 条要求事故后立即通知并转交索赔与传票，属先决条件。依《汽车保险（第三者风险）条例》，保司仍须先赔第三者：的士司机 28.8 万、乘客 20 万，另加自身律师费 16.7 万；法院逐项审查后认定金额合理，故可全额向违约车主追讨。",
      "tc": "香港區域法院 12 月 4 日判令一名車主向中國太平洋保險（香港）償還 655,463 港元。案情：2021 年 3 月沙田火炭路私家車切線撞的士，車主在警署警誡下承認不小心駕駛、其後在裁判法院認罪，但從未通知保險公司，保司 18 個月後才由對方律師信得知。保單第 18(b) 條要求事故後立即通知並轉交索賠與傳票，屬先決條件。依《汽車保險（第三者風險）條例》，保司仍須先賠第三者：的士司機 28.8 萬、乘客 20 萬，另加自身律師費 16.7 萬；法院逐項審查後認定金額合理，故可全額向違約車主追討。"
    },
    "why": {
      "sc": "这是一份可直接用于前线教育的本地判例：不报案的代价不只是被拒赔，还会被反向追讨全部赔款与讼费。对做车险与团体车队的同事，是最有说服力的「通知义务」教材——比讲条款有效得多。",
      "tc": "這是一份可直接用於前線教育的本地判例：不報案的代價不只是被拒賠，還會被反向追討全部賠款與訟費。對做車險與團體車隊的同事，是最有說服力的「通知義務」教材——比講條款有效得多。"
    },
    "actions": {
      "front": {
        "sc": "车险客户出险后 24 小时内书面通知保司并保留记录；明确提醒客户，即使私下和解或已在法庭认罪，仍须报保司。",
        "tc": "車險客戶出險後 24 小時內書面通知保司並保留記錄；明確提醒客戶，即使私下和解或已在法庭認罪，仍須報保司。"
      },
      "midback": {
        "sc": "把「事故通知与文件转交」做成车险理赔一页清单，纳入客户交接与年度提醒。",
        "tc": "把「事故通知與文件轉交」做成車險理賠一頁清單，納入客戶交接與年度提醒。"
      },
      "lead": {
        "sc": "留意同类判例是否形成追偿趋势，尤其对车队与商用车的核保问询与条款解释影响。",
        "tc": "留意同類判例是否形成追償趨勢，尤其對車隊與商用車的核保問詢與條款解釋影響。"
      },
      "cross": {
        "sc": "与理赔/法律同事对齐：私家车与商用车保单通知条款表述差异，统一对外解释口径。",
        "tc": "與理賠/法律同事對齊：私家車與商用車保單通知條款表述差異，統一對外解釋口徑。"
      }
    },
    "rolesImpact": {"front": 2, "midback": 2, "lead": 1, "cross": 1},
    "source": {
      "sc": "Insurance Business Asia [EN原文]",
      "tc": "Insurance Business Asia [EN原文]",
      "lang": "en"
    },
    "boards": ["market"],
    "themes": ["claims", "motor", "litigation", "policy-conditions"],
    "tags": {
      "sc": ["太保香港", "车险", "通知义务", "追偿", "区域法院"],
      "tc": ["太保香港", "車險", "通知義務", "追償", "區域法院"]
    },
    "publishedAt": "2026-12-08T22:33:00+08:00",
    "originalUrl": "https://www.insurancebusinessmag.com/asia/news/legal-insights/confess-convict-vanish-insurer-claws-back-hk655000-from-silent-driver-600316.aspx"
  },
  {
    "id": "msamlin-20261209-kanata-re-cat-bond",
    "clusterCount": 1,
    "score": 62,
    "verifyStatus": "verified",
    "sourceTier": "media",
    "sourceKey": "insuranceasia",
    "contentKind": "news",
    "title": {
      "sc": "MS Amlin 首只巨灾债券超额认购五成至 1.5 亿美元　Kanata Re 2026-1 覆盖美加风暴地震与欧洲风灾 [EN原文]",
      "tc": "MS Amlin 首隻巨災債券超額認購五成至 1.5 億美元　Kanata Re 2026-1 覆蓋美加風暴地震與歐洲風災 [EN原文]"
    },
    "summary": {
      "sc": "Lloyd's 保险公司 MS Amlin 完成首只巨灾债券 Kanata Re 2026-1，规模由原定 1 亿美元上调 50% 至 1.5 亿美元，透过 Gallagher Re 的 Arthur Re 平台发行，提供四年期再保保障，覆盖美国命名风暴、美国与加拿大地震及欧洲风暴。集团在新加坡另有 2021 年起的 Phoenix Re 侧挂计划，经六次年度续期已增至 1.15 亿美元，2027 年新版本筹备中。债券名称取自日语「彼岸」，反映其由日本 MS&AD 保险集团持有。",
      "tc": "Lloyd's 保險公司 MS Amlin 完成首隻巨災債券 Kanata Re 2026-1，規模由原定 1 億美元上調 50% 至 1.5 億美元，透過 Gallagher Re 的 Arthur Re 平台發行，提供四年期再保保障，覆蓋美國命名風暴、美國與加拿大地震及歐洲風暴。集團在新加坡另有 2021 年起的 Phoenix Re 側掛計劃，經六次年度續期已增至 1.15 億美元，2027 年新版本籌備中。債券名稱取自日語「彼岸」，反映其由日本 MS&AD 保險集團持有。"
    },
    "why": {
      "sc": "ILS/侧挂与巨灾债券的定价与超额认购情况，是亚洲再保供给与巨灾风险定价的先行指标。香港今年 10 月刚迎来首宗侧挂发行，观察这类交易能否延续到港，对做财产与巨灾再保的经纪有参考价值——续保谈判前先知道钱在往哪走。",
      "tc": "ILS/側掛與巨災債券的定價與超額認購情況，是亞洲再保供給與巨災風險定價的先行指標。香港今年 10 月剛迎來首宗側掛發行，觀察這類交易能否延續到港，對做財產與巨災再保的經紀有參考價值——續保談判前先知道錢在往哪走。"
    },
    "actions": {
      "front": {
        "sc": "对巨灾高风险财产险客户，提前了解再保成本变动对续保价格的影响，做预期管理，避免续保时才解释加价。",
        "tc": "對巨災高風險財產險客戶，提前了解再保成本變動對續保價格的影響，做預期管理，避免續保時才解釋加價。"
      },
      "midback": {
        "sc": "把 ILS 发行规模与超额认购列入季度再保市场简报，作为续保谈判的背景资料。",
        "tc": "把 ILS 發行規模與超額認購列入季度再保市場簡報，作為續保談判的背景資料。"
      },
      "lead": {
        "sc": "跟踪香港 ILS 市场是否出现第二宗侧挂/巨灾债，评估监管推动 ILS 的成效与本地发行人参与度。",
        "tc": "跟蹤香港 ILS 市場是否出現第二宗側掛/巨災債，評估監管推動 ILS 的成效與本地發行人參與度。"
      },
      "cross": {
        "sc": "与再保经纪对齐：亚洲风险的触发条款与建模差异，判断相关结构能否纳入本地方案。",
        "tc": "與再保經紀對齊：亞洲風險的觸發條款與建模差異，判斷相關結構能否納入本地方案。"
      }
    },
    "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 2},
    "source": {
      "sc": "Insurance Asia [EN原文]",
      "tc": "Insurance Asia [EN原文]",
      "lang": "en"
    },
    "boards": ["market"],
    "themes": ["ils", "reinsurance", "cat-bond"],
    "tags": {
      "sc": ["巨灾债券", "MS Amlin", "ILS", "再保险", "侧挂"],
      "tc": ["巨災債券", "MS Amlin", "ILS", "再保險", "側掛"]
    },
    "publishedAt": "2026-12-09T05:30:00+08:00",
    "originalUrl": "https://insuranceasia.com/insurance/news/ms-amlin-secures-150m-in-debut-catastrophe-bond"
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
    note = ("2026-12-09 19:08 ia-doc-watch（通函/指引 73 条无新增）；新闻稿 HTML 仍 CF 拦截，改经 DS fetch "
            "确认新增两稿：9/12 年报 2025-26、8/12 精神健康专题研究；已入库 official+verified")
    for k in ("ia", "ia_press", "ia_circular"):
        if k in c.get("sources", {}) and isinstance(c["sources"][k], dict):
            c["sources"][k]["health"] = "ok"
            c["sources"][k]["note"] = note
    if "manulife" in c.get("sources", {}):
        c["sources"]["manulife"]["health"] = "warn"
        c["sources"]["manulife"]["note"] = "2026-12-09 19:08 新闻室返回 HTTP 403，本轮未能核对；最近一条仍为 11/2026"
    if "hkfi" in c.get("sources", {}):
        c["sources"]["hkfi"]["health"] = "warn"
        c["sources"]["hkfi"]["note"] = "2026-12-09 19:08 /en/media-centre/press-release 返回 404，站点改版，待更新 URL"
    lc.write_text(json.dumps(c, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"inserted {len(new)} items; total {len(d['items'])}; lastCheck {NOW}")
    for i in new:
        print("-", i["id"])


if __name__ == "__main__":
    main()
