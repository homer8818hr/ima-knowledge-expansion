# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzUyNDE4NzQ4Ng==&mid=2247488458&idx=1&sn=cbc2af60cb1dcf457da65e8fdd25ec36", "Multi-Agent Orchestrator:从零构建多智能体编排实践", "SKILL", 9, "纯工程方法论：任务委派、RPC/Mailbox通信、状态持久化、Transactional Outbox故障恢复、跨模型Context Handoff与六层参考架构，无营销尾巴", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDcwMjM5NA==&mid=2648670497&idx=1&sn=f18ff9cb04d769cd335378de9bbfc3b6", "Harness Engineering(4)——多智能体协作:Multi-Agent架构实战指南", "SKILL", 9, "规划者/生成者/评估者三智能体架构，含Sprint合约模板、成本决策框架、角色通信协议与适用场景判断，方法论加实战案例", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwODQwNTQzNg==&mid=2247498457&idx=1&sn=00063d84410d18f9c21d8df79f44ed5e", "2026年MCP协议企业化跨层趋势:从Agent工具调用协议到本体运行时", "THINK", 9, "深度研报拆解MCP无状态化修订、Ontology MCP、AAIF治理与TP/AP链路，前瞻2026协议标准化趋势，深度观点", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2NjAzNzQ1OA==&mid=2653898986&idx=1&sn=74eb53e317a2cf62c921f3334ec3a731", "MCP协议:让AI工具互联互通的2026新基建", "SKILL", 8, "MCP协议科普：传统API对比、Tools/Resources/Prompts三大能力与2026基金会治理及Tasks原语进展，入门方法论", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMDU1MTE1OQ==&mid=2653565172&idx=1&sn=b7a0cc11f7f77c84401f310f83ce1424", "Evals到底在评什么?一文拆解AI评估的三种方法", "SKILL", 9, "Langfuse拆解人工评估/代码评估/LLM-as-judge三方法，含参考答案维度与生产闭环，评估方法论系统", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNTc1NDIwOA==&mid=2247484113&idx=1&sn=6532aeb1a9da323a1c2b11e478d2a4eb", "别再盲飞了:AI Agent开发中不可或缺的评估(Evals)指南", "SKILL", 10, "基于Anthropic解密Agent评估，涵盖任务/尝试/评分器/轨迹核心概念、从0到1路线图与pass@k及pass^k，无营销", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4NDgzNDkyMA==&mid=2247489492&idx=1&sn=7c0c3748ff6d64d07670204de3adf56a", "Agent测试方法论:别再写测试用例了,你的Agent需要的是一套Eval数据集", "SKILL", 9, "对比测试用例与Eval数据集差异，给出三要素、可抄模板、四步建设流程与三个常见坑，实操性强", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4OTcyMDAzMg==&mid=2247487767&idx=1&sn=2ac4f1ccf10e0d1af465a4a5dfd0a24c", "从0到1学Agent测试:传统测试同学的第一套Evals实战(豆包30题)", "SKILL", 9, "保姆级实操：评测集/指标/执行器/基线报告四件套加豆包劳动法30题完整跑通，可复现", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTcyODg1NQ==&mid=2247550577&idx=1&sn=04e54d3e032733de86b56579c967461d", "Agent记忆机制拆解:短期、长期记忆与向量存储实战", "SKILL", 9, "LangGraph短期记忆checkpointer、长期记忆store命名空间、裁剪摘要、向量检索与选型合规，实操方法论", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MTY1Njk4NQ==&mid=2247529299&idx=1&sn=4ab2d5199ff7fc5193dd87627f15c980", "Agent记忆系统:短期记忆、长期记忆与记忆遗忘", "SKILL", 9, "梳理工作/短期/长期/外部记忆分层、情景语义程序记忆编码、混合存储召回排序、索引选型与压缩遗忘，方法论全景", "ai-r97-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjM2MDIyNQ==&mid=2247671473&idx=1&sn=32e6317f1e593b52cdb5de14a1c6247e", "当Agent拥有肌肉记忆:EverMemOs的长期记忆系统设计与实践", "THINK", 9, "超图记忆HyperMem与Self-Evolving技能自进化，配EverMemBench评测，提出记忆收益高于参数堆砌、多方协作是瓶颈等深度观点", "ai-r97-5"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
