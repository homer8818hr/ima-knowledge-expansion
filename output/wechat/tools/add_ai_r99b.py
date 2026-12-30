# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 第1轮：ima 知识库深度实战与方法论（避开通稿/助力贴）
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTY1MjU2Mw==&mid=2247483738&idx=1&sn=2887d4796c7addc86f648583aa2de809",
     "实战篇：使用腾讯ima搭建简单知识库", "IMA", 10,
     "以做饭类比拆解采集层/输出层，给出五维能力评估雷达图与优缺点，提出知识库蜕壳式进化路径，方法论深度与独特视角兼具", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3OTg3NTEzNA==&mid=2247488743&idx=1&sn=a03b2edc613369134e09cebc67bcf32a",
     "笔记越记越乱？用腾讯ima，两个知识库直接搞定！", "THINK", 10,
     "提出输入/输出双库分类法与筛选三问、转述笔记三问，引入DIKW模型区分自己的知识与收集的知识，直击AI幻觉认知根源", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMTMwNzg0NA==&mid=2247484089&idx=1&sn=f9626f25318858ca5327d06eadee33e7",
     "AI知识库从零到一：个人wiki企业RAG方案", "THINK", 10,
     "系统讲五种实现方式、三种落地模式、LLM Wiki三层架构与RAG六层演化，附Hybrid Search真实实现与两条可复制建库命令", "ai-r99-b"),
    # 第2轮：ima + WorkBuddy 保姆级教程（实操闭环）
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODUwMDAxNg==&mid=2247492084&idx=1&sn=89db6b7d26fbe838a1590b194f0a2e5f",
     "手把手教你用ima+WorkBuddy，3分钟搭建会自进化能自动干活的个人知识库", "IMA", 9,
     "三文件夹管理原始资料/经验/成果，逐步配提示词，含每日简报与知识库体检闭环，全流程截图保姆级可复制", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjIwNjQzMw==&mid=2247484699&idx=1&sn=6e3e2102475e7a9b5823543aa45a652b",
     "WorkBuddy保姆级实操教程【结合ima搭建个人AI知识库】", "IMA", 9,
     "从下载安装、扫码授权到跑通总览清单与选题两任务，给出四类库分类与先跑MVP建议，强调无广纯自用", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3NTE2NjIxMQ==&mid=2247504739&idx=1&sn=3b2205aeb10085d5b42517dd1ff56dd4",
     "WorkBuddy+ima，一键搭好你的AI知识库（保姆教程）", "IMA", 8,
     "角色定位清晰，5分钟打通授权，含三种调用方式、入库方式对照表与四大场景案例；文末星球导流故扣分", "ai-r99-b"),
    # 第3轮：ima 实测对比与功能全解
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDA0NTM1Ng==&mid=2247489596&idx=1&sn=e0fb90c78a0486d8f51e0f4b34389041",
     "【实用AI工具】IMA和飞书知识库使用心得：从功能对比到实际使用建议", "IMA", 9,
     "备考场景真实体验，横向对比ima与飞书定位差异，提出ima收集消化+飞书沉淀体系的组合工作流，评测克制", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3NTQ0NDg2OQ==&mid=2247487805&idx=1&sn=5162c3ccd7bccc113ad50cc79b8bc74e",
     "ima.copilot-AI知识库-完整使用手册与最新动态", "IMA", 8,
     "覆盖版本更新、扩容、模型选择、Copilot模式、知识库/笔记/多模态全功能，手册式全解含大量实操参数", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzM1OTc3Mw==&mid=2247484542&idx=2&sn=e4c741c30e764ec2df57e36190680ba4",
     "【保姆级教程】超详细ima订阅共享知识库方法", "IMA", 7,
     "家长手机订阅+孩子无微信设备登录全流程图解，三步记忆法具体可照做；开头含助力引流故扣分", "ai-r99-b"),
    # 第4轮：真实落地案例与可复制工作流
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTA1NzczOQ==&mid=2247483709&idx=1&sn=56c2bda97c80c71f992646fefae378c6",
     "个人搭建AI知识库的方法", "CASE", 9,
     "用ima搭建倍福技术文档库解决90%客户问题，附AI友好格式排行表与真实问答溯源截图，落地案例扎实", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5MjY4NTg5OA==&mid=2247485077&idx=1&sn=ac27c6ee2f73d46eba202eae0ab7b958",
     "微信读书Skill+WorkBuddy+ima知识库：一句话自动整理全部读书笔记，我后悔没早配", "SKILL", 9,
     "五步配置Skill+连接器+ima自动归档读书笔记，含踩坑提醒与逐条原文溯源截图，工作流可直接复制", "ai-r99-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3NTkyNDg0NA==&mid=2247485625&idx=2&sn=3d0dcee3fbc5237f8be36cfe82d27cc1",
     "AnythingLLM完整教程｜私有化RAG知识库搭建与企业落地实战", "OTHER", 9,
     "十七章系统教程，含六环智库引擎方法论、分块/嵌入/向量库选型与RAG检索优化，深度工程实操指南", "ai-r99-b"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
