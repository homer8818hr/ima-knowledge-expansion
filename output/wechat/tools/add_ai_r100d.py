# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 法律：合同审查 / 法务AI 垂直落地
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzI3NzExNw==&mid=2247485042&idx=1&sn=0290c7a78e2ba294c058b9c20d44e8f6",
     "AI合同审查：4个免费工具替你把关（02·AI工具箱④）", "CASE", 10,
     "2026-07亲测Kimi/通义法睿/法行宝/IMA四款工具审同一份20页技术服务协议，逐条列付款期90天多占资金420万等风险与原文对比，附可复制提示词、脱敏三步、人工复核清单与场景对号入座表，法律合同审查深度实测", "ai-r100-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTI0MTM2NQ==&mid=2247483900&idx=1&sn=0f64152befc87dcd8b13c853288436ef",
     "法律 AI 工具全景图：国内十款、国外十款，谁值得你的预算？", "CASE", 8,
     "法超视团队基于真实客户项目的实践验证版盘点，逐款给定位/核心优势/适合谁/局限与价格口径，末附诉讼为主、企业法务、涉密案件等七种情形的选型速查表，法律垂类工具选型方法论而非泛清单", "ai-r100-d"),
    # 财务：发票 / 对账 / 报表 完整闭环
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDExMzcxMw==&mid=2453643840&idx=3&sn=95dd42369b03521e87bf3e322a1c7613",
     "财务与报表自动化——发票、对账、报表一键搞定", "CASE", 9,
     "十章跑通发票识别→报销→银行流水/应收应付三方对账→报表生成→预算看板→税务合规→连接器定时的财务闭环，引恒力石化票据3分钟识别、掌金AI对账1小时等真实案例，含指令模板、容差规则、7天落地路线与来源标注", "ai-r100-d"),
    # 医疗：辅助诊断 / 患者服务 / 真实临床落地
    ("https://mp.weixin.qq.com/s?__biz=MzUyMTkwODU1OA==&mid=2247546088&idx=2&sn=2ca3f556449e4d28fa7eb89718c57bf1",
     "任善成教授：医疗AI走进临床诊疗全流程，让技术创新惠及更多患者", "CASE", 9,
     "上海长征医院团队31家医院数据构建数字前列腺模型DPM（成果发Nature Biomedical Engineering），交互智能体综合病史/影像/病理做疾病识别、分期、治疗与预后，并可纵向预判耐药与个性化随访，明确最终判断仍由医生把关", "ai-r100-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NzcyNTU2OQ==&mid=2247554049&idx=1&sn=7b14454bb048114fb32bbb7f9350b131",
     "“场景重庆”典型案例 第五期：医疗全景智能体赋能智慧医疗创新应用", "CASE", 9,
     "重庆高新区沪渝研究院“数据治理—模型训练—智能应用”全流程落地：2.5万例多模态数据集、AI标注把单张CT从20-30分钟压到1分钟内，云南弥渡医共体辅助诊断29万次、基层误诊率降约20%，含可复制推广路径", "ai-r100-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MTExMDY3MQ==&mid=2651428310&idx=1&sn=40db84173228d7ee306bae20f6600549",
     "“移动诊疗AI辅助远程会诊”，北京援疆着力打造“京和云诊”移动智慧远程诊疗模式", "CASE", 7,
     "北京儿童医院新疆医院把儿科AI大模型装进移动诊疗车，在和田基层以“移动诊疗+AI辅助+远程会诊”做多学科义诊与高危筛查， AI输出诊疗参考、专家把关，真实患者服务场景但偏活动纪实，故扣分", "ai-r100-d"),
    # 教育：个性化学习 / 智能批改 / 教研
    ("https://mp.weixin.qq.com/s?__biz=MzU3MDgxNjIyOA==&mid=2247500253&idx=1&sn=6aa2b822deec1c1e3e8b4fbd6892c322",
     "新观察①：国家中小学智慧教育平台趣学习活动之“形趣”——以“信息科技”学科为例", "CASE", 8,
     "实测信息科技学科“备课—课堂—课后”工具链：AI教学设计、编程题智能出题、班级/课堂学情诊断、智慧作业批改闭环，教师端学生端双路径，并列出教师版100题/学生版490与817题的题量分布及版本覆盖短板", "ai-r100-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MDgxNjIyOA==&mid=2247500270&idx=1&sn=a0ddda2e97be1b3db4b45e5203dee2e8",
     "新观察③：国家中小学智慧教育平台趣学习活动之“真趣”——以“信息科技”学科为例", "CASE", 8,
     "拆解“一备课包双库支撑”的教研落地：AI双师建议/教学设计/课件/视频/资源五类素材入包，平台可信库+教师自建库双层供给，以《走进网络世界》一课串起备课、作业、学情反馈，讲清从“藏品”到可检索可复用资产的转变", "ai-r100-d"),
    # 科研：文献 / 工作流 / 方法论冷静拆解
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQ5MjkyNQ==&mid=2247486292&idx=1&sn=3532fce8b9dab9ba843d078f9f17a1c0",
     "24分钟 vs 0.2%：AI 做科研，到底是进步还是噱头？", "THINK", 9,
     "不照抄厂商通稿：拆开AI4S三类能力入工作台与六环节工作流（24分钟完成3798 spot空间转录组建模），逐条比对四个提速案例的任务/数据/谁测的口径，泼冷水讲验证瓶颈不足0.2%、研究主题收缩4.63%，给出“科研副驾不是代驾”的引文逐条核/结论自己验/数据分等级", "ai-r100-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTQ3OTQ2Nw==&mid=2247486022&idx=1&sn=65f0d18727d80a97fa0bfbd3d33c8473",
     "日常教学科研AI工具全景地图：7大类、23款工具实测对比（上）", "CASE", 8,
     "按经管教师工作流而非技术分类拆7大类23款工具：免费大模型/文献检索/精读/数据分析/知识管理/教学辅助，逐类给费用、上手成本、核心产出与避坑（不要同时付费3个大模型、主力工具不超3个），含NotebookLM+ima双库真实工作流；文末课程预告轻微导流故扣分", "ai-r100-d"),
    # 电商零售：客服 / 选品 / 转化
    ("https://mp.weixin.qq.com/s?__biz=MzA4ODM0OTU0OQ==&mid=2654206745&idx=1&sn=8205fee7f7a2001668a7609333c30436",
     "腾讯下场做Shopify AI客服，瞄准了中小卖家的转化焦虑", "CASE", 8,
     "亿邦上手实测TenChaty AI独立站客服插件：导购/购物车/订单/售后/转人工十类业务流程分治，按店铺商品FAQ政策作答防幻觉、拿不准转人工，结合库存浏览行为主动促单、弃购发券，并打通邮件/Messenger/Instagram多渠道；含10分钟初始化与兑换码福利故扣分", "ai-r100-d"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
