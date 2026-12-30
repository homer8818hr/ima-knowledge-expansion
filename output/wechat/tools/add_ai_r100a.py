# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 多智能体编排协作（本轮主角度）
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODAxOTA2Mg==&mid=2649979013&idx=1&sn=5f1004348734911fd9e98c1fadf758d5&chksm=bf3f204472eb33a854a868212b33065ba0ae10cdae02c68eff8b8071e2f9d7c55f6c4a7ea82f#rd",
     "workbuddy邪修技巧之多智能体协作", "WB", 10,
     "一句话创建5智能体新媒体团队：主管/选题/文案/设计/审核/运营各配不同模型串并行协作，含内置模型清单、完整可复制提示词与可视化群聊网页，多智能体编排稀缺深度实测", "ai-r100-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NzM5Njk3Nw==&mid=2247486773&idx=1&sn=e04f2d8fef45e806a73cfb0c91e537a6&chksm=86e4b77c704fc1570ca1a96fd5b2ba36f903ce13a68c110ba19496aff525332195e8c0c7c106#rd",
     "实战教程｜一文读懂 WorkBuddy，从一个任务到一支AI团队", "WB", 10,
     "14595字体系化实战：进阶篇讲知识蒸馏、多Agent设计与自动化可靠性，Excel多表合并对账总量守恒、会议后自动串出纪要+PRD+任务表+PPT交付包，每个场景配工作流与可复制提示词", "ai-r100-a"),
    # 专家团/多智能体评测方法论
    ("https://mp.weixin.qq.com/s?__biz=MzUzNzk0MDI3NQ==&mid=2247486527&idx=1&sn=57f0767e2b4f0b57d5742870d1d6adb1&chksm=fb88b8668f7f58178a299966ecddf2048c37f1c282fcc743b6420b69261e02eaf69620880489#rd",
     "拆完腾讯WorkBuddy，我总结出一套AI产品拆解法", "THINK", 9,
     "PM视角实测专家团vs单专家18.6倍积分差、以终为始四档打分与双AI交叉对账，点出记忆厚度才是护城河，多智能体成本质量评估方法论稀缺", "ai-r100-a"),
    # Excel/数据分析自动化
    ("https://mp.weixin.qq.com/s?__biz=MzU5NDU0NDA1NQ==&mid=2247484600&idx=1&sn=ea349b089680a28802bc44d705727e27&chksm=ff12263e2f895bbd1c249942a3cec348add279b2f99dc7bcaefbcf2a60292b3aa894f697827d#rd",
     "WorkBuddy办公实战：用 Excel 数据生成经营分析和管理看板", "WB", 9,
     "按真实场景讲透Excel经营分析：inbox/sources/working/outputs安全目录、先跑10条样本、结构化输出格式、五步操作与可复制指令模板，附验收清单和固化为长期SOP方法", "ai-r100-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjQ4MjA5Nw==&mid=2247484534&idx=1&sn=5ebe96a6dcb984282a0d15c963fcccea&chksm=f54cb048865575ce0d575f98cc4cc021ac0d10be1564f038cd4d94b17fa4d1cbd3f44af57a0f#rd",
     "我用WorkBuddy腾讯文档：从资料整理到自动化办公，全覆盖", "WB", 8,
     "六步实操把腾讯文档接进工作流：授权→搜资料生成文档→出PPT目录→人机双写改稿→协同编辑→设定时任务自动更新周报，文档处理与人机双写组合完整可复制", "ai-r100-a"),
    # 长文档处理与报告生成
    ("https://mp.weixin.qq.com/s?__biz=MzAxNjMxODc2NQ==&mid=2456960014&idx=1&sn=ff5bbe847b55139c4b4d9c488e9de3be&chksm=8dd7465bd59dcfb9e4f7a8ada2513d2c88407cd4833afddb1abf9440083fa52efd0ba97828f4#rd",
     "WorkBuddy 办公实战⑬｜长文档撰写：报告/方案结构化生成", "WB", 9,
     "专攻长文档：大纲→分章撰写→引用资料标注来源→统稿统一口径四步法，以年度总结为例给出审批式写作完整提示词，附传统vs WorkBuddy周期对比", "ai-r100-a"),
    # 知识蒸馏 / 长内容转可调用技能
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODI3OTAwNA==&mid=2247484852&idx=1&sn=fe6f55917f7bbc8bb46a9c19ee67df69&chksm=c41ed7308764d8cf9f1e9b46ff9c0aeac6e6205330c10e7d27821d02cb13caadd526beb9f7f4#rd",
     "WorkBuddy仓颉.Skill，直接蒸馏飞书任意知识文档！", "SKILL", 9,
     "把飞书长文档蒸馏成可复用技能：五步流程含读全文留出处、触发条件/输入/步骤/边界写全、边界测试与新旧版本对照，每项方法要求注明原文章节，长文档处理高阶可复制", "ai-r100-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxMjA3NTkxNg==&mid=2247484490&idx=1&sn=fcb0c0c3b7ea0b20d08542202da5c3c3&chksm=f837fe99f21558b2a17b32066d1b2199152d671d49dc1602a1f63e41b5608a4dab88b5fe5d5c#rd",
     "WorkBuddy 书籍蒸馏功能 · 保姆级使用教程", "SKILL", 8,
     "讲透书籍蒸馏成Skill：仓颉安装、格式处理、增强提示词开关的关键差异、厚书分批喂、哪些书值得蒸与三个误区，把长内容沉淀为长期可调用工具链", "ai-r100-a"),
    # 会议纪要 / transcriptional 工作流
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzQ1MjUzNQ==&mid=2247484274&idx=1&sn=97751f75e33d422525a1acb955ad16a7&chksm=f2436fcbf0c4998121522c6a409b535887654508e1b6ec7f2d6cfde4a08b536d58ac00dc0b63#rd",
     "WorkBuddy 会议办公自动化：录音转文字、智能纪要与待办闭环", "WB", 10,
     "会议全链路：录音转文字与计费限制、三段式纪要与待办字段写法、腾讯会议Skill会前约会自动备议程、跨会议追问检索、会后分发跟进复盘，含合规边界与完整指令", "ai-r100-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNDUyOTQ5OQ==&mid=2247484746&idx=1&sn=7755e812bf3ffbf068cf6ba750595520&chksm=c091cd641265adaa7d6c9f9fc77b883815b723a673991fe2e9043f4b41784d16ac1e02cfc952#rd",
     "WorkBuddy整理会议纪要，从一份转写到待办分4步", "WB", 10,
     "用埋了弹性期限/反问/未指定责任人的示例实测纪要四步，先大纲再生成、挑会议纪要专家，逐条验收模糊被写死/责任人张冠李戴，附积分消耗与真实截图，深度实测稀缺", "ai-r100-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5MTcyNjMwNg==&mid=2471404165&idx=2&sn=a2968f635115d50e31225bee615b5ecf&chksm=8785d23a062da969d1f8701dcb7863dc573e5e307a25e31a68e2bd08044b35fc84d3596d08d4#rd",
     "WorkBuddy会议纪要教程：录音转文字自动提炼决议与待办", "WB", 9,
     "逐章对照官方文档：本地Whisper离线转写保隐私、腾讯会议取录制转写、讨论记录+决议追踪表+关键数据速览三段式、待办落任务列表闭环、验收清单与权限边界，可抄完整指令", "ai-r100-a"),
    # 定时任务 + 长期记忆 + 工作台高阶组合
    ("https://mp.weixin.qq.com/s?__biz=MzcwODMzODU2NA==&mid=2247485847&idx=1&sn=0ba2801a56550482dd225fc2cbb728ec&chksm=f4df109a95741e4365925e4f1d1ce2820f601d2f25092228ab7f1d266be61d5e636049c5b42f#rd",
     "WorkBuddy-个人效率工作台-手把手教程", "WB", 9,
     "从地基/记忆/能力/自动/沉淀五层搭工作台：主动教它记住6类偏好并月度体检、连接器与技能按需装、专家做周报、定时任务是心脏，会议纪要自动落资料库，高阶组合玩法", "ai-r100-a"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
