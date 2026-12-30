# -*- coding: utf-8 -*-
"""R16轮：明清三教合一民间教派（三一教/林兆恩/民间宗教研究）"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MjM5MTczNDk2MA==&mid=2649829545&idx=1&sn=d527978459003e1626c6be608963b207",
     "李志鸿：中国民间宗教研究30年（一）（学术综述：格鲁特/陈垣/吴晗/李世瑜/马西沙/林国平三一教研究脉络+文献清单）",
     "d527978459003e1626c6be608963b207"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzMjE2MzI1NQ==&mid=2649655162&idx=1&sn=923bad6ff2270fd5da2929762a13beaa",
     "唐哲嘉：林兆恩三教合一论与阳明心学关系考辨（苏州大学，闽中王门/道一教三/归儒宗孔即宗心，大量原典引注）",
     "923bad6ff2270fd5da2929762a13beaa"),
    ("http://mp.weixin.qq.com/s?__biz=MzU0MTYxOTI0MQ==&mid=2247507943&idx=1&sn=41e0f2fb8e3252efe3f366a3c823a377",
     "洪修平：三教合一之语的出现与流行略考——兼论与全真道三一教的关系（世界宗教研究2024年第10期，国家社科重大项目成果）",
     "41e0f2fb8e3252efe3f366a3c823a377"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxMDczOTcxNQ==&mid=400284326&idx=4&sn=46c8489b2dc42b4d411bc8d0dee2dcdc",
     "林兆恩与三教合一论及其九序心法（三一教创立背景/抗倭救灾义举/16种全集版本考/九序心法完整九序）",
     "46c8489b2dc42b4d411bc8d0dee2dcdc"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNTg1Njg1OQ==&mid=2247501970&idx=2&sn=f6d5da4d768c2773170d2f8e56f3fdc4",
     "张克伟：读林国平《林兆恩与三一教》（渭南师专学报1994，四要点：非非三教/三教一致/三教合一/归儒宗孔）",
     "f6d5da4d768c2773170d2f8e56f3fdc4"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxMDczOTcxNQ==&mid=2648153942&idx=6&sn=7eec2c0ce7b1851f3a84687f5654f8ef",
     "夏午之音：林兆恩先生对孔子思想的继承与发展（归儒宗孔/四书五经18万言阐释/未始仁/道一教三与儒教体制）",
     "7eec2c0ce7b1851f3a84687f5654f8ef"),
]

rows = [(url, title, fp, "", "R16", "明清民间教派与三一教") for url, title, fp in items]
T.cmd_add(rows)
print("R16 added:", len(rows))
