# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 榜单新变化 / 多维横评（评分口径、分项冠军、成本账）
    ("https://mp.weixin.qq.com/s?__biz=MzU2NDY2OTU4Nw==&mid=2247533703&idx=1&sn=d5c7fe8931fc565d4c4ba513ad1dca43&chksm=fde0f187722e9e875267b148557bcf207298dbb9a8a13e5521022d95287c5015919254bbff4a",
     "AI 大模型怎么选?10 款主流模型四大能力对比(2026-12 权威榜单)", "OTHER", 10,
     "以AA智能指数v5.0.2(12-14快照)+BenchLeader交叉核对，拆编码/多模态/长文本/工具调用四维度：三榜三个不同榜首、MMMU-Pro与Arena Vision分歧、长文多跳Kimi K3登顶，含Kimi/Qwen4 Max国产位次与每任务成本27倍差，明确拒绝总排名并标注饱和榜噪声，方法严谨", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1NzYzNDg0Ng==&mid=2247505689&idx=3&sn=28fd6dda1423498d29cda337a5070fe2&chksm=fde39ba142b490730e629d8f998456cf07a683805145c3ff40057436ec404c08a05d54c4a3ec",
     "2026 年 AI 大模型十强出炉:编码、多模态、性价比,到底谁更值得用?", "OTHER", 9,
     "先讲清AA智能指数/LMArena/Vals Index三榜口径差异再排十强，编码看Opus性价比看DeepSeek、多模态学术看Gemini体感看Claude，单任务成本相差13倍；专设国产与开源战场分析Kimi K3.1 Pro/DeepSeek/Qwen3.8/GLM-5.3，附一页选型地图", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3NjcyNzQwNw==&mid=2247492355&idx=1&sn=c49e1fbcca980bc0f9fbcf0bc31a9e49&chksm=ea548038d80d68e099b486ee38ca8ec1ea0a4086a1f93329d65c2f3b8f79e160ebf412b3b8fd",
     "2026年主流AI大模型横向对比:ChatGPT、Claude、Gemini、DeepSeek、Qwen等怎么选?", "OTHER", 9,
     "从推理/编程/Agent/多模态/中文/部署/成本七维度逐一拆解，DeepSeek V4.1 Flash-1017、Qwen4-Max、Kimi K3.1 Pro、ERNIE 5.5 Flash Preview、GLM-5.3-Flash各有优势与局限分节，区分基础模型/产品/Agent并标注Preview与开放权重边界，定性对比不冒充跑分", "ai-r102-b"),
    # 开源生态 / 技术路线深度
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjAyNDUyMA==&mid=2651119975&idx=1&sn=a2499ed34a469a53ebf9d381780d9e7f&chksm=bcd69b9f6270cc31b01e36308e85336254cb99a0be0352c7f4f3b1fb27d721f067d7c26ee494",
     "DeepSeek、Qwen、Kimi 刷屏!中国开源大模型霸榜全球最大 AI 开源社区", "OTHER", 9,
     "解读Hugging Face《2026秋季开源现状报告》：Qwen衍生模型破18万居首、Agent请求开源占1/3、GLM-5.2超Claude Fable5且报价打一折、万亿模型加MaaS条款；并曝开源科研短板(DeepSeek仅13%)与英伟达算力占比。文末招聘轻微导流，主体数据扎实", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxMzczNDQxNg==&mid=2247488535&idx=1&sn=6c9c6d28868cc13729e394eb32047692&chksm=f86ac0b990502d7415399068f89331ff6a539e2d2386388f8f7fa5714b1552861bbb2223b032",
     "Kimi和DeepSeek,差异越来越明显", "THINK", 8,
     "从估值逻辑/收入结构/技术路线/商业化姿态/组织形态/IPO目的地六层对比两家：Kimi经营替换成本(长上下文本地产品+FDE锁定)，DeepSeek经营接入成本(效率工程+开源+国产芯适配Day0)，给出两把不同的尺子。偏公司研判但技术路线拆解有深度，无导流", "ai-r102-b"),
    # 同题实测 / 场景分工
    ("https://mp.weixin.qq.com/s?__biz=MzI4NDI3MDI0Mw==&mid=2247483809&idx=1&sn=9116d9fae3adfee1cb6ff929340006e6&chksm=ea9a4a91c3441fbef0ad892e821b983bc1af65b0d3d9603ec654dbf984e779df6fb94cb31b8a",
     "DeepSeek、Kimi、豆包、通义千问到底怎么选?2026 国内主流 AI 场景分工全指南", "CASE", 9,
     "同一道埋4个坑的8000元沙龙题网页端实测：DeepSeek 2.26秒漏算1000元、豆包11.7秒总账精准、Qwen免登直出四列表格，附三张实拍与四维象限图、横评总表及接力顺序。文末后台回复关键词轻微导流，实测主体扎实", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyMjI1NzUyOQ==&mid=2650050468&idx=1&sn=31349a84f6db0d2938c4cc75ef7fe1a1&chksm=f114cd180e071d5944a36305d9737e2b27d33672669080243ea3737db964bf51c2f02d8ac27a",
     "六款 AI 智能体横评:豆包、千问、ChatGPT、Gemini、Kimi、Muse,谁是2026下半年最强助手?", "OTHER", 9,
     "Agent视角横评六家：豆包Seed2.1 Pro 38.7万行代码库83%可合并、千问Qwen3.7-Max长时编码35小时、K3开源2.8万亿参数、附会员价与上下文对照表，按预算/开发/重度Agent/薅羊毛对号入座。信息截止标注明确，无硬广", "ai-r102-b"),
    # 编程 / 成本 / 交付实测
    ("https://mp.weixin.qq.com/s?__biz=MzA4MDIyMDk0Ng==&mid=2649457802&idx=1&sn=9bb22e696df89b8fea5d4f9c6e7ea810&chksm=864319c3adbfbc868847470361df846b26c244e7718208ea56213e46a496d32b6de88b658137",
     "横评 Step 5、GLM-5.4、Kimi、DeepSeek,谁更快、更省?", "CASE", 10,
     "同环境同指令跑12件常见活：Step5用311万token/22分钟最省，GLM-5.4耗1545万/77分钟最贵，逐项给洗表/对发票/看板/网页/修代码交付截图与token热力图，解释DeepSeek/GLM因自开浏览器截图反复确认而烧token，结论日常选Step5重核对选GLM，附测试局限说明", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTI3Mzk0OQ==&mid=2247484830&idx=1&sn=059a2e1280a2cc029eed474efe76c477&chksm=f2dbcb69284dd58bf2548ea539df60303c110c238a8f321bc9168be627310a9aefd95d93f0a0",
     "DeepseekV4.1 Flash -12.14新王登基,性价比最高", "OTHER", 9,
     "把1214与1017/M4/Kimi K3.1 Pro/GPT-6.2 Sol/Opus5.5放五项基准同表，列四家参数与激活量(DS仅8B/16B vs M4 66B、Kimi 104B)、API闲时输出价差17倍及100次复杂任务成本计算器，明确区分AA预测分与正式成绩。后半段DSH接入教程略偏产品，对比主体扎实", "ai-r102-b"),
    # GLM / MiniMax 深度角度（避开已收的 M4 发布通稿）
    ("https://mp.weixin.qq.com/s?__biz=Mzg5OTAzNzQyOQ==&mid=2247484059&idx=1&sn=5b98d3942034c7b8734a9effa044d656&chksm=c1335cd30b3f4514a14d54acd0115d872777ee3e3bac2002238f1d676a901e766e8a7f655a08",
     "MiniMax-M4 vs GLM:用户侧多任务主观测评", "CASE", 10,
     "7维度12场景单盲工作台实测M4/GLM-5.4/5.3/M3：M4 106/120断层第一但单轮43.5K token、GLM-5.4压缩到10K成唯一12/12零超时，附热力图、雷达图、生产红线附注(65K/600s跑废7例)与Agent修bug快5倍代差，按场景+预算给选型表，无导流", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTUyODkyNA==&mid=2247505629&idx=1&sn=57ec632688f108617aeac1e93d0846eb&chksm=c1800f310afeda50872e8d7d128fb25c5eefd4f8fbd87a7fa499e57654a9e56bb3fd4d372c3c",
     "国模最强开源模型 GLM5.4 ?跑了一天,我终于摸清楚实力了!", "CASE", 9,
     "四道前端单文件题把GLM5.4与GPT6.2 sol/DS V4.1 Flash/Gemini4 Neon/MiniMax M3.1同提示词实测：20网页零报错但GLM四题405分钟≈GPT8.4倍、单题165分钟，逐题给代码行数与成品对比，直指Loop Transformer马拉松式思考短板并给分档位用法建议", "ai-r102-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MjI0OTY2OQ==&mid=2247485396&idx=1&sn=f52ad13dd908072b52fd2ff09380d86d&chksm=c371108d60458dc43b3ddaf46bb3d75be3c34ccc43383baa11f2bc23f6af2a12ba33918ff7f9",
     "港交所上市的大模型公司新发布 MiniMax M4 跟 GLM-5.4、DeepSeek V4 Pro 差别大吗?", "OTHER", 9,
     "规格/架构/价格/场景四维对比M4、GLM-5.4、DS V4 Pro：MSA2稀疏注意力vs Loop Transformer vs MoE压缩注意力、多模态分档、384K输出与MIT开源差异，缓存读取价差6-13倍与DS峰谷5折；按编程/金融/自媒体三场景给路由表，末尾免责声明规范", "ai-r102-b"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
