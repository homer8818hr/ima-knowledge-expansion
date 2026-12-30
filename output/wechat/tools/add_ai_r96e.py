# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzU3NDUzNzY4Mw==&mid=2247483925&idx=1&sn=7604d077671512717b2b2a64114ea497&chksm=fdd36b3f7f375b3d340004bd904c337c2df850240a5edc1cafe1dc8d71102a4793f369362d51#rd", "从想法到生产：企业级 AI Agent 工程实践", "SKILL", 9, "译介 Anthropic 前向部署团队五阶段13步 Agent 落地方法论，含适配性矩阵、ARD、Evals、Go/No-Go 验收标准，权威深度、可直接落地，无营销尾巴", "ai-r96-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MjI4Nzc3Mw==&mid=2247495813&idx=2&sn=e2430e7d65d7948771e28f9ab70ef764&chksm=c38c7643a97a35892a8834079f5e54f6751e0c2ab7190edbd86f27b75b9d431b3b9ac19112eb#rd", "Agent 数据上下文工程实践：从元数据到可信查询", "SKILL", 8, "以 LinkedIn Data Context Layer 为主线拆解上下文生成/维护/检索全链路，含 Snowflake、Uber 对照实践与量化效果，前沿上下文工程深度案例", "ai-r96-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDUzNzY4Mw==&mid=2247485564&idx=1&sn=399620a9036640ea62ae0fe5d6c11513&chksm=c5506cc539c0bcf2ca9cdb759a67b77138f93e6bfa21b7dbe5489bf27ccdcc374f8775da22cd#rd", "当 AI 的书桌太小：长程 Agent 任务中上下文窗口管理的工程实践", "SKILL", 9, "提出常驻索引机制解决长程任务上下文压缩丢失问题，含设计原则、工作流程、分层索引与落地陷阱，方法论完整且可实操", "ai-r96-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNTExNzMwNg==&mid=2647835423&idx=1&sn=374c490ab6b84b4b1798f3728eb20fd1&chksm=f188cb86fa9cfa9e71470fa5dac1dcd4a09147d822da27a4d3067ae9ed785f7cdd5c02dca5d0#rd", "AI Agent 的有效上下文工程", "SKILL", 8, "Anthropic 应用 AI 团队权威文章译介，系统讲清上下文工程与提示词工程的区别、上下文腐化与长周期任务技术，无营销尾巴", "ai-r96-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNTAyMTMxMA==&mid=2647998441&idx=1&sn=896bc80faadc511c03f5aaa8be7af3f3&chksm=f12fe2f8b4fc518a5273f6224398288808e7a6935faef80fcac016d3590febfe2165b7cd1e2f#rd", "从碰运气到稳定出图：AI 信息图的提示词工程实战", "SKILL", 9, "六步结构化提示词（含反向避坑）加九步工作流的提示词工程实战，方法论+真实案例完整，契合提示词/反向提示词/工作流主题", "ai-r96-5"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzE3MDQ3Mw==&mid=2650412350&idx=1&sn=874a0509b9fc93c42eccbb5439ef91bc&chksm=bff64dfbf61cc65b0e900495b37a83c93f43b961fa7679f9c6938291abedb8a04975c24dbea1#rd", "边界之后——产品力领航者大会 · 嘉宾闭门交流纪要，第二场", "THINK", 9, "AI 时代人才三层能力、组织提效悖论、PM 角色重估与人的价值锚点等深度观点，属深度思考类纪要", "ai-r96-5"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
