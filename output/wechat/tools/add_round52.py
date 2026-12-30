# -*- coding: utf-8 -*-
"""第52轮：Token算力/上下文窗口/蒸馏 关键词候选入池（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=Mzg5MzYxNTI5Mg==&mid=2247500273&idx=1&sn=918af10306dd146de1054e76a0352299",
     "一文读懂大模型知识蒸馏(Knowledge Distillation)",
     "四大压缩流派对比/软硬标签与KL散度/目标蒸馏vs特征蒸馏/DeepSeek蒸馏实践+个人两条实战路径含PyTorch代码", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzcwNDQwNzYxMQ==&mid=2247484201&idx=1&sn=886f82c828e625e1538894e0dceb9b3b",
     "参数､Token､上下文窗口:AI行话扫盲",
     "总参数vs激活参数障眼法/Token乐高积木与计费密码/上下文自动擦除机制/中间遗忘魔咒，通俗且深度到位", 9),
    ("http://mp.weixin.qq.com/s?__biz=MjM5OTk4MDE2MA==&mid=2655312326&idx=1&sn=f5d42356bcfb775f060405d13953aa0e",
     "大模型总被\"带偏\"?上下文工程深度解析",
     "上下文工程100问精华：context rot注意力预算/Lost in the Middle U型曲线/多轮对话39%衰减/上下文四种死法", 9),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "52"
T.save_pool(POOL, rows)
print("round52 added:", len(ROWS))
