# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY0MDk1MDgwOQ==&mid=2247483796&idx=1&sn=b96a3bcb188bef8ad97b420cae3d55bf&chksm=f018cb6d26a382267d9fda1f948a5ced5bc98241a19335a2cebbebf8e93ae559ea84eb20aa51", "结构化面试怎么做:能力项拆解､STAR 追问与评分表设计", 2, 9, "四统一框架下从JD拆能力项，给出STAR追问Action、5/3/1评分锚点、多面试官校准与面试官培训流程。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2MDEwMjUzOQ==&mid=2649822516&idx=1&sn=9be05850f56a83f6a764779e9585a686&chksm=f31f6539cd0a8b5ec63c076df98ad14e35945bbb898802a7eed12c6b96e8faf4e37fd468d054", "校招面试官的新标尺——AI 素养､实习履历和四项核心能力", 2, 9, "面向校招面试官更新评价维度，将AI素养纳入评价表，配STAR追问与评分锚点，贴合校招场景的能力项拆解与打分方法。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTA4Njk4Nw==&mid=2247484574&idx=1&sn=d9fe6cf8d09541aaad00992ae3125a21&chksm=f5c2b5b9d75defe8f59e1104f115a4373fbe285ed5ea5505049f7519e606467270e8e26856d8", "人力资源对不同岗位的结构化面试方案", 2, 9, "分行业分岗位结构化面试实操手册，含四维胜任力、行为化题库、STAR追问、五级BARS行为锚点及面试流程与常见误区。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyMzM5MjIwNg==&mid=2247483974&idx=1&sn=22bc79e92b54c1d8f17f5e4ad6592f7f&chksm=e9db336c13d313926d0a12f5c2b88e71525e32cc5c8a6122b0c87643cfebfd26c4df5a71db29", "从一次对话到可复用的AI招聘武器:手把手教你打造｢结构化面试SOP工具｣Skill", 2, 8, "用AI搭建结构化面试SOP工具，含定制面试清单、STAR追问策略、评分表、红线检查与面试记录表模板，可直接复用落地。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2NTA1NTQxMA==&mid=2247484493&idx=1&sn=fa5daddd7390c6321eb79c9fa2150927&chksm=fd35e14c1a241627b32afbb323cd7e8739e272979a7c9f1c958ae86b95b65bda5534fdf8edd0", "面试官评分表上最常见的 10 个偏见,第 3 个几乎人人中招", 1, 8, "梳理评分表常见认知偏差与纠偏动作，强调先记录后解释、先分维度后总评、先独立打分后校准，提升结构化评分一致性。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTUwMzc0MQ==&mid=2247484171&idx=2&sn=591c18e7f176bbbfe03beeb7f269ac51&chksm=f5a8b6882217440bba045576d4167fec044acbef0bb54676a4d93c6a61fe67d79e2cd152914f", "业务面试官总凭感觉打分,怎么校准", 1, 8, "针对业务面试官凭感觉打分问题，给出行为锚点、结构化提问、面试官培训与校准会落地流程，并明确合规边界，实用性强。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDY4NzA0NA==&mid=2247569105&idx=1&sn=ad4dc227fb56a4f3b85e70e8645a3506&chksm=ce2b4b30db068617ae63e3c084e0420b0380e4979ba7cfaa990f7de0e82ca8cd9192620990f1", "【人才选拔】人才选拔不是终点:用入职后绩效,反向校准选人标准", 1, 8, "以入职后绩效数据反向校准岗位画像、结构化问题清单与评分标准，形成选人—验证—迭代闭环，属招聘复盘方法论。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjQzMTQ3MA==&mid=2247484774&idx=1&sn=6109be0bb4ddad55f5c08303225aedab&chksm=f5bbd9d1a82d8941a26c398136b11055dcf63dc2c4a398ce9f60bcf291100d8c976e38ab6047", "《招聘全流程效率》3.结构化面试评分卡", 2, 9, "提供六维结构化面试评分卡、行为锚点分级描述与校准会四轮流程，可直接套用于校招面试官打分与评分一致性管理。", "xz-r05-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMTczOTExNA==&mid=2247508191&idx=5&sn=14941c6474c7c38350c88cc66b88bb72&chksm=97f707c7c642cc1b9e1bfe26aa68b2a98af801c5ff8fa0e3207ea926bba8016dec449cb6b7ec", "Ⅴ､把专业人才做成流水线:标准､规划､获取､使用､激励､发展", 2, 8, "以A公司案例拆解结构化面试五段流程、行为事件访谈与评分锚点，试用期误判由9降到3，含人才标准与复盘实证。", "xz-r05-e"),
    ("https://github.com/vorojar/ai-native-hiring-guide", "vorojar/ai-native-hiring-guide：AI-Native 工程师招聘面试官手册", 2, 9, "AI-Native工程师招聘面试官手册，含14道结构化面试题、初阶/高阶双版本、5/3/1评分锚点与6条否决项。", "xz-r05-e"),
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
