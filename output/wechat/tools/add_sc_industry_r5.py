# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "industry"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI2ODQ2NTI5Nw==&mid=2247483823&idx=1&sn=de2f03b8dbf7adeaf42537c9784304a0&chksm=eb7ed9f1b9d9e19bf1b8b79ff9b58cb4b65aff22f97ea1b00857e9ab65d3b018da4f952b2ff6#rd", "衬底价格暴跌近八成，设备厂商却在狂欢：碳化硅大尺寸竞赛是突围还是豪赌？", "未署名", 9, "以350毫米碳化硅激光剥离切入，摊开乐观方/谨慎方/结构分化三方观点与衬底价格两年跌64.5%-79%事实，明示不构成投资建议，产业趋势科普扎实", "industry-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MzQ3MjQ2NA==&mid=2247485068&idx=1&sn=d8bceb11f306064a060470059d7b10d7&chksm=fd2000d4b5e566c6b2354cbcadc92bb8ce7a8da0b950e676f0bd01843a827f59d98045ae4d76#rd", "2026 存储芯片产业全景报告：全球格局、国产厂商与技术趋势", "未署名", 9, "按NOR/NAND/DRAM/主控/模组五大板块梳理全产业链，含DRAM工作台、NAND仓库、NOR启动盘通俗类比与2026Q1份额数据，产业链入门友好", "industry-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NzEzODU0Mw==&mid=2247524045&idx=3&sn=e42027df3ff892579ecd56688188d4c6&chksm=cfbaa36498640d4ecb8dbf6ee554437f4af3c2b5eb55ccf5a0d6f5120cf085102abe0e0e6b97#rd", "CSEAC 2026现场直击：国产半导体设备从“能用”到“好用”，供应链迭代进入深水区", "时代商业研究院", 8, "展会一线调研，从量产落地、先进封装增量、零部件补短板三维度看国产设备升级，附不构成投资建议声明，产业视角客观", "industry-r5-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
