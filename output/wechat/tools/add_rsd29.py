# -*- coding: utf-8 -*-
"""R29轮：三教合一思想史学术"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzAwMzU5MDcyNA==&mid=2742850787&idx=1&sn=383e879e385751e993f3dd9f700f0836",
     "汤一介：论儒释道'三教归一'问题（施舟人之问——中国为何无宗教战争/理论基础：包容调和性/政策基础：三教论衡制度/信仰基础：神灵崇拜多元化）",
     "383e879e385751e993f3dd9f700f0836"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5NjgyMjYyNw==&mid=205305044&idx=3&sn=82e75110e87136a1957a8ada2a9a68cb",
     "'三教合一'观念的返本开新（《四库全书》仅8次且全在元代后/卜正民元代起源考/晚明彰显+民间宗教倾向/颜元批判/亨廷顿文明冲突下的榜样意义）",
     "82e75110e87136a1957a8ada2a9a68cb"),
    ("http://mp.weixin.qq.com/s?__biz=MzU0MTYxOTI0MQ==&mid=2247508935&idx=1&sn=5390483f4a14ceba826ee9ded943f5e2",
     "张志刚：儒释道三教合流与佛教中国化——德清'三教会通'观念的思想史意义（憨山崂山十年/融通教观/佛法以人道为镃基/三世论断：不知春秋不能涉世·不精老庄不能忘世·不参禅不能出世）",
     "5390483f4a14ceba826ee9ded943f5e2"),
    ("http://mp.weixin.qq.com/s?__biz=MzI3NDQyNzAzMw==&mid=2247490743&idx=1&sn=a86325337ee420571f7ac0b494d28996",
     "说'三教'(2)：从'三教'之概念到'三教合一'之思想（三教概念三国前无考/梁武帝三教同源/任继愈三分类与潘桂明三阶段说/南北朝调和论谱系）",
     "a86325337ee420571f7ac0b494d28996"),
]

rows = [(url, title, fp, "", "R29", "三教合一思想史") for url, title, fp in items]
T.cmd_add(rows)
print("R29 added:", len(rows))
