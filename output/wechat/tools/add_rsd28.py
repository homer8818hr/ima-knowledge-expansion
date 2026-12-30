# -*- coding: utf-8 -*-
"""R28轮：四书学与儒家经典学术"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MjM5MTIwNTI1OA==&mid=2651758206&idx=2&sn=aff90d777d91a6afb7cdcaf850e99844",
     "《四书》的成立与儒家经学的更新（中国社会科学报：佛教'以佛治心以儒治世'分工挑战/汉唐经学训诂化禄利化局限/四部经典功能定位：大学定规模论语立根本孟子观发越中庸求微妙）",
     "aff90d777d91a6afb7cdcaf850e99844"),
    ("http://mp.weixin.qq.com/s?__biz=MzYzODcxMTgzMw==&mid=2247484006&idx=1&sn=7efce850710b09d78bc60e0589f3d59f",
     "从'课外书'到'必读经'：四书的逆袭（理学札记：五经时代到四书时代/儒佛心性起点关键分别——四端vs清净自性/范仲淹二程朱子挖掘大学中庸/延祐复科制度化）",
     "7efce850710b09d78bc60e0589f3d59f"),
    ("http://mp.weixin.qq.com/s?__biz=MzI1MjM3MjEzOA==&mid=2247488981&idx=1&sn=39ee4cc3028b0a582386c3ae41e1e77f",
     "刘强《论语新识》雍也篇·最根本的学问是对自己有办法（不迁怒不贰过为己之学/程颐《颜子所好何学论》全引/蕅益大师评/钱穆下学上达互参）",
     "39ee4cc3028b0a582386c3ae41e1e77f"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg2Nzc0NzQxMw==&mid=2247505450&idx=1&sn=61742d3755e8fcda3bca4ea48ded8612",
     "宋立林：从中华元典的'四书'到东亚经典的《四书》（光明日报2026：元典时代对轴心时代的反思/邹鲁文明东方雅典/东亚儒学共同体三条件：体系化经典化制度化）",
     "61742d3755e8fcda3bca4ea48ded8612"),
]

rows = [(url, title, fp, "", "R28", "四书学与儒家经典") for url, title, fp in items]
T.cmd_add(rows)
print("R28 added:", len(rows))
