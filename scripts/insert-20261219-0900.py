#!/usr/bin/env python3
"""Insert 2026-12-18 IA circulars (cybersecurity testing/incident notification + GL32 group liquidity) into data/live-items.json.

一次性脚本（匹配 .gitignore 的 scripts/insert-* 规则，不进仓库）。
用法: python3 scripts/insert-20261219-0900.py [--dry]
"""
import json
import shutil
import sys

LIVE = "data/live-items.json"
NOW = "2026-12-19T09:00:00+08:00"

CONTENT_ROLE = {
    "sc": "本站条目为导读与索引：摘要/动作卡由本站整理，不替代原文。请点「打开原文」核对。",
    "tc": "本站條目為導讀與索引：摘要/動作卡由本站整理，不替代原文。請點「打開原文」核對。",
}

cyber = {
    "id": "ia-cyber-testing-incident-notification-20261218",
    "clusterCount": 1,
    "score": 92,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "ia",
    "contentKind": "circular",
    "title": {
        "sc": "保监局通函（INS/TEC/10/48）：高危险企须每周漏洞扫描、每季渗透测试　事故可行时 24 小时内通报",
        "tc": "保監局通函（INS/TEC/10/48）：高危險企須每週漏洞掃描、每季滲透測試　事故可行時 24 小時內通報",
    },
    "summary": {
        "sc": "12月18日通函致所有获授权保险公司CEO，回应近周多宗资料外泄。三项期望：①所有险企加强应用、IT基建与云端环境的漏洞扫描及渗透测试；CRAF整体固有风险「高」或过去12个月曾发生网络事故的险企，须至少每周扫描、每季渗透测试，并于通函日起一个月内向保监局报备频率与范围。②事故须尽快、可行时24小时内用附件表格通报，涉个人资料外泄须同时通报私隐专员公署；14天内交初步根因调查报告，一般三个月内交最终报告。③善用网络情报共享平台（CISP）。",
        "tc": "12月18日通函致所有獲授權保險公司CEO，回應近週多宗資料外洩。三項期望：①所有險企加強應用、IT基建與雲端環境的漏洞掃描及滲透測試；CRAF整體固有風險「高」或過去12個月曾發生網絡事故的險企，須至少每週掃描、每季滲透測試，並於通函日起一個月內向保監局報備頻率與範圍。②事故須盡快、可行時24小時內用附件表格通報，涉個人資料外洩須同時通報私隱專員公署；14天內交初步根因調查報告，一般三個月內交最終報告。③善用網絡情報共享平台（CISP）。",
    },
    "why": {
        "sc": "这是11月20日《强化网络韧性》通函的下一步：上一份讲「对照GL20逐项自查」，这一份直接给出时限与频次——24小时通报、14天根因报告、高危险企每周扫描。对经纪的含义是保司的问询与安全评估会更快更硬，第三方接口与系统供应商的资料要求也会加码。",
        "tc": "這是11月20日《強化網絡韌性》通函的下一步：上一份講「對照GL20逐項自查」，這一份直接給出時限與頻次——24小時通報、14天根因報告、高危險企每週掃描。對經紀的含義是保司的問詢與安全評估會更快更硬，第三方接口與系統供應商的資料要求也會加碼。",
    },
    "actions": {
        "front": {
            "sc": "客户问资料外泄时按公司统一口径回应，说明已按保监局／私隐专员公署要求通报；不要替公司承诺调查时限或结果",
            "tc": "客戶問資料外洩時按公司統一腔調回應，說明已按保監局／私隱專員公署要求通報；不要替公司承諾調查時限或結果",
        },
        "midback": {
            "sc": "合规／IT：核对公司系统与第三方接口是否已被保司索要渗透测试报告或安全评估；确认24小时事故通报链路与内部升级机制，附件《事故通报表格》由谁填",
            "tc": "合規／IT：核對公司系統與第三方接口是否已被保司索要滲透測試報告或安全評估；確認24小時事故通報鏈路與內部升級機制，附件《事故通報表格》由誰填",
        },
        "lead": {
            "sc": "把「24小时通报＋14天根因报告」写进危机通讯预案；明确谁有权向保司／监管提交事故通报；把每周扫描写入高危险企的合规日历",
            "tc": "把「24小時通報＋14天根因報告」寫進危機通訊預案；明確誰有權向保司／監管提交事故通報；把每週掃描寫入高危險企的合規日曆",
        },
        "cross": {
            "sc": "跨境集团依赖（海外母公司、第三方供应商接口）须能一图说清责任边界；离岸客户资料流向要做数据地图",
            "tc": "跨境集團依賴（海外母公司、第三方供應商接口）須能一圖說清責任邊界；離岸客戶資料流向要做數據地圖",
        },
    },
    "rolesImpact": {"front": 2, "midback": 3, "lead": 3, "cross": 1},
    "boards": ["reg", "insurer", "tech"],
    "themes": ["reg", "cyber", "compliance", "hong-kong"],
    "tags": {
        "sc": ["网络保安", "渗透测试", "事故通报", "漏洞扫描", "GL20", "CRAF"],
        "tc": ["網絡保安", "滲透測試", "事故通報", "漏洞掃描", "GL20", "CRAF"],
    },
    "source": {
        "sc": "保监局规管通函 2026-12-18",
        "tc": "保監局規管通函 2026-12-18",
        "lang": "en",
        "name": "保监局规管通函",
        "date": "2026-12-18",
        "note": "Ref: INS/TEC/10/48；附件：Cybersecurity Incident Reporting Form (v1.0, Dec 2026) — 24小时即时通报 / 72小时事故详情 / 14天初步根因 / 约3个月最终报告",
    },
    "featured": True,
    "evergreen": False,
    "publishedAt": "2026-12-18T09:00:00+08:00",
    "originalUrl": "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Circular_Expectations_on_Cybersecurity_Testing_and_Incident_Notification.pdf",
    "contentRole": CONTENT_ROLE,
    "ingestedAt": NOW,
    "summaryShort": {
        "sc": "12月18日通函致所有获授权保险公司CEO，回应近周多宗资料外泄。三项期望：①所有险企加强应用、IT基建与云端环境的漏洞扫描及渗透测试；CRAF整体固有风险「高」或过去12个月曾发生网络事故的险企，须至少每周扫描、每季渗透测试，并于通函日起一个月内向保监局报备频率与范围。②事故须尽快、可行时24小时内用附件表格通报，涉个人资料外泄须同时通报私隐专员公署；14天内交初步根因调查报告，一般三个月内交最终报告。③善用网络情报共享平台（CISP）。",
        "tc": "12月18日通函致所有獲授權保險公司CEO，回應近週多宗資料外洩。三項期望：①所有險企加強應用、IT基建與雲端環境的漏洞掃描及滲透測試；CRAF整體固有風險「高」或過去12個月曾發生網絡事故的險企，須至少每週掃描、每季滲透測試，並於通函日起一個月內向保監局報備頻率與範圍。②事故須盡快、可行時24小時內用附件表格通報，涉個人資料外洩須同時通報私隱專員公署；14天內交初步根因調查報告，一般三個月內交最終報告。③善用網絡情報共享平台（CISP）。",
    },
}

liquidity = {
    "id": "ia-group-liquidity-gl32-casi-20261218",
    "clusterCount": 1,
    "score": 86,
    "verifyStatus": "verified",
    "sourceTier": "official",
    "sourceKey": "ia",
    "contentKind": "circular",
    "title": {
        "sc": "保监局发 GL32 集团流动性风险管理配套文件　更新 CASI 模板与压力情景，2027 年 7 月起适用",
        "tc": "保監局發 GL32 集團流動性風險管理配套文件　更新 CASI 模板與壓力情景，2027 年 7 月起適用",
    },
    "summary": {
        "sc": "12月18日致指定保险控股公司（DIHC）行政总裁通函：随函发出《集团流动性风险管理良好做法》附件1（Base/Stressed LCR 计算、多时间跨度监测、自设风险情景与反向压力测试、应急资金计划CFP演练、第二道防线意见、内控测试）；更新流动性相关CASI模板（季报QR03a/b/c、年报AR05）及保监局指定压力情景（利率+130基点、股楼-20%、信用息差+90基点、15%保单即时退保、新单-30%）。新模板自2027年7月1日起适用：季报首个报告日2027-09-30（11-30截止）、年报2027-12-31（2028-03-31截止）；可自2026-12-31起提前采用；须于2027-04-30前提交FY2026流动性压力测试结果。",
        "tc": "12月18日致指定保險控股公司（DIHC）行政總裁通函：隨函發出《集團流動性風險管理良好做法》附件1（Base/Stressed LCR 計算、多時間跨度監測、自設風險情景與反向壓力測試、應急資金計劃CFP演練、第二道防線意見、內控測試）；更新流動性相關CASI模板（季報QR03a/b/c、年報AR05）及保監局指定壓力情景（利率+130基點、股樓-20%、信用息差+90基點、15%保單即時退保、新單-30%）。新模板自2027年7月1日起適用：季報首個報告日2027-09-30（11-30截止）、年報2027-12-31（2028-03-31截止）；可自2026-12-31起提前採用；須於2027-04-30前提交FY2026流動性壓力測試結果。",
    },
    "why": {
        "sc": "对象是指定保险控股公司（DIHC），不是经纪，对前线无直接动作。但这是集团层面流动性监管口径的定型：Stressed LCR、CFP 与指定压力情景（含15%即时退保）会逐层传导到集团的资本、派息与分红策略，高客做集团财务规划时值得知道监管怎么对集团「上压力」。",
        "tc": "對象是指定保險控股公司（DIHC），不是經紀，對前線無直接動作。但這是集團層面流動性監管口徑的定型：Stressed LCR、CFP 與指定壓力情景（含15%即時退保）會逐層傳導到集團的資本、派息與分紅策略，高客做集團財務規劃時值得知道監管怎麼對集團「上壓力」。",
    },
    "actions": {
        "front": {
            "sc": "无直接动作；客户问集团财务实力时可提监管已按季／按年收集集团流动性指标",
            "tc": "無直接動作；客戶問集團財務實力時可提監管已按季／按年收集集團流動性指標",
        },
        "midback": {
            "sc": "合规／精算：对照附件1核对公司（如属集团成员）是否已有 Base/Stressed LCR 口径；关注保司／集团在2027-04-30前的FY2026压力测试披露",
            "tc": "合規／精算：對照附件1核對公司（如屬集團成員）是否已有 Base/Stressed LCR 口徑；關注保司／集團在2027-04-30前的FY2026壓力測試披露",
        },
        "lead": {
            "sc": "留意集团股东的流动性安排与派息节奏；年度保司评估加入「集团流动性」一栏",
            "tc": "留意集團股東的流動性安排與派息節奏；年度保司評估加入「集團流動性」一欄",
        },
        "cross": {
            "sc": "家族办公室客户做集团保险架构／控股安排时，可用此条说明监管对DIHC的流动性压力测试要求",
            "tc": "家族辦公室客戶做集團保險架構／控股安排時，可用此條說明監管對DIHC的流動性壓力測試要求",
        },
    },
    "rolesImpact": {"front": 1, "midback": 2, "lead": 2, "cross": 2},
    "boards": ["reg", "insurer"],
    "themes": ["reg", "capital", "compliance", "hong-kong"],
    "tags": {
        "sc": ["GL32", "集团监管", "流动性风险", "CASI", "压力测试"],
        "tc": ["GL32", "集團監管", "流動性風險", "CASI", "壓力測試"],
    },
    "source": {
        "sc": "保监局规管通函 2026-12-18（致DIHC）",
        "tc": "保監局規管通函 2026-12-18（致DIHC）",
        "lang": "en",
        "name": "保监局规管通函",
        "date": "2026-12-18",
        "note": "致指定保险控股公司（DIHC）；附件1 良好做法 + 附件2/3 CASI模板（季报/年报）+ 附件4 保监局指定压力情景",
    },
    "featured": False,
    "evergreen": False,
    "publishedAt": "2026-12-18T09:00:00+08:00",
    "originalUrl": "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Circular_18122026.pdf",
    "contentRole": CONTENT_ROLE,
    "ingestedAt": NOW,
    "summaryShort": {
        "sc": "12月18日致指定保险控股公司（DIHC）行政总裁通函：随函发出《集团流动性风险管理良好做法》附件1（Base/Stressed LCR 计算、多时间跨度监测、自设风险情景与反向压力测试、应急资金计划CFP演练、第二道防线意见、内控测试）；更新流动性相关CASI模板（季报QR03a/b/c、年报AR05）及保监局指定压力情景（利率+130基点、股楼-20%、信用息差+90基点、15%保单即时退保、新单-30%）。新模板自2027年7月1日起适用：季报首个报告日2027-09-30（11-30截止）、年报2027-12-31（2028-03-31截止）；可自2026-12-31起提前采用；须于2027-04-30前提交FY2026流动性压力测试结果。",
        "tc": "12月18日致指定保險控股公司（DIHC）行政總裁通函：隨函發出《集團流動性風險管理良好做法》附件1（Base/Stressed LCR 計算、多時間跨度監測、自設風險情景與反向壓力測試、應急資金計劃CFP演練、第二道防線意見、內控測試）；更新流動性相關CASI模板（季報QR03a/b/c、年報AR05）及保監局指定壓力情景（利率+130基點、股樓-20%、信用息差+90基點、15%保單即時退保、新單-30%）。新模板自2027年7月1日起適用：季報首個報告日2027-09-30（11-30截止）、年報2027-12-31（2028-03-31截止）；可自2026-12-31起提前採用；須於2027-04-30前提交FY2026流動性壓力測試結果。",
    },
}

NEW = [cyber, liquidity]

PDF_URLS = {
    "circular|2026-12-18|expectationsoncybersecuritytestingandincidentnotification": "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Circular_Expectations_on_Cybersecurity_Testing_and_Incident_Notification.pdf",
    "circular|2026-12-18|groupliquidityriskmanagementunderguidelineongroupsupervision": "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Circular_18122026.pdf",
}
ATTACH = {
    "circular|2026-12-18|expectationsoncybersecuritytestingandincidentnotification": [
        "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Annex_Cybersecurity_Incident_Reporting_Form_Dec_2026.docx"],
    "circular|2026-12-18|groupliquidityriskmanagementunderguidelineongroupsupervision": [
        "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Annex_1_Note_on_Good_Practices_on_Group_Liquidity_Risk_Management.pdf",
        "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Annex_2_CASI_QS_template_v2026.10_liquidity-related.xlsx",
        "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Annex_3_CASI_AS_template_v2026.10_liquidity-related.xlsx",
        "https://www.ia.org.hk/en/legislative_framework/circulars/reg_matters/files/Annex_4_Liquidity_stress_test_scenario_specified_by_the_IA_2026.pdf"],
}


def main():
    dry = "--dry" in sys.argv
    data = json.load(open(LIVE, encoding="utf-8"))
    items = data["items"]
    added = []
    for it in NEW:
        if any(x.get("id") == it["id"] for x in items):
            print("已存在，跳过:", it["id"])
            continue
        added.append(it)
    if not added:
        return 0
    if dry:
        print("将插入:", [x["id"] for x in added])
        print("原条数:", len(items))
        return 0

    shutil.copy(LIVE, LIVE + ".bak-20261219")
    # 插到最前（12-18 为库内最新日期），保持 NEW 顺序
    for it in reversed(added):
        items.insert(0, it)
    data["meta"]["itemCount"] = len(items)
    data["meta"]["generatedAt"] = NOW
    data["meta"]["windowNote"] = {"sc": f"本库{len(items)}条。", "tc": f"本庫{len(items)}條。"}
    json.dump(data, open(LIVE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("写入完成，条数 =", len(items))

    # 回填 ia-doc-watch 快照里的 PDF URL（快照 gitignored，纯本地）
    try:
        snap_path = "data/_ia_docs/snapshot.json"
        snap = json.load(open(snap_path, encoding="utf-8"))
        n = 0
        from datetime import datetime
        for d in snap:
            if d.get("kind") != "circular" or not d.get("date"):
                continue
            try:
                iso = datetime.strptime(d["date"], "%d %B %Y").strftime("%Y-%m-%d")
            except Exception:
                continue
            subj = (d.get("subject") or "").lower()
            subj = "".join(ch for ch in subj if ch.isalnum())
            k = f"circular|{iso}|{subj[:60]}"
            if k in PDF_URLS and not d.get("pdf"):
                d["pdf"] = PDF_URLS[k]
                d["attachments"] = ATTACH.get(k, [])
                n += 1
        if n:
            json.dump(snap, open(snap_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print("snapshot 回填 PDF URL:", n, "条")
    except Exception as e:  # noqa: BLE001
        print("snapshot 回填跳过:", e)

    # 回写 last-check
    lc = json.load(open("data/last-check.json", encoding="utf-8"))
    note = ("2026-12-19 09:00 ia-doc-watch：新增 12/18 两条通函（网络安全测试与事故通报、GL32集团流动性）已入库；"
            "列表页 CF 403，改用 web_extract 取列表（拿到直链），正文与全部附件已抓取")
    lc["lastCheck"] = NOW
    for k in ("ia_circular", "ia"):
        if k in lc["sources"]:
            lc["sources"][k]["last"] = NOW
            lc["sources"][k]["health"] = "ok"
            lc["sources"][k]["note"] = note
    json.dump(lc, open("data/last-check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("last-check 已更新")
    return 0


if __name__ == "__main__":
    sys.exit(main())
