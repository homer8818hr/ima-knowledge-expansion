# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDE3MTQ4NA==&mid=2247484595&idx=1&sn=50839fdbdeb55d1e0c0e96472c3099a4&chksm=f47a4687ea9e0cf5c76964dd2979142ef5eead4191983a8a980214e29226d75806fd46e0064b", "【人玉·术】HR工具箱｜招聘数据分析看板搭建教程", 2, 10, "给出8项核心指标公式、3张表字段架构、7个转化率公式、标准漏斗参考值与4类瓶颈阈值、渠道ROI实战数据表。", "xz-r18-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxNjc1MTM5Ng==&mid=2247484136&idx=1&sn=7c4bfbf39dfc5b7879a98da418e3c9ec&chksm=c038343f5afd2f74d1305048d3708ce5730abe6b554ffce4539ee8cd5b0bccc2479f426072cd", "面试时惊为天人，入职后一言难尽", 2, 10, "建立面试-入职绩效对照库A/B组数据，给半年回溯3问、试用期通过率考核权重10%-20%/目标85%及胜任力模型迭代4步。", "xz-r18-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNDgzNTg4MA==&mid=2247543616&idx=2&sn=68b0920a2f4f9116e90994cf87110135&chksm=e909e2ab3ea6b81b6f77a4b09cbfff2d640b50077ec8fd070d03c36e34b9c75fdf8f6de1eee5", "招聘总监必备：校园招聘全景图", 2, 10, "MODULE14列7项校招漏斗指标公式与参考目标（到面率>75%、Offer接受率>85%、留存>85%）及周监控/月复盘/季决策机制。", "xz-r18-c"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5NTAwNDA5NQ==&mid=2247486542&idx=1&sn=9d9b32f2c7489c33359a39e293d74189&chksm=c1b3d9eea039eeb7524d3d22ac4080a393fc5bf37159c2d42d9a3dd4af75bb288cfb69330833", "HR 人效入门第一课：别再拿人均营收糊弄老板，8个人效指标一次性讲透", 2, 9, "明确人数口径（简单/加权平均）、全口径人工成本与分部门有效产出，含5诊断维度、行业参考区间及指标联动判断法。", "xz-r18-c"),
    ("https://github.com/ShadowGaoxing/tom-hr-skill/blob/main/references/hr-analytics.md", "tom-hr-skill｜HR数据分析完整指南（招聘指标公式、目标值与Dashboard设计）", 2, 9, "含招聘8项指标公式与目标值（简历转化≥10%、Offer接受率≥80%）、诊断框架、招聘看板分层设计及数据治理要求。", "xz-r18-c"),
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
