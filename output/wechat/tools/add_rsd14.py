# -*- coding: utf-8 -*-
"""R14轮：儒释道与中医养生文化"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzU4NjgyNTUwOQ==&mid=2247484912&idx=1&sn=55a59ba960ee29503dc33296b6831460",
     "黄帝内经读书笔记文化底色篇（5151字：儒医孝道/中庸/道法自然/阴阳/释家中道/中西医对照）",
     "55a59ba960ee29503dc33296b6831460"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5MzQ5MzU2Nw==&mid=2247580892&idx=1&sn=cb719fbfb65893c010b283815b94ee9d",
     "从儒释道文化浅观黄帝内经（曹达飞大夫：治未病与菩萨畏因/医道同源）",
     "cb719fbfb65893c010b283815b94ee9d"),
    ("http://mp.weixin.qq.com/s?__biz=MzE5MTYwNjIyNQ==&mid=2247483842&idx=1&sn=185d0e799f70bfd6b5eae480cd8a1f8b",
     "儒释道与生活：以儒修行以佛修心以道修身（三家不可偏废/人生三重境界）",
     "185d0e799f70bfd6b5eae480cd8a1f8b"),
]

rows = [(url, title, fp, "", "R14", "儒释道与中医养生文化") for url, title, fp in items]
T.cmd_add(rows)
print("R14 added:", len(rows))
