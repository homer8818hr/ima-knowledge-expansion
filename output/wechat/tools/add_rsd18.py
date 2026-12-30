# -*- coding: utf-8 -*-
"""R18轮：佛教孝道与在家修行"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzUzOTA4MzQyNA==&mid=2247488501&idx=1&sn=6e423066e3a110f58f4eb551f78629b3",
     "血脉即法脉：大乘佛教圆融智慧与华夏文明的历史实践（真俗不二/烦恼菩提不二/自利利他不二三重义理+法家族传承+居士行持+母系法脉四类实证+数字时代传承守正）",
     "6e423066e3a110f58f4eb551f78629b3"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQyNTAyMg==&mid=2247534377&idx=1&sn=db60c043bfd4b87e3b04bc2668b9d89d",
     "侯广信：《提谓波利经》对宋代禅宗之影响——以契嵩儒佛融合论为例（佛学研究2020年第2期，五戒配五常与孝道、敦煌写本P.3732，国家社科基金项目）",
     "db60c043bfd4b87e3b04bc2668b9d89d"),
]

rows = [(url, title, fp, "", "R18", "佛教孝道与在家修行") for url, title, fp in items]
T.cmd_add(rows)
print("R18 added:", len(rows))
