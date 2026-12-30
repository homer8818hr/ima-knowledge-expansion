# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI3MTI2ODM5MQ==&mid=2247485295&idx=1&sn=a7030b9d7fdf6dbeeead4f079224ada2&chksm=ebcabb5384cec1fae4cdb7cbd482f26760d5c1ba962b86f2ffda3a6c15169b142b393d588a78#rd", "一文讲透:如何做好校园招聘中无领导小组讨论的面试官", 2, 10, "系统拆解校招LGD面试官角色重构、题目与行为锚定评分表设计、观察记录、多评价者校准、偏差控制、合规与脚本化表演识别。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzODQ5MDY5Ng==&mid=2247486488&idx=1&sn=740cf1c629197b10c1b98ba96ce446fa&chksm=c3b89f464281dac3bd1bbd712e2e8b36178216fcbb67b18a77edcf1bd1fd3e728528fafd20f9#rd", "校园招聘面试—无领导小组讨论面试(含对抗式)", 2, 9, "涵盖LGD五大题型与考察维度体系、六阶段实施流程、评分原则与光环/首因等误差控制，并给出对抗式无领导小组讨论设计。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMjYzNjM2MA==&mid=2247488317&idx=1&sn=9f16a3578f66d4a2337f7b0ce09755ef&chksm=c080ef6e2289a73d3cd4e8e0c0151bc87b7437e72d860356c10c553217a18d47879b38f5cc3b#rd", "校招季破局:HR如何玩转“无领导小组面试”?(附实操指南)", 2, 9, "面向HR的LGD实操指南：两难/资源分配/排序题设计、四步流程把控、角色评判维度与高潜人才案例拆解。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNDgzNTg4MA==&mid=2247543494&idx=1&sn=cba16c451112df2321f4da8d083cbec6&chksm=e991d9aa05f802ab13f7d11661ec257ba4bb63579fc51c6406475ece6607e09619447ab64913#rd", "招聘总监必备:校园招聘全景图", 2, 9, "16模块校招全流程SOP，含在线测评与笔试题库、面试体系设计、面试官认证评分、数据看板与配套工具表单。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxNzc3MzU4MQ==&mid=2247489692&idx=6&sn=647afb9e307010c275542a9188a8f05c&chksm=f80f7184ba2c12b7a5957588e9a47081dcdb42eab33dff394814df6edbbea1f51d9ff4fe58ea#rd", "HR 必看:企业线上招聘笔试怎么做?从出题、防作弊、阅卷到成绩分析的完整流程", 2, 9, "六环节笔试流程、固定/随机/抽题/混合四种组卷、题库容量经验、防作弊按风险分级、合规清单与五个常见坑。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwODI2MDg4NA==&mid=2247484812&idx=1&sn=a4728e22f09037819af01b6c9209b6f6&chksm=f41ba80d6d47f2452bc094a7080b19adf08f64cf6022e97ba15839b0240c036ac7825b0e3818#rd", "招聘笔试外包之后:命题、考务、留档,哪一段责任还在你手上", 2, 9, "从法规视角拆解笔试外包的命题保密、考务留痕、成绩归档责任，给出命题委托、考务记录、授权、归档四张合规单。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxNzc3MzU4MQ==&mid=2247489897&idx=5&sn=bf7033660560945079d8a290b78c2d6f&chksm=f8f2aa297a268bae28eef15630fe1f7e666129910b09b5bacdb42c9d086d7ec62685bae7490f#rd", "大规模校招 & 分散社招笔试:考试云全流程组织、防作弊、AI阅卷对接说明", 1, 8, "对照校招与社招笔试在命题、组卷、并发、防作弊、判分上的差异，提供题库标签、平行卷轮换与ATS对接落地清单。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxNzc3MzU4MQ==&mid=2247489000&idx=3&sn=44a55a7f4ae7172d467279efcbafe6a1&chksm=f80e2411cb5d4b07924cfe3f8f38e82e81ed3a09b9b2e5159f8848db9f2f00f1bb52e88fe621#rd", "企业线上招聘笔试全解:HR 必看的组卷、防代考、监考、阅卷归档落地手册", 1, 8, "覆盖题库组卷、考生接入、分级防作弊、多元阅卷与归档全链路，附万人校招、社招终选、竞聘四类场景配置参考。", "xz-r04-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzOTA1NDYwNw==&mid=2649447433&idx=1&sn=a8aeab4baf2f101a8187d641d5a0bd04&chksm=f076fe357672f6fbb72f8bd543713394538628999385c90e7a6aae9c1d0bb237ff02e3468463#rd", "春招旺季,HR必看的校园招聘全流程实操攻略,速速收藏", 1, 8, "校招全流程实操：线上线下笔试测评组合、AI面试初筛、无领导小组讨论、面试官赋能与院校数据复盘。", "xz-r04-d"),
    ("https://github.com/wangxihua916/Campus-recruitment", "校园招聘·雇主品牌·无领导小组讨论(LGD)实践手册", 2, 8, "校招流程、雇主品牌2W1H主张与无领导小组讨论角色分工、观察员评分表及加减分项，适合HR直接参考借鉴。", "xz-r04-d"),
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
