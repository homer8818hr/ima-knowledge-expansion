# -*- coding: utf-8 -*-
"""R17轮：周易与丹道关系（严格排除算命风水）"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQ3MTg3OQ==&mid=2247537936&idx=1&sn=da4e7e46e3ca3582bb51c6ab5a435eb1",
     "太极与丹道：《周易》在道教内修中的神秘力量（系统梳理先秦道家易→汉代道教→宋元明清内丹易学，四库全书+上虞县志+武当山志史料，四大应用领域）",
     "da4e7e46e3ca3582bb51c6ab5a435eb1"),
    ("http://mp.weixin.qq.com/s?__biz=MzUxMTQ3MTkzMQ==&mid=2247493148&idx=1&sn=b5763ae0f475ef917deb0aee753da1d2",
     "张韶宇：王道渊内丹易学略说（生命哲学研究2022年第2期，大道心易说/朝屯暮蒙说/抽坎填离说/性命混融说，曲阜师大副教授）",
     "b5763ae0f475ef917deb0aee753da1d2"),
    ("http://mp.weixin.qq.com/s?__biz=MzkxNzIwOTc5Mw==&mid=2247512408&idx=1&sn=301423bc01a8ec1eaf48030c7a93d608",
     "王沐：道家丹道修炼的起源和发展（行气玉佩铭/楚辞远游→参同契→南北宗丹统考，南宗先命后性与北宗先性后命辨析）",
     "301423bc01a8ec1eaf48030c7a93d608"),
    ("http://mp.weixin.qq.com/s?__biz=MzUxMTQ3MTkzMQ==&mid=2247494205&idx=1&sn=e22ead1f79312a7839479dc378b225f3",
     "章伟文：先天图、先天学与道教丹道之关系考察（周易研究2014年第2期，北师大教授，邵雍先天图源自陈抟参同契考辨）",
     "e22ead1f79312a7839479dc378b225f3"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQyNTAyMg==&mid=2247530234&idx=1&sn=8131a3c4ee415f44a236293ab7a42844",
     "中国宗教研究年鉴2001-2002道教论文资料目录（含周易参同契丹道易学/七日来复易学与道教文化/性命先后辨析等百余条学术索引）",
     "8131a3c4ee415f44a236293ab7a42844"),
]

rows = [(url, title, fp, "", "R17", "周易与丹道关系") for url, title, fp in items]
T.cmd_add(rows)
print("R17 added:", len(rows))
