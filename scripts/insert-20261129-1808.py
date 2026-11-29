# -*- coding: utf-8 -*-
import json, zhconv
LIVE = '/Users/leonliang/maoquanqingbao/data/live-items.json'
d = json.load(open(LIVE, encoding='utf-8'))
items = d['items']
existing = {i.get('id') for i in items}
urls = {i.get('originalUrl') for i in items}

new = []

new.append(dict(
 id='govhk-digital-platform-workers-bill-20261127',
 clusterCount=2, score=85, verifyStatus='verified', sourceTier='official', sourceKey='govhk',
 contentKind='press',
 title={'sc':'《数码平台工作者补偿条例草案》刊宪　营运商须购强制工伤补偿保险、12 月 9 日立法会首读'},
 summary={'sc':'政府 11 月 27 日刊宪《数码平台工作者补偿条例草案》，首次为餐饮及货品送递的平台工作者设工伤补偿：营运商须购买强制工伤补偿保险、通报意外并备存纪录；病假钱按受伤前 90 日工时三级、最长 12 个月。草案 12 月 9 日提交立法会首读及二读，通过后分阶段实施。'},
 why={'sc':'这是香港第一次把「平台经济」写进法定工伤补偿，而且补偿责任落在营运商、必须靠保险承担——等于新开了一条强制保险的需求线。对做企业/团体险的同事，外送平台、物流承包商会陆续要问「这份保险怎么买」；对个人代理，客户问「外卖员有没有保障」时，答案要准确。'},
 actions={'front':{'sc':'跟餐饮、物流、平台商户客户提一句：新例下的强制工伤保险由营运商负责买，可在团体意外/劳工险之外补充。'},
          'midback':{'sc':'整理三级病假与赔偿项目对照表（病假钱、永久丧失工作能力、医疗费、死亡补偿），备好报价前的解释材料。'},
          'lead':{'sc':'把平台工作者保障列为明年 Q1 企业险专题，先摸清本地有哪些营运商与承包商在港运作。'},
          'cross':{'sc':'与劳工险核保沟通承保口径：受保「工作期间」由前往取货起至送达并返回车辆，与现行雇员补偿有差异。'}},
 rolesImpact={'front':2,'midback':2,'lead':2,'cross':3},
 source={'sc':'香港特区政府新闻公报（劳工处）','lang':'zh'},
 boards=['reg','product'], themes=['reg','hong-kong','product'],
 tags={'sc':['数码平台工作者','工伤补偿','强制保险','外卖员','立法会']},
 publishedAt='2026-11-27T09:00:00+08:00',
 originalUrl='https://www.info.gov.hk/gia/general/202611/27/P2026112600362.htm'
))

new.append(dict(
 id='prudential-hk-portal-data-breach-20261129',
 clusterCount=3, score=78, verifyStatus='verified', sourceTier='insurer', sourceKey='prudential',
 contentKind='press',
 title={'sc':'保诚香港客服平台遭未授权存取　身份证与保单号码外泄、私隐公署展开循规审查'},
 summary={'sc':'保诚 11 月 26 日发现客户服务平台出现资讯安全事件，部分客户的身份证号码、保单号码及联络资料在未经授权下被查阅。公司称暂无证据显示资料被不当使用、不涉完整信用卡资料，服务未受影响，正陆续通知受影响客户。私隐公署已接获通报并展开循规审查。'},
 why={'sc':'这已是本月第四宗香港保险相关机构的网络安全事件（苏黎世、康宏、OneDegree 之后）。客户此刻最想知道的不是技术细节，而是「我的资料有没有被看到、你们会怎么处理」。谁先把统一口径准备好，谁就在信任上得分。'},
 actions={'front':{'sc':'客户问起时只讲已公开事实：26 日发现、涉身份证与保单号、服务正常、公司逐个通知；不猜受影响人数，也不替对方背书。'},
          'midback':{'sc':'把「承保商资料外泄」加入客户服务预案：受影响名单核对路径、通知话术、投诉转介流程。'},
          'lead':{'sc':'检视团队自身客户资料存放与权限，落实最小必要与双因素验证，别只要求客户改密码。'},
          'cross':{'sc':'与合作平台确认事件通报责任与时限，避免客户从第三方先得知消息。'}},
 rolesImpact={'front':3,'midback':2,'lead':2,'cross':2},
 source={'sc':'保诚香港通告（私隐专员公署循规审查，据 RTHK 报道）','lang':'zh+en'},
 boards=['insurer','tech'], themes=['cyber','hong-kong','compliance'],
 tags={'sc':['保诚','资料外泄','私隐公署','网络安全','客户服务']},
 publishedAt='2026-11-29T15:30:00+08:00',
 originalUrl='https://news.rthk.hk/rthk/ch/component/k2/1879660-20261129.htm'
))

new.append(dict(
 id='insuranceasianews-scor-japan-post-longevity-20261129',
 clusterCount=1, score=70, verifyStatus='verified', sourceTier='pro', sourceKey='insuranceasianews',
 contentKind='news',
 title={'sc':'Scor 与日本邮政保险通过 188 亿美元长寿风险再保　设合资载体、年底前交割 [EN原文]'},
 summary={'sc':'InsuranceAsia News 11 月 29 日报道，Scor 与日本邮政保险董事会通过早前公布的交易：日本邮政保险把部分有效业务的长寿风险分出予 Scor，涉及 188 亿美元，双方并设立合资载体，目标 12 月 31 日前完成交割。'},
 why={'sc':'亚太最大级别的一笔长寿风险转移落地，说明「把长寿风险卖出去」已从欧洲延伸到亚洲寿险。对做储蓄分红与退休方案的同事，这是解释「保险公司怎么管理长寿与利率风险」的现成案例，也提示未来产品条款会更强调风险可控。'},
 actions={'front':{'sc':'客户问「保险公司收了这么多保费，风险扛得住吗」时，可用这笔 188 亿美元再保说明风险分散机制。'},
          'midback':{'sc':'整理长寿风险转移与资产负债管理（ALM）的一页说明，供高客沟通使用。'},
          'lead':{'sc':'把再保与资本管理列入团队专业度培训，避免只会讲产品收益。'},
          'cross':{'sc':'关注同类交易对定价与保证结构的影响，续保与新产品比较时纳入考量。'}},
 rolesImpact={'front':1,'midback':2,'lead':1,'cross':2},
 source={'sc':'InsuranceAsia News（引 Scor 与日本邮政保险公告）','lang':'en'},
 boards=['market'], themes=['reinsurance','retirement','apac'],
 tags={'sc':['Scor','日本邮政保险','长寿风险','再保险','合资载体']},
 publishedAt='2026-11-29T17:30:00+08:00',
 originalUrl='https://insuranceasianews.com/scor-japan-post-insurance-approve-us18-8bn-longevity-reinsurance-deal-establish-joint-vehicle/'
))

def conv_tc(v):
    if isinstance(v, dict):
        if 'sc' in v and 'tc' not in v:
            v['tc'] = zhconv.convert(v['sc'], 'zh-tw')
        for k in list(v.keys()):
            if k not in ('sc', 'tc'):
                conv_tc(v[k])
    elif isinstance(v, list):
        for x in v:
            conv_tc(x)

added, skipped = [], []
for it in new:
    if it['id'] in existing or it['originalUrl'] in urls:
        skipped.append(it['id'])
        continue
    conv_tc(it)
    it['summaryShort'] = {}
    for lang in ('sc', 'tc'):
        s = it['summary'][lang]
        it['summaryShort'][lang] = s if len(s) <= 110 else s[:110].rstrip('，、；') + '…'
    it['tags']['tc'] = [zhconv.convert(t, 'zh-tw') for t in it['tags']['sc']]
    added.append(it)

added.sort(key=lambda x: x['publishedAt'], reverse=True)
items[0:0] = added

d['meta']['generatedAt'] = '2026-11-29T18:08:00+08:00'
d['meta']['itemCount'] = len(items)
n = len(items)
d['meta']['windowNote'] = {'sc': f'本库{n}条。', 'tc': f'本庫{n}條。'}

json.dump(d, open(LIVE, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('added', len(added), 'skipped', len(skipped), skipped)
print('total', len(items))
for it in added:
    print(it['publishedAt'], '|', it['sourceKey'], '|', it['title']['sc'][:46], '| summary', len(it['summary']['sc']))
