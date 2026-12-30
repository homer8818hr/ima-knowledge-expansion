# -*- coding: utf-8 -*-
"""R27轮：碧岩录逐则校点系列"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247564585&idx=4&sn=216abfe4c2caccfbf4f8cfd7dc9e00c4",
     "明尧《碧岩录》校点·第十三则巴陵银碗盛雪（提婆宗七返论辩考据/雪窦颂古逐句/附杨曾文《碧岩录》简介：大慧宗杲焚板考）",
     "216abfe4c2caccfbf4f8cfd7dc9e00c4"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzNjM1MjY5Mw==&mid=2247488769&idx=1&sn=87440657b7e59b2248ae9f1cd08d6130",
     "《碧岩录》第三十四则仰山不曾游山（史文校注版：雪窦举古+圆悟评唱+颂古逐句著语+8条禅宗语汇注释：落草之谈/不惜眉毛/没量大人）",
     "87440657b7e59b2248ae9f1cd08d6130"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247559185&idx=3&sn=ddf0b209c79df292fc745c46510b2eb5",
     "明尧《碧岩录》校点·全书百则总目录+四篇原序+第一则圣谛第一义（梁武帝问达摩全则评唱逐句，工具索引价值）",
     "ddf0b209c79df292fc745c46510b2eb5"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzNjM1MjY5Mw==&mid=2247488364&idx=1&sn=3ee7d65ef261d4cb14cf3f994a112bda",
     "《碧岩录》第七十五则乌臼屈棒（史文校注版：宾主互换机锋全则+15条注释：提持/平展/四宾主/回互/肘后符/轻衣拂石劫）",
     "3ee7d65ef261d4cb14cf3f994a112bda"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzNjM1MjY5Mw==&mid=2247487385&idx=1&sn=8f3508b70435777a68b62d60046c59f7",
     "《碧岩录》第三十五则文殊前后三三（史文校注版：无著文殊金刚窟公案全则+16条注释：顶门眼/野盘僧/盏托起源考）",
     "8f3508b70435777a68b62d60046c59f7"),
]

rows = [(url, title, fp, "", "R27", "碧岩录逐则校点") for url, title, fp in items]
T.cmd_add(rows)
print("R27 added:", len(rows))
