import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=Mzg2MzA2Njg4Nw==&mid=2247488979&idx=1&sn=e1ab4035f396e6c65a840755bcd103a8",
     "AI Agent进阶必读：多智能体系统架构全解析（从ReAct到分布式协同）", "e1ab4035f396e6c65a840755bcd103a8",
     "SKILL", "48", 2, 2, 1, 2, 2, 9, "approved", "2026-12-01", "ReAct三阶段执行流程；多智能体三动因（上下文管理/分布式开发/并行化）+Anthropic Opus4多智能体高90.2%；LangGraph五模式vs LangChain五模式对比表+token消耗对比（子智能体/传递/技能/路由）；OpenClaw子智能体模式/Hermes路由模式源码实现；A2A协议vs MCP分工"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3NzQ3OTE1MA==&mid=2649967835&idx=1&sn=f1182c9369bf25ef1a69ebb6a22a7d5d",
     "AI Agent 8大主流架构深度解析（ReAct/Plan-Execute/Reflection/RAG/Multi-Agent等）", "f1182c9369bf25ef1a69ebb6a22a7d5d",
     "SKILL", "48", 2, 2, 2, 2, 2, 10, "approved", "2026-12-01", "企业AI全栈学习地图L3第31篇：8大架构逐一拆解含内部机制/真实痛点/生产数据（Gartner 40%企业引入Agent但40%项目2027前叫停；ReAct$0.06-0.09/任务；Plan-Execute成功率92%vs ReAct85%；工具超30个选型断崖下跌）；MCP月下载9700万事实标准；附架构选型决策框架"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5NzIxODQwMA==&mid=2247484121&idx=1&sn=065e2e59025efac8b40ea1669033f61a",
     "从50种智能体架构源码分析看AI Agent三种工作范式（ReAct/Workflow/Harness）及组织行为映射", "065e2e59025efac8b40ea1669033f61a",
     "SKILL", "48", 2, 2, 1, 2, 2, 9, "approved", "2026-12-01", "中国一汽数行者：50种Agent框架/运行时源码比较，提出ReAct行动决策/Workflow任务组织/Harness执行承载三层范式+组织行为映射（反馈驱动/流程驱动/目标驱动）+目标委派能力(Goal Delegation Capacity)概念；双层架构分类学，独特学术视角"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, row in enumerate(rows):
    data.append([str(start + i)] + list(row))

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
