# -*- coding: utf-8 -*-
"""R9轮：文人儒释道修养"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzU5MjQ2Njk0OQ==&mid=2247485014&idx=1&sn=95bc0a8c11694afbbe0ad237fe47aad5",
     "菜根谭解密：儒释道三教合一（蔡志忠著节选：陶渊明/白居易/苏东坡文人三教交融）",
     "95bc0a8c11694afbbe0ad237fe47aad5"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwNTQ4Mjc2MQ==&mid=2247484339&idx=1&sn=c883db62a9d7b3dff9c5f4e6331b84d4",
     "苏轼——此心安处是吾乡（黄州蜕变：融儒道释重建精神家园/诗风嬗变）",
     "c883db62a9d7b3dff9c5f4e6331b84d4"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk2OTAxODMyNg==&mid=2247496034&idx=1&sn=6476f01ebeaa21b7360afcbe6c9025d5",
     "东坡与佛印的文禅灵魂对话（学术文含15条参考文献/文人禅/三教合一注脚）",
     "6476f01ebeaa21b7360afcbe6c9025d5"),
    ("http://mp.weixin.qq.com/s?__biz=MzUzMzUyODQ4Mw==&mid=2247486014&idx=1&sn=f672a65c53a7aa1af26799d6567bc95d",
     "苏东坡的佛缘：从轻慢不信到参禅悟道（宝月大师/安国寺/南华寺/前世说）",
     "f672a65c53a7aa1af26799d6567bc95d"),
    ("http://mp.weixin.qq.com/s?__biz=MzYyMjkwOTUxMg==&mid=2247483659&idx=1&sn=232ebc36623d0b71b1f5d5a9c2922542",
     "佛僧寺禅缘牵子瞻：苏轼与佛家寺庙禅师交往系统梳理",
     "232ebc36623d0b71b1f5d5a9c2922542"),
]

rows = [(url, title, fp, "", "R9", "文人儒释道修养") for url, title, fp in items]
T.cmd_add(rows)
print("R9 added:", len(rows))
