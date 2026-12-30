#!/usr/bin/env python3
"""第29轮候选入池（WorkBuddy实操 + IMA协同，收官轮）。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

ITEMS = [
    # ---- WB ----
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzYzNzk5NTQxNQ==&mid=2247484294&idx=1&sn=4448eff17f2c9fc61cdc21d4008c173b",
     "一句话做出公众号：WorkBuddy微排版技能实操记录", 1, 1, 2, 1, 3,
     "六步路径：安装技能/写需求选模型/密钥/生成发布/编辑器微调/导入公众号后台"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzcwMDQ3NDkyNg==&mid=2247483894&idx=1&sn=640ab479a7ade953e1413e25c7d80c5b",
     "耗时一个月整理的WorkBuddy学习路线（附实操案例）", 1, 2, 2, 1, 3,
     "基础设置→单任务跑通→接ima/Obsidian→飞书企微扩展；含跑通判定标准"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzI4NDQ3OTAxMQ==&mid=2247487778&idx=1&sn=e39469628da267f802f78a8c3c21602b",
     "如何用WorkBuddy+飞书快速搭建全自动公众号工作流", 1, 1, 2, 1, 3,
     "连接飞书→搭多维表格选题库→指令写入→批量生成10篇文章；可复制指令"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzA4ODAxMzU3Mg==&mid=2647828122&idx=1&sn=aeb860332dff177b9260dc9b1c742dc1",
     "WorkBuddy保姆级教程：手把手跑通第一个应用（附详细实操步骤）", 1, 2, 2, 1, 3,
     "界面功能全解+4实操：手机远控出2.5万字方案/定时任务/羊了个羊/公司首页"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzcwMzA1ODE5Nw==&mid=2247484653&idx=1&sn=8f39fbde1ba8f59c46605b8fdc6e4014",
     "用WorkBuddy挖出4个藏得最深的功能，效率直接翻倍（附实操）", 1, 1, 2, 1, 3,
     "定时任务/资料库/专家智能推荐/发现菜单；每个含可复制指令模板"),
    # ---- IMA ----
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzAwMjYxNjcwMw==&mid=2456446184&idx=1&sn=b2a1afa1fafc838c62ff4afedb5c2df9",
     "WorkBuddy+ima知识库保姆级教程：从连接、使用到实战项目一步到位", 1, 2, 2, 1, 3,
     "J哥原创；生成写作风格规范/风格润色/素材替换/自动化写作流水线"),
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzYzODg0NjI4Nw==&mid=2247484684&idx=1&sn=a7b044be7964e2c6e712071f0f04c44a",
     "WorkBuddy+ima实战教程：4步搭建自动化知识库", 1, 2, 2, 1, 3,
     "工具分工/建库三件事/装ima+WeChat Article Search/API授权/定时任务；含提示词"),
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
        "folder": folder, "round": "29",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

T.save_pool(POOL, rows)
print(f"第29轮新增 {added} 条候选，池内共 {len(rows)} 条")
