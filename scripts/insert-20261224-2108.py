#!/usr/bin/env python3
"""Insert 2026-12-24 21:08 batch.

窗口：2026-12-24 18:08 → 2026-12-24 21:08（3 小时，平安夜）

本批 2 条：
  1) 金管局 12-24 19:45 新闻公报〈金管局节日推出新一轮防骗宣传〉
     —— 因应 11 月底以来连串资料外泄事件；电台声带（雷霆881／叱咤903）、
     即时通讯节日贴图「嗱喳蕉」、社媒帖文；重申「唔撳、唔講、唔過數」与「零信任」；
     12 月起三集《如果世界》防骗短片（official / verified，已读政府新闻公报全文）
  2) AM Best 首评宝丰保险（香港）A-／稳定（2026-12-23 11:24 EST＝香港时间 12-24 00:24，
     属上一窗口漏网，按真实原始日期补录）：SCB 60%／SCSB 40%、约九成直保经 SCB 渠道、
     综合成本率长期低于 90%、2025 净投资回报 5.4%；拟拓分入再保（pro / verified，已读 AM Best 原文）

同日复核无新增（不重复入库）：
  · 保监局新闻稿列表：最新仍 24/12 非执行董事任命（已入库）
  · 保监局 2026 通函列表：最新仍 18/12 两份（已在库）
  · 金管局新闻稿列表：最新仍 21/12（已在库）
  · Asia Insurance Review 24/12 苏黎世 38,583 人外泄 —— 11/20、12/14 已入库（重报）
  · SCMP 23/12 17:30 SFC 券商网络安全（全年损失 US$12.8m、56 宗报告）—— 证券商为主，
    IA 面向的「保持警觉」已于 12/23 入库，不另立条目
  · techritual／hk01 24/12 忠意 157 人 —— 12/23 已入库（18:08 批已列明同事件不重收）
  · gmteight 24/12 重报 sidecar ILS（10/14 旧闻）、H1 统计（10/23 旧闻）—— 不采
  · yesdaily 24/12 数则「最新消息」为 2016–2019 旧稿 —— 不采

用法: python3 scripts/insert-20261224-2108.py [--dry]
"""
import json
import shutil
import sys

LIVE = "data/live-items.json"
NOW = "2026-12-24T21:08:00+08:00"

CONTENT_ROLE = {
    "sc": "本站条目为导读与索引：摘要/动作卡由本站整理，不替代原文。请点「打开原文」核对。",
    "tc": "本站條目為導讀與索引：摘要/動作卡由本站整理，不替代原文。請點「打開原文」核對。",
}


def short(txt, n=110):
    return txt if len(txt) <= n else txt[:n] + "…"


hkma_anti_scam = {
    "id": "hkma-20261224-anti-scam-campaign-precision-fraud",
    "clusterCount": 1,
    "score": 85,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "hkma",
    "contentKind": "press",
    "title": {
        "sc": "金管局圣诞推新一轮防骗宣传　针对外泄资料「精准诈骗」　电台声带、节日贴图、社媒帖文三管齐下",
        "tc": "金管局聖誕推新一輪防騙宣傳　針對外洩資料「精準詐騙」　電台聲帶、節日貼圖、社媒帖文三管齊下",
    },
    "summary": {
        "sc": "金管局 12 月 24 日 19:45 宣布推出新一轮预防「精准诈骗」公众教育：因应 11 月底以来连串资料外泄事件，即日起在雷霆 881 及叱咤 903 播出全新电台宣传声带（郑裕玲演绎如何识破冒客服、「撳 link」骗局），并推出以原创骗徒角色「嗱喳蕉」为主角的即时通讯节日贴图，同时在 Facebook、Instagram、LinkedIn 持续发放帖文。局方 12 月起已推出三集《如果世界》防骗短片，围绕精准诈骗（用外泄的姓名、会员纪录、户口资料度身订造骗局）、零信任（凡涉金钱均须循官方渠道核实）、网络安全纪律（独立密码、多重认证、核实软件来源）三大主题；重申遇可疑信息切记「唔撳、唔講、唔過數」，即使来电者能说出姓名及资料亦不代表身份属实。",
        "tc": "金管局 12 月 24 日 19:45 宣布推出新一輪預防「精準詐騙」公眾教育：因應 11 月底以來連串資料外洩事件，即日起在雷霆 881 及叱咤 903 播出全新電台宣傳聲帶（鄭裕玲演繹如何識破冒客服、「撳 link」騙局），並推出以原創騙徒角色「嗱喳蕉」為主角的即時通訊節日貼圖，同時在 Facebook、Instagram、LinkedIn 持續發放帖文。局方 12 月起已推出三集《如果世界》防騙短片，圍繞精準詐騙（用外洩的姓名、會員紀錄、戶口資料度身訂造騙局）、零信任（凡涉金錢均須循官方渠道核實）、網絡安全紀律（獨立密碼、多重認證、核實軟件來源）三大主題；重申遇可疑信息切記「唔撳、唔講、唔過數」，即使來電者能說出姓名及資料亦不代表身份屬實。",
    },
    "why": {
        "sc": "外泄事件密集期的官方防骗口径更新，直接对应前线最常见的场景：客户收到自称保险公司或银行的来电、短讯。三个可复述的要点是「唔撳、唔講、唔過數」、「凡涉金钱一律零信任」、改走官方渠道核实。注意这是金管局（银行监管方）的公众教育，不是保监局的新监管要求——保险业的官方口径仍是 12/2 四监管机构联合呼吁与 12/23 保监局「保持高度警觉」声明；对外引用时要说清是哪一家监管机构发出的。",
        "tc": "外洩事件密集期的官方防騙口徑更新，直接對應前線最常見的場景：客戶收到自稱保險公司或銀行的來電、短訊。三個可複述的要點是「唔撳、唔講、唔過數」、「凡涉金錢一律零信任」、改走官方渠道核實。注意這是金管局（銀行監管方）的公眾教育，不是保監局的新監管要求——保險業的官方口徑仍是 12/2 四監管機構聯合呼籲與 12/23 保監局「保持高度警覺」聲明；對外引用時要說清是哪一家監管機構發出的。",
    },
    "actions": {
        "front": {
            "sc": "客户问「收到自称保险公司的来电说保单有问题、要我点链接」：三句响应——唔撳链接、唔讲密码或 OTP、唔过数；叫客户改用保单文件或官网上的官方热线核实；可提金管局 12/24 起在电台与社媒推出的「精准诈骗」宣传",
            "tc": "客戶問「收到自稱保險公司的來電說保單有問題、要我點連結」：三句回應——唔撳連結、唔講密碼或 OTP、唔過數；叫客戶改用保單文件或官網上的官方熱線核實；可提金管局 12/24 起在電台與社媒推出的「精準詐騙」宣傳",
        },
        "midback": {
            "sc": "把金管局《如果世界》三集短片（精准诈骗／零信任／网络安全纪律）列入团队早会 5 分钟合规小课，用官方素材而不是自编案例",
            "tc": "把金管局《如果世界》三集短片（精準詐騙／零信任／網絡安全紀律）列入團隊早會 5 分鐘合規小課，用官方素材而不是自編案例",
        },
        "lead": {
            "sc": "把「外泄资料被用于度身订造骗局」列为 2027 年初客户教育主题，同步更新前线话术与投诉／异常查询的处理流程",
            "tc": "把「外洩資料被用於度身訂造騙局」列為 2027 年初客戶教育主題，同步更新前線話術與投訴／異常查詢的處理流程",
        },
        "cross": {
            "sc": "跨境客户：内地与港澳的报警与挂失渠道不同，先按当地渠道报案，再按保险公司／银行官方渠道办保单与账户事宜",
            "tc": "跨境客戶：內地與港澳的報警與掛失渠道不同，先按當地渠道報案，再按保險公司／銀行官方渠道辦保單與賬戶事宜",
        },
    },
    "rolesImpact": {"front": 2, "midback": 1, "lead": 1, "cross": 1},
    "boards": ["reg", "tech"],
    "themes": ["cyber", "fraud", "hong-kong"],
    "tags": {
        "sc": ["金管局", "精准诈骗", "防骗宣传", "资料外泄", "零信任", "网络安全"],
        "tc": ["金管局", "精準詐騙", "防騙宣傳", "資料外洩", "零信任", "網絡安全"],
    },
    "source": {
        "sc": "香港金融管理局新闻公报〈金管局节日推出新一轮防骗宣传　多管齐下提醒市民慎防「精准诈骗」〉（2026-12-24 19:45，政府新闻公报代发）",
        "tc": "香港金融管理局新聞公報〈金管局節日推出新一輪防騙宣傳　多管齊下提醒市民慎防「精準詐騙」〉（2026-12-24 19:45，政府新聞公報代發）",
        "lang": "zh",
        "name": "香港金融管理局 / 政府新闻公报",
        "date": "2026-12-24",
        "note": "新闻稿 19:45 发出，另附 PDF 附件；同日 15:00 的〈政府公布保险业监管局任命〉为另一条（已入库）；局方明言措施因应 11 月底以来连串资料外泄事件",
    },
    "featured": False,
    "evergreen": False,
    "publishedAt": "2026-12-24T19:45:00+08:00",
    "originalUrl": "https://www.info.gov.hk/gia/general/202612/24/P2026122400558.htm",
    "contentRole": CONTENT_ROLE,
    "ingestedAt": NOW,
}

ambest_paofoong = {
    "id": "ambest-20261224-paofoong-hk-initial-rating-a-minus",
    "clusterCount": 1,
    "score": 72,
    "verifyStatus": "verified",
    "sourceTier": "pro",
    "sourceKey": "ambest",
    "contentKind": "report",
    "title": {
        "sc": "AM Best 首评宝丰保险（香港）A- 展望稳定　上海商业银行渠道贡献约九成直保业务　综合成本率长期低于 90% [EN原文]",
        "tc": "AM Best 首評寶豐保險（香港）A- 展望穩定　上海商業銀行渠道貢獻約九成直保業務　綜合成本率長期低於 90% [EN原文]",
    },
    "summary": {
        "sc": "AM Best 12 月 23 日（美东时间，香港时间 12 月 24 日 00:24）首次授予宝丰保险（香港）有限公司财务实力评级 A-（优秀）及长期发行人信用评级「a-」，展望稳定。宝丰为香港一般保险公司，上海商业银行（SCB）持股 60%、上海商业储蓄银行（SCSB）持股 40%，服务 SCB 客户逾 50 年，约九成直保业务经 SCB（其委任持牌保险代理机构）而来，组合集中于团体医疗、财产损坏及雇员补偿。AM Best 指其风险调整后资本（BCAR）2025 年末处最强水平、监管偿付能力远高于最低及订明要求，综合成本率长期低于 90%，2025 年净投资回报 5.4% 且连续四年改善；制约因素为资本规模有限及非评级再保资产敞口。公司拟逐步发展分入再保业务以分散组合。",
        "tc": "AM Best 12 月 23 日（美東時間，香港時間 12 月 24 日 00:24）首次授予寶豐保險（香港）有限公司財務實力評級 A-（優秀）及長期發行人信用評級「a-」，展望穩定。寶豐為香港一般保險公司，上海商業銀行（SCB）持股 60%、上海商業儲蓄銀行（SCSB）持股 40%，服務 SCB 客戶逾 50 年，約九成直保業務經 SCB（其委任持牌保險代理機構）而來，組合集中於團體醫療、財產損壞及僱員補償。AM Best 指其風險調整後資本（BCAR）2025 年末處最強水平、監管償付能力遠高於最低及訂明要求，綜合成本率長期低於 90%，2025 年淨投資回報 5.4% 且連續四年改善；制約因素為資本規模有限及非評級再保資產敞口。公司擬逐步發展分入再保業務以分散組合。",
    },
    "why": {
        "sc": "本地中小型银行系险企的一个评级样板：母行渠道给稳定保费、承保纪律守住综合成本率低于 90%，天花板是资本规模与再保对手质素。对前线有用的两点：判断银行渠道型保司的实力，可以看评级与母公司支持承诺（AM Best 提到 SCB 与 SCSB 已出具承诺函）；首次评级文件通常同时披露业务计划（如拟拓分入再保），可作 2027 年观察点。引用时注明这是评级机构观点，不是监管评级。",
        "tc": "本地中小型銀行系險企的一個評級樣板：母行渠道給穩定保費、承保紀律守住綜合成本率低於 90%，天花板是資本規模與再保對手質素。對前線有用的兩點：判斷銀行渠道型保司的實力，可以看評級與母公司支持承諾（AM Best 提到 SCB 與 SCSB 已出具承諾函）；首次評級文件通常同時披露業務計劃（如擬拓分入再保），可作 2027 年觀察點。引用時註明這是評級機構觀點，不是監管評級。",
    },
    "actions": {
        "front": {},
        "midback": {
            "sc": "与本地中小型一般保司谈再保／分保或渠道合作前，把 AM Best 首评结果（A-／稳定）与母公司支持函一并纳入交易对手评估表",
            "tc": "與本地中小型一般保司談再保／分保或渠道合作前，把 AM Best 首評結果（A-／穩定）與母公司支持函一併納入交易對手評估表",
        },
        "lead": {
            "sc": "观察宝丰等银行系险企是否加速转向分入再保与大湾区一般业务；首评后若评级上调，会带动板块估值与人才流向",
            "tc": "觀察寶豐等銀行系險企是否加速轉向分入再保與大灣區一般業務；首評後若評級上調，會帶動板塊估值與人才流向",
        },
        "cross": {},
    },
    "rolesImpact": {"front": 0, "midback": 1, "lead": 1, "cross": 1},
    "boards": ["insurer", "market"],
    "themes": ["ratings", "capital", "distribution"],
    "tags": {
        "sc": ["AM Best", "宝丰保险", "上海商业银行", "信用评级", "综合成本率", "一般保险"],
        "tc": ["AM Best", "寶豐保險", "上海商業銀行", "信用評級", "綜合成本率", "一般保險"],
    },
    "source": {
        "sc": "AM Best 新闻稿〈AM Best Assigns Credit Ratings to Paofoong Insurance Company (Hong Kong) Limited〉（2026-12-23 11:24 EST；Bernama 12-24 09:28 转载）",
        "tc": "AM Best 新聞稿〈AM Best Assigns Credit Ratings to Paofoong Insurance Company (Hong Kong) Limited〉（2026-12-23 11:24 EST；Bernama 12-24 09:28 轉載）",
        "lang": "en",
        "name": "AM Best",
        "date": "2026-12-23",
        "note": "美东时间 12-23 11:24 发稿＝香港时间 12-24 00:24；FSR A-（优秀）／长期 ICR「a-」，展望稳定；宝丰 1931 年创立于上海、1949 年起根植香港，为上海商业银行委任持牌保险代理机构（FA3130）承保方",
    },
    "featured": False,
    "evergreen": False,
    "publishedAt": "2026-12-24T00:24:00+08:00",
    "originalUrl": "https://news.ambest.com/pr/PressContent.aspx?altsrc=2&refnum=38260",
    "contentRole": CONTENT_ROLE,
    "ingestedAt": NOW,
}

NEW = [hkma_anti_scam, ambest_paofoong]

for it in NEW:
    it["summaryShort"] = {
        "sc": short(it["summary"]["sc"]),
        "tc": short(it["summary"]["tc"]),
    }

DEFAULT_NOTE = "2026-12-24 21:08 复核（窗口 12-24 18:08 → 12-24 21:08）：无新增"

NOTES = {
    "ia_press": "2026-12-24 21:08 web_extract 读新闻稿列表：最新仍 24/12 保监局非执行董事任命（已入库），窗口内无新稿",
    "ia_circular": "2026-12-24 21:08 web_extract 读 2026 通函列表：最新仍 18/12 两份（已在库），无新增",
    "ia": "2026-12-24 21:08 复核：通函指引无新增；新闻稿最新 24/12 任命（已入库）",
    "hkma_press": "2026-12-24 21:08 公报复核：19:45〈金管局节日推出新一轮防骗宣传〉（已入库）；金管局列表页最新仍 21/12",
    "hkma": "2026-12-24 21:08 新增 19:45〈金管局节日推出新一轮防骗宣传〉（本条即来源）",
    "aia_news": "2026-12-24 21:08 无新稿（最新 12/22 AIA×蚂蚁健康，已在库）",
    "aia": "2026-12-24 21:08 无新稿",
    "manulife_news": "2026-12-24 21:08 无新稿（新闻中心最新 12/22 李婉嘉人事任命，非重点）",
    "manulife": "2026-12-24 21:08 无新稿",
    "prudential_news": "2026-12-24 21:08 无新稿（最新 11/24 爱尔眼科合作，已在库）",
    "prudential": "2026-12-24 21:08 无新稿",
    "axa_news": "2026-12-24 21:08 无新稿（最新 12/21 平安健康险跨境直付，已在库；AAN 24/12 为同稿重报）",
    "axa": "2026-12-24 21:08 无新稿",
    "sunlife_news": "2026-12-24 21:08 无新稿（新闻室最新 12/14 夹心世代调查，已在库）",
    "sunlife": "2026-12-24 21:08 无新稿",
    "insurance_asia": "2026-12-24 21:08 列表页 404 持续（warn）；搜索无窗口内香港新稿",
    "insuranceasia": "2026-12-24 21:08 无新稿",
    "insurance_business": "2026-12-24 21:08 403 持续，未复核",
    "insurancebusinessmag": "2026-12-24 21:08 403，未复核",
    "scmp_insurance": "2026-12-24 21:08 需代理，未复核；搜索见 23/12 17:30 SFC 券商网络安全（证券商为主、非保险，未入库）与 24/12 AIR 重报苏黎世 38,583 人（11/20 已入库）",
    "scmp": "2026-12-24 21:08 未复核；搜索无窗口内港险新稿",
    "nfra": "2026-12-24 21:08 无窗口内港险相关新稿",
    "nfra_stats": "2026-12-24 21:08 无 12 月新统计发布",
    "family_office": "2026-12-24 21:08 无窗口内家办新稿",
    "insurtech": "2026-12-24 21:08 无新稿",
    "insuranceasianews": "2026-12-24 18:00 feed-collect：窗口 10 条、新增 0",
    "artemis": "2026-12-24 21:08 403，未复核",
    "fstb": "2026-12-24 21:08 财库局公报复核：窗口内无保险相关新稿",
    "govhk_press": "2026-12-24 21:08 公报复核：18:08 后稿件中保险相关仅 19:45 金管局防骗宣传（已入库）",
    "hkfi": "2026-12-24 21:08 无新稿（培训平台事故同事件已入库；官网 press-release 仍 404）",
    "fsc": "2026-12-24 21:08 未复核（无港险线索）",
    "insuraim": "2026-12-24 21:08 未复核（短窗口）",
    "hkcd": "2026-12-24 21:08 无窗口内新稿（16:48 保监局任命为同事件，已入库）",
    "macaubusiness": "2026-12-24 21:08 无窗口内新稿",
    "eeo": "2026-12-24 21:08 无窗口内新稿",
    "ambest": "2026-12-24 21:08 首评宝丰保险（香港）A-／稳定（美东 12-23 11:24＝港时 12-24 00:24，已在库）",
}


def key_of(it):
    p = it.get("publishedAt") or ""
    return (p[:10] + "T" + (p[11:16] if len(p) >= 16 else "00:00"))


def main():
    dry = "--dry" in sys.argv
    data = json.load(open(LIVE, encoding="utf-8"))
    items = data["items"]
    urls = {i.get("originalUrl") for i in items}
    ids = {i.get("id") for i in items}
    added = []
    for it in NEW:
        if it["id"] in ids:
            print("已存在，跳过:", it["id"])
            continue
        if it["originalUrl"] in urls:
            print("URL 已存在，跳过:", it["originalUrl"])
            continue
        added.append(it)
    if not added:
        print("无新增")
    elif dry:
        print("将插入:", [x["id"] for x in added])
        print("原条数:", len(items))
        return 0
    else:
        shutil.copy(LIVE, "/Users/leonliang/.hermes/cache/scratch/live-items.bak-20261224-2108.json")
        added.sort(key=key_of, reverse=True)
        for it in added:
            k = key_of(it)
            pos = 0
            while pos < len(items) and key_of(items[pos]) >= k:
                pos += 1
            items.insert(pos, it)
            print(f"插入 {it['id']} @ {pos}")
        data["meta"]["itemCount"] = len(items)
        data["meta"]["generatedAt"] = NOW
        data["meta"]["windowNote"] = {"sc": f"本库{len(items)}条。", "tc": f"本庫{len(items)}條。"}
        json.dump(data, open(LIVE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("写入完成，条数 =", len(items))

    lc = json.load(open("data/last-check.json", encoding="utf-8"))
    lc["lastCheck"] = NOW
    for k, v in lc["sources"].items():
        if isinstance(v, dict):
            v["last"] = NOW
            v["note"] = NOTES.get(k, DEFAULT_NOTE)
    lc["sources"].setdefault(
        "ambest",
        {"url": "https://news.ambest.com/", "last": NOW, "note": NOTES["ambest"]},
    )
    lc["sources"]["ambest"]["last"] = NOW
    lc["sources"]["ambest"]["note"] = NOTES["ambest"]
    json.dump(lc, open("data/last-check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("last-check 已更新")
    return 0


if __name__ == "__main__":
    sys.exit(main())
