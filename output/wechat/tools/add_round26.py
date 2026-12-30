#!/usr/bin/env python3
"""第26轮候选入池（应用案例+其他AI为主，思维类降频）。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

ITEMS = [
    # ---- CASE ----
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MzA5MjE5NzQzNQ==&mid=2648186987&idx=3&sn=c5eae727a62419d8ebb939979b2f8692",
     "穿越AI落地的死亡谷：企业数智化转型与降本增效的深度观察", 2, 2, 1, 1, 3,
     "麦肯锡/MIT/德勤数据；六层断点+1·2·4·4·N框架+分行业解析"),
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MzY4OTQ4MjI5NA==&mid=2247483969&idx=1&sn=e922cb976369c0f2fdb6f219c39f4d19",
     "AI数字员工助力中小企业短视频营销降本增效", 0, 1, 2, 1, 3,
     "选题/剪辑/分发/私信/复盘全链路+三笔账+四步落地"),
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MzkzMTUzODA4Nw==&mid=2247503559&idx=3&sn=9ad6ef39b55ae613bbfc854f523fad76",
     "2026年中国AI智能体商业化落地深度研究报告", 2, 2, 0, 1, 3,
     "80%嵌入/31%生产/18%核心；六大场景分级；卖工具转卖结果；取正文最全版"),
    # ---- OTHER ----
    ("OTHER", "http://mp.weixin.qq.com/s?__biz=MzkxMjI2NDc3MQ==&mid=2247781361&idx=4&sn=18dff34860c3b9dd70296f304541fa7a",
     "前沿人工智能安全与治理2026：风险认知与协同治理", 2, 2, 0, 1, 3,
     "世界互联网大会官方报告；五大风险+24国治理就绪度+五项协同；取正文最全版"),
    ("OTHER", "http://mp.weixin.qq.com/s?__biz=MzI3MzY0NTIyMg==&mid=2247501122&idx=1&sn=9bebe0f10041c3f867cd593837e31838",
     "攻防窗口期收紧：OpenAI发布GPT-6 Cyber安全大模型，折射AI安全新走向", 1, 2, 0, 1, 3,
     "81个Firefox漏洞/948个Linux提权；攻防不对称+企业5项挑战"),
    ("OTHER", "http://mp.weixin.qq.com/s?__biz=Mzg3NTMyNzgwNQ==&mid=2247484586&idx=1&sn=f81b762d5012b596dd59b5472d9dc97b",
     "AI标准密集落地：从可信赖到大模型，一文看懂2026新规", 2, 2, 1, 1, 3,
     "GB/T 47507可信赖通则+大模型系列+政务大模型+AI操作系统+人形机器人标准"),
    # ---- WB ----
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzY4OTQwOTY1Mw==&mid=2247487152&idx=1&sn=371eae7135f3f2f288b7d19bd2fff0e8",
     "WorkBuddy必装6个办公技能：Excel、PPT、PDF与发票整理", 1, 1, 2, 1, 3,
     "xlsx/pptx/docx/pdf/storage-analyzer/invoice-organizer+三条使用心法"),
    # ---- SKILL ----
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzcwODQyNzA5NQ==&mid=2247484510&idx=1&sn=0e0d8f14de5ff7f665484831d1782359",
     "WorkBuddy 43个高频提示词：覆盖办公全场景", 0, 1, 2, 1, 3,
     "4大场景43条；每条含边界规则（不编造/异常标记/人工确认卡点）"),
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
        "folder": folder, "round": "26",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

T.save_pool(POOL, rows)
print(f"第26轮新增 {added} 条候选，池内共 {len(rows)} 条")
