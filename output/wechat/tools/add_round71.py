# -*- coding: utf-8 -*-
"""第71轮：数字生命卡兹克扩容R2（放宽标准，目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656208955&idx=3&sn=c947fb6b14363d70876a239b2d4fcd5b",
     "帮大家总结了一下凌晨的OpenAI2026开发者大会", 9, "卡兹克（虎嗅转载全文）：Dots个人Agent（云电脑/4000应用协作/对标Grok Bot与Muse）+ChatGPT Space人机协作空间+GPT-6.1 Sol降本+500刀Pro会员+Decisions API+Codex云端可复用环境+Marketplace企业分发，判断OpenAI从引领转向跟随", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyNjU2ODM2NQ==&mid=2247635732&idx=3&sn=6e7d8e2ea51307c554f232c8d94848b2",
     "毫无保留地分享一下,我是如何让Claude、GPT和Gemini完美协同的。", 10, "卡兹克10万+爆文（转载全文）：御三家性格画像（可沟通性/审美/Harness/严谨度四维）+Claude中枢Gemini军师GPT扛硬活调度结构+大方案双盲出方案互补+CLAUDE.md规则与agy-ask/codex-worker脚本+两级审查分级+刘邦用人论，AI时代管理学", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyOTY0MTI4MA==&mid=2247484105&idx=1&sn=0fa9299624bf80e2f5da9da469c9b3e5",
     "数字生命卡兹克文章全集目录(742篇 · 2023-2026)", 7, "第三方整理的卡兹克742篇文章全集目录（2023年106篇/2024年198篇…2023-2026完整索引），从ChatGPT时代到Agent时代的完整创作轨迹，知识库索引价值高", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5OTYwOTM0Nw==&mid=2650568588&idx=3&sn=30ee9396c1c7194931f4a10fb31de828",
     "AI让数学再也回不去那个旧世界了", 10, "卡兹克长文（转载全文）：OpenAI 722份数学手稿372成果组拆解+准黎曼猜想7/8/矩阵乘法2.25/挂谷猜想四维科普+Lean形式化验证原理与两大局限（抄错题/不懂新旧）+四色定理到开普勒猜想机器证明史+AI科研能力取决于评判器成本、人类或成科学进步最慢一环", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647686773&idx=1&sn=591b814671a1fb66ceb52dc459d9c607",
     "开源百万月活级产品AIHOT,愿每个行业也都有自己的「AIHOT」。", 9, "卡兹克本号原文：AIHOT开源（github KKKKhazix）+旧代码库蒸馏成解耦功能文档再重构的方法论+采集/精选评分/聚簇/日报全流程Prompt开源+愿各行业（法律/HR/金融）自建热点站，设计师出身半年学会AI开发的实践叙事", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656206771&idx=4&sn=eb1f513a127da0221a3b1ff6b90b540b",
     "这个只会做选择题的Jev,却是今年我觉得最特别的大模型", 9, "卡兹克（虎嗅转载全文）：TypeSafe Jev高频决策模型（RLHF创始人Diogo Almeida创业）+System One Model定位+RLCD校准决策强化学习+380ms并行判断/0.042美元每百万Token+AIHOT实测四模型对比+杰文斯悖论命名逻辑", "71"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647688159&idx=1&sn=ded6c6aed885323cd921c6a3a42e5bcf",
     "开源我这折腾了1年的「Agent自动化系统」,愿所有人都能感受Agent的魅力。", 10, "卡兹克本号原文：Agent-Autoloop开源（1600行零依赖内核）+挂起零消耗/事件溯源/指令数据分离/跳数熔断四机制+万物皆插件架构（事件/Agent/通道/CI流水线）+内核确定性原则（禁外连/禁写死产品名）+批奏折式人机协作,踩坑一年沉淀", "71"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
T.save_pool(POOL, rows)
print("round71 added:", len(ROWS))
