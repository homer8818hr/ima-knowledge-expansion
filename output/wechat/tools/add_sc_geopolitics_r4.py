# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "geopolitics"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4ODUyMDI4Ng==&mid=2247483728&idx=1&sn=d388cbb3a5c9f87ded080fb1611a908e&chksm=f20905be4efe1572c820419dcffb51c0e45db39ca0c74e0fd2adac26b865db07d4985758f8e8#rd", "芯片核查风波背后：算力管制与稀土供应链的双向博弈", "产业观察", 9, "三层拆解芯片出口管制与稀土关键材料的双向牵制，厘清稀土在算力链的真实作用，立场中立客观", "geopolitics-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjkwMDU4MA==&mid=2649806944&idx=1&sn=ab3829ed151d332f74618f5f951705c1&chksm=bf3f16aefb330a3964b4966b70254ffc8e07437b17c1f792f5aec777c7c0232492182fa71eaa#rd", "不足一个月！稀土、芯片、锂电出口管制1月10日大限将至", "产业观察", 9, "以2027年1月10日为节点推演温和延期、精准对冲、全面重启三情景及产业链影响，0.1%域外规则解读到位", "geopolitics-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MjY2MTk5Mg==&mid=2247489752&idx=1&sn=dd4953c632d06279b0892dbc15cb9b70&chksm=c1d9013f0d96c7b556a00de1bde470080218c5c0c33b100f3b7f1d36911cf71fdc48299fce60#rd", "美商务部长作证称对华芯片出口管制出现漏洞，为换取稀土供应暂停一项管制规定", "合规观察", 9, "听证会披露50%持股穿透规则被暂停以换取稀土供应，揭示美方芯片管制与关键矿产两难，博弈解读客观", "geopolitics-r4-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS]); rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows); print("done", FOLDER, len(ROWS))
