# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "industry"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkxMDQyNjc4NQ==&mid=2247485012&idx=1&sn=4c33f4bb88d883ee2588d9e3e0e3d71b&chksm=c01eb40b1d00825daabdac8bba2f2f3715e37ddb94ed82ec083ec9068d24352620aa81e4be86#rd", "昇腾950DT上线、摩尔线程两万卡点亮：国产算力这一周集体交卷", "振华观点", 9, "以单周两次规模化交付切入国产算力从芯片验证转向系统级交付的新阶段，产业链机会分层清晰，声明不构成投资建议", "industry-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2NzYyMDgyOA==&mid=2247529885&idx=3&sn=ea4a04f384640430188cb14a39d4854f&chksm=ebfab6f82cdfc178edb77bc1f99adbb83e94c5aa39543f026d7fb2b2d92b065209fc0b366ff8#rd", "2026年半导体存储器行业发展情况与未来发展趋势", "行业研究", 8, "WSTS与IDC多源数据梳理存储器产业链分类、AI超级周期成因与国产厂商份额突破，行业趋势科普扎实", "industry-r4-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS]); rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows); print("done", FOLDER, len(ROWS))
