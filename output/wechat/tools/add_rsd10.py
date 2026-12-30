# -*- coding: utf-8 -*-
"""R10轮：五家七宗各宗专史"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzkwMjY2NjMxMA==&mid=2247485270&idx=1&sn=0717acc266b0bb0257dd04f1e5225532",
     "碧岩雅集033临济佛法大意（碧岩录卷四公案+临济禅风三玄三要四宾主体系）",
     "0717acc266b0bb0257dd04f1e5225532"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0OTg2MzU4MQ==&mid=2247488826&idx=1&sn=2788a5437eeb51951e7efd8b7e57a683",
     "《碧岩录》导读（版本源流/七种善本/核心主旨/禅门第一书/日本茶道影响）",
     "2788a5437eeb51951e7efd8b7e57a683"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247571560&idx=4&sn=bbefe6869a0408f5b04dda78b94a80f7",
     "明尧居士校点碧岩录第五十三则百丈野鸭子（附杨曾文文字禅考据）",
     "bbefe6869a0408f5b04dda78b94a80f7"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwOTY4ODE5Mw==&mid=2247551376&idx=1&sn=4bf1850336766c790b91ae046c840538",
     "曹洞宗与道家思想的义理同源与范式重构研究（12条参考文献/临济近佛曹洞近道）",
     "4bf1850336766c790b91ae046c840538"),
]

rows = [(url, title, fp, "", "R10", "五家七宗各宗专史") for url, title, fp in items]
T.cmd_add(rows)
print("R10 added:", len(rows))
