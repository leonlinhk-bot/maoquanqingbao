#!/usr/bin/env python3
"""Insert 2026-12-04 21:08 collected items into data/live-items.json (prepend) + touch last-check."""
import json
from datetime import datetime, timezone, timedelta

P = 'data/live-items.json'
HKT = timezone(timedelta(hours=8))

NEW = [
{
 "id": "hkma-20261202-joint-warning-data-breach-scams",
 "clusterCount": 1, "score": 90, "verifyStatus": "verified",
 "sourceTier": "official", "sourceKey": "hkma", "contentKind": "press",
 "title": {"sc": "金管局、证监会、保监局、积金局联合呼吁：资料外泄后严防假冒金融机构诈骗",
           "tc": "金管局、證監會、保監局、積金局聯合呼籲：資料外洩後嚴防假冒金融機構詐騙"},
 "summary": {"sc": "四家监管机构 12 月 2 日联合声明：近周香港及全球多行业机构因网络安全事故导致资料外泄，预计趋势持续，不法分子会利用被盗的个人与财务资料冒认服务提供者或金融机构，诱使市民披露更多资料、付款或投资。声明列出六项自保要点（不共用密码、启用多重认证、只经官方渠道核实、谨慎分享个人资料、核对交易纪录、即时报案），并要求受监管机构维持多层网安控制、公平待客、及时协助受害客户。",
             "tc": "四家監管機構 12 月 2 日聯合聲明：近周香港及全球多行業機構因網絡安全事故導致資料外洩，預計趨勢持續，不法分子會利用被盜的個人與財務資料冒認服務提供者或金融機構，誘使市民披露更多資料、付款或投資。聲明列出六項自保要點（不共用密碼、啟用多重認證、只經官方渠道核實、謹慎分享個人資料、核對交易紀錄、即時報案），並要求受監管機構維持多層網安控制、公平待客、及時協助受害客戶。"},
 "why": {"sc": "这是本轮外泄事件中规格最高的官方口径（四局联合），也是唯一可以直接拿给客户看的文本。要点：风险已从「资料外泄」转向「用外泄资料做二次诈骗」，且监管明讲金融机构要「公平待客、及时协助」——客户若在自家保司出事，这条可作沟通依据。",
         "tc": "這是本輪外洩事件中規格最高的官方口徑（四局聯合），也是唯一可以直接拿給客戶看的文本。要點：風險已從「資料外洩」轉向「用外洩資料做二次詐騙」，且監管明講金融機構要「公平待客、及時協助」——客戶若在自家保司出事，這條可作溝通依據。"},
 "actions": {
   "front": {"sc": "客户收到「保司客服」来电索资料时：不要凭对方说得出保单号就相信，挂线后打保单上的官方热线回拨核实，并把这条联合声明转给客户。", "tc": "客戶收到「保司客服」來電索資料時：不要憑對方說得出保單號就相信，掛線後打保單上的官方熱線回撥核實，並把這條聯合聲明轉給客戶。"},
   "midback": {"sc": "把六项自保要点做成一页客户版 checklist（含警方与私隐公署反诈骗热线），续期与理赔沟通时随附。", "tc": "把六項自保要點做成一頁客戶版 checklist（含警方與私隱公署反詐騙熱線），續期與理賠溝通時隨附。"},
   "lead": {"sc": "团队统一口径：不外传客户资料、不在群里讨论哪家保司出事；对外只引这份联合声明。", "tc": "團隊統一口徑：不外傳客戶資料、不在群裡討論哪家保司出事；對外只引這份聯合聲明。"},
   "cross": {"sc": "与银行、证券渠道对齐话术：四局口径一致，跨业客户被假冒时不必各自解释。", "tc": "與銀行、證券渠道對齊話術：四局口徑一致，跨業客戶被假冒時不必各自解釋。"}
 },
 "rolesImpact": {"front": 3, "midback": 2, "lead": 3, "cross": 2},
 "source": {"sc": "香港金融管理局（与证监会、保监局、积金局联合发布）", "tc": "香港金融管理局（與證監會、保監局、積金局聯合發布）", "lang": "zh"},
 "boards": ["reg"], "themes": ["cyber", "fraud", "regulation"],
 "tags": {"sc": ["资料外泄", "诈骗", "四局联合", "网络韧性", "客户沟通"], "tc": ["資料外洩", "詐騙", "四局聯合", "網絡韌性", "客戶溝通"]},
 "publishedAt": "2026-12-02",
 "originalUrl": "https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/12/20261202-3/"
},
{
 "id": "mpfa-20261203-unregistered-mpf-intermediary-conviction",
 "clusterCount": 1, "score": 88, "verifyStatus": "verified",
 "sourceTier": "official", "sourceKey": "mpfa", "contentKind": "press",
 "title": {"sc": "积金局：未注册为强积金附属中介人推销罪成　罚款 6,000 元",
           "tc": "積金局：未註冊為強積金附屬中介人推銷罪成　罰款 6,000 元"},
 "summary": {"sc": "观塘裁判法院 12 月 3 日裁定，朱江玮在未注册为强积金附属中介人的情况下，显示自己进行强积金受规管活动，罪名成立，罚款 6,000 元。积金局欢迎裁决并强调：任何人须先注册为强积金中介人，才可邀请或诱使他人作出强积金决定，或就该等决定提供意见；对违法行为零容忍，会在适当情况提出刑事检控，公众可查阅中介人纪录册核实资格。",
             "tc": "觀塘裁判法院 12 月 3 日裁定，朱江瑋在未註冊為強積金附屬中介人的情況下，顯示自己進行強積金受規管活動，罪名成立，罰款 6,000 元。積金局歡迎裁決並強調：任何人須先註冊為強積金中介人，才可邀請或誘使他人作出強積金決定，或就該等決定提供意見；對違法行為零容忍，會在適當情況提出刑事檢控，公眾可查閱中介人紀錄冊核實資格。"},
 "why": {"sc": "罚款只有 6,000 元，但性质是刑事定罪——这比罚款额重要得多。对同时接触强积金与保险的前线，这是最干净的红线案例：未挂靠主事中介人、未注册就讲强积金或代人决定，属刑事罪行，不是「违规」而是「犯法」。",
         "tc": "罰款只有 6,000 元，但性質是刑事定罪——這比罰款額重要得多。對同時接觸強積金與保險的前線，這是最乾淨的紅線案例：未掛靠主事中介人、未註冊就講強積金或代人決定，屬刑事罪行，不是「違規」而是「犯法」。"},
 "actions": {
   "front": {"sc": "客户问「你帮我搞埋强积金啦」时：先确认自己（及所属主事中介人）是否已注册，未注册就只转介，不报价、不建议、不代填。", "tc": "客戶問「你幫我搞埋強積金啦」時：先確認自己（及所屬主事中介人）是否已註冊，未註冊就只轉介，不報價、不建議、不代填。"},
   "midback": {"sc": "把团队内所有涉及强积金的名字与注册编号对齐主事中介人纪录，季度复核一次。", "tc": "把團隊內所有涉及強積金的名字與註冊編號對齊主事中介人紀錄，季度複核一次。"},
   "lead": {"sc": "新人培训加一页：强积金受规管活动的定义与刑事后果，附这宗判例作教材。", "tc": "新人培訓加一頁：強積金受規管活動的定義與刑事後果，附這宗判例作教材。"},
   "cross": {"sc": "与强积金主事中介人确认转介流程与分佣安排是否符合注册范围，避免「合作」变「无牌销售」。", "tc": "與強積金主事中介人確認轉介流程與分佣安排是否符合註冊範圍，避免「合作」變「無牌銷售」。"}
 },
 "rolesImpact": {"front": 3, "midback": 2, "lead": 3, "cross": 2},
 "source": {"sc": "积金局新闻稿（经 Insuraim 全文转载）", "tc": "積金局新聞稿（經 Insuraim 全文轉載）", "lang": "zh"},
 "boards": ["reg"], "themes": ["mpf", "enforcement", "compliance"],
 "tags": {"sc": ["强积金", "无牌销售", "刑事定罪", "积金局", "中介人注册"], "tc": ["強積金", "無牌銷售", "刑事定罪", "積金局", "中介人註冊"]},
 "publishedAt": "2026-12-03",
 "originalUrl": "https://insuraim.com/zh-HK/news/13052"
},
{
 "id": "ian-20261202-ia-ceo-cyber-wake-up-call",
 "clusterCount": 1, "score": 74, "verifyStatus": "pending",
 "sourceTier": "media", "sourceKey": "insuranceasianews", "contentKind": "news",
 "title": {"sc": "保监 CEO 张云正：连串网络攻击是业界与监管的「警钟」　业界须协作提升韧性",
           "tc": "保監 CEO 張雲正：連串網絡攻擊是業界與監管的「警鐘」　業界須協作提升韌性"},
 "summary": {"sc": "InsuranceAsia News 12 月 2 日报道，在 Insurtech Insights Asia 2026 上，与会者认为保险业在网络安全方面落后，必须协作提升抵御攻击的韧性；报道引述保监局行政总监张云正，把近期连串网络攻击形容为业界与监管机构的「警钟」。全文需订阅，公开可见部分未披露具体监管措施或时间表。",
             "tc": "InsuranceAsia News 12 月 2 日報道，在 Insurtech Insights Asia 2026 上，與會者認為保險業在網絡安全方面落後，必須協作提升抵禦攻擊的韌性；報道引述保監局行政總監張雲正，把近期連串網絡攻擊形容為業界與監管機構的「警鐘」。全文需訂閱，公開可見部分未披露具體監管措施或時間表。"},
 "why": {"sc": "官方表态与同日四局联合声明方向一致，可佐证「监管已把这轮外泄定性为行业性问题」。但只有标题与导语可核，正文在付费墙后——引用时只能讲「警钟」这个定性，不能编造具体措施。",
         "tc": "官方表態與同日四局聯合聲明方向一致，可佐證「監管已把這輪外洩定性為行業性問題」。但只有標題與導語可核，正文在付費牆後——引用時只能講「警鐘」這個定性，不能編造具體措施。"},
 "actions": {
   "front": {"sc": "客户问「监管怎么看」时：先给四局联合声明的六项要点，再补一句监管已形容这轮攻击是「警钟」，不要延伸揣测会否有罚款。", "tc": "客戶問「監管怎麼看」時：先給四局聯合聲明的六項要點，再補一句監管已形容這輪攻擊是「警鐘」，不要延伸揣測會否有罰款。"},
   "midback": {"sc": "把这轮 IA 相关表态（联合声明＋CEO 定性）归档在同一时间轴，供日后客诉与内部培训引用。", "tc": "把這輪 IA 相關表態（聯合聲明＋CEO 定性）歸檔在同一時間軸，供日後客訴與內部培訓引用。"},
   "lead": {"sc": "团队别把「警钟」讲成「即将被罚」，定性不等于处分。", "tc": "團隊別把「警鐘」講成「即將被罰」，定性不等於處分。"},
   "cross": {"sc": "与科技供应商讨论时，可要求对方说明其产品的网络事件通报与取证能力。", "tc": "與科技供應商討論時，可要求對方說明其產品的網絡事件通報與取證能力。"}
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "InsuranceAsia News（引保监局行政总监张云正，全文需订阅）", "tc": "InsuranceAsia News（引保監局行政總監張雲正，全文需訂閱）", "lang": "zh+en"},
 "boards": ["reg"], "themes": ["cyber", "regulator", "resilience"],
 "tags": {"sc": ["张云正", "保监局", "网络安全", "警钟", "Insurtech Insights"], "tc": ["張雲正", "保監局", "網絡安全", "警鐘", "Insurtech Insights"]},
 "publishedAt": "2026-12-02T18:46:00+08:00",
 "originalUrl": "https://insuranceasianews.com/cyber-attacks-a-wake-up-call-for-industry-regulator-ia-ceo-clement-cheung/"
},
{
 "id": "insuranceasia-20261203-hk-medical-cost-104-2027",
 "clusterCount": 1, "score": 78, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "WTW：香港医疗险成本 2027 年料升 10.4%　亚太 12.6% 为全球最高",
           "tc": "WTW：香港醫療險成本 2027 年料升 10.4%　亞太 12.6% 為全球最高"},
 "summary": {"sc": "WTW《2027 全球医疗趋势调查》显示，香港团体医疗保费成本 2027 年预计升 10.4%（2026 年为 10%）；亚太区升 12.6%，为全球最高。WTW 香港健康与福利主管 Eric Lam 指劳动力成本、医疗服务需求、滥用与高额个案（癌症治疗）是主要驱动。59% 亚太受访险企预期未来三年医疗与药品成本续升，66% 感到雇主压价压力；新加坡与韩国以 15% 并列升幅最高。",
             "tc": "WTW《2027 全球醫療趨勢調查》顯示，香港團體醫療保費成本 2027 年預計升 10.4%（2026 年為 10%）；亞太區升 12.6%，為全球最高。WTW 香港健康與福利主管 Eric Lam 指勞動力成本、醫療服務需求、濫用與高額個案（癌症治療）是主要驅動。59% 亞太受訪險企預期未來三年醫療與藥品成本續升，66% 感到雇主壓價壓力；新加坡與韓國以 15% 並列升幅最高。"},
 "why": {"sc": "同源但口径不同：11 月 23 日库内那条是「净成本升 8.6%」，这条是「团体医疗保费成本升 10.4%」。两个数字都对，但不能混用——对客户讲团体医保趋势时说清是哪一个口径，否则一被追问就露底。",
         "tc": "同源但口徑不同：11 月 23 日庫內那條是「淨成本升 8.6%」，這條是「團體醫療保費成本升 10.4%」。兩個數字都對，但不能混用——對客戶講團體醫保趨勢時說清是哪一個口徑，否則一被追問就露底。"},
 "actions": {
   "front": {"sc": "企业客户谈团体医保续保时，用「双位数升幅＋高额个案驱动」定调，并主动说明这是保费成本口径、非个人保单加费承诺。", "tc": "企業客戶談團體醫保續保時，用「雙位數升幅＋高額個案驅動」定調，並主動說明這是保費成本口徑、非個人保單加費承諾。"},
   "midback": {"sc": "整理两口径对照表（净成本 8.6% vs 保费成本 10.4%），放进续保简报附录。", "tc": "整理兩口徑對照表（淨成本 8.6% vs 保費成本 10.4%），放進續保簡報附錄。"},
   "lead": {"sc": "团队别用「医疗通胀 10.4%」去催个人客户加保，那是团体医保口径。", "tc": "團隊別用「醫療通脹 10.4%」去催個人客戶加保，那是團體醫保口徑。"},
   "cross": {"sc": "与做企业福利的伙伴共享：癌症与心血管仍是最贵两类，筛检与慢病管理是可谈的降本抓手。", "tc": "與做企業福利的夥伴共享：癌症與心血管仍是最貴兩類，篩檢與慢病管理是可談的降本抓手。"}
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Asia（引 WTW 2027 全球医疗趋势调查）", "tc": "Insurance Asia（引 WTW 2027 全球醫療趨勢調查）", "lang": "zh+en"},
 "boards": ["product", "market"], "themes": ["medical-inflation", "group-benefits", "pricing"],
 "tags": {"sc": ["医疗通胀", "团体医保", "WTW", "2027", "癌症治疗"], "tc": ["醫療通脹", "團體醫保", "WTW", "2027", "癌症治療"]},
 "publishedAt": "2026-12-03T05:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/in-focus/hong-kong-medical-insurance-costs-climb-104-2027"
},
{
 "id": "insuranceasia-20261203-hk-ride-hailing-insurers",
 "clusterCount": 1, "score": 75, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "保险业联会：逾 10 间险企已推网约车保险　附加第三者保障保费约 1 万至 1.3 万元",
           "tc": "保險業聯會：逾 10 間險企已推網約車保險　附加第三者保障保費約 1 萬至 1.3 萬元"},
 "summary": {"sc": "保险业联会指，目前逾 10 间香港保险公司提供网约车保障，安排分两类：一张保单同时覆盖商用与私人用途，或在现有私家车保单加购附加保障；两种做法都让车辆在载客与自用之间保持受保。联会指竞争可令附加第三者保障保费低至约 1 万至 1.3 万港元，实际按车款车龄、驾驶者年龄与经验、索偿及交通违例纪录厘定。",
             "tc": "保險業聯會指，目前逾 10 間香港保險公司提供網約車保障，安排分兩類：一張保單同時覆蓋商用與私人用途，或在現有私家車保單加購附加保障；兩種做法都讓車輛在載客與自用之間保持受保。聯會指競爭可令附加第三者保障保費低至約 1 萬至 1.3 萬港元，實際按車款車齡、駕駛者年齡與經驗、索償及交通違例紀錄釐定。"},
 "why": {"sc": "与 11 月 27 日「12 间险企」的报道相比，这次是联会口径「逾 10 间」，并首次清楚讲两类承保结构。前线最容易被问的是「点保、几钱」——结构可以讲，价钱只讲区间并说明按核保厘定，别报实数。",
         "tc": "與 11 月 27 日「12 間險企」的報道相比，這次是聯會口徑「逾 10 間」，並首次清楚講兩類承保結構。前線最容易被問的是「點保、幾錢」——結構可以講，價錢只講區間並說明按核保釐定，別報實數。"},
 "actions": {
   "front": {"sc": "车主问「我架车做网约车要唔要加保」：先讲两类做法，再叫客户直接问现有车险公司是否承保，不要代答「一定保」。", "tc": "車主問「我架車做網約車要唔要加保」：先講兩類做法，再叫客戶直接問現有車險公司是否承保，不要代答「一定保」。"},
   "midback": {"sc": "把联会公布的参与险企名单与自家渠道对照，标出可转介的公司。", "tc": "把聯會公佈的參與險企名單與自家渠道對照，標出可轉介的公司。"},
   "lead": {"sc": "团队红线：不得以「网约车保险好平」作招徕，保费区间不是报价。", "tc": "團隊紅線：不得以「網約車保險好平」作招徠，保費區間不是報價。"},
   "cross": {"sc": "与车队、平台运营方谈时，提示数据共享会带来更精细定价，早做风险管理有议价空间。", "tc": "與車隊、平台運營方談時，提示數據共享會帶來更精細定價，早做風險管理有議價空間。"}
 },
 "rolesImpact": {"front": 2, "midback": 1, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Asia（引香港保险业联会）", "tc": "Insurance Asia（引香港保險業聯會）", "lang": "zh+en"},
 "boards": ["product"], "themes": ["motor", "ride-hailing", "hkfi"],
 "tags": {"sc": ["网约车保险", "汽车保险", "保险业联会", "第三者保障"], "tc": ["網約車保險", "汽車保險", "保險業聯會", "第三者保障"]},
 "publishedAt": "2026-12-03T05:15:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/over-10-hong-kong-insurers-enter-ride-hailing-market"
},
{
 "id": "insuranceasia-20261203-aon-asia-rates-q3",
 "clusterCount": 1, "score": 76, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "怡安：亚洲商险费率三季度跌 1%–10%　香港责任险与 D&O 跌 11%–20%、日本逆势加价",
           "tc": "怡安：亞洲商險費率三季度跌 1%–10%　香港責任險與 D&O 跌 11%–20%、日本逆勢加價"},
 "summary": {"sc": "怡安《2026 年三季度全球保险市场洞察》指亚洲商险费率跌 1%–10%，中国、香港、印度、韩国、新加坡均见降价，日本例外升 1%–10%。香港责任险与 D&O 跌幅达 11%–20%，财产险与汽车险跌 1%–10%，网络险维持竞争、承保条件有利。报告并指大型与特殊风险理赔因损失加大、风险互联而拖长结算时间， geopolitical 与供应链扰动令保额与营业中断期更难评估。",
             "tc": "怡安《2026 年三季度全球保險市場洞察》指亞洲商險費率跌 1%–10%，中國、香港、印度、韓國、新加坡均見降價，日本例外升 1%–10%。香港責任險與 D&O 跌幅達 11%–20%，財產險與汽車險跌 1%–10%，網絡險維持競爭、承保條件有利。報告並指大型與特殊風險理賠因損失加大、風險互聯而拖長結算時間，地緣政治與供應鏈擾動令保額與營業中斷期更難評估。"},
 "why": {"sc": "软市场已从「听说」变成有区间的数字，香港 D&O 与责任险跌 11%–20% 是续保谈判的底稿。但同一份报告提醒理赔结算变慢——降费不等于条件变好，谈续保要把条款与理赔能力一起谈。",
         "tc": "軟市場已從「聽說」變成有區間的數字，香港 D&O 與責任險跌 11%–20% 是續保談判的底稿。但同一份報告提醒理賠結算變慢——降費不等於條件變好，談續保要把條款與理賠能力一起談。"},
 "actions": {
   "front": {"sc": "企业客户续保时，用「香港 D&O／责任险跌 11%–20%」作开场，但要同步提醒理赔结算期拉长，谈条件不只谈价。", "tc": "企業客戶續保時，用「香港 D&O／責任險跌 11%–20%」作開場，但要同步提醒理賠結算期拉長，談條件不只談價。"},
   "midback": {"sc": "把三季报费率区间做成行业对照表（财产/责任/D&O/网络/汽车×各市场），供报价前查。", "tc": "把三季報費率區間做成行業對照表（財產/責任/D&O/網絡/汽車×各市場），供報價前查。"},
   "lead": {"sc": "团队别把「全线降价」讲成对客承诺，怡安明说这是非统一的软市场。", "tc": "團隊別把「全線降價」講成對客承諾，怡安明說這非統一的軟市場。"},
   "cross": {"sc": "与理赔团队对齐：结算期拉长的个案要早介入，别等客户投诉才动。", "tc": "與理賠團隊對齊：結算期拉長的個案要早介入，別等客戶投訴才動。"}
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 1, "cross": 2},
 "source": {"sc": "Insurance Asia（引怡安 2026 三季度全球保险市场洞察）", "tc": "Insurance Asia（引怡安 2026 三季度全球保險市場洞察）", "lang": "zh+en"},
 "boards": ["market"], "themes": ["pricing", "soft-market", "commercial"],
 "tags": {"sc": ["怡安", "商险费率", "软市场", "D&O", "责任险"], "tc": ["怡安", "商險費率", "軟市場", "D&O", "責任險"]},
 "publishedAt": "2026-12-03T05:30:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/asias-commercial-insurance-prices-fall-10-aon"
},
{
 "id": "insuranceasia-20261203-fitch-apac-2027-outlook",
 "clusterCount": 1, "score": 74, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "惠誉：亚太保险 2027 年财务稳健　但监管趋严；中国与台湾寿险展望上调至中性",
           "tc": "惠譽：亞太保險 2027 年財務穩健　但監管趨嚴；中國與台灣壽險展望上調至中性"},
 "summary": {"sc": "惠誉预期 2027 年亚太多数保险市场在盈利稳健、资本充足与承保纪律支持下维持稳定，但投资市场波动与监管趋严是主要风险；监管变化涵盖资本要求、风险管理、销售行为与定价。惠誉把中国寿险与台湾寿险展望由「恶化」上调至「中性」，印尼由「中性」下调至「恶化」，指 2028 年底最低资本要求与 2027 年风险为本资本框架带来压力。",
             "tc": "惠譽預期 2027 年亞太大多數保險市場在盈利穩健、資本充足與承保紀律支持下維持穩定，但投資市場波動與監管趨嚴是主要風險；監管變化涵蓋資本要求、風險管理、銷售行為與定價。惠譽把中國壽險與台灣壽險展望由「惡化」上調至「中性」，印尼由「中性」下調至「惡化」，指 2028 年底最低資本要求與 2027 年風險為本資本框架帶來壓力。"},
 "why": {"sc": "评级机构的区域展望就是明年的监管天气预报。香港未被下调，但「销售行为与定价」被列入趋严范围，与本地的佣金改革、分红演示上限是同一方向——可作团队年度合规规划的引子。",
         "tc": "評級機構的區域展望就是明年的監管天氣預報。香港未被下調，但「銷售行為與定價」被列入趨嚴範圍，與本地的佣金改革、分紅演示上限是同一方向——可作團隊年度合規規劃的引子。"},
 "actions": {
   "front": {"sc": "高客问「监管会不会越来越紧」：可引惠誉判断——区域监管趋严但财务稳健，紧的是销售行为与资本，不是产品本身。", "tc": "高客問「監管會不會越來越緊」：可引惠譽判斷——區域監管趨嚴但財務穩健，緊的是銷售行為與資本，不是產品本身。"},
   "midback": {"sc": "把「销售行为与定价」列为明年合规自查重点，提前整理演示与销售流程证据。", "tc": "把「銷售行為與定價」列為明年合規自查重點，提前整理演示與銷售流程證據。"},
   "lead": {"sc": "团队会议上讲清：趋严不等于产品变差，别拿监管当促销话术。", "tc": "團隊會議上講清：趨嚴不等於產品變差，別拿監管當促銷話術。"},
   "cross": {"sc": "与机构渠道交流时，关注印尼等市场资本新规对区域再保与资本配置的溢出。", "tc": "與機構渠道交流時，關注印尼等市場資本新規對區域再保與資本配置的溢出。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "Insurance Asia（引惠誉评级亚太保险展望）", "tc": "Insurance Asia（引惠譽評級亞太保險展望）", "lang": "zh+en"},
 "boards": ["reg", "market"], "themes": ["rating", "capital", "regulation"],
 "tags": {"sc": ["惠誉", "亚太保险", "监管趋严", "资本要求", "2027"], "tc": ["惠譽", "亞太保險", "監管趨嚴", "資本要求", "2027"]},
 "publishedAt": "2026-12-03T06:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/asia-pacific-insurance-faces-tighter-regulations-in-2027-fitch"
},
{
 "id": "insuranceasia-20261204-bolttech-ai-launch-halved",
 "clusterCount": 1, "score": 73, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "bolttech 联手 AWS 与贝恩：AI 令产品上线时间减半　香港一般保险理赔成本降约四成",
           "tc": "bolttech 聯手 AWS 與貝恩：AI 令產品上線時間減半　香港一般保險理賠成本降約四成"},
 "summary": {"sc": "bolttech 与 AWS、贝恩合作扩大 agentic AI 应用：既有合作已令保险计划上线时间缩短逾半，功能开发由数周降至数日；用 AWS 的 Kiro 让非技术人员建原型，需求、规划与测试时间减约五成，车辆型号数据准备由 145 小时降至 15 小时、质检由 20 小时降至 9.5 小时。香港一般保险业务以 AWS Quick 自动化理赔、续保与核保，2026 年理赔处理成本降约 40%；家居险续保约七成个案自动处理，保留人工把关例外。",
             "tc": "bolttech 與 AWS、貝恩合作擴大 agentic AI 應用：既有合作已令保險計劃上線時間縮短逾半，功能開發由數週降至數日；用 AWS 的 Kiro 讓非技術人員建原型，需求、規劃與測試時間減約五成，車輛型號數據準備由 145 小時降至 15 小時、質檢由 20 小時降至 9.5 小時。香港一般保險業務以 AWS Quick 自動化理賠、續保與核保，2026 年理賠處理成本降約 40%；家居險續保約七成個案自動處理，保留人工把關例外。"},
 "why": {"sc": "少数给出「香港本地」量化结果的案例：理赔成本 -40%、续保 70% 自动化。对团队谈 AI，比「模型多强」更有说服力的是这种可核对数字；但要讲清：自动化的是流程搬运，核保判断仍在人手上。",
         "tc": "少數給出「香港本地」量化結果的案例：理賠成本 -40%、續保 70% 自動化。對團隊談 AI，比「模型多強」更有說服力的是這種可核對數字；但要講清：自動化的是流程搬運，核保判斷仍在人手上。"},
 "actions": {
   "front": {"sc": "客户问「AI 会不会乱赔」：可讲这个结构——系统处理常规续保与资料核对，例外与关键决定仍由人审。", "tc": "客戶問「AI 會不會亂賠」：可講這個結構——系統處理常規續保與資料核對，例外與關鍵決定仍由人審。"},
   "midback": {"sc": "自查团队哪些环节是「重复搬运」：续保提醒、资料补齐、报价整理，这些最先可被工具接走。", "tc": "自查團隊哪些環節是「重複搬運」：續保提醒、資料補齊、報價整理，這些最先可被工具接走。"},
   "lead": {"sc": "把 AI 议题从「写文案」转到「缩短理赔与续保周期」，后者才对客户有感。", "tc": "把 AI 議題從「寫文案」轉到「縮短理賠與續保週期」，後者才對客戶有感。"},
   "cross": {"sc": "与 IT／供应商谈自动化时，要求给出「人工复核比例」与「例外处理流程」，不只看节省比例。", "tc": "與 IT／供應商談自動化時，要求給出「人工複核比例」與「例外處理流程」，不只看節省比例。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Asia（引 bolttech、AWS、Bain）", "tc": "Insurance Asia（引 bolttech、AWS、Bain）", "lang": "zh+en"},
 "boards": ["tech"], "themes": ["ai", "claims-automation", "insurtech"],
 "tags": {"sc": ["bolttech", "AWS", "agentic AI", "理赔自动化", "香港"], "tc": ["bolttech", "AWS", "agentic AI", "理賠自動化", "香港"]},
 "publishedAt": "2026-12-04T05:30:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/bolttech-halves-insurance-launch-times-ai"
},
{
 "id": "insuranceasia-20261204-asian-insurtech-funding-q3",
 "clusterCount": 1, "score": 70, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "stats",
 "title": {"sc": "CB Insights：亚洲保险科技三季度仅融资 4,200 万美元、12 宗　全球环比跌 44%",
           "tc": "CB Insights：亞洲保險科技三季度僅融資 4,200 萬美元、12 宗　全球環比跌 44%"},
 "summary": {"sc": "CB Insights《State of Insurtech》显示，2026 年三季度亚洲保险科技公司融资 4,200 万美元、共 12 宗，全球排第三，次于美国（12 亿美元、67 宗）与欧洲（6,600 万美元、21 宗）。全球保险科技股权融资环比跌 44% 至 14 亿美元，交易宗数为 2022 年初以来最低；首三季累计 56 亿美元、334 宗，相当于 2025 年全年的 87.5%。",
             "tc": "CB Insights《State of Insurtech》顯示，2026 年三季度亞洲保險科技公司融資 4,200 萬美元、共 12 宗，全球排第三，次於美國（12 億美元、67 宗）與歐洲（6,600 萬美元、21 宗）。全球保險科技股權融資環比跌 44% 至 14 億美元，交易宗數為 2022 年初以來最低；首三季累計 56 億美元、334 宗，相當於 2025 年全年的 87.5%。"},
 "why": {"sc": "「亚洲第三」听起来体面，但 4,200 万美元的绝对额说明资本在收紧。对依赖 insurtech 工具的中介，含义是供应商会更集中、并购会加快——选工具要看对方资金与续存能力，而不只看 demo。",
         "tc": "「亞洲第三」聽起來體面，但 4,200 萬美元的絕對額說明資本在收緊。對依賴 insurtech 工具的中介，含義是供應商會更集中、併購會加快——選工具要看對方資金與續存能力，而不只看 demo。"},
 "actions": {
   "front": {"sc": "客户被推荐某新平台时，可提醒先看公司规模与背后股东，不急于把全部客户资料迁进去。", "tc": "客戶被推薦某新平台時，可提醒先看公司規模與背後股東，不急於把全部客戶資料遷進去。"},
   "midback": {"sc": "盘点自家依赖的 insurtech 供应商，标注其融资阶段与替代方案。", "tc": "盤點自家依賴的 insurtech 供應商，標註其融資階段與替代方案。"},
   "lead": {"sc": "团队引入新工具时加一道「供应商续存风险」评估，别只看功能。", "tc": "團隊引入新工具時加一道「供應商續存風險」評估，別只看功能。"},
   "cross": {"sc": "与投资端交流：亚洲 insurtech 估值回调，反而是产业资本与险企战略投资的机会窗口。", "tc": "與投資端交流：亞洲 insurtech 估值回調，反而是產業資本與險企戰略投資的機會窗口。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 1, "cross": 2},
 "source": {"sc": "Insurance Asia（引 CB Insights State of Insurtech）", "tc": "Insurance Asia（引 CB Insights State of Insurtech）", "lang": "zh+en"},
 "boards": ["tech", "market"], "themes": ["funding", "insurtech", "capital"],
 "tags": {"sc": ["保险科技", "融资", "CB Insights", "2026 三季度"], "tc": ["保險科技", "融資", "CB Insights", "2026 三季度"]},
 "publishedAt": "2026-12-04T06:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/asian-insurtechs-raise-42m-global-funding-sinks-in-q3-2026"
},
{
 "id": "insuranceasia-20261203-japan-life-bond-impairment",
 "clusterCount": 1, "score": 70, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "日本寿险或可免为债券未实现亏损计提减值　新规最快 2027 年度提前采用",
           "tc": "日本壽險或可免為債券未實現虧損計提減值　新規最快 2027 年度提前採用"},
 "summary": {"sc": "彭博报道，日本注册会计师协会正考虑引入预期信用损失新规，最快 2030 年度生效、容许 2027 年度起提前采用；若发行人信用风险未恶化，寿险公司可不为因利率上升而跌价的日本国债等债券计提减值。现行规则下，公允价值较成本跌 50% 以上，或跌 30%–50% 且发行人信用转差，即可能触发减值。CreditSights 指主要关注点仍是保单退保与失效，而非高利率的经济影响。",
             "tc": "彭博報道，日本註冊會計師協會正考慮引入預期信用損失新規，最快 2030 年度生效、容許 2027 年度起提前採用；若發行人信用風險未惡化，壽險公司可不為因利率上升而跌價的日本國債等債券計提減值。現行規則下，公允價值較成本跌 50% 以上，或跌 30%–50% 且發行人信用轉差，即可能觸發減值。CreditSights 指主要關注點仍是保單退保與失效，而非高利率的經濟影響。"},
 "why": {"sc": "看着技术，实质是「利率上行如何不进利润表」。香港保险公司同样持大量债券，但用的是 IFRS 9／HKFRS 9，规则不同——谈「日本经验」时必须讲清准则差异，不能直接类比。",
         "tc": "看著技術，實質是「利率上行如何不進利潤表」。香港保險公司同樣持大量債券，但用的是 IFRS 9／HKFRS 9，規則不同——談「日本經驗」時必須講清準則差異，不能直接類比。"},
 "actions": {
   "front": {"sc": "客户问「加息会不会令保司亏损」：可区分「账面未实现亏损」与「偿付能力」，并说明不同市场会计准则不同。", "tc": "客戶問「加息會不會令保司虧損」：可區分「帳面未實現虧損」與「償付能力」，並說明不同市場會計準則不同。"},
   "midback": {"sc": "整理一页「利率上行对保司的三层影响」（会计、偿付能力、退保行为），供高客答疑。", "tc": "整理一頁「利率上行對保司的三層影響」（會計、償付能力、退保行為），供高客答疑。"},
   "lead": {"sc": "团队别把日本会计新规讲成「香港也会放宽」，两地准则不同。", "tc": "團隊別把日本會計新規講成「香港也會放寬」，兩地準則不同。"},
   "cross": {"sc": "与投资顾问交流时，关注险企债券组合久期与退保率，比单看利润表更早看到压力。", "tc": "與投資顧問交流時，關注險企債券組合久期與退保率，比單看利潤表更早看到壓力。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 1, "cross": 1},
 "source": {"sc": "Insurance Asia（引彭博、CreditSights）", "tc": "Insurance Asia（引彭博、CreditSights）", "lang": "zh+en"},
 "boards": ["market"], "themes": ["accounting", "interest-rate", "life"],
 "tags": {"sc": ["日本寿险", "债券减值", "会计准则", "利率上行"], "tc": ["日本壽險", "債券減值", "會計準則", "利率上行"]},
 "publishedAt": "2026-12-03T05:45:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/japans-life-insurers-could-avoid-bond-impairment-charges"
},
{
 "id": "ian-20261203-peak-re-ekart-roth-dies",
 "clusterCount": 1, "score": 70, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasianews", "contentKind": "news",
 "title": {"sc": "鼎睿再保险（Peak Re）联合创办人 Eckart Roth 逝世",
           "tc": "鼎睿再保險（Peak Re）聯合創辦人 Eckart Roth 逝世"},
 "summary": {"sc": "InsuranceAsia News 12 月 3 日报道，香港再保险公司鼎睿（Peak Re）联合创办人 Eckart Roth 逝世。他于 2022 年 9 月退休，结束 30 年再保险生涯；当年与 Franz-Josef Hahn 共同创办这家总部设于香港的再保公司，是香港本土再保平台的重要奠基者之一。",
             "tc": "InsuranceAsia News 12 月 3 日報道，香港再保險公司鼎睿（Peak Re）聯合創辦人 Eckart Roth 逝世。他於 2022 年 9 月退休，結束 30 年再保險生涯；當年與 Franz-Josef Hahn 共同創辦這家總部設於香港的再保公司，是香港本土再保平台的重要奠基者之一。"},
 "why": {"sc": "人事消息不是业务信号，但 Peak Re 是香港本土培育的再保平台，创办人离世属行业记忆。谈香港再保生态时可作背景，不宜延伸解读公司策略或股东动向。",
         "tc": "人事消息不是業務信號，但 Peak Re 是香港本土培育的再保平台，創辦人離世屬行業記憶。談香港再保生態時可作背景，不宜延伸解讀公司策略或股東動向。"},
 "actions": {
   "front": {"sc": "无直接客户动作；若客户提到再保人背景，可简述鼎睿是香港本土再保公司。", "tc": "無直接客戶動作；若客戶提到再保人背景，可簡述鼎睿是香港本土再保公司。"},
   "midback": {"sc": "在企业险／再保资料库里补一条鼎睿的创办背景，方便日后引用。", "tc": "在企業險／再保資料庫裡補一條鼎睿的創辦背景，方便日後引用。"},
   "lead": {"sc": "团队不必转发讣闻，避免被误读为与公司关系或立场。", "tc": "團隊不必轉發訃聞，避免被誤讀為與公司關係或立場。"},
   "cross": {"sc": "与再保渠道交流时，可借此了解香港再保人才梯队的接续情况。", "tc": "與再保渠道交流時，可藉此了解香港再保人才梯隊的接續情況。"}
 },
 "rolesImpact": {"front": 0, "midback": 1, "lead": 1, "cross": 1},
 "source": {"sc": "InsuranceAsia News", "tc": "InsuranceAsia News", "lang": "zh+en"},
 "boards": ["insurer"], "themes": ["people", "reinsurance", "hong-kong"],
 "tags": {"sc": ["鼎睿", "Peak Re", "Eckart Roth", "再保险"], "tc": ["鼎睿", "Peak Re", "Eckart Roth", "再保險"]},
 "publishedAt": "2026-12-03T19:27:00+08:00",
 "originalUrl": "https://insuranceasianews.com/peak-re-co-founder-eckart-roth-dies/"
},
{
 "id": "ian-20261203-low-altitude-insurance-data-silos",
 "clusterCount": 1, "score": 71, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasianews", "contentKind": "news",
 "title": {"sc": "Insurtech Insights Asia：数据孤岛与监管差异卡住低空保险　eVTOL 与跨境无人机投保难",
           "tc": "Insurtech Insights Asia：數據孤島與監管差異卡住低空保險　eVTOL 與跨境無人機投保難"},
 "summary": {"sc": "InsuranceAsia News 12 月 3 日报道，Insurtech Insights Asia 2026 座谈指出，香港、澳门与大湾区其他城市之间数据分散、规则不一，令 eVTOL（电动垂直起降飞行器）与跨境无人机营运的承保复杂化；有与会保险公司提出不同应对做法。报道未披露具体产品结构或保费水平。",
             "tc": "InsuranceAsia News 12 月 3 日報道，Insurtech Insights Asia 2026 座談指出，香港、澳門與大灣區其他城市之間數據分散、規則不一，令 eVTOL（電動垂直起降飛行器）與跨境無人機營運的承保複雜化；有與會保險公司提出不同應對做法。報道未披露具體產品結構或保費水平。"},
 "why": {"sc": "低空经济是港府点名的新兴风险口子，但卡点不在承保意愿，而在数据与跨境监管。对做企业险的同事，这是「先别急着卖，先问数据从哪来」的典型场景。",
         "tc": "低空經濟是港府點名的新興風險口子，但卡點不在承保意願，而在數據與跨境監管。對做企業險的同事，這是「先別急著賣，先問數據從哪來」的典型場景。"},
 "actions": {
   "front": {"sc": "客户问「无人机／eVTOL 保险有无得买」：如实说承保能力在，但跨境航段与数据核验仍是难点，先做风险盘点。", "tc": "客戶問「無人機／eVTOL 保險有無得買」：如實說承保能力在，但跨境航段與數據核驗仍是難點，先做風險盤點。"},
   "midback": {"sc": "把低空经济相关客户按「境内／跨境」分类，跨境者先确认航段审批与数据来源。", "tc": "把低空經濟相關客戶按「境內／跨境」分類，跨境者先確認航段審批與數據來源。"},
   "lead": {"sc": "团队别把低空经济讲成现成产品线，目前公开信息仍以座谈讨论为主。", "tc": "團隊別把低空經濟講成現成產品線，目前公開信息仍以座談討論為主。"},
   "cross": {"sc": "与科技、物流客户交换线索：数据共享机制一旦成形，承保与定价才会真正打开。", "tc": "與科技、物流客戶交換線索：數據共享機制一旦成形，承保與定價才會真正打開。"}
 },
 "rolesImpact": {"front": 1, "midback": 1, "lead": 1, "cross": 2},
 "source": {"sc": "InsuranceAsia News（Insurtech Insights Asia 2026 座谈）", "tc": "InsuranceAsia News（Insurtech Insights Asia 2026 座談）", "lang": "zh+en"},
 "boards": ["tech", "market"], "themes": ["low-altitude", "cross-border", "gba"],
 "tags": {"sc": ["低空经济", "eVTOL", "无人机保险", "大湾区", "跨境"], "tc": ["低空經濟", "eVTOL", "無人機保險", "大灣區", "跨境"]},
 "publishedAt": "2026-12-03T16:30:00+08:00",
 "originalUrl": "https://insuranceasianews.com/ready-for-takeoff-data-silos-regulatory-gaps-hinder-low-altitude-insurance/"
},
{
 "id": "insuranceasia-20261204-aon-advisory-launch",
 "clusterCount": 1, "score": 70, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "怡安设逾 600 人顾问业务 Aon Advisory　整合精算、资本与 AI 能力服务险企",
           "tc": "怡安設逾 600 人顧問業務 Aon Advisory　整合精算、資本與 AI 能力服務險企"},
 "summary": {"sc": "怡安成立 Aon Advisory，整合原策略与科技团队及 Inpoint，逾 600 名员工，覆盖精算服务、资本与核保、理赔方案、分析建模、科技与 AI、人力转型，服务产险、寿险与健康福利三大板块；寿险侧重资本效率、资产负债表策略与风险转移，并以 PathWise 精算平台支援。怡安称将继续投资顾问能力。",
             "tc": "怡安成立 Aon Advisory，整合原策略與科技團隊及 Inpoint，逾 600 名員工，覆蓋精算服務、資本與核保、理賠方案、分析建模、科技與 AI、人力轉型，服務產險、壽險與健康福利三大板塊；壽險側重資本效率、資產負債表策略與風險轉移，並以 PathWise 精算平台支援。怡安稱將繼續投資顧問能力。"},
 "why": {"sc": "经纪巨头正把「卖保单」之外的精算与资本顾问做成独立生意，背后是 IFRS 17／RBC 下险企对资本效率的刚性需求。对做高客与家办的团队，这意味着与险企谈判时，对方背后可能多一层第三方资本顾问。",
         "tc": "經紀巨頭正把「賣保單」之外的精算與資本顧問做成獨立生意，背後是 IFRS 17／RBC 下險企對資本效率的剛性需求。對做高客與家辦的團隊，這意味著與險企談判時，對方背後可能多一層第三方資本顧問。"},
 "actions": {
   "front": {"sc": "客户问「为什么保司近年老在调产品」：可解释资本与会计准则压力，产品调整常是资本效率考量。", "tc": "客戶問「為什麼保司近年老在調產品」：可解釋資本與會計準則壓力，產品調整常是資本效率考量。"},
   "midback": {"sc": "关注 Aon Advisory 的公开报告与方法论，作为资本与产品策略的外部参照。", "tc": "關注 Aon Advisory 的公開報告與方法論，作為資本與產品策略的外部參照。"},
   "lead": {"sc": "团队理解产业链分工变化：经纪、顾问、精算的边界在移动，别只盯同业竞争。", "tc": "團隊理解產業鏈分工變化：經紀、顧問、精算的邊界在移動，別只盯同業競爭。"},
   "cross": {"sc": "与家办客户谈保险资本效率时，可引「险企自己也在买顾问服务」作佐证。", "tc": "與家辦客戶談保險資本效率時，可引「險企自己也在買顧問服務」作佐證。"}
 },
 "rolesImpact": {"front": 1, "midback": 2, "lead": 1, "cross": 2},
 "source": {"sc": "Insurance Asia（引怡安）", "tc": "Insurance Asia（引怡安）", "lang": "zh+en"},
 "boards": ["market", "tech"], "themes": ["advisory", "capital", "consulting"],
 "tags": {"sc": ["怡安", "Aon Advisory", "精算", "资本效率", "顾问"], "tc": ["怡安", "Aon Advisory", "精算", "資本效率", "顧問"]},
 "publishedAt": "2026-12-04T05:15:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/aon-launches-insurance-advisory-business-600-plus-employees"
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
    # derive summaryShort from summary (first sentence-ish, <= 110 chars)
    for lang in ('sc', 'tc'):
        s = n['summary'][lang]
        cut = s.split('。')[0]
        n.setdefault('summaryShort', {})[lang] = cut[:120]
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

ts = now.strftime('%Y-%m-%dT%H:%M:%S+08:00')
lc = json.load(open('data/last-check.json', encoding='utf-8'))
lc['lastCheck'] = ts
for k, v in lc.get('sources', {}).items():
    v['last'] = ts
json.dump(lc, open('data/last-check.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('lastCheck ->', ts, '| sources:', len(lc.get('sources', {})))
