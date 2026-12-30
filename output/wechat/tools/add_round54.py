# -*- coding: utf-8 -*-
"""第54轮：AI事业/AI一人公司 关键词候选入池（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzYyMjgxMDMzNw==&mid=2247484340&idx=1&sn=e9d3b49012f031c734978d93d15ed2a2",
     "视角丨李菀:AI时代,思变与机遇  OPC一人公司的成长逻辑",
     "500强高绩效者转身案例/葱花投研与幼师创业者/工具资金场景服务四支柱/C5引擎/低风险创业三步法，演讲实录干净无营销", 9),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "54"
T.save_pool(POOL, rows)
print("round54 added:", len(ROWS))
