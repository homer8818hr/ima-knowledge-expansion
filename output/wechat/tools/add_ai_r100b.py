# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 知识库日常运营与更新机制（本轮主角度）
    ("https://mp.weixin.qq.com/s?__biz=MzcwODUzNjg3Mg==&mid=2247483678&idx=1&sn=a536c544ba4fc78591d7eecd8ce0b68a&chksm=f413cda4a15d91a2ff1aa5ec7788bdf68618c1eac3ab2aec5095d7fb06d2e0d7e09cfc458dc1#rd",
     "把200条吃灰收藏，变成随叫随到的第二大脑", "IMA", 9,
     "实测微信助理+资料库运营知识库：立任务提示词定住上下文、甩链接自动归库、每周问一次并把答案存回去让库自己长大，含4条可复制提示词与三次删库重来的踩坑，知识库更新机制稀缺", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxODcwNzIyMw==&mid=2247488666&idx=1&sn=25b8334aca043725fcf526f10df285ad&chksm=c050cdf9e71ce78b683fcbbf9087934f372b5c107962d7ff8f4c35ec35ac4d76cf7377b64a39#rd",
     "公众号 x IMA知识库知识号 问答客服，扣子机器人退场", "IMA", 8,
     "把107篇研报做成订阅知识库并绑定公众号菜单：知识库说明+8类场景提示词、直接提问/关键词检索/按文件夹浏览三用法、交代背景与拆任务等提问技巧，知识库分享运营可复制", "ai-r100-b"),
    # 知识库问答调优（召回/交叉验证/溯源/幻觉治理）
    ("https://mp.weixin.qq.com/s?__biz=MjM5Nzk0NzIxOQ==&mid=2650879605&idx=1&sn=f27eeecd19eb82ddc6ccb318f3b67c58&chksm=bcaa7e8e62a3594df3b138f4bf48a3dbeadb8a788c977bd46f3ca01977e0ebd15bca745199f5#rd",
     "AI找到的信息怎么沉淀？用 ima 知识库做多文档交叉验证", "IMA", 9,
     "用ima把资料收进常驻库做交叉验证：一库一主题提升语义聚焦、让AI当挑刺的找矛盾与反面证据、生成带引用简报、秘塔→ima回填成闭环，附逐条溯源人工抽查的幻觉治理法", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MDcyNjAzNg==&mid=2247566121&idx=1&sn=310c8aa4d8690f96ddbcd65a81b3ad4c&chksm=cf7e195b7235736521091f5344158d80c928c4e2a27fb274685308a8b427f7b2e8c908e11971#rd",
     "手把手教你搭建商务合同英译智能体", "SKILL", 8,
     "双知识库精准匹配+调最大召回数/最小匹配度控召回精确率、二轮检索与一词一查循环补漏、翻译与译后编辑双提示词及五步迭代优化，知识库问答召回调优讲得具体可复现", "ai-r100-b"),
    # ima与工作流结合
    ("https://mp.weixin.qq.com/s?__biz=MzUzMDA0NTkzMg==&mid=2247486421&idx=1&sn=b0f56bb6f9cebf786d4eff1746c0243d&chksm=fbf153fe8c9ea08e73da4269ee73bb9270e3b02baae9f420bf363b2697de7c4545f124bacdab#rd",
     "7、自动化工作流与 IMA WorkBuddy 联动实战", "IMA", 9,
     "ima知识库+WorkBuddy自动备课流水线：建库→装五研三链Skill→三句话出教学设计/导学案/逐字稿→总结优秀案例造专属Skill，并实测两工具token倍率与容量边界，工作流落地完整", "ai-r100-b"),
    # 团队协作知识库 / 知识库运营与分享
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTUwNDY2Nw==&mid=2247485895&idx=1&sn=0aeb5aa5e0a6738ccf72bc6cf5129084&chksm=f11282afd4dde6547fb93bf26c5de3356c758a837177201971820488e38cb3b4d9c00caf3011#rd",
     "ima、腾讯文档、乐享、WorkBuddy资料库，个人和团队到底该怎么分？", "IMA", 10,
     "讲透5款工具定位：ima个人积累、文档协作交付、乐享组织知识、WorkBuddy执行层、元宝临时问答，提出每类资料唯一可信来源原则与10人内容团队四落点组合案例+换工具防锁死清单", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMDUwMTE3MQ==&mid=2247513935&idx=1&sn=2a81830d66fb4b8ff131045e9295ee17&chksm=c08f6c81c87b5323c42b29037ea516dd05a322d6ed59de48ad5739bf2f8b1cba4308df346953#rd",
     "企业知识还在网盘里躺着？这套中台能问、能搜、能管，还能按 2026 公众号标准出稿", "CASE", 8,
     "自建企业知识中台真实落地：部门级权限隔离、关键词+语义检索补召回、DeepSeek有据问答、知识约束出公众号初稿并同步草稿箱，含架构/业务流程/部署，团队知识资产化可私有化", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NjYxMzQ5OA==&mid=2247495847&idx=1&sn=531c73637663e54efa5100f669cbdced&chksm=ce75c5174c218387ec079c42e2a257d6db3280de42612a9a0ae7652d2171ebc93270f96c9f19#rd",
     "知识库搭建的底层逻辑与实操路径", "IMA", 10,
     "以知识资产为主线讲个人/企业知识库闭环与运营：PARA结构、专人维护防信息坟场、搜索热词反向迭代、混合检索+权限管控，并附中天钢铁/华为知识收割/语雀等13个正反案例", "ai-r100-b"),
    # 知识资产化 / 长期复利与迁移
    ("https://mp.weixin.qq.com/s?__biz=MzU1NDYxNzAxMQ==&mid=2247487112&idx=1&sn=51ccd129f4e508f6bc4c5c8d221a1a33&chksm=fac78a2fd7bc3f32679d0d19f58a229e414d66a7b70717265253bfaf2be4f117740c69a03c6f#rd",
     "我不再翻收藏夹找选题了：3步把爆款拆成1张表", "IMA", 9,
     "用ima收进来/拆开看/存回去三步把素材变资产：按方向建5-8个库、@指定检索防带偏、copilot四个拆解问题只拆不写、结论存成笔记并用双链串起可倒查，点明存回去才产生复利", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMDQ5MjY3NA==&mid=2247484349&idx=1&sn=cf29f32f23c70f64c3f112b83ac1904f&chksm=f548ef090de8b65e246a76a643ee05a60ab257303d07a43fdf6ffeb25ffd267d73f733ef03ff#rd",
     "模型一年一换，为什么你今天花半天搭的本地上下文不太会过时？", "THINK", 9,
     "拆透个人AI助理大脑/手脚/档案室三层分工与资产迁移边界：md档案与ima连接器授权分别归属、分级加密备份、一句防失忆终极自检口令验证恢复，知识资产长期不过时方法论", "ai-r100-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNDM2Nzg5Mg==&mid=2247486746&idx=1&sn=164837af5829c989389d444db438d567&chksm=f199fc7c7a0f0197f54769a8b334a12ce9492065b70ff9de1fbb5b121d106d40e71f56db347f#rd",
     "AI 时代最值钱的是你的上下文，但我却不敢把它交出来", "THINK", 9,
     "亲测本地LLM Wiki知识资产化：原文与Wiki严格分离不覆盖、AI干了什么全列出来溯源降幻觉、数据留本机Markdown可迁移、492文件建1700双链，并打通飞书/微信读书/MCP", "ai-r100-b"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
