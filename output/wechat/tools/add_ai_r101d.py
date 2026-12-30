# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 政务服务AI
    ("https://mp.weixin.qq.com/s?__biz=MzU4NzEwOTAxOA==&mid=2247944249&idx=1&sn=2d7a5a5f39fadd73d469ee40480c6e1b",
     "国产大模型落地吐鲁番政务内网 打造全疆政务AI首个应用范例", "CASE", 9,
     "国产算力部署DeepSeek满血版+Qwen3接入政务内网，51家单位304账号、日均500次办公需求，公文校对/政策问答/纪要生成全本地化，政务内网落地稀缺样本", "ai-r101-d"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NDE2Nzc1MQ==&mid=2653533749&idx=1&sn=433fc77a9a9f6b8e3855f5e98d91e12d",
     "AI助手在政务大厅的落地实践：从「填表申报」到「边聊边办」的路径", "CASE", 8,
     "拆解政务大厅边聊边办三要件：意图识别错字识别率99%/问答匹配95%、数据穿透表单免提交、流程重构而非加对话入口，含预填率/免提交率指标，厂商软文但方法论扎实", "ai-r101-d"),
    # 国企/央企数字化
    ("https://mp.weixin.qq.com/s?__biz=MzkyMzM0NzEwNg==&mid=2247489646&idx=1&sn=666f36b9051c83e20c3f2f23b086054b",
     "央国企智能体应用调研：27%已启动建设，13个落地案例", "CASE", 8,
     "沙丘智库调研27%央国企启动智能体、国资央企达64%，含鞍钢鞍云智鼎、中国华电审计、晶合集成等13个案例，覆盖办公/经营/监督三类场景，报告导流但主体数据扎实", "ai-r101-d"),
    # 建筑业/工程
    ("https://mp.weixin.qq.com/s?__biz=MzU1NTIxOTIxNA==&mid=2247504713&idx=3&sn=7e6ef2e1556f961ccf03c63155631e60",
     "建筑工地的AI实战：审图从5分钟压到30秒，塔吊司机从百米高空回到地面", "CASE", 10,
     "不看演示只看在用：山西钢构审图2-5分钟压到30秒、西安太古里塔吊远程驾驶2万吊次、潍坊AI监理资料效率+75%，含成本账/合规约束/中小企三档复制路径与五条局限", "ai-r101-d"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5OTI1NzMwMQ==&mid=2651477696&idx=1&sn=77950b708ef2522187891f3c29229ee6",
     "工程建设行业生成式AI大模型应用现状与趋势", "THINK", 9,
     "清华土木系团队提出基于信息熵流变的I/O任务分类框架，系统梳理内容生成/解析推理/评估决策三类应用，覆盖AutoCAD/广联达/清华BIM审图等落地，学术框架扎实稀缺", "ai-r101-d"),
    # 农业/智慧农场
    ("https://mp.weixin.qq.com/s?__biz=MzIwODYyMTY2MQ==&mid=2247560064&idx=1&sn=2e2a4a090ddb8f64f2fbf18d4e50d894",
     "科技赋「穗」：广州倾力打造智慧农场AI样板", "CASE", 9,
     "广州17个智慧农场低空+AI空天地一体化：无人机750亩/天效率提升500%、27项指标识别精度超95%、农药减65%、水产用电降33%，多模态大模型+8+N智能体闭环，官方来源", "ai-r101-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5OTAwMDMzNg==&mid=2701452666&idx=1&sn=fa7947b53944128727f1e820145979c3",
     "飞鸟智慧农业管理平台：为荔枝产业装上「智慧大脑」", "CASE", 8,
     "中山大学团队全球首个应用级荔枝智慧果园系统：200万张图训练AI表型模型识别27项指标精度超95%，亩产提升15-20%、农药减35%、巡园成本降80%，落地7省及东南亚", "ai-r101-d"),
    # 物流/供应链
    ("https://mp.weixin.qq.com/s?__biz=MzI1ODQwNTk2Ng==&mid=2247503721&idx=1&sn=c661d0f2f6cabfd646fa9d60fc32aa69",
     "AI在物流供应链行业的应用落地：三个案例，讲透「降本」这件事", "CASE", 10,
     "宝供物流CIO演讲三案例：仓库机器人替换清洁/安保/巡检/采集四种人、IRPS三级库存协同补货、仓库布局算法规划时间从月级到分钟级，空间利用率+15-25%，全程以降本为主线", "ai-r101-d"),
    # 餐饮零售
    ("https://mp.weixin.qq.com/s?__biz=MzI5MDQxNTg4MQ==&mid=2247516184&idx=1&sn=0c0f025f62ff7d2adf2dc2b726bcd46e",
     "门店成本居高不下，AI智能体革命性重构零售餐饮经营模式", "CASE", 10,
     "物美学清路店销售增2.5倍、高鑫陈列达标效率+64.1%、益禾堂月省12万工时、古茗退款率降3%挽回近千万，拆解感知/编排/执行/底座四层架构与数据权限组织三道坎", "ai-r101-d"),
    # 文旅/非遗/博物馆
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzI0Mzk5NQ==&mid=2652749533&idx=3&sn=1e53ca9a62b98efc6d533ea79b549a73",
     "2026年广东「人工智能+文旅」应用案例详情（第二期）", "CASE", 9,
     "官方发布11个文旅AI产品案例：AI书法机器人驻场威尼斯双年展、星福匠AI辅助玉雕非遗线稿从1-2天缩至数秒成本降80%、深圳湾游记服务13万用户核销率超90%，非遗文博落地稀缺", "ai-r101-d"),
    # 公益/NGO
    ("https://mp.weixin.qq.com/s?__biz=Mzk1NzYzMzkxNg==&mid=2247509127&idx=1&sn=f05f3370cf1a54cb3dd79bbc7da481d1",
     "以AI提升效率，以信任支撑增长：爱佑慈善基金会的数字化实践", "CASE", 9,
     "爱佑慈善从一对一反馈到AI报告生成：月报从两天缩到半小时、AI票据审核自动识别核对、AI社工助手还原服务录音细节并交叉校验，公益行业AI落地稀缺真实案例", "ai-r101-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MzU3NjI3Mg==&mid=2247569043&idx=3&sn=01ac77600237e42c542b9941bc140e67",
     "【公益】公益与智能：数字化、搭平台、用AI……到底先干啥？", "CASE", 9,
     "公益时报深度访谈4基金会13机构：一个母亲3000问答AI客服、爱佑AI社工助手重构个案、资助型基金会AI初审效率提升4倍，含10%管理费红线约束与四条伦理红线，冷门行业深访", "ai-r101-d"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
