# -*- coding: utf-8 -*-
"""第61轮：RAG进阶（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzY4OTMxODA0NQ==&mid=2247483906&idx=1&sn=bd7b4fb09f3619d913ca9e12e7a2c04b",
     "GraphRAG:用知识图谱增强大模型全局推理",
     "多跳推理死穴（信息孤岛/表面相似度陷阱）+SPO三元组拓扑+微软GraphRAG离线建图在线检索+Leiden社区检测与社区摘要+LightRAG双层检索+NetworkX实战代码", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA4MDc3MzE1NQ==&mid=2654006298&idx=3&sn=b4f5e0f14c61b71eec7dc3949fef3411",
     "RAG知识库问答系统实战:分块、混合检索、RRF融合与重排全链路拆解",
     "答案质量=检索命中率×模型忠实度公式+P0-P2优化优先级表+标题链语义锚点+BM25完整实现+RRF免调权融合+重排，每步含可跑代码与踩坑说明", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg4ODgzNTY1NQ==&mid=2247483757&idx=1&sn=04d99df7d7fe1a378d74aa0ce7de003e",
     "AI工程化实战录第7期:RAG进阶:HyDE、多路召回与重排序",
     "HyDE假设文档嵌入三变体（基础/Multi/Adaptive）+TREC2025冠军HyDE Vector Mix(α=0.7)+SPLADE学习型稀疏+RRF排名融合+Cross-Encoder选型表+LinkedIn MRR提升77.6%实测", 9),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "61"
T.save_pool(POOL, rows)
print("round61 added:", len(ROWS))
