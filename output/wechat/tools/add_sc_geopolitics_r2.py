# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "geopolitics"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI3MTM4NTgyMw==&mid=2247500772&idx=1&sn=d3ca2bdf2c30d6923e67cc6afb32348a", "光刻机之前还有一道卡,EDA国产替代,进程到哪了?", "半导体产业观察", 10, "以通俗类比讲清EDA在断供博弈中的卡位逻辑,系统梳理三巨头份额、2019-2025三轮断供拉锯、模拟/验证/数字后端分层替代进度与国产厂商攻坚格局,科普加产业深度视角。", "geopolitics-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4Mzc5NzYyMg==&mid=2649914727&idx=1&sn=ff5de0427f954c8f4b8a39b3d5226575", "工业皇冠闪耀的明珠-光刻机 凯鼎 · 产业瞭望:半导体系列", "凯鼎·产业瞭望", 8, "从光刻机分类、发展史、核心子系统到全球市场格局,以及美日荷出口管制与国产替代窗口做体系化科普,覆盖产业链安全且与技术封锁深度绑定。", "geopolitics-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyODcxMjkyMA==&mid=2247492676&idx=1&sn=f39de045e823a1f8d3a6bcb0f53cd1a2", "深度丨复盘日美芯片战争,地缘政治的博弈对产业的影响", "AI芯天下", 9, "系统复盘日本半导体举国崛起至被美日半导体协议、100%关税与扶持韩国打压的完整脉络,并以日鉴中梳理美国对华三阶段遏制,属产业与政策视角的地缘博弈深度文。", "geopolitics-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjUyMTcyMA==&mid=2247483766&idx=1&sn=60c457d8deb94285b32ffea260c84890", "中美贸易战2.0:关税已经不够用了,芯片、稀土和供应链登场", "经贸观察", 10, "按时间线科普2018—2026年贸易战从关税升级到芯片管制、稀土与关键矿物博弈的演变,逐条解释政策工具与产业影响并附公开政策参考,中立客观无荐股导流。", "geopolitics-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
