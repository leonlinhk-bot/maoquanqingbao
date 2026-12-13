#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-13 21:08 轮次：补录 2 条 Insurance Business Asia 遗漏稿 + 回写 last-check。

背景：12-12 21:08 轮次以 InsuranceAsia/IAN RSS 覆盖，未复核 IB Asia 列表页；
IB Asia 12-11 两篇（J-ICS 百慕大整批再保、智能代理分单）在库内无对应条目，
按原文真实日期（12-11）补录，不标成今天。
"""
import json, datetime, io, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
now = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()

items_path = os.path.join(BASE, 'data', 'live-items.json')
d = json.load(open(items_path, encoding='utf-8'))
items = d['items']

new_items = [
{
 "id": "ib-20261211-japan-jics-bermuda-block-reinsurance",
 "clusterCount": 1,
 "score": 70,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "insurancebusinessmag",
 "contentKind": "news",
 "title": {
  "sc": "日本 J-ICS 生效催生「整批再保」潮：寿险准备金迁往百慕大　可交易规模估 1,500–3,000 亿美元 [EN原文]",
  "tc": "日本 J-ICS 生效催生「整批再保」潮：壽險準備金遷往百慕大　可交易規模估 1,500–3,000 億美元 [EN原文]"
 },
 "summary": {
  "sc": "日本金融厅以经济价值为基础的 J-ICS 取代旧偿付能力框架，自 2026 年 3 月 31 日止财政年度起适用，按 99.5% 置信水平校准，对利率、退保与资产负债错配更敏感。整批再保（block reinsurance）因此成为主要资本释放工具：Taiyo Life 与 Fortitude 约 40 亿美元（2025 年 3 月）、日本邮政保险与 Talcott 36 亿美元；2026 年 11 月日本邮政再以约 5.07 亿美元投资 Scor 管理的百慕大载体，覆盖约 188 亿美元准备金的长寿风险。T&D 控股 12 月 8 日董事会批准最多 2.31 亿美元入股 Sconset Reinsurance II（承接安联北美固定指数年金业务一部分）。日本已占百慕大长期再保分入业务的 11%（美国 82%，Biltir 数据）；Freshfields 估计日本约 3 万亿美元寿险准备金中 5–10%（1,500–3,000 亿美元）未来五年可能交易。日本金融厅 2026 年 7 月已修订再保监管指引，收紧交易对手风险与「回拨」（recapture）审查。",
  "tc": "日本金融廳以經濟價值為基礎的 J-ICS 取代舊償付能力框架，自 2026 年 3 月 31 日止財政年度起適用，按 99.5% 置信水平校準，對利率、退保與資產負債錯配更敏感。整批再保（block reinsurance）因此成為主要資本釋放工具：Taiyo Life 與 Fortitude 約 40 億美元（2025 年 3 月）、日本郵政保險與 Talcott 36 億美元；2026 年 11 月日本郵政再以約 5.07 億美元投資 Scor 管理的百慕大載體，覆蓋約 188 億美元準備金的長壽風險。T&D 控股 12 月 8 日董事會批准最多 2.31 億美元入股 Sconset Reinsurance II（承接安聯北美固定指數年金業務一部分）。日本已佔百慕大長期再保分入業務的 11%（美國 82%，Biltir 數據）；Freshfields 估計日本約 3 萬億美元壽險準備金中 5–10%（1,500–3,000 億美元）未來五年可能交易。日本金融廳 2026 年 7 月已修訂再保監管指引，收緊交易對手風險與「回撥」（recapture）審查。"
 },
 "why": {
  "sc": "这是香港的镜像案例：本地 RBC 修订 2026-12-31 生效，同样以资本效率为导向。日本经验说明规则一改，整批再保与离岸载体就从个别交易变成结构性需求——理解「离岸再保 → 回拨风险 → 保单履约」这条链，才能判断保司资本动作对产品定价与长期履约的含义。",
  "tc": "這是香港的鏡像案例：本地 RBC 修訂 2026-12-31 生效，同樣以資本效率為導向。日本經驗說明規則一改，整批再保與離岸載體就從個別交易變成結構性需求——理解「離岸再保 → 回撥風險 → 保單履約」這條鏈，才能判斷保司資本動作對產品定價與長期履約的含義。"
 },
 "actions": {
  "front": {
   "sc": "客户问「保司把旧保单转去百慕大再保」时，讲清三件事：保单条款与权益不因再保改变；再保安排是为释放资本；极端情况下存在回拨，风险最终仍回到原保司。",
   "tc": "客戶問「保司把舊保單轉去百慕大再保」時，講清三件事：保單條款與權益不因再保改變；再保安排是為釋放資本；極端情況下存在回撥，風險最終仍回到原保司。"
  },
  "midback": {
   "sc": "把「再保交易对手与回拨安排」纳入保司尽调清单，作为长期履约能力的观察项，而非只看评级。",
   "tc": "把「再保交易對手與回撥安排」納入保司盡調清單，作為長期履約能力的觀察項，而非只看評級。"
  },
  "lead": {
   "sc": "跟踪香港 RBC 修订 12-31 生效后，是否出现同类整批再保或离岸转分案例，提前准备对客解释口径。",
   "tc": "跟蹤香港 RBC 修訂 12-31 生效後，是否出現同類整批再保或離岸轉分案例，提前準備對客解釋口徑。"
  },
  "cross": {
   "sc": "与精算/再保同事对齐：整批再保对分红保单红利水平与保证给付的潜在影响边界。",
   "tc": "與精算/再保同事對齊：整批再保對分紅保單紅利水平與保證給付的潛在影響邊界。"
  }
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Business Asia [EN原文]", "tc": "Insurance Business Asia [EN原文]", "lang": "en"},
 "boards": ["market"],
 "themes": ["reinsurance", "capital", "offshore", "apac"],
 "tags": {
  "sc": ["J-ICS", "整批再保", "百慕大", "T&D", "回拨风险"],
  "tc": ["J-ICS", "整批再保", "百慕大", "T&D", "回撥風險"]
 },
 "publishedAt": "2026-12-11T21:56:00+08:00",
 "originalUrl": "https://www.insurancebusinessmag.com/asia/news/life-insurance/japans-life-insurers-accelerate-bermuda-reinsurance-push-under-new-capital-rules-600843.aspx"
},
{
 "id": "ib-20261211-agentic-ai-submission-triage",
 "clusterCount": 1,
 "score": 71,
 "verifyStatus": "verified",
 "sourceTier": "media",
 "sourceKey": "insurancebusinessmag",
 "contentKind": "research",
 "title": {
  "sc": "日内瓦协会：智能代理已进入核保分单、理赔与客服生产环境　71% 保司仍要求逐案人工放行 [EN原文]",
  "tc": "日內瓦協會：智能代理已進入核保分單、理賠與客服生產環境　71% 保司仍要求逐案人工放行 [EN原文]"
 },
 "summary": {
  "sc": "日内瓦协会 2026 年 12 月报告调查 53 家保险与再保机构（2026 年 5–8 月，亚太占 26%）：分单（submission triage）、理赔处理、客服是智能代理部署最集中的三条工作流，多数受访者已走出试点进入实际运营。三分之二采用者称有正回报——逾八成生产力提升、约一半成本下降、约四分之一收入增长；但仅约一半认为决策质量或客户体验有改善，原因是多数只把既有流程自动化，未改变决策所依据的信息。71% 的采用者要求最自主的场景仍须逐案人工批准。三年内 42% 预期智能代理成为核心能力、另 34% 预期规模化，瓶颈在流程重构与人才。香港保监局 GenA.I. Sandbox++ 已把主要保司纳入受监督环境并关注自动理赔与客服的操守责任；美国 NAIC 2026 年 3–9 月在 12 州试点 AI 风险评估补充问卷，强调外包不转移保司责任。",
  "tc": "日內瓦協會 2026 年 12 月報告調查 53 家保險與再保機構（2026 年 5–8 月，亞太佔 26%）：分單（submission triage）、理賠處理、客服是智能代理部署最集中的三條工作流，多數受訪者已走出試點進入實際運營。三分之二採用者稱有正回報——逾八成生產力提升、約一半成本下降、約四分之一收入增長；但僅約一半認為決策質量或客戶體驗有改善，原因是多數只把既有流程自動化，未改變決策所依據的資訊。71% 的採用者要求最自主的場景仍須逐案人工批准。三年內 42% 預期智能代理成為核心能力、另 34% 預期規模化，瓶頸在流程重構與人才。香港保監局 GenA.I. Sandbox++ 已把主要保司納入受監督環境並關注自動理賠與客服的操守責任；美國 NAIC 2026 年 3–9 月在 12 州試點 AI 風險評估補充問卷，強調外包不轉移保司責任。"
 },
 "why": {
  "sc": "对中介最实际的一条：保司分单自动化后回覆更快，但「为什么被排后、为什么加费」更难追问；AI 参与的拒保或理赔结论，责任仍在保司，而中介的顾问责任与专业弥偿风险随之上升。这也是做 AI 培训时最该讲清的边界——效率提升不等于决策质量提升。",
  "tc": "對中介最實際的一條：保司分單自動化後回覆更快，但「為什麼被排後、為什麼加費」更難追問；AI 參與的拒保或理賠結論，責任仍在保司，而中介的顧問責任與專業彌償風險隨之上升。這也是做 AI 培訓時最該講清的邊界——效率提升不等於決策質量提升。"
 },
 "actions": {
  "front": {
   "sc": "递交前把结构化字段（行业、保额、既往索偿、风险改善措施）填足填准——AI 分单先看这些；遇 AI 相关核保或理赔争议，坚持要求人工复核与书面理由。",
   "tc": "遞交前把結構化欄位（行業、保額、既往索償、風險改善措施）填足填準——AI 分單先看這些；遇 AI 相關核保或理賠爭議，堅持要求人工覆核與書面理由。"
  },
  "midback": {
   "sc": "建立「AI 参与决策」的记录与申诉流程：保留递交版本、回覆时间、保司理由，争议时才有据可依。",
   "tc": "建立「AI 參與決策」的記錄與申訴流程：保留遞交版本、回覆時間、保司理由，爭議時才有據可依。"
  },
  "lead": {
   "sc": "关注 GenA.I. Sandbox++ 后续对自动理赔与客服的操守要求，评估对分销流程与培训内容的影响。",
   "tc": "關注 GenA.I. Sandbox++ 後續對自動理賠與客服的操守要求，評估對分銷流程與培訓內容的影響。"
  },
  "cross": {
   "sc": "与主要保司运营对接其分单规则与人工复核触发条件，形成对客解释的统一口径。",
   "tc": "與主要保司運營對接其分單規則與人工覆核觸發條件，形成對客解釋的統一口径。"
  }
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "Insurance Business Asia [EN原文]", "tc": "Insurance Business Asia [EN原文]", "lang": "en"},
 "boards": ["tech"],
 "themes": ["ai", "underwriting", "tech", "reg"],
 "tags": {
  "sc": ["智能代理", "核保分单", "日内瓦协会", "AI治理", "GenA.I. Sandbox"],
  "tc": ["智能代理", "核保分單", "日內瓦協會", "AI治理", "GenA.I. Sandbox"]
 },
 "publishedAt": "2026-12-11T15:45:00+08:00",
 "originalUrl": "https://www.insurancebusinessmag.com/asia/news/technology/carriers-automate-submission-triage-as-governance-scrutiny-grows-600793.aspx"
}
]

existing_ids = {i['id'] for i in items}
added = [n for n in new_items if n['id'] not in existing_ids]
if not added:
    print('无新增（已存在）')
else:
    d['items'] = added + items
    d['meta']['generatedAt'] = now
    d['meta']['itemCount'] = len(d['items'])
    # 注意：meta.totalItems 不在 publish-gate 的 META_VOLATILE 内（属「口径段」），
    # 改它会被闸门拦成红灯。历史上它是遗留字段（现停在 1818），本轮不动。
    d['meta']['windowNote'] = {"sc": f"本库{len(d['items'])}条。", "tc": f"本庫{len(d['items'])}條。"}
    with io.open(items_path, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(f'已插入 {len(added)} 条，库内合计 {len(d["items"])} 条')

# ---- 回写 last-check ----
lc_path = os.path.join(BASE, 'data', 'last-check.json')
lc = json.load(open(lc_path, encoding='utf-8'))
lc['lastCheck'] = now
N = {
 "ia_press": "2026-12-13 21:08 新闻稿页仍被 Cloudflare 拦截；以 insuraim 镜像 + InsuranceAsia/IAN 侧核对，最新仍为 12/09 年报、12/11 GL36 通函，本窗口无新稿（非「零新增」，属页内无法核实）。",
 "ia_circular": "2026-12-13 21:08 ia-doc-watch：通函 2026 年 17 条、2025 年 20 条，与基线一致无新增；指引列表本轮抓取失败（DS fetch 3/3 HTTPError），指引侧无法核实。",
 "hkma_press": "2026-12-13 21:08 列表页复核：最新仍为 12/11 FPS x UnionPay（支付类，未录）；无保险相关新稿。",
 "aia_news": "2026-12-13 21:08 新闻稿页复核：最新仍为 11/21 全方位医疗伙伴，无新稿。",
 "manulife_news": "2026-12-13 21:08 新闻室页经直连抓取被 403（代理 IP 被挡），以 insuraim 镜像代检：最新为 12/11 MPF 尊尚Plus 注册优惠（产品推广，未录），无新稿。",
 "prudential_news": "2026-12-13 21:08 新闻中心复核：最新仍为 12/10 粤语语音 AI 挑战赛得奖名单（已入库），无新稿。",
 "axa_news": "2026-12-13 21:08 新闻中心复核：最新仍为 12/07 基层及预防性医疗网络（已在库），无新稿。",
 "sunlife_news": "2026-12-13 21:08 新闻室复核：12/10 135 周年庆典属企业宣传未录；无新稿。",
 "insurance_asia": "2026-12-13 21:08 RSS：最新仍为 12/11 21:00 UTC 一周综述，窗口内无新稿。",
 "insurance_business": "2026-12-13 21:08 列表页直连复核：最新 6 篇均为 12/11（Rising Stars 12/11 16:44 UTC、日本百慕大整批再保、AIA 新加坡 HNW 主管、Sompo CEO、智能代理分单、护照外泄）。前一轮（12-12 21:08）未复核 IB Asia，故补录 12/11 两条：J-ICS 整批再保（600843）、智能代理分单（600793）；其余非港险主线或人事稿未录。",
 "scmp_insurance": "2026-12-13 21:08 商业 RSS：12/12–12/13 最新为北京约谈美车企、置地中环翻新、纽约市长加税集会、九龙湾写字楼成交，均非保险。",
 "nfra": "2026-12-13 21:08 检索复核：12/12–12/13 周末无新文件；财联社 12/11 重报八类不当销售与本库 11/26 通报同事件，未重复。",
 "family_office": "2026-12-13 21:08 以 govhk RSS 代检：12/13《财政预算案》公众咨询展开（一般财政议题，未录）；无家办专项新稿。",
 "insurtech": "2026-12-13 21:08 以 ia-doc-watch 通函列表（37 条）代检无新增；智能代理/AI 治理动态由 IB Asia 12/11 稿覆盖（已补录）。",
 "insuranceasianews": "2026-12-13 21:08 WP-API：最新仍为 12/12 08:00 Full Capacity 周报，另两条 12/12 07:57–07:58（Allianz Commercial 亚洲运营主管任命、标普上调东京海上核心子公司评级）均非港险主线，未录。",
 "artemis": "2026-12-13 21:08 列表复核：最新为 12/11 TD MMIFS Re 2026-2、Ascot 人事、Pelagos Herbie Re、Hiscox Ocelot Re、佛州 SBA 配置劳合社策略，均非港险直接相关（Hiscox 已于 12-11 入库），未逐条录。",
 "nfra_stats": "2026-12-13 21:08 检索复核，周末无新统计发布。",
 "ia": "2026-12-13 21:08 同 ia_press：站点被 Cloudflare 拦截，镜像核对无新稿（最新 12/09 年报、12/11 GL36）。",
 "hkma": "2026-12-13 21:08 同 hkma_press：最新 12/11 FPS x UnionPay，无新稿。",
 "aia": "2026-12-13 21:08 最新 11/21，无新稿。",
 "manulife": "2026-12-13 21:08 页面 403，经镜像代检最新 12/11 产品推广，无新闻稿。",
 "prudential": "2026-12-13 21:08 最新 12/10 已入库，无新稿。",
 "axa": "2026-12-13 21:08 最新 12/07 已在库，无新稿。",
 "sunlife": "2026-12-13 21:08 无新稿。",
 "insuranceasia": "2026-12-13 21:08 RSS 最新 12/11 一周综述，无新稿。",
 "insurancebusinessmag": "2026-12-13 21:08 补录 12/11 两条（J-ICS 整批再保、智能代理分单）；12/12–12/13 无新稿。",
 "scmp": "2026-12-13 21:08 商业 RSS 无保险相关。",
 "fstb": "2026-12-13 21:08 govhk 代检：12/12 财库局局长谈金融机构网络安全（电台节目后简短回应，无新措施，未录）；12/13 预算案咨询展开（一般财政议题，未录）。",
 "hkfi": "2026-12-13 21:08 未复核（/en/media-centre/press-release 仍 404，站点改版待修 URL）。",
 "fsc": "2026-12-13 21:08 周末未复核（台湾金管会无窗口内新稿线索）。",
 "govhk_press": "2026-12-13 21:08 info.gov.hk RSS：12/12–12/13 公报以工伤意外、鼠患、泳池、义工会、预算案咨询为主，无保险/家办专项。",
 "insuraim": "2026-12-13 21:08 镜像最新 12/11 宏利 MPF 推广、12/10 系列（IA/HKMA/中国人寿），IA 侧无 12/12 后新稿。",
}
for k, v in N.items():
    if k in lc['sources']:
        lc['sources'][k]['last'] = now
        lc['sources'][k]['note'] = v
json.dump(lc, open(lc_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('last-check 已回写，时间:', now)
