#!/usr/bin/env python3
"""第25轮候选入池（思维类降频策略首轮）。folder 直接使用短代码。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

# (folder短代码, url, title, auth, depth, practical, fresh, fit, note)
ITEMS = [
    # ---- WB ----
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzY5MzI1Mzk4Nw==&mid=2247485770&idx=1&sn=9cf5172d0503cb996d0ac5fcfbbcea66",
     "讲真现在是入局WorkBuddy的好时候（附2026新版教程）", 1, 2, 2, 1, 3, "工作区/权限/模板/多实战项目，入门到精通"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzY4NTQwNzIwMQ==&mid=2247484361&idx=1&sn=4a7002d4b3157f85fac1023344222da6",
     "WorkBuddy高阶指南（2026）：八大层次深度拆解", 1, 2, 2, 1, 3, "448专家/专家团协作铁律/造专家/Skill体系/Mac V5.8.3实测"),
    # ---- IMA ----
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzcwMzM5OTE2MA==&mid=2247484286&idx=1&sn=4367aa718fc18c96b6c3dc5d719d9bc0",
     "五分钟用ima+WorkBuddy搭建个人知识库：从存储到自动执行（附7步）", 1, 2, 2, 1, 3, "7步骤+提示词，三房间模型/自进化/自动化"),
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzcwMzQ1MzE2MQ==&mid=2247483762&idx=1&sn=838ff64414457e2ef0bc29f6c9391476",
     "终于有人整理出来了：ima+WorkBuddy搭建知识库完整流程", 1, 2, 2, 1, 3, "含wiki/AGENTS.md编译流程，Karpathy式知识库实践"),
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzIwMjU1MTU5MA==&mid=2247491179&idx=1&sn=2aecdaa70ea6ea10dea7809765eaf71b",
     "WorkBuddy+ima搭建个人知识库（附完整操作流程）", 1, 2, 2, 1, 3, "子陌原创4672字，六库分工+电脑手机两种存法+四个调用动作"),
    # ---- SKILL ----
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzIyMzAwNTAzNw==&mid=2647662104&idx=1&sn=794d7a4bce73b36693528d6d5cbbb3c9",
     "如何编写一个高可用的Agent Skill？从机制拆解到生产实践指南", 1, 2, 2, 1, 3, "Anthropic规范/三级加载/四步法/git-workflow示例"),
    ("SKILL", "https://mp.weixin.qq.com/s?__biz=Mzk2NDgyMzM0Mw==&mid=2247631676&idx=2&sn=e3edc593423fe803fe48e1bad268e4c6",
     "做出来容易上线难：搞定企业级Agent要先学会评估", 1, 2, 1, 1, 3, "玻璃盒/白盒/黑盒评估+三层证据权重+AWS客服Agent双轨评估"),
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzA4Nzg2NTY2Mw==&mid=2247487226&idx=1&sn=15accf50a3f46be8cdadaed264564d17",
     "6大开源Agent Skills深度拆解：从SKILL.md到脚本工程", 1, 2, 2, 1, 3, "Anthropic/Superpowers/Microsoft等6项目对比+Output Contract+企业自建四经验"),
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzI4MjQ5ODUzNQ==&mid=2247486167&idx=1&sn=1cb1db9ddf3771ecc09a7cbb28bcb929",
     "Agent Skills可复用能力工程（Skill Engineering）深度拆解", 1, 2, 1, 1, 3, "Skill Engineering范式/frontmatter硬约束/跨厂商标准收敛+供应链风险"),
    # ---- CASE ----
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MjM5NTMxMTIwMg==&mid=2650589651&idx=1&sn=65221f926140337b017e0cbc5d0aa122",
     "AI办公提效实战培训复盘笔记：职场人/猎头/老板全套要点", 1, 2, 1, 1, 3, "真实培训复盘：两套提示词框架+五步人机协同+VBA数据安全+分角色建议"),
]

rows = T.load_pool(POOL)
existing = {r.get("url") for r in rows}
added = 0
for folder, url, title, a, d, p, fr, fit, note in ITEMS:
    if url in existing:
        print("SKIP already in pool:", title)
        continue
    f = T.extract_fp(url) or ""
    total = a + d + p + fr + fit
    rows.append({
        "id": len(rows) + 1, "url": url, "title": title, "fingerprint": f,
        "folder": folder, "round": "25",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

T.save_pool(POOL, rows)
print(f"第25轮新增 {added} 条候选，池内共 {len(rows)} 条")
