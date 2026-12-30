# -*- coding: utf-8 -*-
"""第51轮：世界模型/具身智能/LLM 关键词候选入池（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzI1MjE5MzgwOA==&mid=2247488138&idx=1&sn=e30735174f4749d3e03af37dc2f7eddf",
     "深度解读 世界模型技术脉络综述:从 Dyna 到 Physical AI",
     "港城大四条技术路线系统梳理（隐空间控制/生成式交互/JEPA/空间物理）1990-2026，配原文图示", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzU1OTY1NTE3Mw==&mid=2247484796&idx=1&sn=2a98540b6f480c09c1b6706b865f9a12",
     "深鉴分析丨空间AI:全模态空间智能世界模型ATLAS",
     "李飞飞World Labs Atlas全模态世界模型架构/四模块/自回归扩散Transformer/应用前景系统解析", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg3NDU5ODk4Ng==&mid=2247485791&idx=1&sn=a773431522b0763b55f646ab261a1858",
     "世界模型深度技术解析:原理､范式､分类与核心机制",
     "物理AI四层架构+七大主流流派（生成式/潜空间RL/Marble/对象中心/因果/JEPA/Loop）标准化拆解", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0MjQxMDY1Mg==&mid=2247504381&idx=1&sn=db1c033194462edc8c64dad215cc2f2c",
     "深度拆解具身智能终极闭环:从数据生产､模型训练到人形机器人场景落地",
     "具身数据六要素/五来源八采集方式/VLA+世界模型双核心/数据-模型-场景-回流产业闭环", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg3NjYxMzQ5OA==&mid=2247494700&idx=1&sn=396d22f52a76e770983c3a8de36b0787",
     "全球具身智能与人形机器人产业解析",
     "中美欧日四范式/两大共性瓶颈/政策资本商业化演进/2027千亿2035年1.5万亿市场预判", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "51"
T.save_pool(POOL, rows)
print("round51 added:", len(ROWS))
