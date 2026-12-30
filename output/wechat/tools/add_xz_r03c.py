# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # 简历筛选标准与效率 / AI简历初筛
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzkxNzg3Nw==&mid=2651486467&idx=1&sn=7c159d5e04fcc6c071c07f101f87418a&chksm=bc93b45dca2084911a5ca388c3dbe1d2052fc81b8209bfffb702486c1d79e0d0632a339b0411",
     "筛1000份简历,HR要3天、AI只要10分钟", 2, 10,
     "华夏基石姜燕芬:智能简历解析四步落地、AI面试三环节与语义匹配阈值,附算法偏见审计及合规边界", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjk5OTIyNA==&mid=2247483815&idx=1&sn=c57cb8ee1095083a8941971dda5c4d65&chksm=f16b706c49f3ef48d3156e9fce1d37961c915ffca419f51374834559d8f38859330d2ca4cb9e",
     "当 AI 美化简历vs AI筛选简历,HR 该如何提高人岗匹配度?", 2, 9,
     "引Gem2026数据:硬技能交AI、软技能当面反向STAR核验,关键岗位建人才画像与行为锚定评分,试用期闭环", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwODMyODQ1Nw==&mid=2247583536&idx=1&sn=1e406423edf2365a42b10fba5210dc6f&chksm=c10049c2a2d51171ce48850ffa30fc7b3d4096475a0091335e13bb9a052afc4fb18a45c6f010",
     "应届/实习生简历筛选与面试关注点", 1, 8,
     "面试官视角:用AI按院校、专业、毕业时间与成绩排序初筛,拆解实习经历与AI能力信号解读及面试追问逻辑", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjQ1ODMwNQ==&mid=2655639707&idx=3&sn=de035fc363054e59182beaedf58adbb8&chksm=bd188bb58a6f02a3a899999bd8304bd096035289623d9e63beaa431ecd1b958f708d9bd17026",
     "网申简历筛选标准", 2, 7,
     "解析网申系统简历评分逻辑:专业完全匹配30分等分档加权规则,揭示ATS初筛打分机制与HR筛选标准", "xz-r03-c"),
    # 人才测评工具 / 性格与认知测评
    ("https://mp.weixin.qq.com/s?__biz=MzI3MDUxNTIzNw==&mid=2247491358&idx=1&sn=e7ff672d72f3922a2245cab6a8b56a54&chksm=ebe0c30ad39e9591870be4c6fa10f3e854e4107767ed090b63d0ad3b3c1d3609b0647b8c76e4",
     "人才测评工具组合应用:从测着玩到测得准", 2, 10,
     "引APA效度数据对比四类测评工具,给出基础劣汰、进阶人岗匹配、战略潜力三层组合模型与选型矩阵、华为三层实践", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzkwODc5MQ==&mid=2651284514&idx=1&sn=778a720d49d1b2d9a50a40dc967c1a54&chksm=bcb5618c2cb38c798a909956e12aeef06cfd41b3a52034de172748894bd593a808b3bb61d92e",
     "行测、性格测试、AI面试轮番上阵……该给泛滥的线上测评体系踩刹车了", 1, 8,
     "评论校招测评冗余与效度稀释,建议砍掉与胜任力无关环节、一次测评多次复用,明确算法仅承担初筛辅助", "xz-r03-c"),
    # 测评实践 / 合规与偏见控制
    ("https://mp.weixin.qq.com/s?__biz=MzkzNzk4MDIyMw==&mid=2247518641&idx=1&sn=332827bfd2a75da65f4187ef2d314841&chksm=c315a6cd4b00a25e290d02055673a3361215e38f4ddb3515796b7467cfd574324090af0ba99f",
     "北方华创北森AI面试官:2万场AI面试,人机一致性超70%,校招减负又提质!", 1, 9,
     "千人规模校招AI面试落地复盘:先做减法再做加法,试点验证人机一致性超70%,标准报告衔接业务复试", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzQ1NTcyMw==&mid=2247485076&idx=1&sn=641c7488b4f18d1075a15b635be0c99f&chksm=f5558dac391ac5dae1f6be6f9d725da81857cf3acf63868fc3542caad5cf97260f746ca41fed",
     "面试选人怎么避免偏见,HR要守住的合规边界", 2, 9,
     "拆解信息、评价、决策三条合规边界,结构化面试包四件套与1-5分行为锚点,每批抽查10%低分简历", "xz-r03-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0MzE2MTczNQ==&mid=2247484201&idx=1&sn=c21addfee719f94b4072406504eb8a3e&chksm=e8deac4fb92e65c46b4ef3e589f4ca687a2e107d7dcba9b74abb466ec3c7f5120be03c9be4ad",
     "AI 筛简历被告上法庭:Workday 案给国内 HR 的三条提醒", 2, 9,
     "由Workday案提炼AI筛简历风控:拒绝需人工签字、留规则与抽检记录、合同细分责任,附20份误杀率自测法", "xz-r03-c"),
    # GitHub 优质仓库
    ("https://github.com/kkisme133/resume-screening",
     "简历筛选 Skill(resume-screening):把凭感觉筛简历变成按规则执行", 2, 10,
     "面向实习/校招HR的简历初筛Skill:岗位画像问卷定门槛、5维100分评分模型、Excel与卡片报告三件套及合规规则", "xz-r03-c"),
    ("https://github.com/hanshan8836/AI-Powered-Recruitment-Platform/blob/main/resume-screening-system/README.md",
     "AI简历筛选系统 - 基于Claude Code Agent(备案-执行-公示)", 2, 9,
     "校招AI简历筛选系统方案:标准先行备案、过程透明、结果公示、全程可追溯三阶段流程,含提示词库与申诉机制", "xz-r03-c"),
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
