# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 一人公司 / 独立开发者真实落地
    ("https://mp.weixin.qq.com/s?__biz=MzAxNDE0MTM2NA==&mid=2654258665&idx=1&sn=4daf946598d70cadf46f7008b0349c64",
     "一个独立开发者的欧洲 AI SaaS 上线前合规实践", "CASE", 9,
     "独立开发者亲历AI SaaS出海欧洲的七项合规整改：GDPR数据最小化、BYOK密钥从24小时缩至15分钟、账户删除人工流程、模型供应商DPA/SCC、MoR代税，逐项给出代码级动作与未竟事项，稀缺可复制", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyMzgxNjE3NQ==&mid=2247487415&idx=1&sn=c052074308ce4c46cd6461ffd2fe06c4",
     "一个人活成一支团队：我的 AI 超级个体与一人公司(OPC)实战复盘", "CASE", 10,
     "三层能力架构+四场景端到端交付复盘：七天培训营、周末交付企业软件、短视频矩阵SOP固化为Skill、Obsidian录音卡第二大脑与AI任务看板审批流，附模型选型成本与新手建议，落地细节密集", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MjA3MjMwNw==&mid=2247483692&idx=1&sn=90c9f83b878bb5ff82cdb5e540300e2d",
     "一个人一个AI：一个月使用WorkBuddy的实践复盘", "CASE", 9,
     "真实月度复盘：9版迭代深度文章、周→月→年自动化任务串联、AI介入三信号(高频/耗时/有标准)、产出验证三动作、按风险分级授权，踩坑写入AI记忆形成私人操作手册，方法论凝练", "ai-r101-e"),
    # 个人 AI 工作流搭建
    ("https://mp.weixin.qq.com/s?__biz=MzAxNDMyNjQwNw==&mid=2247484431&idx=1&sn=d1b12b939beb568612b3037e03b63832",
     "如何用AI重构工作流：一个产品营销人一年实战复盘", "THINK", 10,
     "从工作卡点而非AI能力出发，沉淀二十多个工作流：三层递进(接手重复劳动/参与思考/搭建系统)、角色对冲与反方压测、五级固化路径(Prompt→技能→知识库→自动化→智能体)，一线实战可复用", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTA4MDEwNQ==&mid=2247485803&idx=1&sn=c0486e7b6bc5af12026b75771fac4f71",
     "Claude团队独家分享：AI干活效率提升指南(附提示词)", "THINK", 10,
     "译介Anthropic工程经理四维框架：速度(资料给齐/同类批量/沉淀Skill)、高度(交代最终目标)、深度(专业动作与验证)、广度(名词换动词跨领域借解)，每维附可直接复制的提示词，体系化且可操作", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMDQ1ODQ0NQ==&mid=2247483792&idx=1&sn=a8b2200cf709eb94b7f2e74bfc3df3c5",
     "使用 WorkBuddy 4步搭出自动干活的个人 AI 工作台", "SKILL", 8,
     "四步黄金搭建法：6目录+工作说明书+3开关打地基、真实资料洗成表再定150字需求、借皮换骨绑数据发布到手机、单任务跑通再接微信远程与定时；附岗位抄作业清单；文末回复关键词领模板轻微导流故扣分", "ai-r101-e"),
    # 知识管理 / 第二大脑 / AI 辅助学习
    ("https://mp.weixin.qq.com/s?__biz=MzA3MjM3MDIxMg==&mid=2448302165&idx=1&sn=858c280f8254a8abd5ba183afeb9f5cd",
     "分享一个让AI成为第二大脑、又省Token的知识管理法", "OTHER", 9,
     "把个人资料拆成项目/参考/资源/待定四文件夹，让AI按目录精准调用而非全盘扫描，既促成知识连接产生洞见又省Token，亲测桌面清爽、知识资产可复用，方法极简可当天照做", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzI3NzE5NQ==&mid=2247484669&idx=1&sn=81e3de3f2ed466548d57fbfe1532c126",
     "读书读完就忘怎么办？费曼学习法加AI辅助，记住率90%", "SKILL", 9,
     "四步读书法全给提示词：三问预读、AI辅助精读纠偏、固定格式知识卡片(概念/解释/例子/反例)、AI扮读者十问模拟输出，附时间成本与1个月回忆率自测数据，工具无关可直接执行", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzUxMDE4Mw==&mid=2247483748&idx=1&sn=1d0c184dbc2fb6d594da5aaa4a32d334",
     "AI提示词(Prompt)怎么写？12个实用模板提升工作效率", "THINK", 8,
     "整理12个思考型Prompt：苏格拉底提问、双层解释、反向拆解、横纵分析、事实核查、专家会诊、第一性原理、双向钢人论证、七天最小实验等，覆盖提问/学习/分析/决策/自我认知，逐条给适用场景", "ai-r101-e"),
    # AI 写作与表达技巧
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NzYwNjcwNA==&mid=2247499106&idx=1&sn=36c08c31863e60a2a1e94972b2c29780",
     "用AI写公众号，分享6套实用提示词，从选题到润色都能用", "SKILL", 9,
     "把公众号写作拆成选题/定体裁/列大纲/想标题/润色/去AI味六环节，每环给完整提示词；去AI味明确禁用『不是…而是…』套路词并要求人工三改，强调人定主题再让AI补改，实操性强", "ai-r101-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NzAwNzI3NQ==&mid=2247484395&idx=1&sn=4cbd82ffca3c3c196ba5ae5cfa03448e",
     "别让AI只会写文章：搭建一套真正可用的公众号内容生产流水线", "SKILL", 8,
     "七阶段内容流水线(选题→分析→研究→写作→视觉→人工审核→复盘)逐段给提示词与防瞎编红线，强调先研究后写、未验证信息标注、区分实测与理论；AI生成图仅作示意不冒充截图，规范意识强", "ai-r101-e"),
    # 效率系统 / 时间管理
    ("https://mp.weixin.qq.com/s?__biz=MzU1NTIxOTIxNA==&mid=2247500663&idx=2&sn=b7fb3bb6eb055bf900462b13682c1aec",
     "AI日程管理：个人效率升级 07.13 个人AI进阶", "OTHER", 8,
     "把日程表从待办清单改造成价值保护系统：AI时间审计找黑洞、能量块匹配高价值任务、任务前15分钟备上下文+结束5分钟记录的执行护航，三步各附Prompt与工具分层；文末送工具包轻微导流故扣分", "ai-r101-e"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
