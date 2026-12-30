# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 深度方法论：上下文工程 / 技能固化 / 评测体系
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTgzNTgyOQ==&mid=2247490543&idx=1&sn=1fddf50128112da37e72e7457a47700c",
     "如何把脑子里的经验写成永不过期的文件资产？AI Agent实战与上下文工程深度分析", "SKILL", 10,
     "万字拆解七步智能体文件工作流：任务简报先问五个问题、纯文本记忆分层、一页纸Skill触发条件与description只写when/not写法、20案例Pass/Fail是非题评测+做梦校验日志，附Anthropic实证数据与三阶段落地路线，Skill设计与上下文工程方法论极稀缺", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5NTE5ODUzMA==&mid=2247513665&idx=1&sn=6b8aa82ae9fc2d90429189fca62ec813",
     "上下文工程：深度智能体如何「记住」而不把所有内容都堆进上下文", "SKILL", 9,
     "LangChain官方博客详解Deep Agents五种中间件：卸载、摘要、技能渐进式披露、子智能体隔离、长期记忆持久化，逐条给出token阈值与可恢复设计，含竞品分析智能体完整落地样例与切换模型保留记忆代码，上下文工程一线技术拆解", "ai-r99-c"),
    # 提示词工程深度方法论
    ("https://mp.weixin.qq.com/s?__biz=MzAxMzUyODA3Nw==&mid=2647886439&idx=1&sn=ccb4dbd81aabdb0e7732e8afc9b37430",
     "一文搞懂Prompt Engineering：提示词工程到底怎么做", "SKILL", 9,
     "上千条Prompt实战沉淀，七部分讲透原理/心法/六要素框架/5个翻倍技巧/Java工程化/避坑/可抄模板，含单例代码六要素正反例、结构化JSON输出与Spring AI落地、Prompt进Git走Code Review，深度工程方法论", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjQ1NzkzNA==&mid=2247484184&idx=1&sn=fedf8dacb045e158a7d11780f536685f",
     "Prompt Engineering 提示词工程的底层逻辑", "SKILL", 8,
     "用CRISPE模型六要素（上下文/角色/指令/风格/受众/示例）系统讲透提示词，每项配糟糕与优秀Prompt对照，附思维链与自我修正进阶技巧及一个完整融合示例，框架清晰可直接套用", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5OTAzMjAxOQ==&mid=2247483697&idx=1&sn=1af34d1aaafcd00ffc2ed2e7ce84826a",
     "会说话，才能用好AI：提示词入门，四个模板直接抄", "SKILL", 9,
     "以点菜单比喻讲清万能四件套（背景+任务+要求+示例），给出写/读/想/改四个可复制模板覆盖日常九成场景，附先问三个问题、一次只改一个维度、给角色和反例三个翻倍动作，保姆级可抄作业", "ai-r99-c"),
    # Agent 架构 / Skill 设计方法论
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODUyODYxNg==&mid=2247483856&idx=1&sn=b000f3d9762f57fd04876eadc4a8ba6b",
     "工程师的AI中枢，上下文、Skill、MCP各管什么", "SKILL", 9,
     "把Agent中枢拆成上下文/记忆/Skill/MCP/网关/多智能体六部件，用岩土工程真实场景讲清资料分三层、经验写成册子按需翻、工具按风险分级接入、账按整件事算，含Skill触发条件设计与人机签字的落地边界", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjM3OTE0Ng==&mid=2247484970&idx=1&sn=1d8c018212e25d3544094414409e141f",
     "用WorkBuddy搭建电商自动化工作流：从选品、竞品分析到经营复盘", "SKILL", 9,
     "完整工作流方法论：场景识别→流程拆解→Skill封装→自动化执行，给出店铺经营分析Skill的输入变量/固定规则/输出结构设计与任务指令说清目标/列明输入/写明规则/规定输出/设置验收五要素，附L1-L5进阶路线", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjUxMzU5NA==&mid=2247483964&idx=1&sn=d4a99a94994401dd863ace5c3954bcae",
     "我终于整理好了！WorkBuddy的36组宝藏Skill【附安装教程与实操提示词】", "SKILL", 8,
     "筛选36组高频办公Skill并给出选择思路，含Find Skills自动找技能、Office四件套、BrowserSkill、PPT Skill等安装调用五步流程，每组配可直接复制的提示词模板，Skill选型与实操结合", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjcxNDA4OA==&mid=2651904607&idx=2&sn=1b8fc7b4c692f15671ce7accf694654b",
     "AI视频生成自动剪辑保姆级教程（附完整提示词）", "SKILL", 8,
     "把AI做视频拆成分镜/素材/剪辑/精修四段式工作流，每段附可直接复制的完整提示词与规格/画面/节奏/红线约束写法，含点选与框选批注精修技巧，方法论可迁移到报告解读、产品介绍等多场景", "ai-r99-c"),
    # 真实落地案例（保姆级工作流）
    ("https://mp.weixin.qq.com/s?__biz=MzI0MDY3ODc5Mw==&mid=2247484945&idx=1&sn=8bedae1bef637b4f3468f0f47d64f3c5",
     "AI搭子Agent：每月自动整理发票，搭建票据自动化工作流", "CASE", 8,
     "以发票报销为例的保姆级工作流：邮箱MCP连接三个踩坑、可直接复制的六段式定时指令、先跑通再定时的验证清单与行程单匹配/截图插入/去重核对细节，真实落地可抄作业；文末有活动报名导流已扣分", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MTUwMjk5OA==&mid=2247484447&idx=1&sn=26bf74ba961a28e1da828e6603927f7f",
     "别再熬夜备课了！我用WorkBuddy+ima搭建了AI自动备课工作流", "CASE", 8,
     "真实教师场景落地：ima建教学资源库→提炼名师风格五词框架→按模板写教学设计→一键归档→计划任务自动执行，含可直接复制的备课指令与换风格/换教材/补细节调整法，工作流清晰可复用", "ai-r99-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDQwMjQ3Nw==&mid=2247484882&idx=1&sn=d031ffe289cb6d3b599c7593811c4849",
     "我用WorkBuddy+AutoCAD，从零搭建了一套AI自动化绘图工作流", "CASE", 8,
     "从软件安装、目录结构、Skills安装、MCP连接到AutoLISP脚本全链路亲测，含项目文件夹规范、三种连接方案递进与自然语言驱动拆解任务生成绘图脚本，真实从零落地的过程与调试经验", "ai-r99-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
