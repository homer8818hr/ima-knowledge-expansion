# -*- coding: utf-8 -*-
"""第65-69轮：14关键词优化扩充收官（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    # R65 Agent+大模型
    ("http://mp.weixin.qq.com/s?__biz=MzU2Mzk1NzkwOA==&mid=2247507136&idx=1&sn=1ad96459de97d90ddcdcb042ebc3c2a7",
     "万字长文!DeepSeek Super-agent 企业知识库架构深度拆解与落地实践",
     "Router-Worker双层调度+事件驱动/存算分离/Watchdog自愈三机制+六阶段任务闭环（捕获/路由/执行/同步/校验/沉淀）+链式召回+常驻调度范式，万字架构拆解", 9, "65"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwMTc2MjA1OQ==&mid=2247484441&idx=1&sn=e35851eeb78d374f931129b33b881174",
     "【企业级智能体落地实战05】Page Agent实践,网站里的AI操作员",
     "阿里开源page-agent网页AI操作框架企业实战：DOM理解页面+OPERATE/TEACH/CHAT/CLARIFY四类意图分流+自定义工具接入+权限校验/租户体系/授权控件白名单，前后端全栈落地含代码", 9, "65"),
    ("http://mp.weixin.qq.com/s?__biz=MzcwMzM3NTgyMA==&mid=2247483680&idx=1&sn=6d63c4af9eaf6c3dfdb336e9d1ce3fed",
     "一文讲透 AI Agent:从本质到四大核心架构,看懂 AI 如何真正完成任务",
     "Agent=LLM+Planning+Memory+ToolUse+Reflection四架构组合论+ReAct/Self-Refine/Reflexion反思机制+Multi-Agent框架谱系（AutoGen/CrewAI/MetaGPT）+系列知识图谱（Context Engineering/Harness）", 8, "65"),
    ("http://mp.weixin.qq.com/s?__biz=MzI1MjY2NTM3MQ==&mid=2247498863&idx=1&sn=8f3e564d41be5e55f075a7d5d1bd74dc",
     "理解 Agent:把\"智能体\"这个词彻底讲透",
     "三十年概念史（BDI/MAS到ReAct）+五大件解剖+Workflow/Agent分界+自主度L0-L4分级×场域图谱+MCP/A2A协议归一Agentic AI Foundation+GAIA/SWE-bench评测+提示词注入五道防线，全景式深度长文", 10, "65"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2NDU4OTExOQ==&mid=2247693555&idx=1&sn=90cff83d243dd89735aea8afad5d2c07",
     "Multi-Agent全面爆发!一文详解多智能体核心架构及LangGraph框架",
     "LangGraph有向图工作流（State/Node/Edge三要素）+条件分支/循环/并行控制流+状态持久化/断点续跑/时间旅行/人机协作+重试策略/节点缓存/子图机制+Java版本LangGraph4J，含代码实操", 8, "65"),
    # R66 世界模型
    ("http://mp.weixin.qq.com/s?__biz=MzE5ODY4NTkyMA==&mid=2247487817&idx=1&sn=54c357daaa8a4cc972427453994cf36e",
     "一文看懂世界模型:到底是什么,为什么突然火了?",
     "四条路线辨析：JEPA抽象预测（LeCun）/Genie可交互世界生成/World Labs空间智能/NVIDIA Cosmos物理AI数据引擎+核心共识'智能需预测世界'+四大非共识争论（像素/3D/融合/因果）", 9, "66"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&mid=2651061715&idx=1&sn=4e93b470d603e040753f78fb2ff8933a",
     "Einsia AI发布世界模型终极大考!直面物理规律理解,最高仅57分",
     "World Models' Last Exam物理评测：40任务9类物理现象8模型横评+一致性分C与物理分P双层计分（0.15C+0.85P）+程序化物理量测量替代VLM直判+Seedance2.5仅57.76分，生成画面≠理解物理", 8, "66"),
    ("http://mp.weixin.qq.com/s?__biz=MzI4NDMzMTkyNA==&mid=2247485790&idx=1&sn=f0c955b12ca66fb91a3c74d2967205aa",
     "一文读懂世界模型:从视频生成到机器人行动,AI为什么要预测下一步?",
     "1990年Schmidhuber溯源+玩具例子三步法（收集经验/训练预测器/规划或想象训练）+证据递减线（游戏硬证据→模拟基准→真机自选任务）+三大未解难题（分布外物理/误差累积/策略钻空子）", 9, "66"),
    # R67 Token算力+AI幻觉与安全
    ("http://mp.weixin.qq.com/s?__biz=MzY5ODA5NDI2Nw==&mid=2247483988&idx=1&sn=23ce15aca3a010551d8b978f15c865de",
     "AI幻觉深度解析:技术根源、司法裁判与合规应对指南",
     "幻觉四层技术根源（预训练/微调/RLHF/推理）+杭州互联网法院vs南京中院两标杆判例三层注意义务+RAG司法抗辩价值+黑白盒后验检测+分级审查/合同条款设计，技术与法律双视角", 10, "67"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4MzM3MjY2Ng==&mid=2247483823&idx=1&sn=867362a6b523acc15e7521af1e2b57c5",
     "算力账单直降70%:Token管控技术根治大模型烧钱困境",
     "Mamba/SSM混合架构O(N)复杂度+PagedAttention分页缓存+锚定滑动窗口/Gist Token/稀疏注意力三层压缩流水线+TokenOps计量配额熔断治理+分级模型动态路由，全链路管控体系", 8, "67"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyOTE3NzU5MQ==&mid=2651687486&idx=1&sn=53f791cd2a97f9b00aabdc029e14211a",
     "AI大模型进阶系列(05) 上下文如何优化 大模型推理成本账",
     "服务端工程师视角算账：窗口=注意力计算范围非存储+KV Cache按token约0.5MB估算+Prefill算力密集/Decode带宽密集解释输出贵+prompt caching前缀规则+lost in the middle+多轮成本平方曲线", 9, "67"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4NDExMTM1Mg==&mid=2247483813&idx=1&sn=18758368cde0d4f7e0ceb376d358610f",
     "2026大模型推理成本报告:从账单拆解到降本90%的实战方法论",
     "推理占AI支出60-70%结构性反转+显性算力/隐性电力运维等待成本拆解+APIvs私有化TCO盈亏平衡测算+量化/连续批处理/PagedAttention/KV量化六大手段实测降本数据+四象限选型", 9, "67"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyOTIyODg0OA==&mid=2247545772&idx=1&sn=f510bf7efe3a1bba05f79733a21ad2d2",
     "中美大模型每百万 Token 定价与成本拆解:从 API 售价到厂商推理成本",
     "严格区分售价/推理成本/实际支出三概念+Prefill并行vs Decode串行解释1:3-1:6定价比+缓存折扣隐性按需定价（K3命中率90%有效价降80%）+Citi两极分化数据+分层超摩尔定律600倍降价", 9, "67"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5NzM3ODU3Mg==&mid=2247484920&idx=1&sn=354ff5704343b6e6dbd8d3979b4c68f0",
     "大模型推理加速-61 结构如何定下推理成本",
     "结构在预训练定死、推理只能适配：MQA/GQA/MLA三级KV压缩阶梯（320KiB→890B每token）+MoE容量激活解耦三代价（显存/通信/负载）+NSA稀疏注意力+DeepSeek论文级公式推演", 10, "67"),
    # R68 蒸馏+FDE
    ("http://mp.weixin.qq.com/s?__biz=MzI4NDQwMjU0Nw==&mid=2247488178&idx=1&sn=876fbbb6a4953f57c100711233f02c01",
     "一文读懂知识蒸馏:大模型如何将'内功'传授给小模型",
     "Hinton起源（NeurIPS拒稿到核心产业技术）+温度Softmax暗知识+响应/特征/关系三蒸馏范式+端侧部署与能耗刚需+垃圾进垃圾出+推理忘设T=1经典bug", 8, "68"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzMDkzODk5OA==&mid=2247613467&idx=2&sn=d0bb353bc018e413cd550bd8ba3c38cf",
     "聊聊FDE 工程师(Forward Deployed Engineer 前沿/前线部署工程师)",
     "Palantir起源+与售前/实施/外包四维区分+全流程工作拆解（PoC/定制开发/上线调优/Playbook反哺）+硬技能软能力清单+国内40-180万/海外50-70万美金薪资表+四条职业路径", 9, "68"),
    ("http://mp.weixin.qq.com/s?__biz=MzI4MTEwNzAyMQ==&mid=2650327799&idx=4&sn=99cc8ca27809e92b5c68b12e27f93c45",
     "一文详细掌握FED:前沿部署工程师 (Forward Deployed Engineer)",
     "Audit/Evals/Deployment三环节职责+T型人才技能雷达（技术深度×业务广度）+五角色全景对比（战壕里的铸剑师比喻）+面试四维考察+2026薪酬参考", 8, "68"),
    ("http://mp.weixin.qq.com/s?__biz=MzU0ODU1NDU2Mg==&mid=2247489885&idx=1&sn=6d0c880f06c2c38536e16f769879a3a3",
     "FDE(前置部署工程师):AI 落地时代的新物种",
     "MIT 95%试点无成果数据+知识流动方向论（驻场输出人力vs FDE回流知识）+用利润率换护城河+Palantir Foundry演进路径+IT运营FDE化转型/内部FDE/ITBP三启示，组织视角独特", 9, "68"),
    # R69 上下文窗口+LLM+AI副业
    ("http://mp.weixin.qq.com/s?__biz=MzkyODIxNjI5OA==&mid=2247484249&idx=1&sn=f93e03c97caf8c631dc75a998fa7c35f",
     "Context Engineering 上下文工程详解",
     "Prompt到Context的范式升级+六层信息分层模型+write/select/compress/isolate四动作+RAG与Agent即上下文工程+八种失败模式（污染/过载/指令冲突/记忆陈旧）+Context Recall四指标评估+落地六阶段", 10, "69"),
    ("http://mp.weixin.qq.com/s?__biz=MzA5MDQ1NzE0OQ==&mid=2247486000&idx=1&sn=14e72b160c81373e87d6f49ff4c90a53",
     "一文看懂大语言模型(LLM):从Transformer到ChatGPT,AI到底经历了什么?",
     "四阶段技术史（规则/统计/深度学习/Transformer）+Self-Attention原理+GPT生成vs BERT理解双路线+五大平台盘点+五趋势（多模态/Agent/端侧/开源/推理）", 8, "69"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyNjQ4Mzc2OQ==&mid=2247494288&idx=1&sn=f015da46d83163950dcb774bc62ca229",
     "为什么一人公司正在爆发? AI 自媒体,普通人轻资产创业的最好时代",
     "570万一人市场主体同比增40%+AI管生产自媒体管销售双引擎逻辑+虚拟产品零库存赛道+复利效应vs计时劳动+最小闭环起步法，轻资产创业趋势分析", 7, "69"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
T.save_pool(POOL, rows)
print("round65-69 added:", len(ROWS))
