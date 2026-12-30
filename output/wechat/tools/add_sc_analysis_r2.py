# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "analysis"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzIyODU4Mjc2NA==&mid=2247483885&idx=2&sn=9803c7242cfe35872e74200306c91928", "两年暴跌、两年暴涨：看懂半导体界最疯狂的“内存价格周期”", "天才数码君", 9, "科普视角拆解内存价格周期的标准化寡头垄断、产能长鞭效应、重资产停产悖论三大底层矛盾，四阶段复盘及AI改写供给逻辑与观察者指标", "analysis-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MTUxMzM3Nw==&mid=2648928378&idx=1&sn=7891694620f25f78076628882875780a", "半导体周期深析：过热期前夜的攻守进退", "研知研值", 9, "基于WSTS/SEMI/德勤数据提出库存×产能×技术三层周期嵌套框架，附产业链价值分布哑铃型、细分赛道景气分化与三情景展望", "analysis-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTYyMTM5OQ==&mid=2247484783&idx=1&sn=b53ad41d8a30708340b93280d5de9157", "连涨23个月，闪存第一次跌了！", "Memory市场信息共享", 10, "深度拆解NAND合约价23个月首跌与营收暴涨500%的矛盾，含四派机构分歧、现货先跌合约后跌传导链及采购/中游/投资三类策略", "analysis-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NTAzNjc0NQ==&mid=2649944667&idx=2&sn=67a7b94d3f55b0fb82ea10dc31fc31ee", "储存芯片的“超级周期”高点！这家公司内部却陷减持潮", "中国工业报", 9, "以江波龙为案例剖析周期高点产业资本减持动机、产业链夹心层困境与85亿库存风险，公司研究与周期拐点结合", "analysis-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2NjU3NDk2MQ==&mid=2247484080&idx=1&sn=47ce3cb7ea399894479d717bdb9c8a04", "半导体产业链价值分布与投资机会全解析", "一土股方", 9, "将产业链拆为四层级并标注各环节利润分配比例与代表公司毛利率，含核心环节筛选框架与周期验证视角", "analysis-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2ODY2NTM5NA==&mid=2247483775&idx=1&sn=0562aab010958a81890ed8444e3ecfef", "2026半导体产业链全景复盘：价值分布、全球格局、国产替代主线与赛道机会", "小钱升职记", 9, "梳理上游/中游/下游三大板块价值占比与国产替代壁垒，含中国区域集群一核多极格局及四大产业趋势", "analysis-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMzMyOTY3Ng==&mid=2247569847&idx=1&sn=a43b930ebc99f91624e5dc2a55a2dbb9", "「芯技术」AI算力狂飙，究竟带火了多少芯片赛道？", "芯技术", 9, "从计算、存储、互联、电源管理、先进封装五维度拆解AI算力向芯片产业链的传导与应用需求扩散", "analysis-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NDgzNTQ4MA==&mid=2247806072&idx=2&sn=a3749d74f1b44bb108c86435181751db", "全球芯片产能分布，仅供参考", "半导体行业观察", 9, "摘译OECD晶圆产能地理分布报告，按工艺节点/芯片类型/所有权/商业模式拆解全球产能格局与各国扩张潜力", "analysis-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4NTQ0MTY4Mg==&mid=2247484539&idx=1&sn=7f6fdafa264141295b28d43e56315d6d", "豪威登顶车载CIS，份额36%超安森美", "半导体与AI", 9, "复盘车载CIS份额从安森美到豪威的换位过程，含车规认证壁垒、技术换挡、高阶智驾细分格局与国产新秀出海案例", "analysis-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTY2NTc3OA==&mid=2247484219&idx=1&sn=665915884996d5ff61fc61fa1e2c450e", "深度解析｜氮化铝（AlN）半导体市场份额：日企垄断高端，国产加速突围", "芯中达材料", 8, "以2025年数据拆解氮化铝市场规模、单晶/多晶结构与日企双寡头80%高端份额，梳理国内粉体到基板的国产替代进度", "analysis-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMjk0Njc1Mw==&mid=2247486769&idx=1&sn=d98a23868493aaacf655de85d9807aa3", "中微公司与北方华创，正在进入真正的较量", "楷叔投研", 9, "对比中微与北方华创平台化与技术型两条发展路径、营收规模与薄膜沉积新战场，解析设备多工艺协同竞争逻辑", "analysis-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTQ0NTIwOQ==&mid=2649776308&idx=1&sn=a5e40f7cbf52f1d2dd3f22d7f9c3e41f", "半导体行业最新深度研究分析报告", "INCHAM智库", 9, "以严格数据口径与证据等级串联器件销售—资本开支—设备订单—公司收入传导链，拆解全球需求与设备扩产结构", "analysis-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
