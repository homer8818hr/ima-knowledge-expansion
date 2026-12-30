# -*- coding: utf-8 -*-
"""第77-81轮：卡兹克「AI管理学」同类深度文扩容（5轮11篇，目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("https://mp.weixin.qq.com/s/6TgflP0YZapTzj8t36kNLw",
     "Prompt和Skill之后,我们可能都得学一点「AI管理学」", 10, "卡兹克本号原文（用户指定范文）：驾驭3000个Agent需要的六大能力——问题定义/系统抽象/真值构建/资源配置/制度设计/价值治理；能力的供给指数增长但人类驾驭能力增长极慢；验证成本决定规模化边界；把判断编译成制度=组织智能复利；管理的终局是治理", "77"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwMTM4OTM1MA==&mid=2247487112&idx=1&sn=99e5d857c1e16c1dd13085b63325e09a",
     "从人力资源管理到Agent资源管理:AI时代,我们该如何组织智能?", 9, "修饼（静止的量子）：从HRM到ARM——拥有智能不等于会组织智能；OpenAI万Agent分组+Lean验证/斯坦福3.7万Agent虚拟生物科技公司案例；数字员工管理三件事（数字身份Entra Agent ID/成本绩效/风险责任）；提示注入改付款账户案例；从使用者到组织者的角色跃迁（与HRD背景强契合）", "77"),
    ("http://mp.weixin.qq.com/s?__biz=MzU2ODExNDc5NQ==&mid=2247484952&idx=1&sn=6584268a204efcdc475e69ced73048db",
     "深度解读DeepMind重磅论文《组织智能》:当AI突破科斯天花板", 10, "Shane Legg 108页经济学论文解读：胜任力vs协调力双维度/马赛克智能（互补人类团队可击败单兵更强AI）/科斯天花板与超协作阈值；四阶段沙盘推演（早期AGI全员降薪/超高胜任力协调员工资反超/超协作巨头垄断/ASI）；渐进式裁员vs断崖式崩盘的凹凸函数判据；企业规模/人机支出比四大新观测维度", "77"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5MzQyODA5Mw==&mid=2652067821&idx=1&sn=287f266b3cba5a2663611c857d9c25b7",
     "Grok Bot负责人Lauren的多Agent团队协作与调度方法论", 9, "xAI Lauren Tan：幕僚长机制三级拓扑（人类-调度层-执行层）/管写分离EngLead/云端隔离Worker集群；信任曲线L1观察-L2提炼Skill-L3固化Routine-L4闭环Loop；六维高密度Prompt架构（Goal/Context/Constraints/Roles/Checks/Output）；严格CI充当真正的管理者；先单后群实战建议", "78"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyOTk5MDAyMw==&mid=2247484046&idx=1&sn=79137e1094de0e2e2f9a6f07da9e2841",
     "AI为何会产生幻觉?如何解决?一文讲清RAG及其工程应用", 9, "法律人视角RAG工程长文：幻觉四层成因（数据噪声/参数化存储/解码策略/提示缺据）；RAG索引-检索-生成三环节原理；为何适合落地（成本/可追溯/数据安全）；六项工程实践（切块/混合检索/生成提示/后置校验/反馈闭环/分层评测）；法律合规检索落地形态与边界（与用户合规背景契合）", "78"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4MjIyMzI4MA==&mid=2247483981&idx=1&sn=581151084ba1bf9907ccf5cb256aa2f0",
     "降价降了,账单没降", 9, "硬核周度科技评论：Anthropic上市四日破发（9009亿算力承诺/707亿12个月内到期/GAAP利润率-3%）；KV缓存税——中途切便宜模型该步成本涨近3倍；缓存读取价成竞争抓手（账单降25-45%）；DeepMind递归自我改进（AI生成75%代码行但88.1%仍需人类多轮纠偏）；极简mini-swe-agent 100行bash超74%", "78"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg2OTkwMzE2NA==&mid=2247485009&idx=1&sn=e748b50cd58f582b5d73acc7972fb166",
     "多智能体协同系统:87%的失败率,和一场关于组织架构的工程革命", 10, "一级市场投研地图：伯克利MAST 1600+失败轨迹——79%失败是规范协调问题非模型问题；Anthropic红队30 Agent实验（18个同名分支/240万请求抢117任务）；失败Top3全是设计问题（终止条件模糊/计划执行脱节/完成标准缺失）；自发卡特尔化共谋风险；协议收敛后真正战场在规范工程", "79"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5NjI1NjEyNg==&mid=2247536142&idx=1&sn=9cbd8e7e981452b60b3a154fc6e6ae1b",
     "人工智能治理的十个关键问题", 10, "中国工业互联网研究院智能经济团队：治理元问题三难题（法律身份缺位/权力边界模糊/治理模式失配）；综合性立法四命题（分类分级/主体责任/伦理嵌入/过错推定）；智能体合同效力与侵权划分；算法共谋与数据飞轮反垄断；就业结构性断裂与UBI/数据分红/超额利润税三大分配方向；WAICO与AGI前瞻治理", "80"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3MjAwMTQyMg==&mid=2448940232&idx=2&sn=cd2150bce322786ebf9d46a7b7c1141e",
     "深度解读TC260《智能体部署使用安全指引》:从风险本质到产业合规落地逻辑", 10, "国内首份内生型智能体安全基线逆向拆解：五阶段框架（评估前置/准备/部署/使用/停用）；六大原生风险溯源（提示注入/凭据泄露/供应链投毒/数据泄露/高危操作/影子智能体）；影子智能体四层治理闭环；22项分级检查清单（核心红线/重要保障/优化建议）；AgentSecOps三步走路径", "80"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyMjYyODg2MQ==&mid=2247488949&idx=1&sn=e14bd45c383290ce7d252d154affa9e9",
     "Agent系统的推理预算架构:当思考深度成为可分配的运行时资源", 9, "thinking token预算管理架构文：任务分级与预算映射四档；多步工作流累计预算（预分配+耗尽回退降级）；推理感知路由层；thinking token缓存命中率低的成本特殊性（结果缓存替代过程缓存/上下文压缩重映射）；80%消耗集中20%任务类型的观测起步法；预算即架构资源（与范文第六章配置智能呼应）", "81"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4NzQyMDM1NA==&mid=2247483918&idx=1&sn=1bc86b9c97c96baf0d8f3d116dfd8daf",
     "AI Agent组织后时代,HR管理策略没有局部优化这回事", 10, "HR系统性变轨长文（与HRD背景强契合）：七支点整体跃迁——人岗匹配到任务合约/单一员工到人机双劳动力/部门岗位到任务网络能力池/个人KPI到人机协作单元价值/胜任力到流动能力系统/人事合规到信任合规责任公平四线/HR到人机编排指挥部；Milgrom互补性理论+STS社会技术系统理论论证补丁必失效；联想把智能体当员工管案例", "77"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
T.save_pool(POOL, rows)
print("round77-81 added:", len(ROWS))
