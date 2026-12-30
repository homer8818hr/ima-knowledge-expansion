# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # Agent / Skill / MCP 应用层科普
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjI2Mjc5Mg==&mid=2247484260&idx=1&sn=a6f56a6c7a2f6fd9f23ba63ec6c4d2ff",
     "Agent、Skill、MCP 通俗详解：零基础也能一次看懂", "SKILL", 10,
     "用公司新员工比喻讲清三者分工：Agent=决策+工具+循环的运行系统、Skill=渐进式披露的可复用说明书、MCP=M×N降为M+N的开放连接协议；附2026-07-28版无状态化新规范、提示注入安全提醒、学习路线与6道自检题", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNjQ3Njg5NQ==&mid=2247556052&idx=1&sn=1e5057ae58dee82b3ca71c4a5462bc3d",
     "AI Agent、MCP、Skills、Harness 到底是什么？一篇文章讲明白", "THINK", 8,
     "以高校学情分析智能体为贯穿案例，拆解Agent任务规划、Skills封装专业方法、MCP三原语标准化连接、Harness负责上下文/权限/异常与结果验证四层协同，点明MCP不等于权限自动授予，适合团队概念对齐", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NTI0NDE1Mg==&mid=2247493561&idx=1&sn=d86be8df281193d8a2442ff617d4c538",
     "一文搞懂腾讯 ADP、MCP、Agent", "OTHER", 8,
     "借合同解析回填OA场景分层讲清ADP平台、MCP协议与MCP网关、Agent决策核心、Skill原子工具的关系，纠正『MCP封装业务逻辑』『需多个网关』等4个高频误区并给出企业落地五步，属应用层架构科普", "ai-r111-d"),
    # 模型评测与选型
    ("https://mp.weixin.qq.com/s?__biz=MzU1NTUxNDQ4MQ==&mid=2247546722&idx=1&sn=a755bb0df10fad62c520bd7bdabd0cff",
     "10 款国产主流大模型横评：各自擅长什么、短板在哪、什么场景选谁", "THINK", 9,
     "先定开放程度、上下文、核心强项、短板边界、落地条件五维，再逐款拆豆包/Qwen/DeepSeek/文心/GLM/星火/Kimi/MiniMax/混元/盘古，给出按场景选型对照清单与只看榜单、开源等同可商用等6个误区", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NDAxMDA4Mw==&mid=2247484325&idx=1&sn=8fbfedb705f146f1e78e3f4210d80726",
     "化学与生物科研的本地大模型选型：配置、排名与坑", "OTHER", 9,
     "提出排名按方面看而非总分，给出2026-12八方面定性梯队与榜单对照；按Mac内存/NVIDIA显存分档推荐本地模型，讲清科研四件事与序列结构专用模型分工，附引用幻觉、量化伤推理等6条避坑提醒", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5NDkwOTcyNQ==&mid=2247488663&idx=1&sn=04b3c77826cf4f2578ab2238ba31d4b4",
     "AI 大模型与智能体完全横评：选型对比，一篇读懂", "THINK", 8,
     "区分大模型与Agent工作台定位，横评GPT/Claude/Gemini/DeepSeek/Kimi/豆包及WorkBuddy的能力边界与官方资费，按低成本试用、通用办公、开发、长文档、多模态、私有化给场景选型建议并提示POC与人工复核", "ai-r111-d"),
    # OpenAI ChatGPT 新能力实测
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTA4MDEwNQ==&mid=2247486258&idx=1&sn=49be6bbada36139d63cfd1886c6bec1a",
     "OpenAI 又搞新花样？实测 ChatGPT Plus 新功能 Dots 到底有什么用！", "OAI", 9,
     "Plus档个人智能体Dots实测：自带云端Debian沙盒与浏览器、Activity View活动视图、权限规则面板和代支付控制，对比Grok Bot单一大管家vs多Bot小分队；跑定时热点早报并披露博士实习生综合征、工具失忆、额度消耗三短板", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNTA4NTM3Mg==&mid=2652020167&idx=1&sn=b26d40db19efa477ad6f9b75782e5046",
     "用嘴就能操控电脑！响应最高快 26 倍，ChatGPT Skydive 首发实测", "OAI", 9,
     "Skydive实时视频流+语音操控桌面首发实测：玩钢琴块15秒三星、Canva复刻Logo从18分钟缩到2分55秒、飞书找同事聊天；两阶段风险检测与夺回控制权，说明仅Pro 100美元起/macOS 26且额度消耗快、结果导向仍逊于旗舰", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3OTg3NTEzNA==&mid=2247488765&idx=1&sn=bda7c5d82df4048e176e8011624245da",
     "实测 GPT-6.3 Astra，ChatGPT 终于又会说人话了！", "OAI", 9,
     "从写作沟通、视频理解与剪辑三场景深度实测GPT-6.3 Astra：对比6.2表达明显丝滑、能听语气并结合画面找纪录片素材、粗剪视频一次加动效，并借『AI游牧民族』反思应按任务判断工具而非追新订阅", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxOTU4NzEyOQ==&mid=2247526059&idx=1&sn=93ba262fddbc199d27de95ab8fd8918e",
     "实测 GPT-6 新功能，ChatGPT 正在变成软件的超级入口", "OAI", 9,
     "围绕Intelligent UI做7个跨领域实测：剧本杀侦探、皇帝模拟、家居方案对比、16步鼓机、咖啡店盈亏模拟器、AI选题评分台，提炼『按需生成界面』趋势并点出难替代专业软件、数据保存与长期稳定性待解", "ai-r111-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMzQ3NzgxMw==&mid=2247486237&idx=1&sn=4e4bb0d1c9909587533fb9974e25baad",
     "GPT-6.3 发布后，我实测了 ChatGPT 的 10 种玩法，从长沙雪景到课程讲解，太激动了！", "OAI", 8,
     "雅思教师以真实教学与创作场景实测10种玩法：弧形照片墙、橘子摘取小游戏、照片转3D漫游、长难句网站、英文点单交互页、数字人与短视频、自制skill批阅87篇作文、听力地图题游戏与考点讲解视频", "ai-r111-d"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
