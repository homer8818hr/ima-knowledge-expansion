# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # AI+HR 落地实战：用工合规与劳动法边界
    ("https://mp.weixin.qq.com/s?__biz=MjM5NDE2MjkzMw==&mid=2650731724&idx=1&sn=7833727b8882dc55ce54e7e47b8ec35d",
     "用工合规洞见丨AI进入HR的每一天,用工合规的边界该如何校准", "OTHER", 9,
     "上海外服合规专栏七部分拆解AI入HR边界：三类场景义务、六规范加最高法意见、四个判例、AI文书违法与数据泄露、员工AI伪证攻防、三道闸及HR七条落地清单", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzOTgyMDg2OA==&mid=2247490064&idx=1&sn=bab184e3699a92d81953ffc686c2d94a",
     "长安普法 当 AI 遇上劳动法:岗位调整、人员优化合规指南", "OTHER", 9,
     "结合京穗杭判例厘清AI替岗不等于客观情况重大变化，区分第40条第3项与第41条经济性裁员门槛程序，给出调岗四要素、岗位影响评估与梯度安置证据闭环", "ai-r107-e"),
    # HR三支柱智能化
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTQ5MzY0OA==&mid=2247483677&idx=1&sn=cb38922c341ab1d9104197df3845487f",
     "一张图讲清:AI在HR三支柱怎么用", "SKILL", 8,
     "按SSC/COE/HRBP分工：SSC重复事务自动化、COE薪酬对标与制度草案当参谋、HRBP只给离职风险线索不给结论；实施按SSC→COE→HRBP自下而上，守住人的判断责任", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5ODkzNTM5NA==&mid=2247493874&idx=1&sn=3688c879db6dd7da8a38e65195b48496",
     "AIHR:从传统三支柱到AI时代的人力资源管理新范式", "THINK", 9,
     "以IBM AskHR承接94%问询、海尔19个招聘智能体与97%筛选准确率为样本，拆出价值定位/工作对象/职责边界/能力结构四重前提变化及岗位管理转向任务管理", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyOTkxMDAyOA==&mid=2247485703&idx=1&sn=ea5f5ba7ddcc56d540c1c9094b57a837",
     "当AI重构HR三支柱模型,HR该干什么", "THINK", 8,
     "咨询顾问拆解SSC转AI运营兜底、HRBP转智能人才分析师、COE转策略与算法规则智库，指出算法偏见/数据质量/人机边界四类坑与SSC→HRBP→COE三阶段落地", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5Njc0NDc5NQ==&mid=2247485973&idx=1&sn=d69e0a4fda70da7ee9924be85f6d775c",
     "智能体时代重构HR三支柱的任务?", "THINK", 9,
     "提出数字员工/嵌入工具/人三类归属判据：面向人服务与跨系统端到端用数字员工(SSC15/COE6/BP4个)，后台确定性与合规审计用嵌入工具，高判断力留给人", "ai-r107-e"),
    # HR 提示词与 WorkBuddy 工作台实战
    ("https://mp.weixin.qq.com/s?__biz=MzkyNTUwMTkzMQ==&mid=2247484375&idx=1&sn=3ac665421a61f977e49a8fd83af937dd",
     "HR必备的10个AI提示词模板,提高工作效率", "SKILL", 10,
     "十年HR从40+指令筛出10条实战提示词：JD改写、200份简历逐项打分表、结构化行为面试题与评分表、录用建议、绩效面谈、拒加薪、员工关系、培训方案与制度改写", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxOTAzNDYxMQ==&mid=2247487363&idx=1&sn=730b51679092c3306973133e258e06d7",
     "HR 别再学提示词了,你缺的是会干活的 AI", "WB", 10,
     "「HR的AI工作台」连载首篇：提示词解决怎么问、任务制Agent(WorkBuddy/豆包工作)交付可验收成品；HR家底是制度/口径/模板，附≥8分交AI打分与生态选型标准", "ai-r107-e"),
    # AI招聘算法歧视与合规风控
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NzcxMDk5Ng==&mid=2247548307&idx=1&sn=be5588603552c9cdbc7484bfa4beceac",
     "研究 AI趋势下,人工智能招聘算法歧视的风险防控与合规路径", "OTHER", 9,
     "江三角律师拆数据歧视与算法运用歧视两类风险含亚马逊案例，给出采集最小必要、去特征纠偏、告知申诉人工复核及索要第三方公平性测试报告等合规要点", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTE0MzEwNw==&mid=2247484008&idx=1&sn=a697dd9469fe9dfd5457f92cff7c0fec",
     "深度洞察当人工智能开始替企业选人:全球招聘中的算法歧视、自动化决策与雇主责任", "OTHER", 9,
     "梳理欧盟AI Act时间轴、第50条透明度与第5条情绪识别禁令，借SCHUFA案辨析自动评分与GDPR第22条，强调人工点击确认不等于有效复核及间接歧视审查", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4OTQ4NzczNw==&mid=2649884920&idx=1&sn=a52f147a47ab103f94d8d9aeafd59b43",
     "欧盟执法第二枪打向你的简历——AI招聘工具首被\"现场检查\",算法歧视的账怎么算?", "OTHER", 9,
     "解读欧盟首批AI招聘现场检查与Art.26部署者义务，对照个保法第24条与就业促进法第62条，给求职者识别歧视3信号及企业索偏见审计、留复核、改合同3动作", "ai-r107-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDMwNDc3Mg==&mid=2247483715&idx=1&sn=a26dae1af7a58b14b7b9a21686e61966",
     "AI招人,也\"歧视\"人?Workday深陷算法偏见诉讼,2026年HR最大合规警钟", "OTHER", 9,
     "复盘Mobley v. Workday集体诉讼2026年6月裁决与斯坦福26%黑人/15%亚裔岗位歧视数据，剖析历史数据偏见与自动拒绝三因，给工具审计、人类在环、留痕三建议", "ai-r107-e"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
