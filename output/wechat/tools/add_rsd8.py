# -*- coding: utf-8 -*-
"""R8轮：周易哲学解读"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzAwMDU2OTcyMw==&mid=2651136083&idx=2&sn=35856580894770170c98cf55bfc91906",
     "《周易》中蕴含的创新智慧（光明日报杨德科：变易/革故鼎新/日新盛德）",
     "35856580894770170c98cf55bfc91906"),
    ("http://mp.weixin.qq.com/s?__biz=MzYzOTY4MDU1Mg==&mid=2247484586&idx=1&sn=f2f5a409b02e7d28224cc64b03654f93",
     "读懂《周易》：拨开占卜迷雾（经传结构/阴阳八卦/四大哲学精神）",
     "f2f5a409b02e7d28224cc64b03654f93"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNzI3NjgzNQ==&mid=2666685932&idx=1&sn=425519aae3408ace2a7fa6684d2307a7",
     "乾坤并建：自强不息厚德载物的精神源流与哲学意蕴（学术论文式）",
     "425519aae3408ace2a7fa6684d2307a7"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg4MDg4ODAyOQ==&mid=2247489966&idx=3&sn=a4d7068714a90ab8532c13d74c291865",
     "自强不息的三重涵义（意志力/主体性/恒久性）与厚德载物",
     "a4d7068714a90ab8532c13d74c291865"),
    ("http://mp.weixin.qq.com/s?__biz=MzI0MjM1OTI2Nw==&mid=2247485335&idx=1&sn=0b5f50c8b92aa885be61e42d0b486fb4",
     "《周易》乾坤二卦全文逐爻详解（张居正映照乾卦/历史人物对照坤卦）",
     "0b5f50c8b92aa885be61e42d0b486fb4"),
]

rows = [(url, title, fp, "", "R8", "周易哲学解读") for url, title, fp in items]
T.cmd_add(rows)
print("R8 added:", len(rows))
