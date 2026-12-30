# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTYzOTcwMw==&mid=2247526300&idx=1&sn=70604ceb1f0e42c012209b61e9f273b3&chksm=ce804b865cb07223fbab0a2def3d534ea97d1ca39663fc29e2236fd6021a2d5463fd3627ecd6#rd", "妙计时刻 vol.149  你的校招 EVP,还停留在几年前吗?", 2, 9, "剖析旧校招EVP失效原因，提出意义感与生存感平衡、薪酬透明、AI工作方式、招聘体验即品牌等六调整方向。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTYzOTcwMw==&mid=2247524414&idx=1&sn=48c54c2fbcb6e24130fb37ce211313f4&chksm=cefddc0474c92c974bbbf5eb638cfb8e53947e4214ca33210e0eded888b95280de2427ddafd5#rd", "卷起来了 vol.152  校招季,EVP终于要“见真章”了!", 2, 9, "总结EVP融入校招六方向：把愿景拆成人话、做强招聘到入职体验、说清用人要求、长期品牌资产与字节案例。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTY4NjI5Mg==&mid=2247483850&idx=1&sn=926a08d51a7e57f254b198ff51f1b986&chksm=f1ed7d9a2b6dc3543f85193028627b0d78990aead5886e7407494a1a9343570113ada177ffef#rd", "校招中的雇主品牌-秋招总结,看这个就行了", 2, 10, "以人才决策旅程七阶段复盘雇主品牌，建立活动表现/人才影响/业务价值三层归因、ROI矩阵与效果评估仪表盘。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTY4NjI5Mg==&mid=2247483845&idx=1&sn=37d2608599639651314486f8ff1cb8a0&chksm=f14b1f53dffd8d83b442f80583603b9a4923333004d2b0c6222f0c89c080bf3055886091c0a5#rd", "校招中的雇主品牌 - 避免让应届生选offer像开盲盒", 2, 10, "提出企业主动公开八类关键信息、覆盖决策影响圈，落地OFFER UNBOXED应届生Offer透明计划与效果评估指标。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2OTUzMjU5Ng==&mid=2247490575&idx=1&sn=076a30a771a5d5c3423fe8970dd41c88&chksm=cfe96c2175048e0807dc88ea0e0ed5d8c879aa028575712dec0d5402ec2aa1c433712f170c0d#rd", "小公司如何在校招中PK大厂?雇主品牌形象的快速树立", 2, 9, "中小公司差异化定位与低成本落地：视觉/内容/口碑三维度搭建、校招全流程渗透、目标院校与私域人才池运营。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTYzOTcwMw==&mid=2247525385&idx=1&sn=33886a65f516438d47c73bed0d57fb61&chksm=ce5aafc1fde1b7469ddfb470dab77a19003cfd0cbb2a9c58958bd53dd00dd768e46d19edcfc6#rd", "妙计时刻 vol.137  员工故事不是“温情素材”,而是候选人下决定时的助推器!", 2, 8, "面向校招内容营销：按候选人关切设计员工故事、匹配官网/JD/Offer各触点，建立可复用员工故事库。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MTA5Njk0MA==&mid=2247494623&idx=1&sn=78f51e9d5dbc9f3dc7d3426cd6ecf6c6&chksm=fc9d5d0dc44a506f1359f2325419b139e80f9042be155f63ed3e5e4a33082268a434262dd88d#rd", "为什么名校光环的管培生流失率最高?校招踩坑经验全盘复盘", 2, 9, "复盘名校管培生高流失成因：打杂式轮岗、价值锚定错位、导师无激励，给出实战攻坚、导师绩效挂钩与破格提拔对策。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5ODYxMTMzMQ==&mid=2247483817&idx=1&sn=f9f44a138211c8d7751eeec8b543cdd3&chksm=9707581efc1da06b94680dabaa5253a8b29f9bad0eb78710086b7000085b13fa9737f08a1ffb#rd", "字节跳动管培生轮岗制拆解:3个核心设计,HR能直接抄", 2, 9, "拆解项目制任务、360即时反馈、轮岗导师制三大支柱，附12周轮岗周期、双周轻反馈、决策日志与晋升挂钩动作。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjg2NjQ4OA==&mid=2247499049&idx=1&sn=529a375295e3d25e23ce5258c4da451f&chksm=f1f9a08f15cb19c7746a71a0e9f5f05397fbc3f31d3f1fb5313253699a70d26711c6642f04b3#rd", "管培生招聘,为什么中小企业更容易输在细节上?附22份实用工具(建议收藏)", 2, 9, "中小企业管培生甄选全流程SOP：需求分析、人才画像、简历筛选、LGD与结构化面试、录用决策及候选人体验细节。", "xz-r09-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMzIyNjgyMQ==&mid=2247561163&idx=2&sn=2ba09c1232b1be439dec36755a03f59d&chksm=c0a1937bf159f1f8224ca41e46f81ee3261a93edf31d49b693169a0942ff921d11bb5aa7967f#rd", "管培生培养计划:轮岗导师项目实战", 2, 10, "管培生培养系统工程：三类培养目标、画像先行、先宽后深轮岗路径与三不原则、双导师制、项目实战及评估定岗。", "xz-r09-d"),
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
