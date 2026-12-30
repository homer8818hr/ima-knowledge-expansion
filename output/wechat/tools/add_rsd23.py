# -*- coding: utf-8 -*-
"""R23轮：弘明集佛道论衡续篇"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzkwMTYxNjgyOQ==&mid=2247485145&idx=1&sn=ce64a7f27f2ca5d223aba7fc4dae824f",
     "方广锠：汉文佛教文献学概论·论衡部（弘明集14卷/破邪论/辨正论/广弘明集30卷/集古今佛道论衡/甄正论等全部论衡文献清单+傅奕法琳论争+唐代道先佛后礼制）",
     "ce64a7f27f2ca5d223aba7fc4dae824f"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5NDQ2MTA4Mw==&mid=2247524310&idx=1&sn=ecc746704e71c1435f1ed4b23c07fa3c",
     "刘林魁：破邪论编纂及唐五代版本考（古籍研究第76辑，国家社科重点项目18AZJ003：丽藏本/慧琳本/可洪本版本对照，法琳论文到论著二三十年编纂过程）",
     "ecc746704e71c1435f1ed4b23c07fa3c"),
]

rows = [(url, title, fp, "", "R23", "弘明集论衡续篇") for url, title, fp in items]
T.cmd_add(rows)
print("R23 added:", len(rows))
