# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkxOTYwOTIzNw==&mid=2247485292&idx=1&sn=675a3eb4ba07f4be85b37ba5849c7cb3&chksm=c0babb963ed36bae9fad42b16b3cb267469b5e371e9a4f0de5703bf4bccef9eee2396d7d4b40", "【人力篇·招聘与配置】工具箱@内推激励方案全套模板:从“花钱买简历”到“信任投资”的升维设计", 2, 10, "附四维激励表：基础岗3000-5000元按入职40%/试用期30%/满年30%发放，含伯乐积分、零成本四货币与避坑清单。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxOTI5OTg4MQ==&mid=2247506949&idx=1&sn=529ad353cd667b3b6d474d13e3a05f27&chksm=9655aa80c767e940c219a783ff6428724843f8d51e219c8a8b0fd9a4279b05d730b101eba1e0", "招聘实战:渠道、漏斗与猎头都该怎么用", 2, 9, "给出有效简历成本公式与三层渠道经营、月度淘汰低效渠道机制，及六层漏斗乘积模型、48小时反馈等时限与校招白皮书数据。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NjkyNTYzNw==&mid=2247485411&idx=1&sn=a3db4a72b53fce9d4b61cca29f184982&chksm=ed642d7d6ef107359652ff5f028d8b6d1e10fbac7e59d019eb58b9d17ef0e555466d046115db", "校企合作、技工定向培养,制造企业稳定人才供应链落地路径", 2, 9, "拆出7步落地路径：选校3标准、协议5项条款、课程30/50/20配比、双师共育、月度考核淘汰与顶岗实习师徒制定岗。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk1NzcyMDcxMg==&mid=2247484090&idx=1&sn=5094684be2e46c85ecba31bdfc94231b&chksm=c2a21287912f3f57c98d15f8ac0ee873cbb011af883d5f333a02e1c1dba9c29d6a6167e9c842", "HR专访校园大使雇主视角洞察报告", 2, 9, "给出校园大使三维选拔模型、培训期/进阶期/工作期阶梯赋能、物质+特权双轨激励及院系/社群/个体三层渗透打法。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2OTUzMjU5Ng==&mid=2247490597&idx=1&sn=210cf5cf6cb8477f361a49970c1c2ebf&chksm=cf804d0adc93b31b5a1bf6ab810817b0247678b0cf9904fd9ccf54e1e993a84c1233670653bf", "HR春招前置指南:过年不打烊,年后抢人王", 2, 8, "引前置布局到岗率+42%、周期-35%数据，给节前/节中/节后三段节奏、渠道质量成本复盘与人才池分层激活清单。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTQ3ODA0Mg==&mid=2648732926&idx=1&sn=408bcfdc3994ecfb3ad3bac3bacb5947&chksm=86f11b73616b4cddf87fc6b7dba3f828997d49a30869e05c51e92ba1b568a3638cf63c8a1387", "校企合作,人力公司靠边站?", 2, 8, "梳理中智、红海、兴蜀等真实案例，归纳产业学院共建、订单定向班、AI实训基地、跨企业实训中心等5种校企合作模式。", "xz-r12-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5OTA1OTcyOQ==&mid=2247483853&idx=1&sn=5b05476d9452268de1dea7cf0d1ded60&chksm=97505d5c13c4ede154e58427a63068e33711ab42abc14f1a0e5683866c8a00738c3fcae3fcf1", "从定人、渠道、猎才到留人:写一份让领导觉得专业的校招方案", 2, 8, "给出校招方案五步：预算与指标基线表、线上种草+线下收割渠道组合、宣讲加企微48小时跟进、简历24小时反馈与新人社群。", "xz-r12-b"),
    ("https://github.com/hermes-hq/hodios/blob/main/library/career-hr/hiring/plan-campus-recruiting/prompt.md", "GitHub｜hermes-hq/hodios：校招与应届生招聘规划框架（院校分层、渠道与按来源指标）", 2, 9, "校招规划框架：按转化率倒推目标量、院校分层与社团/校友大使渠道清单、月度日历、offer保温及按来源留存与成本指标。", "xz-r12-b"),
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
