# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # 结构化提问与评分一致性
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzAwMTIwMg==&mid=2649563257&idx=1&sn=04366874e6e6edda2bb6a6578febe197",
     "90%的HR说在做结构化面试，真正落地的不到一成", 1, 10,
     "拆解标准化、行为化、可比性三原则与六步流程：岗位胜任力拆解、行为情景题库及评分锚点、评委培训、独立打分与汇总校准", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4NzM2NTQyMA==&mid=2247501291&idx=1&sn=de0a34a4fa0447af68f372eb17dfd859",
     "同一个候选人，面试官意见完全不同，HR该怎样组织讨论？", 1, 9,
     "引OPM结构化面试指南与Campion研究，给HR组织证据合议方法：先对齐能力要求、独立评分、区分证据不足与表现不达标", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNjAzNTc2MQ==&mid=2651695976&idx=1&sn=9a3394c643a0ed69f5287d398d6a0625",
     "面试考官培训和评分一致性，怎么保证", 2, 10,
     "四道机制保评分一致：考官资格筛人与回避、一岗一表行为锚定、考前试评校准收分差、多考官独立打分与超阈值复核留痕", "xz-r06-a"),
    # 反偏见、合规红线与面试官赋能分工
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzQyMzQ3NQ==&mid=2247486019&idx=1&sn=f10833f1bbcdaa9bbaffc0a07f7bbec9",
     "AI招聘面试中HR与业务面试官如何分工配合", 1, 9,
     "明确AI、HR、业务面试官三层职责与权限表，业务面试官提前读画像、追问行为证据、24小时提交评价并参加统一校准", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0NjAzOTgxMQ==&mid=2247483751&idx=1&sn=bc1813c4d4b2ecba77a806f1a0fc910b",
     "AI面试官歧视首案，HR招聘红线一文读懂", 1, 9,
     "以AI面试歧视判例拆解显著告知、申诉出口与算法可解释三条红线，给AI初筛标签加人工复核与双线存档落地动作", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzQ1NTcyMw==&mid=2247485121&idx=1&sn=0a61c4233afe02b979e4418c835fc927",
     "面试官培训课程怎么选，适配不同团队的判断清单", 1, 8,
     "面向HR负责人与业务主管的赋能采购清单：内部痛点盘点、五项选型标准与初创/成长/中大型企业课程形式匹配建议", "xz-r06-a"),
    # 面试官提问手册与题库
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MTU4MjEyNA==&mid=2247516169&idx=1&sn=a59fafb42edf70f0eb64f6b44b4176b3",
     "HR工具包｜面试官全套实操招聘技巧", 1, 8,
     "30-40分钟面试五阶段时间分配、STAR行为面试与剥洋葱式三层追问、80/20沟通法则及通用高频提问与识谎要点", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNjY1Mjk0Ng==&mid=2247485355&idx=1&sn=b75c1f4728c284bd71bbf7303db8b007",
     "告别无效聊天！HR通用面试提问全攻略：精准识人，高效招对人", 1, 9,
     "求真适配预判三原则配STAR连环追问，按破冰、能力核验、特质深挖、动机、反向提问分场景给提问话术与禁问清单", "xz-r06-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjcwOTE4OQ==&mid=2247483741&idx=1&sn=5826570f736a3efcb39924346c786ab5",
     "招聘面试中如何提问？", 1, 8,
     "七段式标准化面试提问流程与15个样板问题，按认真、努力、负责任、乐观等素质逐层追问细节，适合业务面试官训练", "xz-r06-a"),
    # GitHub 优质仓库/文档
    ("https://github.com/findscripter/everything-skills/blob/main/07-productivity/interview-system-designer/SKILL.md",
     "GitHub｜招聘面试体系与流程设计：评分量规、去偏清单与校准审计", 1, 10,
     "按职级编排面试loop、胜任力映射、统一1-4量规与题库，附去偏清单及季度打分偏差校准审计脚本", "xz-r06-a"),
    ("https://github.com/dongshuyan/compass-skills/blob/master/skills/assess-interview-candidate/references/structured-interview-methods.md",
     "GitHub｜结构化面试与问题设计方法：共同核心题与时间结构", 2, 9,
     "依据OPM与ISO 10667-1设计共同核心题与问题池、30分钟时间结构、证据化记录口径及反歧视禁问红线", "xz-r06-a"),
]
X.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows = X.load_pool()
for u,t,auth,score,note,rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":auth,"depth":2,"practical":1,"fresh":2,"fit":2,
                      "total":str(score),"status":"approved","round":rnd,"note":note})
X.save_pool(rows)
print("done", len(ROWS))
