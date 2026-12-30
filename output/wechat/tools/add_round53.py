# -*- coding: utf-8 -*-
"""第53轮：AI幻觉安全/FDE/DeepSeek 关键词候选入池（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=Mzg2OTUyNjA1Nw==&mid=2247484577&idx=1&sn=4686d87f27d5e4195126648caf5e9a6d",
     "大模型为什么\"胡说八道\":幻觉成因深度解析",
     "幻觉三类型（事实/忠实/逻辑）+训练三阶段成因+代码触发实验+参数影响验证，测试视角严谨", 9),
    ("http://mp.weixin.qq.com/s?__biz=Mzg2MjA4MzMzOQ==&mid=2247485109&idx=1&sn=c52285268b76da42f0b253e29800b3b1",
     "DeepSeek:从开源模型到千亿融资,重新理解它的位置",
     "四层生态连接器定位/五类客户地图/SWOT/开源商业化飞轮/千亿融资四重意图分析", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzkyNjU2ODM2NQ==&mid=2247635732&idx=1&sn=06b542923364e630996c1bd8f807230f",
     "DeepSeek开源了\"全家桶\",我让6款模型直接把DeepSeek复刻了出来",
     "硅星人实测6模型复刻DeepSeek网页：产品架构图/像素级还原/文件解析/分享闭环/各家产品基因对比", 8),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5NTE5ODUzMA==&mid=2247506496&idx=1&sn=9817e73c96c710203a5f8bcecedf290c",
     "DeepSeek 开｢Harness｣公众号,释放什么信号",
     "Agent=Model+Harness范式/Claude Code后门与国产替代窗口/25亿美元ARR商业验证/国内Harness军备赛格局", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA5NTQ5NDM0NQ==&mid=2648790793&idx=1&sn=d1918f69a82ec2fc62baebde1ef5732c",
     "｢AI落地最后一公里｣是谁在跑?一文读懂爆火的前沿部署工程师 FDE",
     "95%试点无产出/FDE画像与矛盾能力/与售前实施顾问辨析/武汉培训工程/GEO三启发", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzcwMjM0MTMyMQ==&mid=2247484011&idx=1&sn=a73882c01a2ae8e7ba8e2f8bc7ddf2f8",
     "中国企业AI落地的核心瓶颈:不是模型,而是FDE——前沿部署工程师的崛起与产业价值",
     "验证逻辑反转80/20换位/One Team与Gatekeeper/央视体育中石油北大医院三案例/三本账与付费三层演变", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA3MjY4NDYxOA==&mid=2652281379&idx=1&sn=59157dcc4ae352fd0b10b5e131cbeb88",
     "一文搞懂 FDE:AI 落地时代 最抢手的\"前线部署工程师\"",
     "7000字职业图谱：18年演化史/中美薪资对照表/与相邻岗位辨析/三层能力模型/四阶段学习路线/五轮面试拆解", 9),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "53"
T.save_pool(POOL, rows)
print("round53 added:", len(ROWS))
