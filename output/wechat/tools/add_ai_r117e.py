# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 组织设计与岗位重构
    ("https://mp.weixin.qq.com/s?__biz=MzkzNjkzMDA5Mw==&mid=2247484231&idx=1&sn=cc40df756ea82f7473d2fd8a9d6bc739&chksm=c3bbb19bc193319398c43d381661a65f20863b3be1d63ae9dc93a71e24ab0eba935b5aedd389",
     "企业AI转型,组织架构怎么设计?", "OTHER", 10,
     "2-5人小队+50-100个专用Agent的编排图取代组织架构图,拆解CoE中枢/业务Spokes、AI指导委员会与伦理风险委员会分工", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjMzMTA0Ng==&mid=2247486126&idx=1&sn=5c8326a4f1264f145de0f170b08809db&chksm=f2e82f03e7b16c3901c49629c208562a76c993d21a3175ae625bacc26c3e5b581efbd968f7c0",
     "SHRM发布2027 CEO优先事项报告:AI正在改变组织结构和岗位设计", "OTHER", 9,
     "207位CEO调研:80%组织已变、78%岗位重设,44%建中枢、43%按流程重组、42%增AI治理岗,附任务分析与四步重构", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTQxMDA4Mw==&mid=2247484442&idx=1&sn=8fc36aa8c31105ea4cce1a88fa278ab4&chksm=f2aabac2b308050ac6e801a1d2603089de22f7a30a56f3c1609622b30535ff1a4fa0dff53711",
     "当岗位成为废墟:一份关于AI时代组织重构的深度解读", "THINK", 9,
     "以泰勒三定拆解岗位的工业时代属性,引曾鸣任务制与亚马逊、美的、联想、森马案例,给出网络化/小型化/合作化三趋势", "ai-r117-e"),
    # 落地路径与一线复盘
    ("https://mp.weixin.qq.com/s?__biz=MzE5ODE3NjIxMw==&mid=2247484719&idx=1&sn=0f5f4423571fe167b9f34c71be7fe84a&chksm=979052a9666d540c67b983b215b3fbf20b55d244d2104faa742a043c189058039a5f4e722792",
     "企业AI增长落地实战系列002 Anthropic的FDE团队:AI落地的5个阶段13步流程", "SKILL", 10,
     "场景双关卡筛选、ARD需求文档、MCP与平台设计、生产影子模式、Go/No-Go上线评审与人工审核渐进退出,附两类评估清单", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656218840&idx=3&sn=39fde1971eed5754fde84144c3dd1d64&chksm=678e26bbc5cdec43367b82b2d252e52be95ac0b2654b5aadbc231803ed719e3a0177271b92f0",
     "不卖Token,卖结果:一位CEO亲自下场的AI转型复盘", "OTHER", 9,
     "合思马春荃找矿/采矿/炼矿/分矿:可替代性×规模化四象限选场景、按单10元卖审核结果、AI马力定价与分型分权分享", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNjM2MzQyNg==&mid=2247727163&idx=1&sn=c5e0791f6209d1cac0ffaa4dcd6f500b&chksm=e9098b04fb22b9a64005c42c014ffdfcf927afcb438741017f34dfacfbbb3ee90bc0ab21e18c",
     "FDE走进央国企!一个三年AI项目的落地复盘", "OTHER", 9,
     "三年央国企项目复盘:客户关系图与内部教练、标杆场景与验收款项、按价值×可实现性选小切口,第三年把培训放在技术前面", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTMxMDI2NQ==&mid=2247491162&idx=1&sn=b7333d21e186e964b0065cbfbf233af5&chksm=f59e0432c435de5a4cd014cc0b5b709e6e902a743e856a3ab9dc3d3ec3902a4dd4f60d7d35f6",
     "超级OPC实战录2:企业AI落地与百万级案例复盘,真问题问不清AI项目就做偏", "CASE", 9,
     "百万级制造智能核价案例:业务考古画流程图、经验萃取先解专家安全感、北极星指标前置验收,准确率约80%仍需人工确认", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxOTIxMDY4OQ==&mid=2650164505&idx=1&sn=5a78adf37589b71237120b983a552245&chksm=8e702405d89a25a5e5c8ec547bec33ce33cee3e4fcd97dd63b18e28ffecd5f0bba6f29f8797d",
     "AI时代的企业进化:从智能化转型到价值创造", "OTHER", 9,
     "AI价值四层(省人/换打法/赚钱/决策),场景卡片六要素与价值×可行性排优先级,成熟度四阶段与只买工具不改流程等三误区", "ai-r117-e"),
    # AI治理与合规红线
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTI5MDU1Mg==&mid=2247483912&idx=1&sn=2abc376630848e62f5b2b17a7229d3d0&chksm=f106cd19f845aab6f64dc7384ed953568e5af259e46fae1a8cf71953c1fbfa80efbb141c7ea1",
     "企业内部AI工具使用政策怎么写:企业落地实践与核心条款", "OTHER", 10,
     "汇业律师拆三类误区与四组条款:白名单准入、数据分级与输入禁区、人机分工三档责任、留痕培训与分级处置,附试点复审节奏", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4NDk1MTI1OQ==&mid=2247484182&idx=1&sn=913bb26ea9bad107c004046edde4ed9f&chksm=fce236c6be52eba15210d49d7a4868b2d759ec4ea4413d90f5a5bcc08e336162dc56d26e4ce5",
     "数据合规落地实操14:企业AI合规体系总收官,全套制度模板索引、30天/90天落地路线图、迎检资料包清单", "OTHER", 9,
     "20份制度文件清单+30天止血/90天建体系路线图+六文件夹迎检资料包,含员工AI红线清单、RAG入库审批与API脱敏整改", "ai-r117-e"),
    # 中小企业与培训赋能
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDE4MTM3Mg==&mid=2247483780&idx=1&sn=49866492c58cf3a2f2e37919b919955a&chksm=cef5d523a59842deeda9c055ae2961f09e3e8c20ed53b778b94d360ab7223073a3fd5018423b",
     "中小企业AI转型的三步走:先诊断,再选型,后落地", "OTHER", 9,
     "获客/客服/运营/数据/生产五环节自诊断打分,场景驱动选型并算成本收益机会三笔账,试点→优化→复制→固化12周节奏", "ai-r117-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MTA0NjMwOA==&mid=2662632110&idx=1&sn=3df429828a006d3d5f20b4ad85810bdd&chksm=85e1d20c0b700cabf308437669fc6e237b6438c71ba5fd486f4bd723f19a9d81510bdd84d6a0",
     "企业如何通过AI培训提升员工效率,从听懂到落地", "OTHER", 8,
     "培训失败三根源+管理层/骨干/基层分层内容,课前调研-集中实训-30天陪跑闭环,先划人工复核与敏感数据红线,按耗时与使用率验收", "ai-r117-e"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
