# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "primer"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTM3NTYwNg==&mid=2247483656&idx=1&sn=7fc5f8eeab11206e430cc8f8294e5b47&chksm=f2fc06f601b32f342368d4767feb02005b5735c5405718fb4f6e2cfc65be847a998c754b67e7#rd", "一文看懂半导体全产业链：从沙子到芯片完整链路，收藏备用", "产业科普", 8, "思维导图式讲透上游材料设备、中游设计代工封测到下游终端的全链路，入门友好；尾部关注导流轻微，主体扎实扣分保留", "primer-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzQyMzQzMQ==&mid=2247484207&idx=2&sn=d2ec0bd164036c19224981d4dfcf1fea&chksm=f593874ce37c5373ad4af9faf30199af796e306957b080292065cc630e6ba4e30b8549221cb4#rd", "芯片只看几纳米？一文读懂先进封装的重要性", "硅基与硝烟", 9, "用平房拉电线对比摩天大楼电梯讲透2.5D/3D封装与Chiplet、HBM内存墙，类比生动的科普标杆；文中含股票代码标注已折价", "primer-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3ODc1ODQ3MQ==&mid=2247487403&idx=1&sn=003b697356082d7766db2a8433f489ee&chksm=cef74438efbcb48bffe439ac5022bd6989376f288234d6834f3bdabd04b067ed372e59be8e19#rd", "先进封装产业链，一文读懂半导体必不可少的那些设备", "科技汇", 9, "说人话拆解先进封装OSAT、设备、材料、IP四大板块及代表企业，明确纯技术科普不构成投资建议", "primer-r4-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS]); rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows); print("done", FOLDER, len(ROWS))
