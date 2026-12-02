#!/usr/bin/env python3
"""Insert 2026-12-02 21:08 collected items into data/live-items.json (prepend) + touch last-check."""
import json
from datetime import datetime, timezone, timedelta

P = 'data/live-items.json'
HKT = timezone(timedelta(hours=8))

NEW = [
{
 "id": "sunlife-20261202-info-security-incident",
 "clusterCount": 1, "score": 86, "verifyStatus": "verified",
 "sourceTier": "insurer", "sourceKey": "sunlife", "contentKind": "press",
 "title": {"sc": "永明金融公告资讯安全事件：有人未经授权查阅系统　人寿及康健客户资料可能被查阅",
           "tc": "永明金融公告資訊安全事件：有人未經授權查閱系統　人壽及康健客戶資料可能被查閱"},
 "summary": {"sc": "香港永明金融 12 月 2 日在官网刊出「资讯安全事件」通告：11 月 30 日发现有人未经授权查阅其中一个系统，部分人寿及康健客户资料可能被查阅，强积金帐户及客户未受影响。公司称已即时控制、向「相关部门」通报并陆续联络受影响客户，服务如常。通告未公布受影响人数与资料种类，亦未点名通报对象。",
             "tc": "香港永明金融 12 月 2 日在官網刊出「資訊安全事件」通告：11 月 30 日發現有人未經授權查閱其中一個系統，部分人壽及康健客戶資料可能被查閱，強積金帳戶及客戶未受影響。公司稱已即時控制、向「相關部門」通報並陸續聯絡受影響客戶，服務如常。通告未公佈受影響人數與資料種類，亦未點名通報對象。"},
 "why": {"sc": "这是本轮外泄中第一家主动在官网挂通告、但把口径压到最低的保司——「可能被查阅」不写成「已确认外泄」，「相关部门」不点名。前线要分清：这是官方原话，可引用；受影响名单与人数监管方尚未公布，不可推测。",
         "tc": "這是本輪外洩中第一家主動在官網掛通告、但把口徑壓到最低的保司——「可能被查閱」不寫成「已確認外洩」，「相關部門」不點名。前線要分清：這是官方原話，可引用；受影響名單與人數監管方尚未公佈，不可推測。"},
 "actions": {
   "front": {"sc": "客户拿着这条来问「我是不是也中了」：如实说官方已联络受影响客户、服务如常，引导客户打官方客服线（通告内号码）核实，不要替公司承诺有没有受影响。", "tc": "客戶拿著這條來問「我是不是也中了」：如實說官方已聯絡受影響客戶、服務如常，引導客戶打官方客服線（通告內號碼）核實，不要替公司承諾有沒有受影響。"},
   "midback": {"sc": "把「官方通告 vs 媒体转述」分开存档：通告全文留证，转述只作线索；日后续期或客诉时口径以通告为准。", "tc": "把「官方通告 vs 媒體轉述」分開存檔：通告全文留證，轉述只作線索；日後續期或客訴時口徑以通告為準。"},
   "lead": {"sc": "团队内部统一一句标准答法，禁止同事在群里转「第八家是谁」这类未经证实的名单。", "tc": "團隊內部統一一句標準答法，禁止同事在群裡轉「第八家是誰」這類未經證實的名單。"},
   "cross": {"sc": "与医疗、体检等转介方对齐：第三方接口是这轮共性，问对方是否已收到保司的接口安全检查通知。", "tc": "與醫療、體檢等轉介方對齊：第三方接口是這輪共性，問對方是否已收到保司的接口安全檢查通知。"}
 },
 "rolesImpact": {"front": 3, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "香港永明金融（官方客户通告）", "tc": "香港永明金融（官方客戶通告）", "lang": "zh"},
 "boards": ["insurer"], "themes": ["cyber", "data-privacy", "insurer-risk"],
 "tags": {"sc": ["永明金融", "资讯安全事件", "资料外泄", "客户通告"], "tc": ["永明金融", "資訊安全事件", "資料外洩", "客戶通告"]},
 "publishedAt": "2026-12-02",
 "originalUrl": "https://www.sunlife.com.hk/zh-hant/client-support/information-security-message/"
},
{
 "id": "rthk-20261202-redomiciliation-100-applications",
 "clusterCount": 1, "score": 76, "verifyStatus": "verified",
 "sourceTier": "media", "sourceKey": "rthk", "contentKind": "news",
 "title": {"sc": "许正宇：公司迁册制度累计收到逾百宗申请　已处理过半、包括宏利与安盛",
           "tc": "許正宇：公司遷冊制度累計收到逾百宗申請　已處理過半、包括宏利與安盛"},
 "summary": {"sc": "财库局局长许正宇 12 月 2 日在保险业活动上表示，公司迁册制度累计收到逾百宗申请、已处理超过一半，当中包括宏利与安盛两家大型保险公司，其中一家把 AI 高层派驻香港。他并提到低空经济、太空经济等新兴风险领域，以及瑞士精炼厂来港带来的新承保与再保险需求。",
             "tc": "財庫局局長許正宇 12 月 2 日在保險業活動上表示，公司遷冊制度累計收到逾百宗申請、已處理超過一半，當中包括宏利與安盛兩家大型保險公司，其中一家把 AI 高層派駐香港。他並提到低空經濟、太空經濟等新興風險領域，以及瑞士精煉廠來港帶來的新承保與再保險需求。"},
 "why": {"sc": "迁册不再是口号：宏利、安盛已把注册地搬到香港，这是「风险管理中心」最硬的落地证据，也是高客问「香港还稳不稳」时可以用的事实。但要守住边界——迁册谈的是注册地与监管归属，不等于保单保障更强。",
         "tc": "遷冊不再是口號：宏利、安盛已把註冊地搬到香港，這是「風險管理中心」最硬的落地證據，也是高客問「香港還穩不穩」時可以用的事實。但要守住邊界——遷冊談的是註冊地與監管歸屬，不等於保單保障更強。"},
 "actions": {
   "front": {"sc": "高客问「外资会不会撤」时，可用「宏利、安盛已迁册来港」作事实回应，随即补一句：这是公司注册地安排，与你的保单条款无关。", "tc": "高客問「外資會不會撤」時，可用「宏利、安盛已遷冊來港」作事實回應，隨即補一句：這是公司註冊地安排，與你的保單條款無關。"},
   "midback": {"sc": "整理一份「迁册≠保单变更」的一句话说明，放进客户 FAQ，避免被解读成产品卖点。", "tc": "整理一份「遷冊≠保單變更」的一句話說明，放進客戶 FAQ，避免被解讀成產品賣點。"},
   "lead": {"sc": "团队话术里把「风险管理中心」和「保单安全」脱钩，避免同事用迁册做成交承诺。", "tc": "團隊話術裡把「風險管理中心」和「保單安全」脫鉤，避免同事用遷冊做成交承諾。"},
   "cross": {"sc": "低空经济、太空经济、黄金精炼是新承保口子，与企业险及再保团队交换线索。", "tc": "低空經濟、太空經濟、黃金精煉是新承保口子，與企業險及再保團隊交換線索。"}
 },
 "rolesImpact": {"front": 2, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "香港电台（引财库局局长许正宇）", "tc": "香港電台（引財庫局局長許正宇）", "lang": "zh"},
 "boards": ["insurer", "market"], "themes": ["redomiciliation", "risk-management-hub", "policy"],
 "tags": {"sc": ["公司迁册", "宏利", "安盛", "风险管理中心", "许正宇"], "tc": ["公司遷冊", "宏利", "安盛", "風險管理中心", "許正宇"]},
 "publishedAt": "2026-12-02",
 "originalUrl": "https://news.rthk.hk/rthk/ch/component/k2/1880018-20261202.htm"
},
{
 "id": "govhk-20261202-tax-incentive-bill-gazette",
 "clusterCount": 1, "score": 78, "verifyStatus": "verified",
 "sourceTier": "official", "sourceKey": "govhk", "contentKind": "press",
 "title": {"sc": "优惠税制条例草案 12 月 4 日刊宪：合资格企业最长五年 5% 或半税　12 月 9 日立法会首读",
           "tc": "優惠稅制條例草案 12 月 4 日刊憲：合資格企業最長五年 5% 或半稅　12 月 9 日立法會首讀"},
 "summary": {"sc": "《2026 年税务（修订）（订明活动的税务宽减）条例草案》12 月 4 日刊宪、12 月 9 日提交立法会首读：经严格筛选的合资格企业可享最长五年、5% 或半税（法团即 8.25%）优惠税率，须从事金融、先进制造、创科研发、总部活动、物流供应链五类重点活动并达实质营运与雇员门槛；由财政司司长领导的督导委员会逐宗审批，2027/28 课税年度起生效。",
             "tc": "《2026 年稅務（修訂）（訂明活動的稅務寬減）條例草案》12 月 4 日刊憲、12 月 9 日提交立法會首讀：經嚴格篩選的合資格企業可享最長五年、5% 或半稅（法團即 8.25%）優惠稅率，須從事金融、先進製造、創科研發、總部活動、物流供應鏈五類重點活動並達實質營運與僱員門檻；由財政司司長領導的督導委員會逐宗審批，2027/28 課稅年度起生效。"},
 "why": {"sc": "谈家办与跨境架构最怕含糊的「香港税低」。这份草案把刊宪日、首读日、生效年度、税率与门槛都写死了，是可以直接给客户看的时间表；同时也说清楚「符合最低要求不等于自动合资格」，别把 5% 讲成普惠。",
         "tc": "談家辦與跨境架構最怕含糊的「香港稅低」。這份草案把刊憲日、首讀日、生效年度、稅率與門檻都寫死了，是可以直接給客戶看的時間表；同時也說清楚「符合最低要求不等於自動合資格」，別把 5% 講成普惠。"},
 "actions": {
   "front": {"sc": "高客问「香港有什么税务优惠」时，只讲五类重点活动与门槛、逐宗审批，不要承诺客户一定符合。", "tc": "高客問「香港有什麼稅務優惠」時，只講五類重點活動與門檻、逐宗審批，不要承諾客戶一定符合。"},
   "midback": {"sc": "把草案要点整理成一页，与会计师、律师对齐口径后再给客户，避免税务意见越界。", "tc": "把草案要點整理成一頁，與會計師、律師對齊口徑後再給客戶，避免稅務意見越界。"},
   "lead": {"sc": "团队红线：税务优惠只转述官方条文，不代客设计架构，转介专业顾问。", "tc": "團隊紅線：稅務優惠只轉述官方條文，不代客設計架構，轉介專業顧問。"},
   "cross": {"sc": "与家办、律所、会计师事务所共享这份时间表，作为 2027 年前架构调整的共同基准。", "tc": "與家辦、律所、會計師事務所共享這份時間表，作為 2027 年前架構調整的共同基準。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 1, "cross": 3},
 "source": {"sc": "香港特区政府新闻公报（财经事务及库务局）", "tc": "香港特區政府新聞公報（財經事務及庫務局）", "lang": "zh"},
 "boards": ["family"], "themes": ["tax", "family-office", "policy"],
 "tags": {"sc": ["优惠税制", "条例草案", "家办", "税务宽减", "实质营运"], "tc": ["優惠稅制", "條例草案", "家辦", "稅務寬減", "實質營運"]},
 "publishedAt": "2026-12-02T16:30:00+08:00",
 "originalUrl": "https://www.info.gov.hk/gia/general/202612/02/P2026120200455.htm"
},
{
 "id": "ibm-20261202-markel-ai-marine-war-breach-agent",
 "clusterCount": 1, "score": 68, "verifyStatus": "verified",
 "sourceTier": "media", "sourceKey": "insurancebusinessmag", "contentKind": "news",
 "title": {"sc": "Markel 推海事战争破例 AI 代理：自动备料、核保人仍拍板　战争险比价转向比答复速度",
           "tc": "Markel 推海事戰爭破例 AI 代理：自動備料、核保人仍拍板　戰爭險比價轉向比答覆速度"},
 "summary": {"sc": "Markel 国际推出 Marine War Breach Agent：自动抽取船舶与航次资料、识别相关条款、备齐合规查核材料，再由专业核保人判断，用于缩短船只进入高风险水域前的破例审批时间。工具出自其 3 月成立的 AI 赋能中心，设计上保留人在回路；文中引 BCG 指约八成全球贸易货量走海运、五条受扰航道承载约三分之一海运贸易。",
             "tc": "Markel 國際推出 Marine War Breach Agent：自動抽取船舶與航次資料、識別相關條款、備齊合規查核材料，再由專業核保人判斷，用於縮短船隻進入高風險水域前的破例審批時間。工具出自其 3 月成立的 AI 賦能中心，設計上保留人在回路；文中引 BCG 指約八成全球貿易貨量走海運、五條受擾航道承載約三分之一海運貿易。"},
 "why": {"sc": "AI 落地最容易被验证的位置，不是对客话术，而是「资料搬运＋条款比对」这类中后台流程。对做货运险、战争险的经纪，客户比价之外开始比「多久给答复」——这是可量化的服务差异，也是香港、新加坡区域枢纽正在发生的竞争点。",
         "tc": "AI 落地最容易被驗證的位置，不是對客話術，而是「資料搬運＋條款比對」這類中後台流程。對做貨運險、戰爭險的經紀，客戶比價之外開始比「多久給答覆」——這是可量化的服務差異，也是香港、新加坡區域樞紐正在發生的競爭點。"},
 "actions": {
   "front": {"sc": "企业客户问「AI 会不会代替核保」时，用这个案例说明现状：AI 备料、人拍板，卖点是速度与确定性。", "tc": "企業客戶問「AI 會不會代替核保」時，用這個案例說明現狀：AI 備料、人拍板，賣點是速度與確定性。"},
   "midback": {"sc": "盘一下自家哪些流程属于「资料搬运＋条款比对」，那是最先能被工具接走的部分。", "tc": "盤一下自家哪些流程屬於「資料搬運＋條款比對」，那是最先能被工具接走的部分。"},
   "lead": {"sc": "团队 AI 议题从「写文案」转到「缩短核保答复时间」，后者才是可向客户量化的。", "tc": "團隊 AI 議題從「寫文案」轉到「縮短核保答覆時間」，後者才是可向客戶量化的。"},
   "cross": {"sc": "与再保、海运客户谈航线风险时，可引「五条受扰航道承载约三分之一海运贸易」这组数据。", "tc": "與再保、海運客戶談航線風險時，可引「五條受擾航道承載約三分之一海運貿易」這組數據。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Business Asia（引 Markel、BCG、Willis Re）", "tc": "Insurance Business Asia（引 Markel、BCG、Willis Re）", "lang": "en"},
 "boards": ["tech"], "themes": ["ai", "underwriting", "marine"],
 "tags": {"sc": ["Markel", "AI 代理", "战争险", "核保效率", "航线风险"], "tc": ["Markel", "AI 代理", "戰爭險", "核保效率", "航線風險"]},
 "publishedAt": "2026-12-02",
 "originalUrl": "https://www.insurancebusinessmag.com/asia/news/marine/markel-launches-ai-agent-to-speed-marine-war-breach-decisions-599541.aspx"
},
{
 "id": "artemis-20261202-selective-high-point-re-350m",
 "clusterCount": 1, "score": 62, "verifyStatus": "verified",
 "sourceTier": "media", "sourceKey": "artemis", "contentKind": "news",
 "title": {"sc": "Selective 巨灾债券加码至 3.5 亿美元、定价指引下调　发行人正吃投资者胃纳",
           "tc": "Selective 巨災債券加碼至 3.5 億美元、定價指引下調　發行人正吃投資者胃納"},
 "summary": {"sc": "美国产险公司 Selective 将其第二笔巨灾债券 High Point Re 2027-1 的发行目标由 3 亿美元上调至 3.5 亿美元，票息指引由 2.75%–3.25% 下调至 2.25%–2.75%，为四年期多灾因再保保障、覆盖全美 50 州，较 2023 年首发扩大承保地域。文中指当前定价环境对发行方有利。",
             "tc": "美國產險公司 Selective 將其第二筆巨災債券 High Point Re 2027-1 的發行目標由 3 億美元上調至 3.5 億美元，票息指引由 2.75%–3.25% 下調至 2.25%–2.75%，為四年期多災因再保保障、覆蓋全美 50 州，較 2023 年首發擴大承保地域。文中指當前定價環境對發行方有利。"},
 "why": {"sc": "同一时间香港在推 ILS：许正宇刚说资助延至 2028、正研 PCC 架构，而海外市场的巨灾债正在「加量又压价」。两边对照看，就明白香港要抢的是发行人，不是投资者——定价环境好时发行人才会来。",
         "tc": "同一時間香港在推 ILS：許正宇剛說資助延至 2028、正研 PCC 架構，而海外市場的巨災債正在「加量又壓價」。兩邊對照看，就明白香港要搶的是發行人，不是投資者——定價環境好時發行人才會來。"},
 "actions": {
   "front": {"sc": "客户问「巨灾债券是什么」时，用一单实例讲：保险公司把地震台风风险卖给债券投资者，投资者收票息、承担触发损失。", "tc": "客戶問「巨災債券是什麼」時，用一單實例講：保險公司把地震颱風風險賣給債券投資者，投資者收票息、承擔觸發損失。"},
   "midback": {"sc": "高客若被推荐 ILS 基金，先问清：底层是哪些 peril、触发是 indemnity 还是 parametric、流动性窗口多长。", "tc": "高客若被推薦 ILS 基金，先問清：底層是哪些 peril、觸發是 indemnity 還是 parametric、流動性窗口多長。"},
   "lead": {"sc": "团队别把「香港推 ILS」讲成客户可直接参与的产品，本地零售渠道目前并无对应工具。", "tc": "團隊別把「香港推 ILS」講成客戶可直接參與的產品，本地零售渠道目前並無對應工具。"},
   "cross": {"sc": "与机构渠道交流可留意定价走低对再保容量与费率的外溢，影响下一年度企业险报价。", "tc": "與機構渠道交流可留意定價走低對再保容量與費率的外溢，影響下一年度企業險報價。"}
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 2},
 "source": {"sc": "Artemis（巨灾债券市场报道）", "tc": "Artemis（巨災債券市場報道）", "lang": "en"},
 "boards": ["market"], "themes": ["ils", "cat-bond", "reinsurance"],
 "tags": {"sc": ["巨灾债券", "ILS", "再保险", "定价指引"], "tc": ["巨災債券", "ILS", "再保險", "定價指引"]},
 "publishedAt": "2026-12-02T19:30:00+08:00",
 "originalUrl": "https://www.artemis.bm/news/selective-now-targeting-upsized-350m-high-point-re-2027-1-cat-bond/"
},
]

d = json.load(open(P, encoding='utf-8'))
items = d['items']
have = {i['id'] for i in items}
urls = {i.get('originalUrl', '') for i in items}
added = []
for n in NEW:
    if n['id'] in have or n['originalUrl'] in urls:
        print('SKIP dup', n['id'])
        continue
    added.append(n)
d['items'] = added + items

now = datetime.now(HKT)
meta = d.setdefault('meta', {})
meta['generatedAt'] = now.strftime('%Y-%m-%dT%H:%M:%S+08:00')
meta['itemCount'] = len(d['items'])
n_total = len(d['items'])
meta['windowNote'] = {'sc': f'本库{n_total}条。', 'tc': f'本庫{n_total}條。'}

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', n_total)
for a in added:
    print(' +', a['id'], a['publishedAt'])

# touch last-check
ts = now.strftime('%Y-%m-%dT%H:%M:%S+08:00')
lc = json.load(open('data/last-check.json', encoding='utf-8'))
lc['lastCheck'] = ts
for k, v in lc.get('sources', {}).items():
    v['last'] = ts
json.dump(lc, open('data/last-check.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lastCheck ->', ts, '| sources:', len(lc.get('sources', {})))
