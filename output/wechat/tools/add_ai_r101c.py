# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # Skill 封装与模块化设计 / 复用
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTg2NTE5Nw==&mid=2247489840&idx=1&sn=1c1bfdec9cafc5100b18b0e98aa2f622&chksm=f14a256030bcb82bd66ab11ededcfbfae458881fdc7975a41ed40310d5436f49dc50cf5a54ce#rd",
     "WorkBuddy 自定义技能包：把你重复两次以上的活封成专属 Skill，从零创建到传上技能商店", "SKILL", 9,
     "以重复≥2次的任务筛选为起点，讲清填空式零代码创建与SDK上架两段路径，含SKILL.md+config.yaml结构、skills add/list/scan/publish命令及描述过宽致误触发的踩坑与自检清单，封装到分享闭环完整", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzQ1NzA1OQ==&mid=2247484656&idx=1&sn=19a1eb7bb7b8d603551fe9880818f438&chksm=f5b01e64298d7717aec1c04056b2573577f0dee5b6c94ee920a8f990ba58872625adca6fe2ca#rd",
     "教你用 WorkBuddy 仅需3步，把一本书变成可复用的Skill（附提示词）", "SKILL", 8,
     "以知识地图→7要素流程封装→创建测试三步，讲清触发条件/输入/执行/输出/边界的模块化设计与references目录用法，附两段可直接复制的提示词及正常/异常/边界三重测试，复用方法论扎实", "ai-r101-c"),
    # Skill 市场 / 生态 / 变现
    ("https://mp.weixin.qq.com/s?__biz=MjM5OTEwMTI2MQ==&mid=2660291208&idx=1&sn=7efe4e3565b7fca5a39f7053b2bc53a1&chksm=bc4bfae10c474bea93d1ade841dfb9ef3c0e27081b9643f2eb2dfba3dfd7f2032506de4711bc#rd",
     "AI攻略｜WorkBuddy上可以卖技能了，头部AI开发者实现月入3000美元的技能变现", "SKILL", 9,
     "拆解技能/专家付费变现机制：买断与订阅两种定价、实名签约+微信提现三步上架、内测1%服务费，并对照GPT Store/ClawHub收入分布指出可封装的专业判断才是壁垒，市场生态分析冷静有数据", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjc0ODYyNw==&mid=2247484265&idx=1&sn=bb17156461480038e0d8ec7f0a95c978&chksm=f1cd701fe26c9cfcdf996e4c8e34cc0f90b69d82ae3683a5a919fbb3a125a5aa3b1193bcf7da#rd",
     "55个行业场景，20万项技能：WorkBuddy 悄悄长成了一个“应用商店”", "SKILL", 8,
     "以55场景/30领域/日活千万数据勾勒技能生态，列举律师26年经验炼成技能、药师7000条知识服务5000药店等复用案例，并点出覆盖≠用好、专业需人工复核、数据安全三边界，生态视角完整", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxMjE3MzIyOA==&mid=2247486509&idx=1&sn=b2037af3f18dc8cc7320f3e4a36a6478&chksm=f8f771ebc6a12391196486c95910447d082505a33588f118f984168accbb0cbd0a79a60dbb90#rd",
     "WorkBuddy 必装12个 Skill 详解：从安装到实战，一篇讲透", "SKILL", 7,
     "逐个讲清find-skills/skill-creator/self-improving-agent/skill-scanner等12个技能的用途、安装方式、场景与避坑，附安装速查表与先审计后安装的安全底线，覆盖技能创作与体检的工具链", "ai-r101-c"),
    # MCP 协议实操 / 接入自定义工具与服务
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MTM3MjMxNQ==&mid=2247485944&idx=1&sn=8d51fb8dcbfe1e7da70350c51d7338b9&chksm=c3b0151d2e878bd18a1c60de5522684a0ac73fe70a1abf2dd0dbc602ba11494a1da92f981587#rd",
     "手把手教你给AI“开挂”：Workbuddy自定义MCP工具配置全攻略", "SKILL", 9,
     "从Python/Node环境准备讲到百度地图、Excel现成MCP配置，再用FastMCP写@tool的server.py并配mcpServers的command/args/cwd，讲透stdio下JSON-RPC调用与mcp.run机制，自定义工具开发实操极完整", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNDE3Mzg5Nw==&mid=2247525567&idx=1&sn=c0c2dec1adeee2fbccd60963935bb2a3&chksm=c17c27e8f731c4ac725c4c5957477df7cb7e3d94bff48e38231bd15060f9aa0676c4d8c72249#rd",
     "WorkBuddy MCP 怎么配置？接入自定义工具与数据源的方法", "OTHER", 8,
     "按协议是什么、mcp.json写在哪、浏览器/数据库/内部API三类接入、连不上按启动-配置-授权三层排查、第三方服务守来源权限凭据三条准入线展开，配置可复用与最小权限讲得清楚（文末厂商导流扣分）", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0OTg1MDQzOA==&mid=2247486940&idx=1&sn=5b69b39a5dc4462b518ae258effcbc77&chksm=fa1742be8955ce79ba493d7b89c71d7b666dc12bd9faeaf4cae2e346dbc8da8a42400ca3799c#rd",
     "连接器与 MCP 入门：让 AI 连上外部服务·普通人学会使用 WorkBuddy 第15课", "OTHER", 8,
     "讲清MCP(HTTP/SSE/stdio)与CLI两种接入方案、市场安装与自定义mcp.json两条路径、安装≠连接需主动授权、deny>ask>allow权限规则及mcp__服务器__工具命名格式，并以官方资料核验、平台差异标注严谨", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NDMzMjg3Ng==&mid=2247484591&idx=1&sn=fff53fa21a0cca77cd6b41e3bdbcd424&chksm=e858012fe7da76908edc09b1c9eedadf99c01c336727272c53d38833b8f37a1a1e2aaafb692e#rd",
     "一句话生成整套电商素材：WorkBuddy + PixPix MCP 保姆级接入教程", "CASE", 8,
     "以SSE远程MCP为例给出懒人一键配置与手动写transport/url两种接入、OAuth授权用系统默认浏览器的坑、信任开关与重启步骤，并演示一句话拆解写文案→批量出图→生成视频的完整工具调用链路", "ai-r101-c"),
    # Agent 工作流高级编排：条件分支 / 循环 / 子流程 / 状态机
    ("https://mp.weixin.qq.com/s?__biz=MzA4ODU3NTE2Mw==&mid=2247483944&idx=1&sn=c1a0118b7fd809fc54ce52a68be64180&chksm=911d09935d45fe3634c7be76551a8f2e3d19e94067e04daefb7d5234c9a05348ad9d4c5bb267#rd",
     "Agent学习系列 第4课：Agent 状态机与工作流编排", "THINK", 9,
     "围绕可控性讲透五字段状态结构、DAG杜绝循环依赖、LangGraph的Node/Edge/Conditional Edge/State Reducer，并以调用指纹+执行轨迹+阶段退出条件防死循环、Checkpoint从断点续跑，含Research Agent实战", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1NDk0Mzk3Mw==&mid=2247484821&idx=1&sn=23167ac5fb1c2787e46f59ee17bff643&chksm=fa6dfb757dd41e6e7fa8400df39409eef94e62ac6a0af2287d5bbe2c3776441091384accdf0d#rd",
     "Agent 工作流编排：DAG、状态机与图结构实践", "THINK", 9,
     "系统对比DAG/状态机/图结构三种抽象，逐项讲顺序、并行汇聚、条件分支、循环迭代四类控制流，并覆盖定义与运行实例、状态数据流、Event History恢复、暂停人工介入、重试超时与可观测性，工程深度突出", "ai-r101-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2OTYwNDQzOA==&mid=2247484048&idx=1&sn=d52f81f9e12f19e9ec1b632fb021f51e&chksm=eb714647bfadb208e059bd623d546069f067180f9fb0e2a25cecd9d2301ed0a2c08e8020ec56#rd",
     "Agent智能体开发系列03｜工作流编排", "THINK", 9,
     "以代码负责控制流、模型负责业务流为主线，拆解线性流水线、条件分支、并行扇出扇入、循环迭代四种模式的适用场景与兜底，并给Workflow+Agent混合架构的分层设计、统一Schema、异常分支与人工节点预埋", "ai-r101-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
