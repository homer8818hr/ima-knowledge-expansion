# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "geopolitics"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzk1Nzg4Nzg2MQ==&mid=2247498034&idx=1&sn=ef808d8b67143cdcc57f616d390cc197&chksm=c2325eb63956d1bff11152d6a90ed70d7cf9f45404bccc0989e241b83ef49d6ec601af56dc41#rd", "【战略深解读】“扼喉点”？美国对华芯片战略布局的成效、困境与展望", "未署名", 10, "万字长文基于《扼喉点》《芯片战争》梳理美对华芯片管制从实体清单、小院高墙到H20-H200反复的完整时间线，客观分析扼喉成效与技术阈值漏洞，无导流", "geopolitics-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDA5MjU5OA==&mid=2247485182&idx=1&sn=4419abefebc577b3e728263ea056ae1d&chksm=c5a1506acd3677fe46c33624e311bd61bd2f2eec3530eb4c986cb4070deed71e9d3e2a02bf6f#rd", "芯片战争1——如何破局芯片卡脖子问题", "史诗级韭菜", 9, "以《芯片战争》为线索梳理BIS管制十年政策变化与高端芯片全球化分工，用会员制俱乐部类比解释卡脖子逻辑，产业地缘科普无荐股", "geopolitics-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjI0NjAxNA==&mid=2247486278&idx=1&sn=1076f0964dc83594da7f66bb9b165613&chksm=f11cbd19dabd085d1e8812e2cc918ab35a9f6d0fef8399702b17e9b142613df80cc8cc8e6e0b#rd", "方寸硅片，搅动百年大国博弈：读懂《芯片战争》，看懂今天的科技角力", "未署名", 9, "大白话梳理美苏冷战、美日厮杀、台积电代工革命、中美博弈四回合，含EUV光刻技术科普，历史纵深与科技博弈解读兼具", "geopolitics-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MjI3Njc0NTk4MQ==&mid=2650597335&idx=2&sn=b4f08ea32d20942e3bd29f47f0e6fa17&chksm=b6a477d79a03aeff2366f86c052bc262986d1b6afbb5961dd1e5c2891e96e7cc79aabdd95f4d&scene=27", "存储双雄崛起，中国半导体突围", "21世纪经济报道", 9, "深度复盘长鑫跳代研发逆势扩产、长江存储Xtacking架构突破，结合合肥国资144亿与武汉1600亿国家存储器基地，以新型举国体制视角看国产替代进展", "geopolitics-r5-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
