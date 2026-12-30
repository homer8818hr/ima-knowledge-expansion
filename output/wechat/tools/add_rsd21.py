# -*- coding: utf-8 -*-
"""R21轮：明清民间宗教宝卷研究"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzU0NDczNzA1Ng==&mid=2247556820&idx=1&sn=c7405236bc980b0174b98e2648547cc4",
     "《聊斋志异》注释中的地名辨析（学术文，罗祖罗梦鸿/罗教五部六册/无为教四支组织系统/桃花洞苦悟十三载文献互证）",
     "c7405236bc980b0174b98e2648547cc4"),
    ("http://mp.weixin.qq.com/s?__biz=MzYyMjQ1MzI2OQ==&mid=2247484991&idx=1&sn=411b3eae4bfb5451a45a6b4df644b7e7",
     "涉县娲皇宫崇祯元年李永明摩崖题刻田野考察报告（2026新发现：四重断代/罗教本源论神格论修行论终极论四层教义/晋冀交界唯一实物）",
     "411b3eae4bfb5451a45a6b4df644b7e7"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwNTA5ODkwOQ==&mid=2651070619&idx=1&sn=bae95d8d79cdd015bdc462e081fa91f0",
     "盖建民：濮文起先生与中国民间宗教文献整理研究新进展（大理大学研讨会发言：宝卷经卷放回教派传统+由整理走向思想史+三点启示）",
     "bae95d8d79cdd015bdc462e081fa91f0"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMTAxNzY1Mg==&mid=2247564914&idx=2&sn=f5c8eb932c3981e2f7315275e00c3e4b",
     "《中国民间宗教通史》书荐与完整目录（濮文起150万字，国家社科重点项目：无为教五部六册/三一教/宝卷思想宫殿/天地门教经卷）",
     "f5c8eb932c3981e2f7315275e00c3e4b"),
    ("http://mp.weixin.qq.com/s?__biz=MzU1MTQ0OTQyOA==&mid=2247484575&idx=2&sn=3d76ab251059f83cdacb63bddd3518a4",
     "濮文起专家学者介绍及完整论文著述清单（宝卷学发凡/罗清论/三教应劫总观通书再探等百余篇学术索引）",
     "3d76ab251059f83cdacb63bddd3518a4"),
]

rows = [(url, title, fp, "", "R21", "宝卷与民间宗教研究") for url, title, fp in items]
T.cmd_add(rows)
print("R21 added:", len(rows))
