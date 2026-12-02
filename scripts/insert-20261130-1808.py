#!/usr/bin/env python3
"""Insert 2026-11-30 collected items into data/live-items.json (prepend) + bump meta."""
import json
from datetime import datetime, timezone, timedelta

P = 'data/live-items.json'
HKT = timezone(timedelta(hours=8))

NEW = [
{
 "id": "govhk-2025-insurance-sector-receipts-20261130",
 "clusterCount": 1, "score": 88, "verifyStatus": "verified",
 "sourceTier": "official", "sourceKey": "govhk", "contentKind": "stats",
 "title": {"sc": "2025 年保险业总收益破万亿　达 10,054 亿元、按年升 38%　六大行业之首",
           "tc": "2025 年保險業總收益破萬億　達 10,054 億元、按年升 38%　六大行業之首"},
 "summary": {"sc": "政府统计处 11 月 30 日公布 2025 年经济活动按年统计调查结果：保险业总收益 10,054 亿元，按年升 38.0%，为六大行业之首；平均每间公司总收益 3.733 亿元（+38.8%）。营运开支及雇员薪酬合计 750 亿元（+2.0%）。全行约 2,700 间公司、8.19 万人从业。",
             "tc": "政府統計處 11 月 30 日公佈 2025 年經濟活動按年統計調查結果：保險業總收益 10,054 億元，按年升 38.0%，為六大行業之首；平均每間公司總收益 3.733 億元（+38.8%）。營運開支及僱員薪酬合計 750 億元（+2.0%）。全行約 2,700 間公司、8.19 萬人從業。"},
 "why": {"sc": "收入升 38%、成本只升 2%，说明这轮景气是靠新单撑起来的，而不是靠加人加开支。对 IFA：行业在扩张，议价空间在；但同一组数据也会被监管用来追问「钱是花在渠道费用还是客户保障上」，佣金与费用的口径只会更紧。",
         "tc": "收入升 38%、成本只升 2%，說明這輪景氣是靠新單撐起來的，而不是靠加人加開支。對 IFA：行業在擴張，議價空間在；但同一組數據也會被監管用來追問「錢是花在渠道費用還是客戶保障上」，佣金與費用的口徑只會更緊。"},
 "actions": {
   "front": {"sc": "客户说「保险业是不是走下坡」时，用 10,054 亿、按年升 38% 回答。", "tc": "客戶說「保險業是不是走下坡」時，用 10,054 億、按年升 38% 回答。"},
   "midback": {"sc": "把这组数据存进行业底稿，作为年度汇报与合规论证的宏观锚点。", "tc": "把這組數據存進行業底稿，作為年度匯報與合規論證的宏觀錨點。"},
   "lead": {"sc": "用「收入升 38%、成本只升 2%」讲行业效率，支撑团队扩张与招聘论证。", "tc": "用「收入升 38%、成本只升 2%」講行業效率，支撐團隊擴張與招聘論證。"},
   "cross": {"sc": "对照金融业（银行除外）与银行业的增幅，向跨境客户解释香港金融业的结构变化。", "tc": "對照金融業（銀行除外）與銀行業的增幅，向跨境客戶解釋香港金融業的結構變化。"}
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 1},
 "source": {"sc": "政府统计处（新闻公报）", "tc": "政府統計處（新聞公報）", "lang": "zh"},
 "boards": ["market"], "themes": ["hong-kong", "statistics", "market"],
 "tags": {"sc": ["保险业总收益", "政府统计处", "2025年", "万亿"], "tc": ["保險業總收益", "政府統計處", "2025年", "萬億"]},
 "publishedAt": "2026-11-30T16:30:00+08:00",
 "originalUrl": "https://www.info.gov.hk/gia/general/202611/30/P2026113000279.htm"
},
{
 "id": "fwd-hk-pcpd-breach-4300-20261129",
 "clusterCount": 1, "score": 74, "verifyStatus": "verified",
 "sourceTier": "media", "sourceKey": "hk01", "contentKind": "news",
 "title": {"sc": "富卫香港网上平台资料外泄　私隐公署初估约 4,300 人受影响、涉代理身份证号",
           "tc": "富衛香港網上平台資料外洩　私隱公署初估約 4,300 人受影響、涉代理身份證號"},
 "summary": {"sc": "富卫香港 11 月 24 日发现网上平台部分功能有未授权活动，29 日在网站发通知。私隐专员公署同日初步估计约 4,300 人受影响：约 1,600 名客户涉姓名、出生日期或银行户口号码；约 2,700 名保险代理涉姓名、香港身份证号码及地址。公署已展开循规审查，富卫称已隔离受影响功能并展开数码鉴证。",
             "tc": "富衛香港 11 月 24 日發現網上平台部分功能有未授權活動，29 日在網站發通知。私隱專員公署同日初步估計約 4,300 人受影響：約 1,600 名客戶涉姓名、出生日期或銀行戶口號碼；約 2,700 名保險代理涉姓名、香港身份證號碼及地址。公署已展開循規審查，富衛稱已隔離受影響功能並展開數碼鑑證。"},
 "why": {"sc": "这已是 11 月第 5 间出事的香港保险公司（OneDegree、苏黎世、保柏、富卫、保诚），已公布规模的个案合计逾 15.5 万人次。代理侧涉身份证与地址，说明外泄不只是「客户问题」——团队的住址与证件资料同样躺在别人的系统里。",
         "tc": "這已是 11 月第 5 間出事的香港保險公司（OneDegree、蘇黎世、保柏、富衛、保誠），已公佈規模的個案合計逾 15.5 萬人次。代理側涉身份證與地址，說明外洩不只是「客戶問題」——團隊的住址與證件資料同樣躺在別人的系統裡。"},
 "actions": {
   "front": {"sc": "客户问「我资料安不安全」时只讲已公开事实：4,300 人、字段分类、公署已审查；不猜名单，也不承诺「你不在其中」。", "tc": "客戶問「我資料安不安全」時只講已公開事實：4,300 人、欄位分類、公署已審查；不猜名單，也不承諾「你不在其中」。"},
   "midback": {"sc": "把「承保商资料外泄」写进客服预案：受影响名单核对路径、通知话术、投诉转介流程。", "tc": "把「承保商資料外洩」寫進客服預案：受影響名單核對路徑、通知話術、投訴轉介流程。"},
   "lead": {"sc": "检视团队自己客户资料的存放与分享权限，落实最小必要与双因素验证，别只叫客户改密码。", "tc": "檢視團隊自己客戶資料的存放與分享權限，落實最小必要與雙因素驗證，別只叫客戶改密碼。"},
   "cross": {"sc": "与合作平台确认通报责任与时限，避免客户从第三方先得知消息。", "tc": "與合作平臺確認通報責任與時限，避免客戶從第三方先得知消息。"}
 },
 "rolesImpact": {"front": 3, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "香港01（引私隐专员公署）", "tc": "香港01（引私隱專員公署）", "lang": "zh"},
 "boards": ["insurer", "tech"], "themes": ["cyber", "hong-kong", "compliance"],
 "tags": {"sc": ["富卫", "资料外泄", "私隐公署", "网络安全", "保险代理"], "tc": ["富衛", "資料外洩", "私隱公署", "網絡安全", "保險代理"]},
 "publishedAt": "2026-11-29",
 "originalUrl": "https://www.hk01.com/article/60416249"
},
{
 "id": "insuranceasia-singapore-ilp-highlights-sheet-20261130",
 "clusterCount": 1, "score": 72, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "news",
 "title": {"sc": "新加坡收紧投连险披露　2027 年 6 月起须提供「产品重点说明书」 [EN原文]",
           "tc": "新加坡收緊投連險披露　2027 年 6 月起須提供「產品重點說明書」 [EN原文]"},
 "summary": {"sc": "Insurance Asia 11 月 30 日报道，新加坡金管局要求险企自 2027 年 6 月 1 日起为投连险提供「产品重点说明书」，列明主要特点、风险、费用与红利条件，并以图解显示不同客户类别的收费，设六个月过渡期；当地寿险协会另于 11 月 16 日起加入 0% 回报情景（演示利率上限仍为 4% 与 8%）。",
             "tc": "Insurance Asia 11 月 30 日報導，新加坡金管局要求險企自 2027 年 6 月 1 日起為投連險提供「產品重點說明書」，列明主要特點、風險、費用與紅利條件，並以圖解顯示不同客戶類別的收費，設六個月過渡期；當地壽險協會另於 11 月 16 日起加入 0% 回報情景（演示利率上限仍為 4% 與 8%）。"},
 "why": {"sc": "香港与新加坡在投连式产品的披露上长期互相参照。新加坡把「费用怎么收」做成标准表格与图解，很可能就是下一块拼图。对 IFA：现在就把自家投连产品的费用讲清楚，比等监管要求再改话术省事得多。",
         "tc": "香港與新加坡在投連式產品的披露上長期互相參照。新加坡把「費用怎麼收」做成標準表格與圖解，很可能就是下一塊拼圖。對 IFA：現在就把自家投連產品的費用講清楚，比等監管要求再改話術省事得多。"},
 "actions": {
   "front": {"sc": "给投连客户做一页「费用与收费」图解，先于监管要求。", "tc": "給投連客戶做一頁「費用與收費」圖解，先於監管要求。"},
   "midback": {"sc": "对标新加坡 PHS 要素，检查现有产品说明是否已覆盖风险、费用与红利条件。", "tc": "對標新加坡 PHS 要素，檢查現有產品說明是否已覆蓋風險、費用與紅利條件。"},
   "lead": {"sc": "把「披露标准化」列入明年产品培训议题。", "tc": "把「披露標準化」列入明年產品培訓議題。"},
   "cross": {"sc": "留意客户同时持有两地投连保单时的披露口径差异。", "tc": "留意客戶同時持有兩地投連保單時的披露口徑差異。"}
 },
 "rolesImpact": {"front": 2, "midback": 3, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Asia", "tc": "Insurance Asia", "lang": "en"},
 "boards": ["reg", "product"], "themes": ["reg", "product", "disclosure"],
 "tags": {"sc": ["新加坡", "投连险", "产品重点说明书", "MAS", "披露"], "tc": ["新加坡", "投連險", "產品重點說明書", "MAS", "披露"]},
 "publishedAt": "2026-11-30T15:32:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/news/singapore-tightens-disclosure-rules-investment-linked-insurance"
},
{
 "id": "insuranceasia-clyde-six-emerging-risks-2027-20261130",
 "clusterCount": 1, "score": 70, "verifyStatus": "verified",
 "sourceTier": "pro", "sourceKey": "insuranceasia", "contentKind": "report",
 "title": {"sc": "Clyde & Co 列出 2027 年六大新兴风险　极端天气、AI、能源安全与国家级网络攻击 [EN原文]",
           "tc": "Clyde & Co 列出 2027 年六大新興風險　極端天氣、AI、能源安全與國家級網絡攻擊 [EN原文]"},
 "summary": {"sc": "Insurance Asia 11 月 30 日报道，Clyde & Co 综合保险、经纪与风险专业人士访谈，列出 2027 年六大新兴风险：极端天气、国家级网络攻击、AI 应用、能源安全、人与社会风险，以及超加工食品引发的诉讼。报告指这些风险相互交织，AI 系统嵌在流程中不易察觉，损失累积与责任归属最难评估。",
             "tc": "Insurance Asia 11 月 30 日報導，Clyde & Co 綜合保險、經紀與風險專業人士訪談，列出 2027 年六大新興風險：極端天氣、國家級網絡攻擊、AI 應用、能源安全、人與社會風險，以及超加工食品引發的訴訟。報告指這些風險相互交織，AI 系統嵌在流程中不易察覺，損失累積與責任歸屬最難評估。"},
 "why": {"sc": "这份清单可以直接当客户风险体检表：企业客户最常忽略能源与供应链，个人客户对 AI 判赔与超加工食品诉讼几乎无感。对 IFA：把风险语言从「保额够不够」升级到「哪一类风险正在变大」，才是明年的差异化。",
         "tc": "這份清單可以直接當客戶風險體檢表：企業客戶最常忽略能源與供應鏈，個人客戶對 AI 判賠與超加工食品訴訟幾乎無感。對 IFA：把風險語言從「保額夠不夠」升級到「哪一類風險正在變大」，才是明年的差異化。"},
 "actions": {
   "front": {"sc": "拜访企业客户时用六大风险开场，问对方今年哪一项变化最大。", "tc": "拜訪企業客戶時用六大風險開場，問對方今年哪一項變化最大。"},
   "midback": {"sc": "对照清单检查现有产品除外责任与条款是否覆盖新兴风险。", "tc": "對照清單檢查現有產品除外責任與條款是否覆蓋新興風險。"},
   "lead": {"sc": "把清单做成季度培训材料，训练「先问风险、再谈产品」。", "tc": "把清單做成季度培訓材料，訓練「先問風險、再談產品」。"},
   "cross": {"sc": "关注 AI 与数据跨境对跨境架构客户的合规影响。", "tc": "關注 AI 與數據跨境對跨境架構客戶的合規影響。"}
 },
 "rolesImpact": {"front": 2, "midback": 2, "lead": 2, "cross": 2},
 "source": {"sc": "Insurance Asia（引 Clyde & Co）", "tc": "Insurance Asia（引 Clyde & Co）", "lang": "en"},
 "boards": ["market"], "themes": ["risk", "climate", "ai"],
 "tags": {"sc": ["新兴风险", "Clyde & Co", "极端天气", "网络攻击", "AI"], "tc": ["新興風險", "Clyde & Co", "極端天氣", "網絡攻擊", "AI"]},
 "publishedAt": "2026-11-30T05:00:00+08:00",
 "originalUrl": "https://insuranceasia.com/insurance/in-focus/six-emerging-risks-could-reshape-insurance-exposures-in-2027"
},
]

d = json.load(open(P, encoding='utf-8'))
items = d['items']
have = {i['id'] for i in items}
added = []
for n in NEW:
    if n['id'] in have:
        print('SKIP dup', n['id'])
        continue
    added.append(n)
d['items'] = added + items

now = datetime.now(HKT)
meta = d.setdefault('meta', {})
meta['generatedAt'] = now.strftime('%Y-%m-%dT%H:%M:%S+08:00')
meta['itemCount'] = len(d['items'])
n = len(d['items'])
meta['windowNote'] = {'sc': f'本库{n}条。', 'tc': f'本庫{n}條。'}

json.dump(d, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'total', n)
for a in added:
    print(' +', a['id'], a['publishedAt'])
