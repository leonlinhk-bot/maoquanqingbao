#!/usr/bin/env python3
"""Insert 2026-12-23 21:08 batch.

窗口：2026-12-23 18:08 → 21:08（3 小时，晚间静默期）
本批 1 条：
  1) 澳门《特区公报》12-23 刊登行政长官批示，许可设立「立桥人寿保险（澳门）」——港资立桥金融集团
     在澳门「先银行后保险」补齐寿险牌照（media / Macau Business，英文原文）

同日 18:08 批次已收录 7 条（IA 网络安全表态、AIA×蚂蚁健康、黄金共保池、金管局跨境数据平台、
忠意资料外泄、保联培训平台、美亚香港外泄）；晚间复核为同一事件的不同媒体报道（881903 19:38 忠意、
HKET 保监局通函细节、The Standard 英文版），按同事件不重复处理。

用法: python3 scripts/insert-20261223-2108.py [--dry]
"""
import json
import shutil
import sys

LIVE = "data/live-items.json"
NOW = "2026-12-23T21:08:00+08:00"

CONTENT_ROLE = {
    "sc": "本站条目为导读与索引：摘要/动作卡由本站整理，不替代原文。请点「打开原文」核对。",
    "tc": "本站條目為導讀與索引：摘要/動作卡由本站整理，不替代原文。請點「打開原文」核對。",
}


def short(txt, n=110):
    return txt if len(txt) <= n else txt[:n] + "…"


welllink_macau = {
    "id": "macaubusiness-20261223-well-link-life-macau-license",
    "clusterCount": 1,
    "score": 62,
    "verifyStatus": "verified",
    "sourceTier": "media",
    "sourceKey": "macaubusiness",
    "contentKind": "news",
    "title": {
        "sc": "澳门特首批给寿险牌照　港资立桥金融集团获批设立「立桥人寿（澳门）」　先有立桥银行七间分行、香港立桥人寿 2019 年成立 [EN原文]",
        "tc": "澳門特首批給壽險牌照　港資立橋金融集團獲批設立「立橋人壽（澳門）」　先有立橋銀行七間分行、香港立橋人壽 2019 年成立 [EN原文]",
    },
    "summary": {
        "sc": "澳门商业（Macau Business）12 月 23 日报道：澳门行政长官岑浩辉在《澳门特区公报》（周三刊登）作出批示，许可设立「立桥人寿保险（澳门）股份有限公司」（Well Link Life Insurance (Macau) Company Limited），新公司须在澳门金融管理局（AMCM）批出的一般及特别条件下在澳门经营人寿保险业务。总部设于香港的立桥金融集团在澳门已全资持有立桥银行（前身为 Novo Banco Asia，2017 年收购），设七间分行；集团在大湾区业务涵盖银行、证券经纪及一般保险与人寿保险，香港的寿险子公司立桥人寿于 2019 年成立。报道指 AMCM 现时发出牌照的人寿保险公司共 13 家。",
        "tc": "澳門商業（Macau Business）12 月 23 日報道：澳門行政長官岑浩輝在《澳門特區公報》（周三刊登）作出批示，許可設立「立橋人壽保險（澳門）股份有限公司」（Well Link Life Insurance (Macau) Company Limited），新公司須在澳門金融管理局（AMCM）批出的一般及特別條件下在澳門經營人壽保險業務。總部設於香港的立橋金融集團在澳門已全資持有立橋銀行（前身為 Novo Banco Asia，2017 年收購），設七間分行；集團在大灣區業務涵蓋銀行、證券經紀及一般保險與人壽保險，香港的壽險子公司立橋人壽於 2019 年成立。報道指 AMCM 現時發出牌照的人壽保險公司共 13 家。",
    },
    "why": {
        "sc": "澳门不是本店主场，但这条是「大湾区牌照版图」的一个样本：港资中小型集团走「先在澳门开银行、再补寿险牌照」的路径，渠道天然是银行保险。对前线的实际用途是口径——澳门与香港是两套独立监管与牌照制度（澳门 AMCM、香港保监局），保单不跨境通用、销售须当地持牌；客户问「澳门买的和香港买的有何不同」时，先分清司法管辖区再谈产品，别把两地说成一回事。",
        "tc": "澳門不是本店主場，但這條是「大灣區牌照版圖」的一個樣本：港資中小型集團走「先在澳門開銀行、再補壽險牌照」的路徑，渠道天然是銀行保險。對前線的實際用途是口徑——澳門與香港是兩套獨立監管與牌照制度（澳門 AMCM、香港保監局），保單不跨境通用、銷售須當地持牌；客戶問「澳門買的和香港買的有何不同」時，先分清司法管轄區再談產品，別把兩地說成一回事。",
    },
    "actions": {
        "front": {
            "sc": "客户问澳门保单与香港保单的分别：先讲两地监管与牌照各自独立（AMCM／保监局），保单与消费者保障不跨境通用；不替客户做「去哪边买」的建议",
            "tc": "客戶問澳門保單與香港保單的分別：先講兩地監管與牌照各自獨立（AMCM／保監局），保單與消費者保障不跨境通用；不替客戶做「去哪邊買」的建議",
        },
        "midback": {
            "sc": "若客户同时是立桥银行澳门客户，留意其寿险接通后的产品与转介安排；跨境转介前先核对两地牌照与销售许可",
            "tc": "若客戶同時是立橋銀行澳門客戶，留意其人壽接通後的產品與轉介安排；跨境轉介前先核對兩地牌照與銷售許可",
        },
        "lead": {
            "sc": "列为大湾区牌照布局观察项：港资中小型集团以「银行＋保险」组合进场，留意其分销模式与后续增资动作",
            "tc": "列為大灣區牌照佈局觀察項：港資中小型集團以「銀行＋保險」組合進場，留意其分銷模式與後續增資動作",
        },
        "cross": {
            "sc": "跨境招揽的红线不变：未获当地牌照不得在澳门（或香港）主动推销，两地均要求中介人持牌",
            "tc": "跨境招攬的紅線不變：未獲當地牌照不得在澳門（或香港）主動推銷，兩地均要求中介人持牌",
        },
    },
    "rolesImpact": {"front": 1, "midback": 1, "lead": 2, "cross": 1},
    "boards": ["market"],
    "themes": ["market", "gba", "regulation"],
    "tags": {
        "sc": ["立桥人寿", "立桥金融集团", "澳门", "寿险牌照", "澳门金管局", "大湾区"],
        "tc": ["立橋人壽", "立橋金融集團", "澳門", "壽險牌照", "澳門金管局", "大灣區"],
    },
    "source": {
        "sc": "Macau Business（2026-12-23）〈Well Link Group gets green light to set up life insurance arm in Macau〉[EN原文]；批示于《澳门特区公报》周三刊登",
        "tc": "Macau Business（2026-12-23）〈Well Link Group gets green light to set up life insurance arm in Macau〉[EN原文]；批示於《澳門特區公報》周三刊登",
        "lang": "en",
        "name": "Macau Business / 澳门特区公报",
        "date": "2026-12-23",
        "note": "英文报道，未标发稿时间；批示周三（23/12）刊登；新公司须 AMCM 批出一般及特别条件后方可经营；AMCM 现有人寿保险公司 13 家",
    },
    "featured": False,
    "evergreen": False,
    "publishedAt": "2026-12-23",
    "originalUrl": "https://macaubusiness.com/well-link-group-gets-green-light-to-set-up-life-insurance-arm-in-macau/",
    "contentRole": CONTENT_ROLE,
    "ingestedAt": NOW,
}

NEW = [welllink_macau]

for it in NEW:
    it["summaryShort"] = {
        "sc": short(it["summary"]["sc"]),
        "tc": short(it["summary"]["tc"]),
    }

DEFAULT_NOTE = "2026-12-23 21:08 复核（窗口 18:08→21:08，晚间静默）：无新增"

NOTES = {
    "ia_press": "2026-12-23 21:08 复核：web_extract 读新闻稿列表页，最新仍 23/12/2026〈IA urges industry stakeholders to maintain vigilance〉（已在 18:08 批次入库），晚间无新稿",
    "ia_circular": "2026-12-23 21:08 ia-doc-watch：通函 2026/2025 + 指引共 76 条，无新增",
    "ia": "2026-12-23 21:08 复核：通函指引 76 条无新增；新闻稿未见晚间新稿",
    "hkma_press": "2026-12-23 21:08 复核：HKMA 列表最新仍 23/12 跨境数据验证平台（已在库），无晚间新稿",
    "hkma": "2026-12-23 21:08 无新稿",
    "aia_news": "2026-12-23 21:08 无新稿（12/22 AIA×蚂蚁健康已在库）",
    "aia": "2026-12-23 21:08 无新稿",
    "manulife_news": "2026-12-23 21:08 无新稿（12/22 人事任命非重点，未入库）",
    "manulife": "2026-12-23 21:08 无新稿",
    "prudential_news": "2026-12-23 21:08 无新稿",
    "prudential": "2026-12-23 21:08 无新稿",
    "axa_news": "2026-12-23 21:08 无新稿",
    "axa": "2026-12-23 21:08 无新稿",
    "sunlife_news": "2026-12-23 21:08 无新稿",
    "sunlife": "2026-12-23 21:08 无新稿",
    "insurance_asia": "2026-12-23 21:08 列表页 404 持续（warn）；搜索无窗口内香港新稿",
    "insuranceasia": "2026-12-23 21:08 无新稿",
    "insurance_business": "2026-12-23 21:08 403 持续，未复核",
    "insurancebusinessmag": "2026-12-23 21:08 403，未复核",
    "scmp_insurance": "2026-12-23 21:08 需代理，未复核；搜索无窗口内新稿",
    "scmp": "2026-12-23 21:08 未复核；搜索无窗口内新稿",
    "nfra": "2026-12-23 21:08 无窗口内港险相关新稿",
    "nfra_stats": "2026-12-23 21:08 无 12 月新统计发布",
    "family_office": "2026-12-23 21:08 无窗口内家办新稿",
    "insurtech": "2026-12-23 21:08 无新稿",
    "insuranceasianews": "2026-12-23 21:08 feed-collect：窗口 10 条、新增 0（全为已在库或非港险）",
    "artemis": "2026-12-23 21:08 403（feed-collect 同报），未复核",
    "fstb": "2026-12-23 21:08 公报页面复核：23/12 稿件无新增保险相关（跨境数据平台、银行骗案、HKICL 伪冒网站等已在/非保险）",
    "govhk_press": "2026-12-23 21:08 公报复核：无新增保险稿",
    "hkfi": "2026-12-23 21:08 保联培训平台事故（881903 19:38 重发，同事件已在库）；官网 press-release 仍 404",
    "fsc": "2026-12-23 21:08 未复核（无港险线索）",
    "insuraim": "2026-12-23 21:08 未复核（短窗口）",
    "hkcd": "2026-12-23 21:08 未复核（短窗口）",
    "macaubusiness": "2026-12-23 21:08 首次纳入：立桥人寿（澳门）获澳门特首批示许可设立（本条即来源）",
}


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
        shutil.copy(LIVE, "/Users/leonliang/.hermes/cache/scratch/live-items.bak-20261223-2108.json")
        added.sort(key=lambda x: x["publishedAt"], reverse=True)
        for it in reversed(added):
            items.insert(0, it)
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
        "macaubusiness",
        {"url": "https://macaubusiness.com/", "last": NOW, "note": NOTES["macaubusiness"]},
    )
    lc["sources"]["macaubusiness"]["last"] = NOW
    json.dump(lc, open("data/last-check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("last-check 已更新")
    return 0


if __name__ == "__main__":
    sys.exit(main())
