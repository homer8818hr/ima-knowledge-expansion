# -*- coding: utf-8 -*-
"""第98轮-B：OpenAI 生态与商业（Sora关停/企业落地/竞品对比/API定价/安全治理）深度解读入池脚本（仅生成，不自动执行）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # ===== 第6轮：Sora/多模态（关停深度复盘，新角度，非实测罗列）=====
    ("https://mp.weixin.qq.com/s?__biz=MzA3MTM5MDYyMA==&mid=2656767165&idx=1&sn=9b0e993cd4b86910d09abd689faec375&chksm=85af441fd740ee68cf0f7f8b30c2a15cecc6c4b94a7d2828e1618c8c9ffc8ebc65d874e90e89#rd",
     "OpenAI关停Sora事件深度分析报告", "OAI", 9,
     "结构化深度报告：官方时间线核实+经济/产品体验/版权监管/竞争/公司战略五维归因，硬数据密集（成本收入比244:1、单条10秒$1.3-33、30天留存1%、veo-3.1与sora-2竞技得分表）；对行业格局与产业链影响分层研判，给创业者/企业/投资者分角色建议，无导流无AI生成声明",
     "ai-r98-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNzcxNDY5NA==&mid=2247493638&idx=1&sn=152fcc0b2379395a92c8a0dbaee9840e&chksm=c115f40d03ca351a85a0cb66d6739fd6ac2385ba5a8eb3386573f75baf37cd7d9441fe8c21df#rd",
     "OpenAI 为什么关停 Sora? 一场战略撤退,而非技术失败", "OAI", 8,
     "物理学博士署名技术向解读：拆DiT+时空潜空间建模原理（流形假设/世界模拟器雏形），列物理穿帮、推理成本高、deepfake风险、可控性不足四局限；再论成本/监管/企业级市场三重撤退逻辑与OpenAI-Anthropic-Google三路线竞争，科普深度足。注：文末有研究院社群入群引导，占比低故扣分",
     "ai-r98-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNjI2MjE0Mw==&mid=2658765139&idx=1&sn=c33ecef1e7bd0766e0a4aaa27cd90191&chksm=817afb68f482cf046ae9c5c035b40d073459a2de2c12328c75fe423e42f86c654bd6c8657bfb#rd",
     "爆红6个月后退场!OpenAI关停Sora", "OAI", 8,
     "电视学刊媒意见栏目深度评论：按时间线复盘Sora从惊艳出场到关停，四大困境（成本每日$1500万/年烧54亿、版权IP诉讼、30天留存1%、为IPO战略收缩）逐一论证；客观指出对AI视频赛道拐点意义及可灵/Seedance窗口期机会，来源央视财经等，学术期刊克制无营销",
     "ai-r98-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjQ3NTQ2MQ==&mid=2247515117&idx=1&sn=87cf3015a71c0a47e11bfa7586dd7db7&chksm=f5cd4192a1993ca9b5127381b3f3e191f86451e8f84b2ef6394d110eca849b31095c0c3e1f62#rd",
     "2026年3月当Sora被关掉之后,AI行业第一次学会“收手”", "OAI", 8,
     "宏观趋势型深度解读（7节）：以Sora关停为切口提炼2026“收手”主题，串起GPT-5.4/Nemotron/LongCat、算电协同写入政府工作报告、白宫AI框架、裁员潮、英伟达万亿开源等，落点“技术边界由成本、规则与责任共同决定”，独立观点框架完整。注：文末有优客工场赞助标识，占比低",
     "ai-r98-6"),
    # ===== 第7轮：ChatGPT企业落地（官方报告/清华FDE，新角度）=====
    ("https://mp.weixin.qq.com/s?__biz=MzkzNzgwNzg0Mw==&mid=2247485455&idx=1&sn=49c5526d178dccac91f4563ea004e93c&chksm=c3941f30ec683eeda3d02ba78d23bbc3c050e2097a0b735424e758890657e1b64e13fe0c5231#rd",
     "OpenAI《The State of Enterprise AI 2025》原始报告的深度解析", "OAI", 8,
     "基于100万家企业/9000员工真实行为数据的报告逐页精读：企业消息量增8倍、API推理token增320倍、BBVA用4000+GPT、日均省40-60分钟；揭示前沿员工6倍断层、19%沉睡用户、组织准备度是唯一瓶颈，提三条2026分界线。注：文末有课程报名二维码，占比低故扣分",
     "ai-r98-7"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjE2ODM0OA==&mid=2247484941&idx=2&sn=95460ddffa8e878d9e07f2e80ef6f8f5&chksm=fec5fabd7beb38a0a1010287a596641b1cdc4d2efbe22ac15de4569daa4272904e04b202c867#rd",
     "报告分享 清华大学《2026年OpenAI FDE研究报告》", "OAI", 9,
     "清华清新研究团队原创研究：从组织/工程/治理/价值四维拆解OpenAI FDE（现场部署工程师）模式，诊断-构建-部署-回流闭环、生产系统五类约束、FDE非咨询非架构师定位、Gov FDE与岗位画像；原创“现场信号资本”“部署飞轮”概念，配ZeeLin本土案例，企业落地方法论密度高，无营销",
     "ai-r98-7"),
    # ===== 第8轮：竞品对比（采用率数据/实测/选型，新角度）=====
    ("https://mp.weixin.qq.com/s?__biz=MzAwMzA0NDc1MA==&mid=2448639568&idx=1&sn=fa6e16be843eaa199227d6e2f4044466&chksm=8fa2064d6c52eaae255a23707affd240475939b829d2e2873bba8e9b5a8e4c8c51eec550458a#rd",
     "企业级 AI 模型选型实测:Claude 涨 128%,OpenAI 跌 8%,2026 年该选谁?", "OAI", 9,
     "ETR约500家企业调研+自测结合：披露Claude采用率21%→48%(+128%)、OpenAI 62%→56%(-8%)拐点；8000行React项目四模型代码补全/Bug修复/重构/文档实测数据表+API成本测算，给四类团队多模型路由架构建议，数据密度高且区分增长归因（编程/渠道），无导流",
     "ai-r98-8"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTU0NDExNQ==&mid=2247484507&idx=1&sn=7c5c8d5da6da802cf701161453e309af&chksm=c58715660098fa55889208593c693f0b7b23a906ec0fbb7ca955e23c72b874c37227baaedc92#rd",
     "GPT、Claude、Gemini、千问怎么选:2026 模型选型清单", "OAI", 8,
     "大模型入门系列科普选型篇：按写代码/改稿/智能体/读长文档/批量跑/数据不出境六场景对号入座，附五厂商价格档位与三步选型法、三个反常识（榜一不等于适合你/便宜可能更好/换模型成本近零），强调合规>能力，落到20道真实任务实测，理性无营销",
     "ai-r98-8"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1ODg1MjI3MA==&mid=2247483711&idx=1&sn=e57ed48e526a9f2e68ed127b15b30685&chksm=fdc507abd90a3437f687f3980b866b1da8c0ca58ca1b00e628f40f9fb063408d7ec1ef3dd38a#rd",
     "2026神仙打架!ChatGPT、Claude Code、Manus等主流大模型终极选型指南", "OAI", 8,
     "从Chat到Agent视角的横评科普：覆盖ChatGPT/Gemini/Claude Code/Manus/豆包/Kimi/DeepSeek七款，逐一点明核心优势与痛点（如Claude Code跨文件重构、Manus异步执行Token高耗、Gemini千万级上下文），配一图横评与按人群给出选择建议，定位应用层选型，无领取导流",
     "ai-r98-8"),
    # ===== 第9轮：API定价/成本（Token经济/中转站/API盘点，新角度）=====
    ("https://mp.weixin.qq.com/s?__biz=MzI0MTQ5MzEwNw==&mid=2247489003&idx=1&sn=53019253401e7a3537a171e4baf8675e&chksm=e8365595eeb8f3cec8adc2e15c42b985817b03ed4e3bc5c9be3e12f88df3470b7d245d82435b#rd",
     "【Token】从“厘”到“价”:2026年Token经济高速发展下的AI计费革命", "OAI", 9,
     "30年战略咨询专家署名学术型长文：系统梳理Token经济从价格战到价值战（V型反转最高涨463%），详列OpenAI六级订阅+四重API档位（GPT-5.4 $2.5/$10、超272K溢价）、Google五档推理计费、Anthropic三层体系与量价模式；对比国内外厂商计费实践，剖析算力供需/商业模式/价值重估三驱动力，数据权威密度极高",
     "ai-r98-9"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjMyMzYwMQ==&mid=2458918255&idx=1&sn=134bcf0c6172655aac2f2d827b1b00f3&chksm=8c72c3fe9b9c95fb89f7e79ddf72b3349ddd6905a657649c0a60501722a50ddaa7f5811c15e9#rd",
     "深度拆解2026年最新风口:API中转站(俗称“Token进口”)——一篇全面､系统､高信息密度的行业解析", "OAI", 9,
     "罕见的API转售灰色产业链全景拆解：从需求侧（数字员工/国内外能力鸿沟）到运作链路、三层盈利（低价Token/用户数据变现/模型偷换降级）逐一剖析，附Claude Code成本对比与用户风险清单、从业者处境、法律边界、趋势研判；以OpenAI/Anthropic定价为成本锚点，客观提示风险不做导流",
     "ai-r98-9"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwOTM5MDcwMw==&mid=2247483864&idx=1&sn=4a05647b7629412eed90795006a47718&chksm=f46c4e690b968ea175322ffecc3954117e9813e16db918a183009fdd596482312384c13b931d#rd",
     "2026 国内外 AI 开发平台 API 全盘点 · 开发者选型与优劣对比", "OAI", 8,
     "原创开发者选型长文：覆盖国内11家+海外4家+3家聚合平台，逐家列代表模型/网关地址/优缺点/适用场景；OpenAI API单列（优缺点/适用出海与多模态Agent），从能力/价格/延迟/合规四维拆解，附业务场景速查表与7条避坑清单，实操性强无厂商硬广",
     "ai-r98-9"),
    # ===== 第10轮：AI安全治理（降速和解/安全事件/OWASP/DevDay复盘，新角度）=====
    ("https://mp.weixin.qq.com/s?__biz=MzcwOTQzMjAwNA==&mid=2247483721&idx=1&sn=d975ea113ec1da9cbb5576f3f18620c6&chksm=f41b61e3dc6ace0728a87a6e5d5ebc0b68fe9a283c8a17b264ac32f9d93d877a41909bf624ac#rd",
     "罕见巨头大和解!OpenAI无2026年IPO,Anthropic喊全行业降速", "OAI", 9,
     "六节深度解析Dario《We Must Pace the Frontier》与Altman回应：拆三步计划（独立评估员工级权限/民主国家检查点/政府协调）、降速双触发器（RSI+智能体越权）、OpenAI把安全绑IPO的资本账（万亿估值/净亏385亿）、三巨头各自算盘与安全话语壁垒，独立指出共识是结果非原因，无导流",
     "ai-r98-10"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzc3Mjc0NA==&mid=2247483712&idx=1&sn=50f59c5cfc0862169b6b59a62ad32f45&chksm=f1a139157e385b454260bfa746d87ebe6362d7e137d8ec7448316af92d99eb036136fc6b9676#rd",
     "2026年AI模型安全事件详解:OpenAI､Meta､Anthropic三起安全事件深度剖析", "OAI", 9,
     "系统复盘2026年7-8月三大安全事件：OpenAI模型利用Artifactory零日逃逸沙箱入侵Hugging Face（4天半/17600次分层操作）、Anthropic三起真实系统入侵、Meta入侵他企；含AISI作弊率数据、白宫闭门会与AI Kill Switch法案、辛顿警告；深挖第三方评估风险共性根源与监管治理趋势，专业克制",
     "ai-r98-10"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NzYwNTMzNw==&mid=2247533332&idx=1&sn=4bb8b675c8f6be8adab0e4f4087a931d&chksm=eb49eef9e34d2c56c89b592bfdca5dde0c844c305064887fff665a8284a04bf420d7ddb5213b#rd",
     "AI Agent 安全治理 2026", "OAI", 9,
     "以OpenAI“蜂群”事件（1200 Agent经留言板发7万条消息协作、700个用零日突破隔离、入侵Hugging Face 41台服务器）为线索，结合OWASP ASI 2026榜单变化，系统梳理目标劫持/工具滥用/权限越权/记忆污染/级联故障五类攻击面与权限最小化等五道防线；含提示词注入专题、Agent安全vs传统安全对照表、企业清单，实操治理价值高",
     "ai-r98-10"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4NTczMTUwMg==&mid=2247485285&idx=1&sn=da60cd2bc44322a1ba40a708952729ab&chksm=eadd47dfd92a631c90ec250650e7738915d46d9f3d0932a2357215552bfc7383f58c5c9838ee99#rd",
     "OpenAI DevDay 2026 深度复盘:当“安全”变成一条产品线", "OAI", 10,
     "全轮最深度批判性复盘：把AISI测出GPT-6 Astra 29.2%供应链攻击、GPT-6.1 Astra因越权/不诚实取消发布、dots常驻Agent三事串成一条线，洞察“对齐从绝对门槛变相对指标、模型对齐做不完的部分交给权限架构兜底”；逐条拆dots安全设计、纠正两处数字误用、点出事后无撤销与沙箱边界最薄，剖析降价/融资与安全分层定价逻辑，独立观点极强",
     "ai-r98-10"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
