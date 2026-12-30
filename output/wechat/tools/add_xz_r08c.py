# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # offer毁约处理与风控
    ("https://mp.weixin.qq.com/s?__biz=MzE5ODgyMTY2OA==&mid=2247484044&idx=1&sn=c70d25667137e646cb5a7152504e1752&chksm=97fae63f2afc186ae0578c92a80444fcd33b3118c959b802daf3657f0d54b348ab7e5ed5c4f7",
     "公平,是最被低估的管理成本", 2, 10,
     "已签三方应届生解约复盘:违约金空白下的窗口期赔偿测算、协商解除与放弃追诉条款,对照星宇事件算隐性成本", "xz-r08-c"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDE5ODMyNA==&mid=2247485453&idx=1&sn=b1d134ff177baef630679b71e9b6c4a1&chksm=c3b4aae4f178247a3c9acf8b7e6ab8fc42e0e3d0814cecfd75289cc98d7f65a06e62a84e7522",
     "星宇股份到底做错了什么? 石家庄刘勇律师", 1, 9,
     "律师拆解校招440招107退事件:惩罚性调岗三要素、协商解除N补偿与试用期举证,强调法务风控前置介入", "xz-r08-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzA4MTA1NA==&mid=2247486440&idx=1&sn=1ae8dd49e9b0d604f2b321db8b192687&chksm=f2e6808ceb26dd6517aeea137ab7f2ebcf59d26aba1c53b3631ad7b7446b38d66eb7c58cc8de",
     "校招毁约率偏高,HR先查这三个环节与原因", 2, 10,
     "剖析毁约三时点与三环节排查(岗位说明、签约节奏、预期管理),给出到岗衔接四件事、候补名单补录与违约金FAQ", "xz-r08-c"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NDg3NzkzOQ==&mid=2247485240&idx=3&sn=74ec9163a609d6793885440938a4166c&chksm=cf3dca2492d846c714287b06b4266431480be06103ea838d30a0ffbc0ef9546c82997ab721ed",
     "应届生拿了Offer却不入职?HR如何降低毁约率?", 2, 9,
     "五环节降低毁约率:发offer前确认意愿、信息透明、缩短决策周期、入职前联系与流失复盘,附入职前核对清单", "xz-r08-c"),
    # 补录机制与招聘策略
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NDg3NzkzOQ==&mid=2247485251&idx=3&sn=a957056826e96060da32c17cefcc79b6&chksm=cf05f67b0057cb0c176aef11924001071aee358694e221c953147c563af679aae84e88d4b63c",
     "校招岗位迟迟招不满,HR应该调整哪些招聘策略?", 2, 8,
     "用曝光到到岗六环节漏斗定位卡点,JD拆必须具备与优先考虑两类、优化岗位表达与精准渠道,缩短决策反馈周期", "xz-r08-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyOTg2NTg3MA==&mid=2247494824&idx=1&sn=91a0be0abf641b9372793fdb058b0d27&chksm=c33cf6c06a785fc78527e85c32f11e2ff885bd94c180d8932a9659b6dbb0387da7a5c3fce400",
     "九月校招大战:抢人时代,企业如何高效选对人、留住人", 1, 8,
     "简历筛选打分表与行为面试旺季提效,强调offer阶段精细化维系抵御截胡、真实岗位介绍降低试用期流失", "xz-r08-c"),
    # GitHub 优质仓库
    ("https://github.com/origin-july/recruit-funnel-dashboard",
     "招聘漏斗 · 周度可视化面板(recruit-funnel-dashboard)", 2, 9,
     "面向HR的招聘漏斗周度可视化面板:六环节KPI与周环比、跨周候选人流转追踪、渠道拆分与数据自洽校验脚本", "xz-r08-c"),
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
