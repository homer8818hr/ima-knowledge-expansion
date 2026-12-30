# -*- coding: utf-8 -*-
"""第56轮：世界模型与具身智能进阶（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzU5ODI1MjgxMA==&mid=2247484585&idx=1&sn=5fdc7410924d69ef238676385a65f4e4",
     "Genie 4正式开放,世界模型开始从生成视频走向模拟现实",
     "Genie4三大升级（实时交互/物理模拟/原生音频）+Genie与Gemini分工架构+机器人产业世界模型价值+英伟达Cosmos等产业竞争格局+场景漂移等局限，深度产业技术解析", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzI5MTYzMzA5Nw==&mid=2247489356&idx=1&sn=250359cf8d1f57218afe9efc1c6869f0",
     "万字解读世界模型:从PlaNet到Genie 2,AI如何学会在脑海中模拟未来",
     "147页综述(arXiv:2606.00133)四维分类解读：三件套架构/Dreamer与MuZero里程碑/五大方法论家族/想象链CoT新范式/五大挑战，学术级体系化", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA4MDMzNTc2Ng==&mid=2650247556&idx=1&sn=941d9a59c0d0de193979c23724574e3b",
     "《中国人工智能系列白皮书—具身智能(2026版)》深度解读",
     "学会白皮书六项核心结论：离身到具身范式升级/手眼脑协同/VLA向WAM迭代/数据成本下行（InternData-A1合成数据验证）/工业率先落地/中美欧竞争与国标发布", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzcxMDIwMTUzMg==&mid=2247484540&idx=1&sn=5b167e5e5f99d98ba1c7baae6330cd95",
     "AI具身智能:VLA模型——让机器人看懂听懂会做的AI引擎",
     "VLA四大流派对比表（RT-2/OpenVLA/π0/SmolVLA/Octo）+参数缩小120倍速度提升10倍的瘦身趋势+流匹配优于离散token+灵巧手触觉融合，技术密度高", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "56"
T.save_pool(POOL, rows)
print("round56 added:", len(ROWS))
