# -*- coding: utf-8 -*-
"""第60轮：Agent记忆系统与上下文工程（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzcwNzM5MDI2NA==&mid=2247483865&idx=1&sn=5cc60a30054a04b732693c9d1b429d6f",
     "Agent记忆架构:分层模型、遗忘曲线与双路记忆实现",
     "四层记忆（短期/情景/语义/程序性）+Ebbinghaus遗忘曲线五种机制（时间衰减/巩固/裁剪/摘要/驱逐）+双路记忆与用户画像冲突解决+MemoryManager代码实现", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzY5NjI4ODAxMg==&mid=2247484843&idx=1&sn=069146fcaac2f1782744b30e1b0f7e3c",
     "Agent的记忆系统:短期、长期、情景记忆怎么设计",
     "token预算分配（System20%/工具15%/历史50%/输入15%）+向量BM25混合检索代码+压缩时机与结构化摘要Prompt模板+10轮实验88%vs62%对比+场景边界判断", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5Mjc3NTg1Mw==&mid=2247491489&idx=1&sn=94b65e8ec7b8b435c8b1077c63a60f52",
     "一文看懂Agent记忆架构:短期记忆、长期记忆与自我进化如何协同",
     "认知科学四类记忆对应+热温冷三层存储（图谱记忆逻辑一致性）+自我进化（自主修改/元认知指令）+框架横评（Mem0/Zep时序图谱15个百分点/Letta）+记忆漂移三风险", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzIyODQ3NjU2MA==&mid=2247483851&idx=1&sn=9125471a32a18c92e1a38323da2b2181",
     "AI Agent上下文工程:从提示词优化到上下文压缩的全链路实践",
     "Context Package七项公式+生命周期七环节+Immutable Context缓存友好设计+Memory Score量化+Context Ranking四维评分+四类压缩与状态化压缩（State替代对话史）", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg3NDA1MTgwNA==&mid=2247493031&idx=1&sn=3d120a5cc47235271df57ae6cc93bb2a",
     "AgentScope如何压缩工具结果:守住LLM上下文窗口的工程实践",
     "PR #1585源码拆解：_split_tool_result_for_compression切分时机（结果落库前）/阈值设单次推理预算10-20%/逐条而非总量控制/截断摘要分块卸载三策略对比", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzE5MTM1ODE4Ng==&mid=2247488335&idx=1&sn=177a1ea73a1e23573fdee2b396a05800",
     "大模型上下文工程核心策略解析:窗口管理、消息编排、记忆压缩与检索增强",
     "四大核心策略体系：窗口管理四策略（滑动/阈值/动态预算/分层隔离）+首尾注意力规律编排技巧+结构化摘要Schema+检索增强，方法论系统完整含代码", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "60"
T.save_pool(POOL, rows)
print("round60 added:", len(ROWS))
