# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3NzE5NTg1OQ==&mid=2650823776&idx=1&sn=6998c5dacd59f4866a846f0d8d34b6ba&chksm=85c83203ccb4ab12b5e253ee97f4728ca5b5a06a8bd17676cc9f9e4767dc2f31a72587ee0c5b", "命题技巧：国有企业招聘笔试与面试命题技巧", 2, 10, "西三角署名：国企非人事考试口径，五大岗位族×三级分层收敛5-6项行为锚点，区分校招社招命题权重。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNzk3NTI3OA==&mid=2247493467&idx=3&sn=231de700350f7c25039882be9591054b&chksm=9a04a73a261bb9f9e4dac29bfba1330a0a0fc5433344a2f9958bb8c14716d80de4bf2c36edcc", "知识干货：国有企业人力资源管理《百问百答》(二)", 2, 9, "国企招聘实操：需求论证会删歧视条件、考官库随机抽取含回避、STAR面试录像存档受纪委抽查。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNTA4NDYwNg==&mid=2454611783&idx=1&sn=f4e4fdeeb1d64177e8545367107f5d55&chksm=8d1a2309e6c6cfe65b2267e1118ec77c7e4dc71d971b6c5f28a882d7c94b8a6e3e986335f5dc", "春招的名额，12月就该锁定了", 2, 10, "25人需求拆三笔、12-3月时间表，寒假实习3-4周真实项目+导师津贴+三项考核，留用率50%-60%。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyMzc2OTA1NA==&mid=2247486720&idx=1&sn=a6c154db21ba07bf5f68182bc095d63e&chksm=fbaf8e7c14e1712129fff973e4f266c2d86b4dbf9f154988df61da58f4735e343bbd8ce5a173", "方正研究丨大学生毕业即转正，“实习协议”挡不住事实劳动关系", 2, 9, "李弘晟律师以冯某案拆解：毕业后续签实习协议仍认定劳动关系，判违法解除赔偿，附裁判要点。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDM5Mzc1NQ==&mid=2247483786&idx=1&sn=affcc89aba6de4a2e9ccda2a01ef3ffb&chksm=c589409e62c39e25264a468dcbcba53b4bca437331f9b9376f6ea0d7bbc89d437d9e6351061d", "“实习生”纠纷16个疑难问题解析(上)", 2, 9, "企业实习协议要点：明确“实习”字样、期限、补贴非工资、存录取通知书复印件，解析二倍工资起算点。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NTQ3MjM4MQ==&mid=2649513728&idx=1&sn=10959b2ba2459d9a520e6909e9785054&chksm=bf924e742ddb8b2ec9018f811a8b3760e2b0d6f84920ad2f9b6078d21599dfac838c75a34b79", "出海22年，苏州金龙的国际化人才培养实践", 2, 9, "张莉建署名复盘：海外150国/业务占比60%，针对校招新人流失，以“小步慢跑”建国企国际化人才培养体系。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NjU1MTk3NQ==&mid=2651407663&idx=2&sn=52cbc19600cc8a26aadc425d21f75576&chksm=8583e86d8306bef25a9a508034793bb4533f6a3a5638d23a1a205432e1789e43ff83db0018f6", "2026年HR公认的海外学历，到底看重什么？", 2, 8, "HR视角：中留服认证为国企/事业单位/大厂校招网申硬门槛，区分认证效力与真实能力评估。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwODYzODUxMg==&mid=2247500696&idx=1&sn=d6d9e44cc92272081ac377f9a850c190&chksm=c16f3f94be7353b4caca03be8c8a47ba23e8f034db4cc34aba3c94715c857a3a10b72737b170", "央国企实习转正真相：实习经历、考核结果和正式名额到底有什么关系", 2, 9, "拆央国企实习类型、考核清单（考勤/质量/导师评价/答辩/排名）与编制、统考等正式名额约束。", "xz-r19-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwODYzODUxMg==&mid=2247500674&idx=1&sn=3236f90cd98a60a5612ff4b5827e41f2&chksm=c128464955122b4c4d7b9f9ae008ea790951246339edb9fd325ef385f616dbca29644049e08b", "严把人才准入关口 应届生需读懂央国企政审与背景审查规则", 2, 8, "央国企政审审查重点含基本信息/学历/奖惩/违法违纪/家庭成员，涉密财务岗从严，需档案材料一致。", "xz-r19-d"),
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
