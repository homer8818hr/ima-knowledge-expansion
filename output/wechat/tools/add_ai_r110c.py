# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 提问力 / 判别力 / 判断力训练
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MDk3NzgxNw==&mid=2247490845&idx=1&sn=fb6489491e01150f0239433575e25f55",
     "AI时代,“提问力”才是硬通货——深度解读学习的底层逻辑重构", "THINK", 8,
     "提出问题定义权取代标准答案，警惕逻辑空心与流利错误，用事实一致性/溯源/逻辑闭环三维判别，从线性完成转向反馈迭代", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1MzAzNzcwNw==&mid=2247511167&idx=1&sn=1b67131a405804d4d0d5e399f7b99220",
     "在后AI时代,重塑对工作的判断力", "THINK", 9,
     "剖析专业顾问执行力与判断力按年资分配的时间轴被AI打破，判断力由执行力蒸馏、新人成长路径被切断，主张主动重构注意力分配", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxOTI3NjI4Nw==&mid=2653140375&idx=1&sn=588c81a5f1ad7d66f51567ceb2b5cb34",
     "我们都在说,AI时代最重要的是判断力。可是判断力从哪里来?", "THINK", 8,
     "借律师实验与5172名客服研究论证判断力需犯错反思反馈，给新人写主张/求反方/复盘与组织放权三法；文末教练招募导流扣分", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNDY3NzQ1MA==&mid=2650169687&idx=1&sn=815ee07ff999aacfacb4f03520f17cf7",
     "AI辅助决策:管理者如何用AI提升判断力?", "THINK", 9,
     "把AI用作结构化异议者与备选方案生成器，守四条底线并保护原生判断力，给出定义问题到记录依据的七步AI决策工作流", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxNzkwMjc1MA==&mid=2247488436&idx=1&sn=088c7536dfe6ebac5303d8bfff821e72",
     "AI 时代,个体的三大核心能力:提问、判断、选择", "THINK", 9,
     "提问用固定五空模板、判断用标记-溯源-交叉验证-留存四步核验并让AI自我辩驳、选择以三问自查，配真实踩坑复盘", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NjYyNDU1Ng==&mid=2247492448&idx=1&sn=842ad719f3ab783eb7a3072e34102009",
     "当AI越来越聪明: 我们如何守住判断力?", "THINK", 9,
     "据NIST与CHI研究给出出处核查、让AI指出判断假设的反例提问、最小必要信息上传三条实操", "ai-r110-c"),
    # 个人效率升级为组织能力 / Agent时代工作方式
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDkwODgxOA==&mid=2247484961&idx=1&sn=e49c61b8ed8f5c29f9648c755a7c2f98",
     "孙振耀:AI提高了个人效率,为什么没有自动转化为组织效益?(BDC 第二届创新大会 · 精彩回顾系列)", "THINK", 10,
     "拆任务/定分工/验结果/留做法四步算时间账，查评审瓶颈，按辅助-自动化-重塑重设考核，沉淀组织资产", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTY5MjI4Ng==&mid=2247487280&idx=1&sn=e372eee5ce4de7d004ea93c91a808a36",
     "AI让每个人都更高效了,为什么组织可能反而更低效?", "THINK", 9,
     "引Workday与NBER数据揭示局部优化与共谋对峙，拆三类内耗、全面脑设与五个复盘问题；文末导流扣分", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4NDQ3MzE0OA==&mid=2651183185&idx=1&sn=8331c7d76d2f1fade73b2385be2a18dc",
     "从个人提效到组织效率,OpenAI最新3个案例都指向一件事:重做工作流(附6步法)", "THINK", 9,
     "拆Basis固化Skill、Clay长期上下文、Exa人工审查三案例，给出端到端流程与共享资产六步法；文末导流扣分", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODMwOTE1Ng==&mid=2247483984&idx=1&sn=27d99f1ff56f395a682204ba73679ffd",
     "每个人都在用AI提速, 组织效率真的提升了吗?——重新思考个人效率与组织效率之间的那道鸿沟", "THINK", 9,
     "用Glean/BCG数据定位审核瓶颈、信息孤岛、节奏撕裂，给出会议即生产、群聊用AI、为上下游写Skill等四法", "ai-r110-c"),
    # AI 认知升级 / 能力重构
    ("https://mp.weixin.qq.com/s?__biz=MzU5NzM3NDAyMg==&mid=2247512685&idx=1&sn=6dd92783411abc02ac8476ef9f097fe3",
     "年会专家观点  徐飞:AI时代的认知升级与能力培养", "THINK", 9,
     "以元知识与根能力对冲知识爆炸，界定人保留价值与风险决策、AI做方案执行，提出五种高阶思维与价值校准", "ai-r110-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTIwNjIwNg==&mid=2247485498&idx=2&sn=8a66d15c2619dcaa4889bfd50bd0578d",
     "告别“工具人”思维,AI时代的能力重构与认知突围", "THINK", 7,
     "从知识储备转向提问、判断与跨界整合，给出目标拆解、AI协作习惯、跨界视野三项能力重构动作，观点清晰但偏随笔", "ai-r110-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
