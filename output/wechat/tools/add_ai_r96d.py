# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDM5OTY4NA==&mid=2247484273&idx=1&sn=539a39c0e164a53233a6944e50bace6c",
     "做AI短剧的有福了!用WorkBuddy从剧本到成片全流程实战,这套模板直接抄作业了(附保姆级流程)", "WB", 9, "WorkBuddy官方实操：先搭四层短剧工作台(项目表/内容创作/素材/成片)，再走剧本→角色资产库→分镜→视频生成→剪辑成片六步；每步给出可直接复制的指令与一致性规范，图文并茂、零基础可跟做", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5OTY2NjcwOA==&mid=2654039025&idx=4&sn=706c90326c24457164307f2d5eea5101",
     "用WorkBuddy辅助挖网络漏洞实战速查表示例", "SKILL", 8, "Skill应用清单+工作流范例：资产测绘/信息收集/批量探测/漏洞初筛四阶段流水线，SRC技能包与第三方SecSkills清单，人机分工矩阵，强调仅授权范围内测试与沙箱最小权限", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MzE2Mzk0Mw==&mid=2247511164&idx=1&sn=4252b74704728e4211a95810390b2344",
     "风光摄影实战教程 WorkBuddy AI修图技巧 风光摄影AI修图全教程", "WB", 9, "WorkBuddy修图实操：erase/enhance/beauty/restore/matting五种能力边界，先诊断再动手五步工作流，石潭云海两案例全流程拆解，六组可直接抄的场景配方+避坑清单+高清输出真相", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjQyMTc3OA==&mid=2247484687&idx=1&sn=b42cc4d64025a357a00a7896ec83dabb",
     "8000字WorkBuddy超详细教程,手把手带你从入门到实战", "WB", 9, "体系化实操教程：Ask/Plan/Agent/Skills/连接器五入口，万能提示词五要素公式，周报与PRD一键生成，企微钉钉接入、自定义模型、自动化工作流，配上手避坑与模板复用建议", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5ODg2NzQ3MA==&mid=2247487572&idx=1&sn=c6ab2922d479e64492e29866e5a7438f",
     "【巽哥说】用ima知识库蒸馏出一个项目式学习教学设计的skill", "SKILL", 10, "方法论标杆：ima-skill-creator把PBL知识库蒸馏为七步法Skill，ima-copilot与WorkBuddy双初版交叉PK再互融合并，开源到SkillHub；点明AI结构化人的积累而非替人思考", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MzA2NzU4MA==&mid=2247484162&idx=1&sn=9b9de4afba6268affede6d4c4e16efbe",
     "腾讯ima还能这样用?一个指令让AI自动读写你的知识库(附Skill安装包)", "IMA", 9, "ima API+Skill实操：ima-skill三大模块(笔记/知识库/深度研究)、五条自然语言场景演示、两步安装与API Key配置、Copilot与知识号发布Skill定位对比及安全说明", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MzE1MDg2NQ==&mid=2650954541&idx=1&sn=b286ba1cca3ba7fc8060efd6b8db609b",
     "腾讯生态大会2026 WorkBuddy应用全景", "CASE", 9, "应用案例合集：包子铺订单工作台日销300→800、副校长零代码校园管理系统、制造企业1013场景月审2万单、新华三token激励日对话130万次、伊利运营提效50%与订单+26%、泰康代理人助理", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDg0MTkzOA==&mid=2247507640&idx=1&sn=c16488e762002782b64822fbb48b0884",
     "快来连接 Buddy One,解锁 ima x WorkBuddy 的 3 个高效工作流", "IMA", 9, "ima官方工作流：多处资料一起用、共享资料库+Buddy One、同一套资料反复用出新价值三个场景；资料互通/积分互通与绑定步骤、四个常见FAQ，全程图形化", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NDg2MDg1MA==&mid=2247520182&idx=3&sn=de508c7737bfee0c3a98136707d9d867",
     "WorkBuddy+ima教师智能工作流实操系列⑤教学设计篇:从知识调用到教学方案生成", "SKILL", 9, "完整教学工作流：查找资料→梳理思路→生成教学设计初稿→检查调整→封装为教学设计Skill，五条可复制提示词，教师全程保留判断；文末附研修信息", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNDE3MzE1OA==&mid=2247483825&idx=1&sn=481360b3e603101eba4b870611d2452c",
     "实操案例:如何用WorkBuddy+ima打造企业知识库", "CASE", 10, "企业落地案例：按业务场景把10万字资料分企业基本资料/爆款营销/品牌规范/违禁词四类，ima承载+WorkBuddy定制专属Skill一句话出品牌文案，延伸至企业AI助理与长期运营机制", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NDg2MDg1MA==&mid=2247520180&idx=3&sn=7b7240a60e4612149a8e1454f9f80361",
     "WorkBuddy+ima教师智能工作流实操系列④从资料库到教学资产库:让知识可调用、可复用", "SKILL", 9, "教学资产库方法论：raw原始资料区+wiki结构化知识区+AGENTS.md处理规则+index.md索引四层架构，ima Claw配置同步桥梁与知识编译任务指令，含目录结构文件示例", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NDg2MDg1MA==&mid=2247520176&idx=3&sn=e99b31cd6f0932e3112327da26485a41",
     "WorkBuddy+ima教师智能工作流实操系列③ 让AI更懂你:教师画像与AGENTS.md入门", "SKILL", 8, "AGENTS.md入门方法论：五类作用、教师画像填写六注意，用同一任务对比测试使用前后在输出偏好/格式/工作规则三方面的差异，可复用的个性化AI工作方式", "ai-r96-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTg2MDQwNw==&mid=2247491059&idx=1&sn=7166ab0ff770af4902da439f5de0fe6c",
     "教师必装:这套WorkBuddy微课Skill,10分钟出一节课,整套流程开源了(提示词全给你)", "SKILL", 9, "Skill实操案例：edulab开源Skill一键安装(npx skills add)，新建任务先加载Skill的关键坑，数学/物理/化学/语文等多学科实测与成本拆解，全程算力免费可复现", "ai-r96-4"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
