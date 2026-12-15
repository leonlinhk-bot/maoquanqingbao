#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12 月度 AI 与保险科技扫描（12-01 任务补跑）：插入 5 条新条目 + 回写 insurtech last-check。"""
import json, datetime

TZ = datetime.timezone(datetime.timedelta(hours=8))
now = datetime.datetime.now(TZ)
now_iso = now.strftime("%Y-%m-%dT%H:%M:%S+08:00")

NEW_ITEMS = [
    {
        "id": "insurtech-weibao-samsung-ai-claims-20261214",
        "clusterCount": 1,
        "score": 76,
        "verifyStatus": "pending",
        "sourceTier": "insurer",
        "sourceKey": "jjckb",
        "title": {
            "sc": "腾讯微保×三星财险「AI核赔」上线　平均10秒出结果、门诊结案时效缩至0.1天",
            "tc": "騰訊微保×三星財險「AI核賠」上線　平均10秒出結果、門診結案時效縮至0.1天"
        },
        "summary": {
            "sc": "腾讯微保与三星财险共建的「AI核赔」正式上线：将核赔规则前置，融合大模型、OCR、产品规则库及ICD／医院／医保「三库」，用户提交报案后秒级完成票据识别、核责、风控与理算。平台称平均10秒输出核赔结果、最快4秒，95%案件30秒内完成理算，准确率98%以上；门诊总结案时效由0.6天降至0.1天、赔款最快10分钟到账，大额、复杂及争议案件仍由人工深度介入。AI智能报案已覆盖超百款人身险产品，截至2026年11月累计协助70万件报案。",
            "tc": "騰訊微保與三星財險共建的「AI核賠」正式上線：將核賠規則前置，融合大模型、OCR、產品規則庫及ICD／醫院／醫保「三庫」，用戶提交報案後秒級完成票據識別、核責、風控與理算。平台稱平均10秒輸出核賠結果、最快4秒，95%案件30秒內完成理算，準確率98%以上；門診總結案時效由0.6天降至0.1天、賠款最快10分鐘到賬，大額、複雜及爭議案件仍由人工深度介入。AI智能報案已覆蓋超百款人身險產品，截至2026年11月累計協助70萬件報案。"
        },
        "why": {
            "sc": "这是「规则前置＋人机协同」把核赔从人工比单变成秒级预审的可核数字案例：AI做标准化门诊件、人做疑难争议，正是理赔自动化最该讲清的边界；内地平台＋保司共建模式，对香港保司与中介谈AI理赔分工有直接参考。",
            "tc": "這是「規則前置＋人機協同」把核賠從人工比單變成秒級預審的可核數字案例：AI做標準化門診件、人做疑難爭議，正是理賠自動化最該講清的邊界；內地平台＋保司共建模式，對香港保司與中介談AI理賠分工有直接參考。"
        },
        "actions": {
            "front": {
                "sc": "向客户说明AI快赔与人工复核的分工：简单门诊件快、复杂争议仍有人看",
                "tc": "向客戶說明AI快賠與人工覆核的分工：簡單門診件快、複雜爭議仍有人看"
            },
            "midback": {
                "sc": "对标「报案端AI预审＋核赔端规则前置」的理赔流程设计",
                "tc": "對標「報案端AI預審＋核賠端規則前置」的理賠流程設計"
            },
            "lead": {
                "sc": "内地平台与保司共建AI核赔的节奏参考",
                "tc": "內地平台與保司共建AI核賠的節奏參考"
            },
            "cross": {}
        },
        "rolesImpact": {"front": 1, "midback": 3, "lead": 2, "cross": 1},
        "source": {"sc": "经济参考网", "lang": "zh"},
        "boards": ["tech", "insurer"],
        "themes": ["ai", "claims", "insurtech"],
        "tags": {
            "sc": ["腾讯微保", "三星财险", "AI核赔", "理赔自动化", "10秒"],
            "tc": ["騰訊微保", "三星財險", "AI核賠", "理賠自動化", "10秒"]
        },
        "contentKind": "press",
        "publishedAt": "2026-12-14T14:27:00+08:00",
        "originalUrl": "http://jjckb.xinhuanet.com/20261214/e94f30209fec4600b26ab3262550d138/c.html",
        "ingestedAt": now_iso,
        "contentRole": {"sc": "本站导读", "tc": "本站導讀"},
        "featured": False,
        "evergreen": False
    },
    {
        "id": "aihk-know-your-agent-guidelines-20261210",
        "clusterCount": 1,
        "score": 72,
        "verifyStatus": "pending",
        "sourceTier": "pro",
        "sourceKey": "aihk",
        "title": {
            "sc": "香港人工智能协会发布「认识你的代理」指引　AI代理须建名册、定权限、重大行动留人拍板",
            "tc": "香港人工智能協會發布「認識你的代理」指引　AI代理須建名冊、定權限、重大行動留人拍板"
        },
        "summary": {
            "sc": "香港人工智能协会（AIHK）在年会上提出自愿性「Know Your Agent」指引：机构须为重要AI代理建立清单、指定责任人，并在部署前审批权限；涉及金融交易、敏感对外通讯等重大行动须获人工授权；同时须备有经测试的暂停代理与故障恢复程序，不应仅因试点成功就下放更大自主权。AXA香港及澳门Gary Ho指，须区分「推进个案」与「影响客户结果的决定」。指引出台之际，金管局金融学院11月报告显示13%金融机构已落地代理式AI、56%计划采用。",
            "tc": "香港人工智能協會（AIHK）在年會上提出自願性「Know Your Agent」指引：機構須為重要AI代理建立清單、指定責任人，並在部署前審批權限；涉及金融交易、敏感對外通訊等重大行動須獲人工授權；同時須備有經測試的暫停代理與故障恢復程序，不應僅因試點成功就下放更大自主權。AXA香港及澳門Gary Ho指，須區分「推進個案」與「影響客戶結果的決定」。指引出台之際，金管局金融學院11月報告顯示13%金融機構已落地代理式AI、56%計劃採用。"
        },
        "why": {
            "sc": "代理式AI的治理正在从「要不要用」转成「谁能授权它做什么」。AIHK这套「建名册、定权限、人工拍板」三件事，正好是保司与中介落地AI代理时最常漏的环节，也与MAS的「认识你的代理」思路同向，可作为内部AI治理清单的现成框架。",
            "tc": "代理式AI的治理正在從「要不要用」轉成「誰能授權它做什麼」。AIHK這套「建名冊、定權限、人工拍板」三件事，正好是保司與中介落地AI代理時最常漏的環節，也與MAS的「認識你的代理」思路同向，可作為內部AI治理清單的現成框架。"
        },
        "actions": {
            "front": {
                "sc": "客户问「AI会不会替你决定」：讲清哪些步骤系统只推进、哪些必须持牌人拍板",
                "tc": "客戶問「AI會不會替你決定」：講清哪些步驟系統只推進、哪些必須持牌人拍板"
            },
            "midback": {
                "sc": "按「名册—责任人—权限审批—暂停程序」四件套自查团队AI工具",
                "tc": "按「名冊—責任人—權限審批—暫停程序」四件套自查團隊AI工具"
            },
            "lead": {
                "sc": "把AI代理权限分级写入团队制度，别等监管硬性要求",
                "tc": "把AI代理權限分級寫入團隊制度，別等監管硬性要求"
            },
            "cross": {}
        },
        "rolesImpact": {"front": 2, "midback": 3, "lead": 2, "cross": 1},
        "source": {"sc": "Insurance Business Asia（引 AIHK）", "lang": "en"},
        "boards": ["reg", "tech"],
        "themes": ["ai-governance", "agentic-ai", "reg"],
        "tags": {
            "sc": ["AI代理", "Know Your Agent", "AIHK", "人工监督", "AI治理"],
            "tc": ["AI代理", "Know Your Agent", "AIHK", "人工監督", "AI治理"]
        },
        "contentKind": "news",
        "publishedAt": "2026-12-10",
        "originalUrl": "https://www.insurancebusinessmag.com/asia/news/technology/hong-kong-ai-guidelines-call-for-human-oversight-of-insurance-decisions-600535.aspx",
        "ingestedAt": now_iso,
        "contentRole": {"sc": "本站导读", "tc": "本站導讀"},
        "featured": False,
        "evergreen": False
    },
    {
        "id": "obin-series-a-28m-20261208",
        "clusterCount": 1,
        "score": 72,
        "verifyStatus": "pending",
        "sourceTier": "pro",
        "sourceKey": "obin",
        "title": {
            "sc": "代理式AI平台Obin完成2,800万美元A轮　纽约人寿战略投资、累计融资3,500万",
            "tc": "代理式AI平台Obin完成2,800萬美元A輪　紐約人壽戰略投資、累計融資3,500萬"
        },
        "summary": {
            "sc": "纽约金融AI代理平台Obin 12月8日宣布完成2,800万美元A轮，由Peak XV Partners领投，纽约人寿（New York Life）战略投资、旧股东Motive Partners跟投，累计融资3,500万美元。平台面向受监管金融机构，覆盖核保、理赔、组合监控等场景；强调「模型负责阅读、金融编译器负责决定」，让代理在机构自身治理与模型风险框架内运行，强化审计与跨云／跨模型可移植性。纽约人寿CIO Deepa Soni称已将其列为战略AI伙伴。资金用于把代理从试点推入多部门生产环境。",
            "tc": "紐約金融AI代理平台Obin 12月8日宣布完成2,800萬美元A輪，由Peak XV Partners領投，紐約人壽（New York Life）戰略投資、舊股東Motive Partners跟投，累計融資3,500萬美元。平台面向受監管金融機構，覆蓋核保、理賠、組合監控等場景；強調「模型負責閱讀、金融編譯器負責決定」，讓代理在機構自身治理與模型風險框架內運行，強化審計與跨雲／跨模型可移植性。紐約人壽CIO Deepa Soni稱已將其列為戰略AI夥伴。資金用於把代理從試點推入多部門生產環境。"
        },
        "why": {
            "sc": "保险公司直接下场做战略投资者，选的是「受治理的代理式AI」而非单点工具——反映保司采购逻辑从「买copilot」转向「要能进生产、可审计的代理平台」。对评估香港保司同类采购与供应商格局有参考。",
            "tc": "保險公司直接下場做戰略投資者，選的是「受治理的代理式AI」而非單點工具——反映保司採購邏輯從「買copilot」轉向「要能進生產、可審計的代理平台」。對評估香港保司同類採購與供應商格局有參考。"
        },
        "actions": {
            "front": {},
            "midback": {
                "sc": "代理平台选型看三件事：治理与审计、模型可换、权限边界",
                "tc": "代理平台選型看三件事：治理與審計、模型可換、權限邊界"
            },
            "lead": {
                "sc": "保险AI融资与保司战略投资动向观察",
                "tc": "保險AI融資與保司戰略投資動向觀察"
            },
            "cross": {}
        },
        "rolesImpact": {"front": 0, "midback": 2, "lead": 2, "cross": 0},
        "source": {"sc": "Obin / Insurance Innovation Reporter", "lang": "en"},
        "boards": ["tech", "market"],
        "themes": ["agentic-ai", "insurtech", "funding"],
        "tags": {
            "sc": ["Obin", "代理式AI", "纽约人寿", "A轮融资", "保险科技"],
            "tc": ["Obin", "代理式AI", "紐約人壽", "A輪融資", "保險科技"]
        },
        "contentKind": "news",
        "publishedAt": "2026-12-08",
        "originalUrl": "https://www.obin.ai/blog/obin-raises-35m-series-a",
        "ingestedAt": now_iso,
        "contentRole": {"sc": "本站导读", "tc": "本站導讀"},
        "featured": False,
        "evergreen": False
    },
    {
        "id": "veridox-seed-6-5m-ai-claims-fraud-20261201",
        "clusterCount": 1,
        "score": 70,
        "verifyStatus": "pending",
        "sourceTier": "pro",
        "sourceKey": "veridox",
        "title": {
            "sc": "英国Veridox完成650万美元种子轮　以AI对抗AI伪造理赔证据、设「AI法庭」审查真伪",
            "tc": "英國Veridox完成650萬美元種子輪　以AI對抗AI偽造理賠證據、設「AI法庭」審查真偽"
        },
        "summary": {
            "sc": "曼彻斯特保险科技Veridox 12月1日宣布完成650万美元种子轮，由NPIF II–PXN Equity Finance领投，Outward VC、Seed X、Haatch参与，累计融资780万美元。平台在理赔材料进入调查员前自动检查文件与图片的元数据、压缩痕迹等，筛出疑似篡改或AI生成的高风险个案；其「AI Courtroom」由控辩双方AI代理各自举证、再由AI「法官」判断证据真伪，最终结论仍由人决定。客户包括加拿大Wawanesa Mutual、第三方理赔管理商及律所Kennedys、DAC Beachcroft。引Aviva 2026年6月数据：其品牌疑似理赔欺诈达2.33亿英镑，诈骗者越来越多使用AI生成图片与文件。",
            "tc": "曼徹斯特保險科技Veridox 12月1日宣布完成650萬美元種子輪，由NPIF II–PXN Equity Finance領投，Outward VC、Seed X、Haatch參與，累計融資780萬美元。平台在理賠材料進入調查員前自動檢查文件與圖片的元數據、壓縮痕跡等，篩出疑似篡改或AI生成的高風險個案；其「AI Courtroom」由控辯雙方AI代理各自舉證、再由AI「法官」判斷證據真偽，最終結論仍由人決定。客戶包括加拿大Wawanesa Mutual、第三方理賠管理商及律所Kennedys、DAC Beachcroft。引Aviva 2026年6月數據：其品牌疑似理賠欺詐達2.33億英鎊，詐騙者越來越多使用AI生成圖片與文件。"
        },
        "why": {
            "sc": "生成式AI让假照片、假单据的成本趋近于零，理赔风控的攻防已变成「AI对AI」。这个案例把筛查放在调查员之前、把可解释证据留给法庭，正好回答「AI参与拒赔如何自证」；Aviva的2.33亿英镑数字也说明这不是未来问题。",
            "tc": "生成式AI讓假照片、假單據的成本趨近於零，理賠風控的攻防已變成「AI對AI」。這個案例把篩查放在調查員之前、把可解釋證據留給法庭，正好回答「AI參與拒賠如何自證」；Aviva的2.33億英鎊數字也說明這不是未來問題。"
        },
        "actions": {
            "front": {
                "sc": "提醒客户：理赔照片与单据请保留原件，AI筛查会看元数据",
                "tc": "提醒客戶：理賠照片與單據請保留原件，AI篩查會看元數據"
            },
            "midback": {
                "sc": "理赔反欺诈流程评估「材料真伪筛查」环节的投入",
                "tc": "理賠反欺詐流程評估「材料真偽篩查」環節的投入"
            },
            "lead": {
                "sc": "AI伪造证据对理赔成本与拒赔争议的影响",
                "tc": "AI偽造證據對理賠成本與拒賠爭議的影響"
            },
            "cross": {}
        },
        "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 0},
        "source": {"sc": "Tech.eu / PXN Ventures", "lang": "en"},
        "boards": ["tech", "market"],
        "themes": ["insurtech", "funding", "fraud"],
        "tags": {
            "sc": ["Veridox", "AI伪造", "理赔反欺诈", "种子轮", "AI法庭"],
            "tc": ["Veridox", "AI偽造", "理賠反欺詐", "種子輪", "AI法庭"]
        },
        "contentKind": "news",
        "publishedAt": "2026-12-01",
        "originalUrl": "https://tech.eu/2026/12/01/veridox-raises-65m-to-scale-ai-powered-fraud-prevention-and-expand-across-canada-and-europe/",
        "ingestedAt": now_iso,
        "contentRole": {"sc": "本站导读", "tc": "本站導讀"},
        "featured": False,
        "evergreen": False
    },
    {
        "id": "belairdirect-chatgpt-auto-quote-20261211",
        "clusterCount": 1,
        "score": 75,
        "verifyStatus": "pending",
        "sourceTier": "insurer",
        "sourceKey": "belairdirect",
        "title": {
            "sc": "加拿大belairdirect成首间在ChatGPT内提供车险报价的保司　插件直连报价引擎、投保仍回官网或电话",
            "tc": "加拿大belairdirect成首間在ChatGPT內提供車險報價的保司　插件直連報價引擎、投保仍回官網或電話"
        },
        "summary": {
            "sc": "Intact Financial旗下belairdirect 12月11日推出ChatGPT插件，成为加拿大首间可在ChatGPT内完成车险报价的保险公司：安大略省单一车辆、单一驾驶人的合资格客户可在对话中逐条回答、核对并确认资料后取得报价；插件直连其安全报价工具，内置所需同意与披露。ChatGPT只做报价，客户仍须转往belairdirect.com或电话完成投保。公司称这是其十年AI投资的延伸，下一步扩至其他省份与家居保险。业界视为保险分销进入「对话式AI入口」的首个北美实例。",
            "tc": "Intact Financial旗下belairdirect 12月11日推出ChatGPT插件，成為加拿大首間可在ChatGPT內完成車險報價的保險公司：安大略省單一車輛、單一駕駛人的合資格客戶可在對話中逐條回答、核對並確認資料後取得報價；插件直連其安全報價工具，內置所需同意與披露。ChatGPT只做報價，客戶仍須轉往belairdirect.com或電話完成投保。公司稱這是其十年AI投資的延伸，下一步擴至其他省份與家居保險。業界視為保險分銷進入「對話式AI入口」的首個北美實例。"
        },
        "why": {
            "sc": "分销入口的迁移信号：客户已经在ChatGPT里问保险，保司开始把「报价」放进对话界面，但把「成交」留在受监管渠道。对中介的意义不是被替代，而是「被比较的方式」变了——报价透明化后，专业价值要落在解释条款、核保沟通与售后。",
            "tc": "分銷入口的遷移信號：客戶已經在ChatGPT裡問保險，保司開始把「報價」放進對話界面，但把「成交」留在受監管渠道。對中介的意義不是被替代，而是「被比較的方式」變了——報價透明化後，專業價值要落在解釋條款、核保溝通與售後。"
        },
        "actions": {
            "front": {
                "sc": "客户拿着ChatGPT报价来问：把「报价≠承保」讲清，重点比条款与除外",
                "tc": "客戶拿著ChatGPT報價來問：把「報價≠承保」講清，重點比條款與除外"
            },
            "midback": {
                "sc": "渠道合规评估：对话式AI入口的同意、披露与身份验证要求",
                "tc": "渠道合規評估：對話式AI入口的同意、披露與身份驗證要求"
            },
            "lead": {
                "sc": "关注AI入口对获客与比价流程的重塑",
                "tc": "關注AI入口對獲客與比價流程的重塑"
            },
            "cross": {}
        },
        "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 0},
        "source": {"sc": "belairdirect（CNW）", "lang": "en"},
        "boards": ["tech", "insurer"],
        "themes": ["ai", "distribution", "insurtech"],
        "tags": {
            "sc": ["belairdirect", "ChatGPT", "车险报价", "对话式AI", "分销渠道"],
            "tc": ["belairdirect", "ChatGPT", "車險報價", "對話式AI", "分銷渠道"]
        },
        "contentKind": "press",
        "publishedAt": "2026-12-11",
        "originalUrl": "https://www.newswire.ca/news-releases/belairdirect-becomes-first-canadian-auto-insurer-to-offer-auto-insurance-quoting-in-chatgpt-827986745.html",
        "ingestedAt": now_iso,
        "contentRole": {"sc": "本站导读", "tc": "本站導讀"},
        "featured": False,
        "evergreen": False
    }
]

# --- 1. live-items.json ---
path = "data/live-items.json"
data = json.load(open(path, encoding="utf-8"))
existing_ids = {it["id"] for it in data["items"]}
existing_urls = {it.get("originalUrl", "") for it in data["items"]}
added = []
for it in NEW_ITEMS:
    if it["id"] in existing_ids or it["originalUrl"] in existing_urls:
        print("SKIP (dup):", it["id"])
        continue
    data["items"].insert(0, it)
    added.append(it["id"])

data["meta"]["itemCount"] = len(data["items"])
data["meta"]["generatedAt"] = now_iso
data["meta"]["windowNote"] = {
    "sc": f"本库{len(data['items'])}条。含12月15日月度AI与保险科技扫描（12-01 任务补跑）+{len(added)}条。",
    "tc": f"本庫{len(data['items'])}條。含12月15日月度AI與保險科技掃描（12-01 任務補跑）+{len(added)}條。"
}
json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"INSERTED {len(added)} items; total now {len(data['items'])}")
for a in added:
    print(" +", a)

# --- 2. last-check.json ---
lc_path = "data/last-check.json"
lc = json.load(open(lc_path, encoding="utf-8"))
if "insurtech" in lc.get("sources", {}):
    lc["sources"]["insurtech"]["last"] = now_iso
    lc["sources"]["insurtech"]["note"] = (
        f"{now_iso[:16]} 月度AI与保险科技扫描（12-01任务补跑）："
        "新增5条（微保×三星AI核赔、AIHK Know Your Agent指引、Obin A轮、Veridox种子轮、belairdirect ChatGPT报价）。"
    )
lc["lastCheck"] = now_iso
json.dump(lc, open(lc_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(f"last-check.json insurtech.last -> {now_iso}")
