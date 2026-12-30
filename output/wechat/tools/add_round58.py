# -*- coding: utf-8 -*-
"""第58轮：幻觉评测与DeepSeek生态深挖（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzIxNDg2NzYwOQ==&mid=2247483807&idx=1&sn=2eb50c25a76315627a8b6d8ec70a327a",
     "RAG深度解析:检索增强生成的原理、代码与工程实践",
     "三类结构性缺陷形式化+Embedding对比学习+五种切分策略+PDF清洗对策+MTEB/C-MTEB评测+七大向量数据库对比+Qdrant部署与稠密稀疏混合检索，工程完备", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzYzNTAwODIyMg==&mid=2247498155&idx=6&sn=8716e8bc5e09771fc0d4ceca07c837ab",
     "RAG论文日报:Benchmark Radar基准数据库等20篇精选(9月16日)",
     "20篇RAG前沿论文速递：Benchmark Radar动态基准库1283条记录/VDGR-RAG分层知识图/GASP幻觉检测/LegalGraphRAG法律多智能体/CQC-RAG跨查询一致性等", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzI2ODA4MzYzMQ==&mid=2648214334&idx=1&sn=1ae21be342f4929469de53d08b31fb80",
     "大模型为什么会说谎:幻觉的原理、表现与缓解方法全面解析",
     "六种幻觉类型（事实性/忠实性/指令/逻辑/引用/上下文）+30%prompt 70%内在归因+幻觉雪崩机制+三层缓解方法（训练/推理/后处理）+引用幻觉率33-37%数据，含6篇参考文献", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzkwNjcwNTIwOA==&mid=2247492046&idx=1&sn=a452130a673c770951460b24df4c3e26",
     "DeepSeek R2推理成本再降30%:将再一次把token价格打下来",
     "结构性降本四要素（更狠量化/更短推理链/KV Cache/投机解码）+自托管0.1-0.15美元每百万token+开源权重账单变折旧+混合路由四步行动清单含代码", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "58"
T.save_pool(POOL, rows)
print("round58 added:", len(ROWS))
