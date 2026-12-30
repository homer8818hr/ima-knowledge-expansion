# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTU1NjIwOA==&mid=2649480670&idx=1&sn=7fc70f0aaef614086445535a71d9b83d",
     "位列第一的WorkBuddy能做多少HR工作?附部分实操案例", "CASE", 9, "HR垂直场景落地合集：简历匹配度0-100评分、JD解析发布、面试流程自动化、合同离职文书合规校验、FDE胜任力模型、工资表/考勤人力成本计算，配四张真实产出截图，点明AI只做机械工作、判断洞察温度仍归人", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NDE1MDQ3OQ==&mid=2650107838&idx=1&sn=932b80efb008ebcbd5778b2d682e8652",
     "我在甲方做薪酬绩效之128--使用workbuddy的4个实战案例", "CASE", 8, "薪酬绩效岗亲测四例：科技感日历图、面试日历提醒卡片（时间地点候选人自动排期）、面试邀约话术、四段式岗位JD；每例给完整提示词、操作步骤、产出截图与改善体感点，零基础可复现", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQyODk1OQ==&mid=2247484194&idx=1&sn=7cd0e7810477d9777c8aa1e89b15a3dd",
     "我用企业微信ima知识库WorkBuddy,打造了AI客户跟进系统——企业AI落地FDE案例", "CASE", 9, "外贸企业真实落地案例：企微沉淀聊天+ima建客户知识库+WorkBuddy调度三件套分工，落地四步（整数据/喂知识/定口径/划权限）、三个误区、老板盯三件事，把客户上下文从销售脑中搬进系统", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMTEyMzE5OA==&mid=2247487816&idx=1&sn=4622a3b6c9cf2d768ae79042b407b162",
     "WorkBuddy正式进入供应链:这10个应用场景正在加速落地", "CASE", 9, "供应链十大落地场景拆解：需求变化检查、物料齐套缺口、计划负荷冲突、采购交期到货、供应商履约质量、在制停滞、委外核对、耗用成本差异、呆滞库存、交付偏差复盘，逐场景给输入、边界与核验要点", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MjMxNTM3NA==&mid=2247495657&idx=1&sn=279da0d989adad2b814ccc7841040435",
     "从“会聊天”到“会干活”:湖西王集团携手腾讯WorkBuddy开启制造业AI实战新范式", "CASE", 8, "制造业企业全员实战：百余员工拿真实脱敏单据跑通报废分析/工单跟踪/报表统计，智能体六块拼图与七步运行法、三条约定，各组自研业务小程序路演，强调人核验与模板沉淀兜底", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODU0MjUxNw==&mid=2247492327&idx=1&sn=510eafcd73a1c5a3c8c17977d1f2add5",
     "制造业职场提效18个可直接照搬的WorkBuddy实战技能,告别90%重复工作", "SKILL", 9, "制造业18条可复制指令模板：生产日报、质检不良汇总、库存台账、设备运维、效率周期对比、物料损耗、工作总结、整改报告、安全汇报、岗位职责、作业规范、5Why复盘、供应商话术等，分类打包附产出截图", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTQ4NTk2MA==&mid=2247484211&idx=1&sn=f608049a33b7d47f53e3c3af6016803d",
     "WorkBuddy非标自动化行业实战手册:8大应用场景,从机械设计到售后落地,一篇跑通全流程", "CASE", 9, "非标自动化细分行业落地全景：8大岗位32场景覆盖机械设计/电气PLC/工艺/项目/装配调试/质量测试/采购供应链/售后，含可复制提示词、12个Skills设计、知识库架构与真实设备交付案例", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjA1NTc4Nw==&mid=2456926728&idx=1&sn=7c85a6e3d811d597f10b55c6e5855fc6",
     "药企销售部·Workbuddy·Guide·(六)资料库升级篇--团队知识库落地·看板自动出", "CASE", 9, "医药销售团队知识库落地：把六层目录映射为资料库团队空间（文档/多维表/页面/网盘），一句话生成销售监测看板并建立page-database动态绑定，强调脱敏与合规留痕，全流程教学", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzQzMjEwNw==&mid=2650067864&idx=1&sn=093957684b5528c6a7c6e510113bd93b",
     "在WorkBuddy里用“案件分析报告(法律关系分析法Plus)”Skill模拟分析“渝见小面”案件", "SKILL", 8, "法务Skill实操：先连华宇元典法律数据MCP再装SkillHub技能，用真实商标侵权案（渝见小面vs遇见小面）跑出法律关系分析报告，附争议点识别、法条适用与相似判例比对全过程", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNjMzMjg0Ng==&mid=2247492329&idx=1&sn=2d4784da5b4df072ae2293c929119614",
     "最强(免费)类案检索组合:workbuddy法规案例库skill", "SKILL", 9, "律师视角法务Skill六步法：装WorkBuddy、上传元典法规助手Skill、配API Key、自然语言检索、按需改Skill（公众号来源门禁规则）、接入ima知识库导出备忘录，附重疾险执行真实研究案例", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyMjM2MDUxMA==&mid=2247484982&idx=2&sn=0ac2fb35b982295cd40bd452db4ca398",
     "WorkBuddy企业落地复盘:一个人如何撑起一支团队", "CASE", 8, "企业级代理商一线复盘：公众号内容六环节流水线、单人搭6角色AI虚拟团队平替全职岗、热点营销双技能联动，附传统/AI耗时与成本对账、积分隐性成本三大消耗大户与规模化三大真实难题", "ai-r97-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTM2MDk1OQ==&mid=2649394920&idx=1&sn=1b7680eef66a94b1147bce7c8cca6d7f",
     "7个职场Skill一键搞定:用WorkBuddy告别周报、合同与复盘内耗", "SKILL", 9, "方法论+可抄骨架：周报/竞品/简历/合同/复盘/选题/知识库七Skill，逐个给触发场景、输入输出、指令骨架与合规边界，附完整SKILL.md示例、落地优先级与组织操作系统视角", "ai-r97-4"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
