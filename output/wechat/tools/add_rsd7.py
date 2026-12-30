# -*- coding: utf-8 -*-
"""R7轮：禅宗五家七宗与佛道关系史"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MjM5Mjc2OTU3Mw==&mid=2654009273&idx=2&sn=eec9192a591657a37d7910fa2bfcec23",
     "参禅五家七宗（灵隐寺官方法脉梳理）",
     "eec9192a591657a37d7910fa2bfcec23"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyNDIzODYwNw==&mid=2247483816&idx=1&sn=7a766343ed460a3a53bba58d3fdaeb23",
     "略说禅宗五家七宗（五家宗风：敲唱/互换/函盖截流/方圆默契/一切现成）",
     "7a766343ed460a3a53bba58d3fdaeb23"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0NjY2NjM3NA==&mid=2247486670&idx=1&sn=83bb639e976d59f5c9358a3f884be28d",
     "一花开五叶之禅宗五家七宗（各宗传承+日韩传播史）",
     "83bb639e976d59f5c9358a3f884be28d"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5NzQ4MDQyOQ==&mid=2247483711&idx=1&sn=e50bbfa511ef41a8a06f7e4b798c4439",
     "三教之争：佛教怎么在中国争出自己的位置（牟子理惑论到契嵩辅教编）",
     "e50bbfa511ef41a8a06f7e4b798c4439"),
    ("http://mp.weixin.qq.com/s?__biz=MzA5ODE3OTUxNA==&mid=2649100206&idx=1&sn=a1a5aa763e249819f0d8a087afe8f5bb",
     "儒释道三者关系：冲突与融合（学术长文）",
     "a1a5aa763e249819f0d8a087afe8f5bb"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwNTI3Mjc4NQ==&mid=2247485333&idx=1&sn=37d47711070c0d321e019058774c94bf",
     "佛道之争(一)：北朝佛道斗争史（太武帝灭佛/夷夏论/三破论）",
     "37d47711070c0d321e019058774c94bf"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQzNjI5Mw==&mid=2247483683&idx=2&sn=21e9e374330289f7146640093e0146ad",
     "佛道之争与佛本之争：汉藏文化现象比较研究",
     "21e9e374330289f7146640093e0146ad"),
]

rows = [(url, title, fp, "", "R7", "禅宗五家七宗+佛道关系史") for url, title, fp in items]
T.cmd_add(rows)
print("R7 added:", len(rows))
