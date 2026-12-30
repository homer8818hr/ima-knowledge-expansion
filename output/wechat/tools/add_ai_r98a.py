# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 第1轮：ChatGPT 最新功能/使用技巧
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjUyMTcwNQ==&mid=2247483759&idx=1&sn=1df462d530342f1db5b3dfbf382a740e",
     "26年12月版：如何跟AI对话，OpenAI & Anthropic官方指南与Grok团队土豆姐的7个顶级心法", "OAI", 10,
     "整合土豆姐(Grok团队)7个提示词心法+OpenAI/Anthropic 2026官方指南，每条标注出处年份，含复述目标、反向采访、行话、实证验收、规则焊进流程，附可直接抄的中文模板与一张表带走，深度使用技巧稀缺", "ai-r98-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5Nzc4MzE2OQ==&mid=2247487280&idx=1&sn=427614ce98cee5a9e6509bbd94aec065",
     "GPT-6.2来了！新一代ChatGPT全面解析：模型选择、使用技巧与应用指南", "OAI", 8,
     "系统梳理Astra/Sol定位、Instant到Extra High四档思考模式、五大场景提示词、模型选择表与安全边界，应用层科普覆盖面全，附常见问题答疑", "ai-r98-1"),
    # 第2轮：GPT-6.3 Astra 深度实测（避开首发解读）
    ("https://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656227152&idx=2&sn=11021ca6dc976c0eb91bdab797d48ecf",
     "GPT-6.3 Astra实测：更快、更能做，但也有做不完的事", "OAI", 10,
     "虎嗅三项独立实测(鹈鹕骑车/英伟达10-Q/文字游戏)对比Opus 5.5，附AA榜单成本对比与OpenAI营收压力分析，观点克制指出答案并不总是肯定，深度实测独特角度", "ai-r98-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDE0Mjc4MA==&mid=2651299148&idx=1&sn=69c158ceb647677a3a7850af1df838f3",
     "实测OpenAI新旗舰GPT-6.3 Astra：没有GPU就手搓渲染器，做不完就给需求降级", "OAI", 9,
     "两项高难度Blender实测(盛唐长安城/江南水乡)含完整提示词与两轮自审迭代，指出AI为完成任务会糊弄甲方、完成度距专业电影水准仍远，实测视角独特", "ai-r98-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzI1NjM0NQ==&mid=2247493767&idx=1&sn=b3f232a850d46d09790baf6749417502",
     "GPT-6.3 Astra深度实测：看了10个社区作品、做了8个实验，最后用它给自己剪了一期评测视频", "OAI", 10,
     "用Astra给自己剪6分55秒评测视频，搭Model Lab网站做8个可交互实验，逐帧复盘第35秒串场、语速返工、旁白6次作者说，从需求表达反推提示词写法，角度极为独特", "ai-r98-2"),
    # 第3轮：Skydive 企业应用实战案例（避开发布实测/冷思考/开源平替）
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODQ0MzkzOQ==&mid=2247483863&idx=1&sn=bb0ee3e2de24be9a72bba0e2d7470816",
     "OpenAI发布Skydive：AI不再只是回答问题，而是开始直接操作电脑", "OAI", 9,
     "聚焦官方案例(喜剧演员剪视频)与跨应用操作链，辨析Skydive与宏/RPA/桌面Agent区别、执行中干预与隐私边界，给出办公流程最先受影响环节，应用层深度解读", "ai-r98-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MjQxOTI0Mg==&mid=2247484030&idx=1&sn=0a09d56ee5375f9da272aff312364ebc",
     "差距半年暴涨至8.1倍！OpenAI《2027企业AI》报告：这3个动作正在拉开代差", "OAI", 10,
     "拆解OpenAI官方Enterprise Signals报告：76%输出来自Agent、前沿企业8.1倍代差，含Asana(5年→2周)、BNY(审阅-75%)、Amplitude(1月→1-2天)三标杆案例与5步落地清单，企业应用案例扎实", "ai-r98-3"),
    # 第4轮：Codex 持续模式 / Agent 基础设施（避开普通Codex实操）
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQzNDUxNQ==&mid=2247484511&idx=1&sn=4cecf8fafc9081c449181e9cebf23bbe",
     "GPT-6.3 Astra复杂编码怎么选：保持常规推理还是开启Codex Persistent持续模式", "OAI", 9,
     "讲清推理五档与Persistent不是叠加关系及KernelGen/数学题提分来源，四类开发场景选型、桌面端/CLI实操命令、开启四前提与防烧额度四条写法，工程落地深度指南", "ai-r98-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTUxMTA4Mw==&mid=2247484408&idx=1&sn=fd099c065c314815a1d2e14d433a3ed3",
     "OpenAI详解Codex持续模式：连干24小时，却有两项跑分反跌", "OAI", 10,
     "翻openai/codex仓库PR与工单，披露耗时涨29倍/费用3倍、AA实测一升两降，挖出云渠道屏蔽、看表空转、API限制三道硬边界，揭短视角独特", "ai-r98-4"),
    # 第5轮：ChatGPT 桌面版 macOS 电脑操控体验
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjE4MzAyMQ==&mid=2247484590&idx=1&sn=059634642831dcc17f644387fc7738b0",
     "刚刚，ChatGPT接管Mac桌面，苹果的闸门已在路上", "OAI", 10,
     "深挖提速来自链路而非模型(GPT-6.1 Terra)、木桶效应、额度账与桌面入口之战，梳理苹果macOS 27.3收闸与前苹果团队渊源，观点鲜明", "ai-r98-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwOTc2NDU3OQ==&mid=2649044436&idx=1&sn=c77d463960957a8ec30e31d9fab8205b",
     "ChatGPT可以边看屏幕边操作Mac了？", "OAI", 9,
     "从开发者视角辨析速度口径，指出官方未披露帧率/带宽/延迟、不足以复现26倍，强调接入团队需逐项定义可看窗口、可调用工具、可发送应用，技术边界分析独特", "ai-r98-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NzgwMDY4Mg==&mid=2247483717&idx=1&sn=4529e5d3e29f2b50f7aa73293a260052",
     "ChatGPT Skydive：动嘴就能让它实时接管你的Mac", "OAI", 9,
     "保姆级实测：macOS三步授权与快捷键、中文用户Control+Space冲突避坑、6个高频省时场景(比价/发票归档/口述改公式/画圈带教)、额度三坑，应用层案例具体可复用", "ai-r98-5"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
