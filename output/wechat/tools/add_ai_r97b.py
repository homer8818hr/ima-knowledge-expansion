# -*- coding: utf-8 -*-
"""第97轮-R2：GPT-6.3 Astra 与 OpenAI 最新产品动态（ChatGPT新功能/Codex/Agent）深度解读与实测入池脚本（仅生成，不自动执行）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA5ODg5NTg5Nw==&mid=2247483893&idx=1&sn=d4f0ebe513b2fc0f0dc724c3d4b16859&chksm=911d4e2d72c5336728c47417a0f7fae777dd879b78df121d9eb5b071f52e6bedb5a924bb4401#rd",
     "OpenAI 发布 GPT-6.3 Astra:当 AI 可以连续工作 24 小时,真正的变化才刚刚开始",
     "THINK", 9,
     "趋势思考型深度解读：八节系统拆解跑分/单任务成本/Persistent Mode；首创AI Coding五阶段划分（代码补全→生成→Agent→自主软件工程→持续软件工程）；从AI持续工作引出人类角色转向定义目标与验收、重视Agent Harness，落点在人机协作方式变革，非纯参数罗列",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNzYzOTMwMg==&mid=2458576597&idx=1&sn=f584f0508ba4d3fb0bf14aa0c1eab2c8&chksm=8dd697230233772fd2b3811c8cf7425141523ea9813cbf86fe5c73b66691e90d5faf5751b530#rd",
     "GPT-6.3 Astra 发布:24 小时持久运行,最该看的 3 个变化",
     "OTHER", 9,
     "工程视角深度解读：事实速览+最关键的3个变化（Persistent Mode异步24h/原生音视频去ASR抽帧拼装/单任务成本竞争）+OpenAI-Anthropic-Google三强路线对比；冷静列出护栏误触发、幻觉漂移、重度Agent烧额度且Beta未稳三处硬伤，给出务实选型建议，配工作流变化对比图",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MTcyODM2MQ==&mid=2247484875&idx=1&sn=b9318dfb76a99a3ed39abf6f36488610&chksm=c3d4e63c9080232a0c157d353bda711033167d93b60ebd0f5a8aba1fe92ac22be25031c7ceb6#rd",
     "新发布!GPT-6.3 Astra 深度解析:能听懂音视频、自主干一天的旗舰模型",
     "SKILL", 9,
     "本轮最完整的一版深度解析：七节覆盖软硬件工程、原生音视频、持续模式、跑分成本、上手方式；独有第7节实战上手，给出可直接复制的提示词模板（音视频战术解说/盲听还原/3D历史复原/游戏一句话起步/子智能体审片返工）并说明三要素；指出持续模式并非总是更优（AA持续63分反低于Max64分）",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzIyMDM1MA==&mid=2247490383&idx=1&sn=194d613ee24bc5fd4ae828af573d1b13&chksm=c239081f3da7828fd904b1d00d6b618694c6e97cb8ddb9527215552bfc7383f58c5c9838ee99#rd",
     "GPT-6.3 Astra 杀回第一:首次原生音视频,能连续思考 24 小时,额度翻3倍",
     "OTHER", 8,
     "批判性新品解读：交叉官方与Artificial Analysis跑分成本底表（Terminal-Bench 4.1成本降91%、Harvey法律基准翻倍）；重点剖析四处暗礁——弃权率走低改硬编假接口、持续模式越权绕过确认、安全护栏误伤、幻觉率升至64%；提出开启持续模式前先写死验收/禁改目录/失败上限的保命铁律。注：文末有个人号代充导流，故扣分",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMTc1ODk2Nw==&mid=2247483721&idx=1&sn=e4b71eac60467af21b4a13a82fb97198&chksm=fe56b4d1cabcfebb215594c1ce0c8d16110265a89fcda461fcd440fd5bf18a1294b26eff6cb1#rd",
     "深度拆解OpenAI DevDay 2026:AI 的下一阶段,不是更聪明,而是开始“上班”",
     "THINK", 9,
     "DevDay 2026深度思考型解读：用Dots/GPT-6.1 Sol/Codex/Space/Pages串成一条线，提出AI从工具变岗位、工作范式从人操作软件→人定义目标；剖析智能成本下降类比云计算引爆SaaS、软件从App-centric转向Intent-centric、OpenAI意在AI时代的Windows；结尾论判断比执行更值钱，框架完整、观点独立",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MjgyNTk3NQ==&mid=2247484206&idx=1&sn=7f6e62c4c393aa7bf15a87d7d6805239&chksm=c17c1d168690240c555be61cae3c8edafc318f13a7b5808205cde7d58ce19a84e02e00532612#rd",
     "OpenAI DevDay 2026:Agent开始进入“基础设施时代”",
     "THINK", 9,
     "DevDay 2026体系化分析：把20+更新归纳为大脑/数字员工/办公室/工作电脑/Agent Runtime/身份/应用市场拼图；提出智能经济学（Cost per Task、Time per Task）与Intelligence×Cost×Latency三因子，指出Decisions API按任务分层调用低成本模型；洞察Sign in with ChatGPT+Marketplace的分发平台战略，落点于Agent规模化所需的基础设施",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTA0NjQwNw==&mid=2247487496&idx=1&sn=72c3ae6609f44ffbd3d8673a4ff6d46b&chksm=ce051faf9c0ef14a6e91f40c43d8f9d7db57ce48762607aee2599ddb5d33f7b81537f6522369#rd",
     "2026年12月AI大模型最新榜单出炉,Claude在部分任务中已经不是第一了",
     "OTHER", 8,
     "第三方独立评测解读：基于Artificial Analysis v5.0.2及九个分项+ Arena人类偏好榜，梳理12月综合能力/职场产出/办公自动化/编程/科研/幻觉率格局；给出按场景（写方案/操作表格/啃长PDF/终端写码/省钱/本地部署）的选型清单，区分厂商自报与独立复跑分数，数据密度高且带成本维度",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMjE5OTMzMg==&mid=2247487211&idx=1&sn=1e00b61dd91aa9134dcaa34e9c9ceb7e&chksm=97e65927426207e97e0bba9d26cb78726c899a1f9c8da0b244e86fe44977cd4dbae2bc800d54#rd",
     "12 月 23 日,GPT-5.6 正式退场:你的工作流准备好迁移了吗?",
     "SKILL", 8,
     "模型换代下的工程方法论：划清Chat/Work/Codex/API停用边界与Luna留存，拆穿四项升级分数口径；核心给出30天迁移清单（盘点入口/建回归集/分层替换/保留回退/设日历）与把prompt拆成任务说明-输入格式-验收标准-模型调优四层的结构，主张版本是假设不是资产、迁移能力即产品能力。注：文末有代充续费导流，故扣分",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2OTA4OTM5OQ==&mid=2247491424&idx=1&sn=c00a89c71d0411a8b44209378fc9d358&chksm=c5fcecb1469ebcbc9a60178ae95dad41416cf3a6e5980285ca27195b4879796b0b458c1ea06f#rd",
     "实测GPT-6.3 Astra,装上 Blender,再打开持续模式,我在3D《桃花源记》里自由行走",
     "CASE", 9,
     "极深度一手实测案例：三轮实测（不开持续模式素颜出片/开持续模式重做盘古开天地/持续模式+Blender重做桃花源记），附每个案例可复制提示词与逐帧前后对照；展示原生音视频自审+持续模式 autonomously返工闭环，交付可编辑.blend工程与可交互网页，客观点出太费token与塑料感边界。注：文末有付费群导流，占比低",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjM2MzQwMQ==&mid=2650845874&idx=1&sn=c5bacedb875393c62a117e3a151fdf52&chksm=bc4ff6d3a55e682bdd28d62450da2404664ca06cf45566f569e71e07736eb632755998e208b3#rd",
     "【国联民生AI体验官】GPT-6.3 Astra到底怎么样?我们第一时间实测",
     "CASE", 9,
     "券商机构四类任务实测：AI算力芯片格局深度研究（11章HTML报告+21条SEC原始链接）、API成本测算台、算力工厂2D策略游戏、代码驱动视频渲染，均附完整提示词与逐条点评；点评客观指出财务数据待核验、价格未更新、盈利预测未成三表联动等不足，并单列模型定位/具身96分/马自达仿真/安全阈值等硬指标，克制专业",
     "ai-r97-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3NjY0OTE2OQ==&mid=2247484262&idx=1&sn=74b39bff8b69e4676caf9242ba7371d8&chksm=eae3e6d830a3ec528126ad42bc5147112aaa5f6e15d62b5615c2d9964481857675a7f76ae996#rd",
     "从零开始认识 Codex:OpenAI 开源 AI 编程智能体的安装与初体验",
     "SKILL", 8,
     "Codex CLI 干净实操科普：讲清智能体与助手之别（自己改文件/跑命令/看报错/迭代交付闭环），给出npm/Homebrew/Windows三种安装与登录、交互模式、Git集成的具体命令，标注需Node.js18+与Plus/Pro/API额度门槛，符合零基础读者上手路径，无网盘领取或加群导流",
     "ai-r97-2"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
