# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # Agent 评测基准（新 benchmark）
    ("https://mp.weixin.qq.com/s?__biz=MzIyMTI5ODM5NQ==&mid=2247485199&idx=1&sn=72144a2f3d541c93e87f9b36fda7ebf9",
     "AI Agent评测基准全景：我们到底在测什么？", "SKILL", 10,
     "评测基准全景系列首篇：建立坐标系并拆解GAIA/OSWorld/WebArena三大通用基准，各附2026完整成绩表；点出裸模型44.8%→系统级92.36%近50分差来自脚手架、HAL三维报告立规矩、Berkeley审计证明8大头部基准均可被exploit刷分，基准可被攻破的警示极稀缺", "ai-r102-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5MDUyMDIxNA==&mid=2247718541&idx=1&sn=3c32c90700fc674c86f6319c5545bd28",
     "Meta发布新榜单：覆盖5大类120个真实任务，通用Terminal-Use Agent到底有多难？", "SKILL", 9,
     "极市平台拆解Meta新基准TUA-Bench：把Terminal当通用电脑入口，120任务覆盖办公/网页/系统/科研/多媒体5类20子类，程序化verifier验最终产物；Claude Code+Opus 4.8最高仅65.8%，含时间预算/推理档位/成本性价比分析，新benchmark解读扎实。注：文末有CV交流群导流，扣分", "ai-r102-c"),
    # 鲁棒性评测盲区（新 benchmark + 提示注入）
    ("https://mp.weixin.qq.com/s?__biz=MzI4MjQ5ODUzNQ==&mid=2247486182&idx=1&sn=e48895583d1984d35a381f1e88a72690",
     "大模型安全｜On Task, Off Track：near-target 提示注入下 LLM 与 Agent 鲁棒性评测的盲区", "OTHER", 9,
     "BytesPulse深度解读NTBench：把攻击目标离合法输出的距离变成可调变量，提出near-target(同任务错细节)注入；7个LLM×10语言任务+2个Agent基准，near-target在每模型每设定下均高于fixed-target，专门训练的Meta-SecAlign-70B ASR从3.2%升至36.7%；九条观点逐条区分文献事实与作者推断", "ai-r102-c"),
    # 红队测试专题（实战经验视角）
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTM3ODg3Nw==&mid=2247484785&idx=1&sn=d10c081a7fb3307c0fc6f17fdbe76e34",
     "大模型越狱攻击与防御：越狱模式分类、红队测试与对齐策略", "OTHER", 9,
     "把越狱归为策略失衡而非单点BUG，按作用机制分六类(人格重构/指令优先级/编码变形/上下文累积/跨语言/梯度对抗)；红队从试提示升级为覆盖矩阵五步法，含22种策略组合94.29%→对齐后14%实证、Garak/PyRIT/DeepTeam工具映射OWASP/NIST/MITRE；对齐SFT+RLHF/DPO+对抗回流闭环与ASR/过度拒答率门禁", "ai-r102-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxNzYxMjY2OQ==&mid=2247483847&idx=1&sn=65ef21d3753f73f5d7fe9ba611e9d607",
     "大模型红队测试实战指南", "OTHER", 8,
     "半年客户红队实战总结：传统vs大模型红队对照表、五大攻击维度(注入/越狱/训练数据泄露/RAG投毒幻觉/Agent权限滥用)各配真实脱敏案例；方法论含威胁建模、HarmBench/AgentHarm/MM-Safety测试集、自动化+人工渗透、漏洞验证与报告四件套。注：文末有红队交流群及系列预告导流，主体扎实故扣分保留", "ai-r102-c"),
    # 可解释性研究
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTYzNTkyMw==&mid=2449696925&idx=1&sn=262e01026013bef09472bc10d9cd24fa",
     "AI大模型可解释性", "THINK", 9,
     "系统梳理可解释性五条技术路线：特征归因(SHAP/LIME/IG)、探针、机制可解释性(神经元/特征叠加/SAE/电路)、因果干预(激活替换/引导/追踪)、内生可解释性五范式；覆盖2025-26从描述性到可操作性(Locate→Steer→Improve)转变、SAE特征可靠性争议、 faithful/completeness等评价难题，并结合网安列六个结合方向", "ai-r102-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyMjMxMTE4Ng==&mid=2247484086&idx=1&sn=578657d6b363757b131ff81c94bd9f2d",
     "事情很严重了！他给世界留下一个 6 到 12 个月的倒计时", "THINK", 9,
     "以DeepMind机制可解释性负责人Neel Nanda辞职加入METR为线索，讲透叠加/多义性、稀疏自编码器Gated SAE、Gemma Scope开源400+SAE、TransformerLens等可解释性核心进展；提出看不见/管不住/追不上三道门与思维链6-12个月失效判断，科普深度足且非日报通稿", "ai-r102-c"),
    # 对齐技术（RLHF/RLAIF/DPO 新角度）
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzQxNzk1Mg==&mid=2247484025&idx=5&sn=476ae80f6f3b8197e056d2735ca73861",
     "大模型对齐技术研究报告：RLHF、RLAIF、红队测试、内生安全与价值对齐", "THINK", 8,
     "对齐技术深度报告：核心判断是瓶颈已从算法转到评测与验证；拆行为/意图/规范三层对齐、规格博弈/奖励黑客/谄媚/越狱/伪对齐五类失效；梳理偏好学习→RLHF标准化→DPO与AI反馈→可验证奖励(RLVR)四阶段谱系，含RLAIF约70%偏好率、HarmBench多轮越狱超70% ASR等口径标注。注：机构署名冗长有导流色彩，扣分", "ai-r102-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MzUyMTMwOA==&mid=2247499144&idx=1&sn=a69963d49d2714de67fb3a79675d6c71",
     "一文详解大模型「后训练」：SFT、RLHF、DPO、RLAIF、RLVR", "UNC", 8,
     "从零走向AGI系列科普：用一张三维表讲清SFT/RLHF/DPO/RLAIF/RLVR的训练信号、反馈来源与优化方式，逐个拆SFT能力边界、RLHF三步与KL约束、DPO绕过奖励模型、RLAIF宪法式自我批评修订、RLVR程序化verifier；强调五者组合而非依次替代，图示丰富。注：文末有公众号关注引导，扣分", "ai-r102-c"),
    # 模型偏见与公平性 / 评测偏见
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDE0MDU5NA==&mid=2247483833&idx=1&sn=1fe747319d0f8497938bcba6afed6a45",
     "告别“偏科生霸榜”！这才是AI大模型最公平的评测模式", "THINK", 8,
     "从智能指数V5国产模型集体下滑切入，指出单一总分榜本质是『谁出题谁赢』的考卷偏见；提出通用兜底+垂直分科互不加权的核心思想，并以OpenAI FrontierScience、医疗病理判读、教育细分任务等实践佐证分科测评趋势，评测公平性新角度", "ai-r102-c"),
    # 深度伪造识别 / 合成内容检测
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzE1ODEwNQ==&mid=2247484219&idx=8&sn=49cce63adfc414bd1eb0f212851372fe",
     "全球AI内容治理与深度伪造监管研究报告", "OTHER", 8,
     "淞基科技研究报告：深度伪造从GAN→自编码器→扩散模型三次跃迁、合成边际成本趋零而识别成本高昂；量化在线深伪50万→800万条(16倍)、欺诈损失37亿美元，梳理苹果平台义务/中国印欧标识溯源/印度3小时下架/Anthropic独立评估/广电专项五大监管范式，标识-溯源-检测-下架-评估五位一体闭环", "ai-r102-c"),
    # 幻觉成因与缓解（用户视角科普，与已收录司法/工程向区分）
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTk1NzA5Mg==&mid=2247492586&idx=1&sn=95b71ddb65915072c3803a072c6e0153",
     "AI 也会出错：聊聊大模型的幻觉现象与应对思路", "UNC", 8,
     "山东大学齐鲁医院HRAI专栏科普：六大成因(概率生成/数据局限/迎合用户/知识压缩失真/推理链断裂/指令偏差)、六种表现与医疗法律金融学术四大高风险场景；三个识别技巧+精准提问/要求来源/思维链/允许说不四心得，并辩证看创意领域幻觉价值，把AI当实习生而非权威，面向业务人员可落地", "ai-r102-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
