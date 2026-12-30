# -*- coding: utf-8 -*-
"""R11轮：弘明集佛道论衡文献"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=Mzk2NDQ5OTY1Mw==&mid=2247497442&idx=1&sn=2bad820046552081b8c2c8d3c8294918",
     "译经辨名与创宗：佛教中国化的文化转译考论（大量学术引注/弘明集广弘明集论衡）",
     "2bad820046552081b8c2c8d3c8294918"),
    ("http://mp.weixin.qq.com/s?__biz=MzYyMTIzNTQyMA==&mid=2247484156&idx=1&sn=ba8965b2cb0623e521a1e62822bffce2",
     "儒释道三教历史辩难系年谱脉络（从牟子理惑论到明清三教合一完整时间线）",
     "ba8965b2cb0623e521a1e62822bffce2"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzNjY0MjE1Ng==&mid=2247483661&idx=1&sn=615c441d31a52307ac74e96fab6cb94d",
     "驳外道说：道教真的辩不过佛教吗（敦煌文书道教诠理答难翻案/论衡记载倾向性）",
     "615c441d31a52307ac74e96fab6cb94d"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyNDY1MDA4NQ==&mid=2247483713&idx=1&sn=853b7d34d792360034541c8bdcda7b0b",
     "佛道辩经：六场架一句一句拆开看（顾欢夷夏论/笑道论/傅奕法琳逐项拆账）",
     "853b7d34d792360034541c8bdcda7b0b"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQyNTAyMg==&mid=2247536314&idx=2&sn=800fc3faa4d94b06f3b503305a98260e",
     "韩焕忠：佛教对中土孝亲观的因应之道（苏州大学哲学系学术论文/契嵩孝论）",
     "800fc3faa4d94b06f3b503305a98260e"),
]

rows = [(url, title, fp, "", "R11", "弘明集佛道论衡文献") for url, title, fp in items]
T.cmd_add(rows)
print("R11 added:", len(rows))
