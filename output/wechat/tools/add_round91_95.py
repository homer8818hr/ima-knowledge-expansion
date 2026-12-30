# -*- coding: utf-8 -*-
"""第91-95轮：腾讯云社区科普+应用层定位重跑（5轮16篇，目标：未分类）"""
import sys, re
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("https://cloud.tencent.com/developer/article/2709488",
     "大模型入门:从猜词游戏到超级大脑,一篇读懂AI大模型", 9, "科普标杆：全程打比方——参数=脑细胞(7B=720亿)/小模型像小学生大模型像教授/合成数据=自己出题自己做；2026高质量人类数据将被学光的趋势讨论；零基础可读", "91"),
    ("https://cloud.tencent.com/developer/article/2724518",
     "大模型是什么?一文读懂AI浪潮背后的原理、演进与商业逻辑", 9, "科普+商业视角：大模型是巨大统计机器而非数据库、本质是生成不是搜索；Token/注意力/参数用类比讲透；生成与搜索的区别决定幻觉成本应用全部讨论", "91"),
    ("https://cloud.tencent.com/developer/article/2744868",
     "AI大模型:从参数到智能的完整解析", 9, "科普：词向量→RNN→注意力→Transformer→预训练微调→多模态Agent发展脉络；用最小代码讲清是什么/怎么工作/能做什么/不能做什么/普通人如何上手；小明放书指代消解例子", "91"),
    ("https://cloud.tencent.com/developer/article/2781919",
     "从AI机遇到现实生产力", 10, "应用层标杆：真实经营数据——投标宝标书36h→14h/1药网选品效率+83%缺货率4.9%→2.4%/找钢网数字员工半年参与交易11.07亿/伊利订单+26%运营提效50%/麦芽传媒专业能力产品化；AI从省钱到挣钱+工程能力平权", "92"),
    ("https://cloud.tencent.com/developer/article/2778016",
     "腾讯混元Hy4正式版:WorkBuddy personal agent怎么用?从交办任务到验收成果", 9, "应用教程：personal agent用法——适合试点任务清单（周期性文档/材料汇总/格式转换/会议事务/带图分析）；用量估算提示（按聊天经验估会严重偏低）；多项目并行进度管理", "92"),
    ("https://cloud.tencent.com/developer/article/2740667",
     "从超级个体到超级团队,AI落地的下半场,拼的是组织生产力", 9, "组织生产力视角：垂类Agent进业务产线案例（Ardot设计/DatabaseClaw数据库/天御风控）；腾讯乐享知识治理闭环（查重/冲突检测/密级/进出库审批）；连接器与SkillHub让能力流通（组织视角与HRD契合）", "92"),
    ("https://cloud.tencent.com/developer/article/2793982",
     "混元Hy4 flash发布:PPT生成、文档处理实测,日常办公能省多少", 8, "办公实测：耗时-70%/成本1/15效果持平；WorkIndex评测集8子集全对应真实办公（PPT制作修改双写/文档编辑/表格修复/音视频/视觉理解）；评估导向聚焦日常产物非榜单分数（note:文内含限时促销信息）", "92"),
    ("https://cloud.tencent.com/developer/article/2795549",
     "WorkBuddy日活超1000万!企业版覆盖一半中国500强,六种落地打法首次公开", 10, "组织落地打法（HRD强契合）：洁柔1500账号Token排名文化/长信基金规矩先行(数据不出域敏感岗本地模型)月活90%/联通华盛欢乐模式只奖不罚财务3Skill省31省2天对账/蒙牛AI先行官200人45个数字员工奶牛诊疗Skill/长安火箭班驻场共创/1药网场景切入", "93"),
    ("https://cloud.tencent.com/developer/article/2774949",
     "企业AI Agent规模化落地:MCP、权限与安全治理的工程实践", 9, "应用治理：决定项目成败的是接系统/管权限/留痕迹三件事；伊利蒙牛天虹案例共性=场景选对+知识沉淀；深圳港集团私有化数据不出域七类场景；顺着企业工作方式接入而非推倒重来", "93"),
    ("https://cloud.tencent.com/developer/article/2741889",
     "腾讯云WorkBuddy联合伙伴落地垂直智能体业务全链路", 8, "垂直智能体生态案例清单：北大法宝法律研究风险审查文书生成(可执行可追溯可复核)/腾讯健康医学数字员工/帆软MOSS增长谋士/通达信投研/用友畅捷通智能财务——专业能力保留关键决策给人的范式", "93"),
    ("https://cloud.tencent.com/developer/article/2715405",
     "找钢网用腾讯云ADP打造数字员工:一个企微入口,接住数万家钢贸商日常提问", 9, "案例深描：开放意图交给Agent严谨流程交给Workflow的分工范式；查货权/发票/额度等真实场景；参数校验权限判断接口调用异常处理的确定链路；企业数字员工灵活入口与严谨过程的矛盾解法", "93"),
    ("https://cloud.tencent.com/developer/article/2768874",
     "手把手教你掌握新一代AI工具", 9, "应用教程：提示词四件套(角色背景任务要求)模板示例；Few-shot/CoT/迭代调优进阶；长文档精读(标注原文位置)/多模态生成/AI编程分任务交付/RAG问答机器人四大场景实操", "94"),
    ("https://cloud.tencent.com/developer/article/2705326",
     "提示词不是打字,是下指令——新手必会的万能公式", 9, "新手科普：五要素万能公式(角色/背景/任务/要求/格式)全程生活化类比(素食主义者/医生问诊)；好任务标准=AI看完不需追问；反例对照具体示范", "94"),
    ("https://cloud.tencent.com/developer/article/2744124",
     "一个普通人最该掌握的AI能力:提问", 9, "科普：AI第一人称自述——粗问→追问→限定的迭代提问法；六大要素(用途/场景/风格/篇幅/立场/禁忌)；把模糊念头翻译成可执行规格；高频场景建个人提示词库实测提效50%", "94"),
    ("https://cloud.tencent.com/developer/article/2775520",
     "Prompt Engineering从入门到精通", 8, "进阶教程：8技巧(角色/CoT/Few-shot/JSON格式约束/迭代优化/温度参数)+高级模式；温度参数创意与严谨的取舍；第三段展开式迭代优化示范", "94"),
    ("https://cloud.tencent.com/developer/article/2794717",
     "AI落地两难:不用怕落后,乱用怕踩坑|55个专属Buddy,拆解中小企业AI难题", 9, "中小企业务实指南：三条建议——别贪大先打穿一个场景(周鸿祎)/设AI应用官由业务负责人兼任而非IT/允许试点失败；50人企业首年投入5万内6-12个月回本；法律34服务商346技能/电商GMV11.05亿", "95"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, score, note, rnd in ROWS:
    aid = re.search(r"article/(\d+)", u).group(1)
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
            r["fingerprint"] = "tc-" + aid
T.save_pool(POOL, rows)
print("round91-95 added:", len(ROWS))
