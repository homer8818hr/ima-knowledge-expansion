# -*- coding: utf-8 -*-
"""R12轮：曾国藩王阳明专文深读"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzY0MDI1MzcxNQ==&mid=2247483927&idx=1&sn=c4f61d33c6b750618b97cf56dd95d5a3",
     "曾国藩的一天：王阳明心学到底讲什么（程朱理学革命对象+冈田武彦王阳明大传心/事/路）",
     "c4f61d33c6b750618b97cf56dd95d5a3"),
    ("http://mp.weixin.qq.com/s?__biz=MzU1NDEzODE3OQ==&mid=2247485377&idx=1&sn=5f870fafbd57da3a0cbedb75a61b74f5",
     "传习录66条先知后行还是行中求知（九问九答+儒释道三家次第印证）",
     "5f870fafbd57da3a0cbedb75a61b74f5"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODQzNDk2OQ==&mid=2247484135&idx=1&sn=a9ef3940bff548ec9fdff3c9b0d2251a",
     "两位半圣贤：孔、王阳明、曾国藩的修身与家国初心",
     "a9ef3940bff548ec9fdff3c9b0d2251a"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNzI3NjgzNQ==&mid=2666688561&idx=1&sn=5590311e4f30bb2c103bd1cbe373860e",
     "胜人者力自胜者强（道德经33章跨学科长文：儒释道+中西心理学管理学对标）",
     "5590311e4f30bb2c103bd1cbe373860e"),
]

rows = [(url, title, fp, "", "R12", "曾国藩王阳明专文深读") for url, title, fp in items]
T.cmd_add(rows)
print("R12 added:", len(rows))
