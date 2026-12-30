# -*- coding: utf-8 -*-
"""R22轮：佛教孝道与孝经会通"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=Mzk0OTc2Mjc5Nw==&mid=2247494922&idx=1&sn=f4db9eb9c1dbabab52809f4736502218",
     "彭华：试论佛教伦理与道教伦理的儒学化（西华大学学报2010，五戒配五常/契嵩孝为戒先/目连戏/大足石刻父母恩重经变/智旭世间出世间孝）",
     "f4db9eb9c1dbabab52809f4736502218"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxOTEyODg2MA==&mid=2658665319&idx=1&sn=ee7de5da6ec3398d71ffc649c0777805",
     "萧放：亡灵信仰与中元节俗（文史知识1998，上古秋尝→梁武帝盂兰盆会→道教三元节，儒佛道三教合流民俗考）",
     "ee7de5da6ec3398d71ffc649c0777805"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzMjYzNzIwOA==&mid=2247485225&idx=1&sn=7833d85eb5d3bf72c0c19841805839b1",
     "黄崑威：儒佛会通视域下的孝道观——明教契嵩辅教篇孝论研究（大运河佛教文化研讨会论文，仿孝经体例/从孝经到孝僧/北宋排佛背景）",
     "7833d85eb5d3bf72c0c19841805839b1"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwMjA3MDI5OQ==&mid=2247489457&idx=1&sn=46d0b3f17eeb94d465a6178659fc353b",
     "吴孝斌：儒禅会通之禅宗孝道——以六祖惠能与契嵩孝论为例（学术研讨会论文，鬻薪养母/临终报恩/孝名为戒/禅门清规孝道仪轨）",
     "46d0b3f17eeb94d465a6178659fc353b"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5ODU4NTA2MQ==&mid=2247490684&idx=1&sn=32b59a909706d33d0013684305f4b5d0",
     "邓莹辉马利远：两宋儒禅关系的演变及对僧诗创作的影响（长江大学学报2025，智圆契嵩宗杲儒佛会通/僧诗儒学化/忠孝节义淑世精神）",
     "32b59a909706d33d0013684305f4b5d0"),
]

rows = [(url, title, fp, "", "R22", "佛教孝道与孝经") for url, title, fp in items]
T.cmd_add(rows)
print("R22 added:", len(rows))
