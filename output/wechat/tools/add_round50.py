# -*- coding: utf-8 -*-
"""第50轮：智能体Agent/大模型/MCP 关键词候选入池（目标：未分类 folder_7533407491874269）"""
import csv, sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    # (url, title, note, score)
    ("http://mp.weixin.qq.com/s?__biz=MzU1NTMyOTI4Mw==&mid=2247778536&idx=4&sn=f32908843d1af2db1d0bdbce4fb794c3",
     "Agent Harness 解析:智能体架构深度拆解",
     "编排循环/工具/记忆/上下文管理12组件+Anthropic/OpenAI/LangGraph框架对比；含白皮书推广但正文技术密度极高",
     9),
    ("http://mp.weixin.qq.com/s?__biz=MzkzMDQzMTEyNg==&mid=2247484564&idx=1&sn=db57f6011f4a532eb5d4b1d7e565dcab",
     "MCP Apps 深度解析:从工具调用到可交互的智能体应用",
     "工具携带UI资源/宿主桥接/两段通信/沙箱安全三层校验，含排泊实战案例与官方SDK代码",
     9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5NTE5ODUzMA==&mid=2247515987&idx=2&sn=26d4a82f49cda11bf3fa9fe379326b99",
     "MCP 的 5 种轻量替代方案:让 AI 智能体调用工具的另一种方式",
     "原生工具调用/PydanticAI类型化工具/REST适配器/有界子进程/webhook五种方案对比+OWASP过度代理指引",
     8),
    ("http://mp.weixin.qq.com/s?__biz=MzUyMjE2MTYzNQ==&mid=2247484740&idx=1&sn=ac056aea28278850ea253ef7ddd8f174",
     "大语言模型训练与推理核心原理解析",
     "Decoder架构/BPE分词/位置编码/MHA-GQA/KV缓存/量化压缩全链路，覆盖大模型+Token+上下文窗口多关键词",
     9),
]
T.cmd_add(POOL, "UNC",
          [f"{u}|{t}" for u, t, _, _ in ROWS])
# 补写 note 与 total
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "50"
T.save_pool(POOL, rows)
print("round50 added:", len(ROWS))
