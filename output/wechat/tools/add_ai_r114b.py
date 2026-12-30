# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # WorkBuddy / 办公 Agent 一线实操复盘
    ("https://mp.weixin.qq.com/s?__biz=MzI3MzcxMDExNg==&mid=2247484466&idx=1&sn=d42aa8fc397ea50445879edd5e427a2d",
     "WorkBuddy 智能体搭建:4 个坑,踩完才懂它不是聊天", "WB", 9,
     "复盘派活式使用WorkBuddy的四个坑：任务式提问、删改先出清单、大任务拆四步、先定验收标准，总结派活六要素与两段式交付", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjA2NDI2MQ==&mid=2247486985&idx=1&sn=fb2673a3a06a73d4d79146e8cb2b724a",
     "怎么用AI Agent最省额度?分享3套高频提示词,顺带实测豆包工作与WorkBuddy", "WB", 9,
     "用同一套提示词和3个模型跑11轮对照测试豆包工作与WorkBuddy，记录耗时、积分与成败，给出写提示词四要点和按难度选模型省钱表", "ai-r114-b"),
    # 多智能体协作与 Agent 体系实战
    ("https://mp.weixin.qq.com/s?__biz=MzAwNTc2NTE0NA==&mid=2247490733&idx=1&sn=dd137ff77dc5bd47739e4dd73bfc1d32",
     "如何在飞书,搭出一套专属Agent团队(附超级助理agent提示词)", "CASE", 9,
     "拆解飞书搭AI团队四层能力：选模型、配工具MCP、建记忆、沉Skill；以猎头视角招第一个AI员工，并用提示词复刻飞书超级助理", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNDUwMzc5MQ==&mid=2451714198&idx=1&sn=b5a0bb01e774abb7b2bb287aae90c47c",
     "AI Native 公司实战指南:从技术栈到 Agent 体系,一篇讲透怎么做", "CASE", 9,
     "一家内容公司从用AI工具到用Agent重构流程：Codex创建、Hermes维护、飞书执行的三件套，Agent组织部与五阶段生命周期落地路线图", "ai-r114-b"),
    # Dify / Coze / 工作流平台实战教程
    ("https://mp.weixin.qq.com/s?__biz=Mzk1Nzk5NTk3MA==&mid=2247483838&idx=1&sn=5e725c076e5eab92a9435177311362d4",
     "Dify实战:从0到1搭建企业内部知识库智能助手 篇二:工作流搭建", "CASE", 9,
     "Dify企业知识库助手工作流：问题分类器分流拒答省token、混合检索防幻觉、Code节点算日期、透传user_email做权限控制", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NDM5MTM2Mg==&mid=2247483710&idx=1&sn=62b7b93d3321741e709b3061fe82fce4",
     "一个AI小白的实操记录:Dify知识库搭建入门攻略,从分段到检索", "CASE", 8,
     "零基础用Dify把学习笔记做成问答库：通用与父子分段参数、混合检索、提示词四段式、温度与引用配置，并给出可直接抄的推荐参数表", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTI3MDc0Ng==&mid=2247484658&idx=1&sn=25a925840a3758aad891a62fb3a45a8c",
     "零代码搭建专属AI智能体!Coze保姆级实操教程,新手也能一键上手", "OTHER", 8,
     "Coze零代码搭智能体五步：人设与回复逻辑提示词模板、插件与知识库上传、工作流拖拽、预览调试微调、一键多渠道发布", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MDc3MzE1NQ==&mid=2654006298&idx=4&sn=d5bebf7a33a0a103d0915abb14bb2c52",
     "手把手教你用 Dify 搭建私有知识库,从部署到上线全流程(保姆级教程)", "OTHER", 8,
     "Dify私有知识库保姆级教程：Docker部署与避坑、接入DeepSeek或Ollama、分段与混合检索参数、创建问答应用并发布API或网页", "ai-r114-b"),
    # 工作流编排与 MCP 工具调用科普
    ("https://mp.weixin.qq.com/s?__biz=MzA5NDM4MjMxOQ==&mid=2447579302&idx=1&sn=86c95938813e1d8054e04cce717cdf6e",
     "工作流编排式Agent:n8n VS. Dify", "OTHER", 9,
     "对比n8n与Dify：概念门槛、分支与兜底工作流、400+集成与社区生态、RAG与交付界面，按对话应用/复杂集成/RAG给出选型建议", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzM3NTMwMA==&mid=2650068047&idx=1&sn=92e5fb31ef6575ad6c1a3af1cf44abfb",
     "什么是AI工作流(Workflow)?n8n、Dify、Make这些工具,如何让AI自动完成一整套工作?", "OTHER", 8,
     "从咖啡店场景讲清AI工作流：触发器、节点、条件、循环、API与Webhook，八步资讯日报案例，对比Workflow与Agent及六大风险", "ai-r114-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTc4NTkwNg==&mid=2247492619&idx=1&sn=0ed52c69b55158b8b1edc0ece99307e3",
     "Hermes 接入 MCP 使用教程", "OTHER", 8,
     "Hermes接入MCP全流程：区分Agent/MCP/服务器三概念，config.yaml配置文件系统与Git服务、mcp test验证连接、reload生效与排错", "ai-r114-b"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
