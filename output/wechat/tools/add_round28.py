#!/usr/bin/env python3
"""第28轮候选入池（应用案例实战复盘 + 思维类轻量补漏）。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

ITEMS = [
    # ---- CASE ----
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MzY5MDQ3MjQ3OA==&mid=2247484009&idx=1&sn=a67f1734cb78aca14498d3228e663e4b",
     "10万块做的智能体两个月没人打开：AI落地卡住的从来不是技术（企业AI实战局复盘）", 1, 2, 2, 1, 3,
     "FDE落地完整链路；四卡点/前采/进场/验收报价/企业三档/获客八法；大量量化"),
    # ---- THINK ----
    ("THINK", "http://mp.weixin.qq.com/s?__biz=MzkzNDQ5MzM2Ng==&mid=2247497706&idx=1&sn=1c23af33052f396b876810e5ab32363d",
     "AI时代三大核心能力研究报告：提问力、复杂性与价值判断", 2, 2, 1, 1, 3,
     "WEF/OECD/ETS/MIT/哈佛引用；三者辩证关系+培养路径；认知卸载防线"),
    ("THINK", "http://mp.weixin.qq.com/s?__biz=Mzg5MzA5ODgwMQ==&mid=2247492215&idx=1&sn=d10f9c96bb5c5d1536389812797cc790",
     "李飞飞点破的AI时代底层能力：用认知四象限系统掌握提问力", 1, 2, 2, 1, 3,
     "四象限成长路径4→2→1→3+四步训练+万能三段论+薄厚问题"),
]

rows = T.load_pool(POOL)
existing = {r.get("url") for r in rows}
added = 0
for folder, url, title, a, d, p, fr, fit, note in ITEMS:
    if url in existing:
        print("SKIP:", title)
        continue
    f = T.extract_fp(url) or ""
    total = a + d + p + fr + fit
    rows.append({
        "id": len(rows) + 1, "url": url, "title": title, "fingerprint": f,
        "folder": folder, "round": "28",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

T.save_pool(POOL, rows)
print(f"第28轮新增 {added} 条候选，池内共 {len(rows)} 条")
