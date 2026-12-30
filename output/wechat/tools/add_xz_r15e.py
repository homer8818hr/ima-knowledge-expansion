# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTI3NzA0NA==&mid=2247484661&idx=1&sn=0038f0d9e7d282e4af899a4ae39fec65", "2027届秋招面试怎么面?这套面试题库HR直接抄", 1, 10, "按技术/运营/销售/通用分岗设三轮题库，每题列考察意图、评估要点、优质表现与风险信号，含限时实操与AI必问模块。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwOTE3NDI2Mg==&mid=2247484800&idx=1&sn=b37faf7daf414f4123f98f46f728ff9a", "【人玉】术面试技术多轮面试与决策校准:录用决策的客观化方法", 1, 10, "给出1-5分行为锚点写法、候选人原话记录、评分独立封存、决策校准会三段式与有条件录用出口，附11条一页纸清单。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjgzNTEzNw==&mid=2247484505&idx=1&sn=31886d394dcae9f00c200ba392be05fa", "面试评分表:别写「沟通能力,4分」", 1, 10, "演示推动力/抗压每维度写定义+3分合格线+5分优秀线，一题一维度配听什么，合议先念记录、分歧最大先谈、用人经理最后说。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3MjMwOTkyMA==&mid=2247484176&idx=1&sn=34553f093f13748a90a651964d01d906", "校招:判断容易,校准很难", 1, 10, "用可训练性/学习速率/动机可持续替代存量评估，给卡点追问、承接反馈三反应、硬底线+加权不取平均+指定决策人写风险机制。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNzUxODU4Mg==&mid=2649547962&idx=1&sn=6fcecdb4dd33f47ffb79e10b20a41184", "HR 面试总靠感觉?一张表搞定", 1, 9, "六维权重评分卡(专业能力25%等)配1/3/5分行为锚与一票否决，24小时内独立填表再校准，附STAR追问与三个坑。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4Mzg5ODg2NA==&mid=2247485283&idx=1&sn=43c4a114344099515b616525d0eb28f6", "HR 面试官认证:一套让招聘不翻车的体系", 1, 9, "面试官管理/运营/认证三段体系：五条红线、45分钟流程、六类话术、A+~F面评评级与24小时纪律，引效度r=0.51。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzE3MDI4Nw==&mid=2247501508&idx=1&sn=5ac6bcf9e2a45182455d8d2d4316302d", "43道题32分,招人这道关不能只留一个人", 1, 9, "以国网43题32分切入四层失真，给按岗位价值分层的决策机制、三项能力+一页纸+评分锚点，强调录用理由留痕可复盘。", "xz-r15-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTM5NjcyOA==&mid=2247483715&idx=1&sn=ee162c614bb4c065a3e08e006495b070", "HR 面试干货告别凭感觉招人,用好这套面试技巧,精准识才", 1, 8, "面试前3项准备与STAR提问、5大认知偏差对策、40-60分钟流程节奏表，面试后集体校准会按行为证据统一意见。", "xz-r15-e"),
    ("https://github.com/xiaciyiding24/tencent-meeting-hr-interview/blob/main/references/scoring-rubric.md", "GitHub｜多维度评分标准(Scoring Rubric)：岗位分级权重、1-5分锚点与硬否决门", 2, 9, "初/中/高级四维度权重表、1-5分红黄绿行为锚、4级Verdict阈值、硬否决门、加权算例与多轮聚合及偏差控制。", "xz-r15-e"),
    ("https://github.com/morehao/agent-skills/blob/main/skills/resume-griller/references/answer-and-scoring.md", "GitHub｜答案键与评分(answer-and-scoring)：四级锚点与判定优先级", 2, 9, "每题4/3/2/1四级锚点(★及格线)、五维度权重、优先级判定规则、事实风险独立记录与200字三段面评草稿模板。", "xz-r15-e"),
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
