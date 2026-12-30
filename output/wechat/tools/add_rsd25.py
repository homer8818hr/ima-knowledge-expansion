# -*- coding: utf-8 -*-
"""R25轮：碧岩录文献与文字禅学术"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzkyMjM5ODk5Nw==&mid=2247493172&idx=2&sn=eb2b2d0ab488cfda484b9a120034a549",
     "《碧岩录》原序四篇全文：普照序+方回万里序+周驰序+三教老人序（原始文献：'圆悟说经之心大慧讳说之心'成毁之辨核心文献）",
     "eb2b2d0ab488cfda484b9a120034a549"),
    ("http://mp.weixin.qq.com/s?__biz=MzIxNTU2NjQzNQ==&mid=2247484403&idx=3&sn=831d1076eecb49159d4108850befcdda",
     "《碧岩录》：一部被亲手烧毁的天下第一书（纵横向研究综述：烧书始末/五层结构解剖/文字禅演进四阶段/碧岩录vs五灯会元/含8条信息来源）",
     "831d1076eecb49159d4108850befcdda"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwMzU2MzY5Ng==&mid=2650678055&idx=1&sn=01d15db21d02a48664bf0fc63725dbed",
     "圆悟克勤的《碧岩录》与文字禅的泛滥(2)：学术长文（巴陵吹毛剑全评唱解读/文字禅合理性辩护/引马端临·卡西尔·忽滑谷快天）",
     "01d15db21d02a48664bf0fc63725dbed"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3ODI4OTI4Ng==&mid=206117819&idx=2&sn=d29caae2acfc23b724e1203245e64724",
     "禅宗灯录谱系工具资料：24种灯录完整清单+碧岩录/从容录/无门关/宗镜录结构总介绍（含大正藏册号）",
     "d29caae2acfc23b724e1203245e64724"),
]

rows = [(url, title, fp, "", "R25", "碧岩录文献与文字禅") for url, title, fp in items]
T.cmd_add(rows)
print("R25 added:", len(rows))
