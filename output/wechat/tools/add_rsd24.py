# -*- coding: utf-8 -*-
"""R24轮：三教经典现代诠释与跨文化比较"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzA3MDEzMjA1MA==&mid=2651618059&idx=2&sn=83017fabe29899d09fa474274585337f",
     "杜维明：儒家哲学的现代转化——谈二十一世纪的儒学（新儒家代表，儒学第三期/思孟心学性善论/轴心文明对话/精神性人文主义/启蒙心态反思）",
     "83017fabe29899d09fa474274585337f"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk3NTgxNTUxNg==&mid=2247484866&idx=1&sn=1c807047c621251979f119e7e363b8c1",
     "宗教互鉴视域下道教理念的跨文化传播与本土化融合（格义与创造性转化/禅道交融/伊斯兰以儒诠经/利玛窦合儒，跨宗教比较学术框架）",
     "1c807047c621251979f119e7e363b8c1"),
]

rows = [(url, title, fp, "", "R24", "三教现代诠释") for url, title, fp in items]
T.cmd_add(rows)
print("R24 added:", len(rows))
