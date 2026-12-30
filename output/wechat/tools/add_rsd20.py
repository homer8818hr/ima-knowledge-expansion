# -*- coding: utf-8 -*-
"""R20轮：从容录碧岩录逐则解读"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzYzNzA2MzczNg==&mid=2247484806&idx=1&sn=7dbd64f1bb43b3f4197827f2d92e3e81",
     "从容录第一则逐则解读：世尊升座默然（白槌点示+易传寂然不动感而遂通互参+动静知止+万松评唱，儒释相通范本）",
     "7dbd64f1bb43b3f4197827f2d92e3e81"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5MDk4NDU1Nw==&mid=2247489143&idx=1&sn=e4a56508098d3550912b400f5a383279",
     "从容录053黄檗噇糟逐句疏解（引庄子轮扁斫轮/歧路亡羊/墨子染丝+苏格兰人谬误辨析+碧岩录第11则对照）",
     "e4a56508098d3550912b400f5a383279"),
    ("http://mp.weixin.qq.com/s?__biz=MzUzODQzMjU5OQ==&mid=2247492039&idx=1&sn=bc18ac10eae5053a3e147b9040de606c",
     "看话参禅溯源表详解18：万松老人与高峰原妙（引卍续藏原文+禅要三要/大信根大愤志大疑情+参活句不参死句考据）",
     "bc18ac10eae5053a3e147b9040de606c"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247571216&idx=4&sn=50f4de97314456ba242c86d44dd62158",
     "明尧居士校点《碧岩录》第四十六则镜清雨滴声（垂示+著语+评唱+雪窦颂 + 杨曾文碧岩录文字禅源流考/大慧宗杲焚板）",
     "50f4de97314456ba242c86d44dd62158"),
    ("http://mp.weixin.qq.com/s?__biz=MzI4MTQ4Mzc5NQ==&mid=2247488541&idx=1&sn=e56b2df10b559de4a5ea4b94d3f3827e",
     "《碧岩录》洞山无寒暑处（垂示/公案/评唱/颂古全文+白话译文，曹洞五位回互正偏接人+战国策韩卢逐块典源）",
     "e56b2df10b559de4a5ea4b94d3f3827e"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwNDYzMDYxNw==&mid=2247487080&idx=1&sn=55ef9ebcb7d2550e03605b8fdbd30eb7",
     "《碧岩录》第一则武帝问达摩全注（廓然无圣/真俗二谛+生僻字典故解析+白话直译+只履西归公案考辨）",
     "55ef9ebcb7d2550e03605b8fdbd30eb7"),
    ("http://mp.weixin.qq.com/s?__biz=MzU3MDc0NDIxOA==&mid=2247484481&idx=1&sn=721074ffe2c189201a15a677bd95d551",
     "碧岩录：长庆有三毒（佛果圜悟克勤垂示评唱+雪窦颂古，如来二种语/聋人争得闻/死水不藏龙公案）",
     "721074ffe2c189201a15a677bd95d551"),
]

rows = [(url, title, fp, "", "R20", "从容录碧岩录逐则") for url, title, fp in items]
T.cmd_add(rows)
print("R20 added:", len(rows))
