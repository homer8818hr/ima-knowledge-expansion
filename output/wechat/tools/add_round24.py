#!/usr/bin/env python3
"""第24轮候选入池（人工复核后写入，round=24）。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

# (folder_code, url, title, auth, depth, practical, fresh, fit, note)
ITEMS = [
    # ---- AI工具-workbuddy ----
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzY5OTUxNDY5Mw==&mid=2247483676&idx=1&sn=1f761ec0bb78737d40dd7f13e4498020",
     "WorkBuddy最新保姆级教程：界面、配置、4个实操案例一次讲清", 1, 2, 2, 1, 3, "实操详尽：重命名/活动方案/销售报表/小游戏"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MjM5MjMyODIzMg==&mid=2652309162&idx=1&sn=a1373442124b80510326e6f9cd12900c",
     "20分钟快速上手WorkBuddy：腾讯的桌面智能体工作台，真的能帮你干活", 1, 2, 2, 1, 3, "5个实战：文件整理/数据分析/录音转写/海报/自动化简报"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=Mzk4ODUwMDAxNg==&mid=2247490381&idx=1&sn=7b4b5bd54f352a7fa4010ee20d813ae0",
     "练完15个实操应用案例你的WorkBuddy就牛了", 1, 2, 2, 1, 3, "15个案例+43提示词+模板+自动化状态机；与候选#8疑似同源，保留本篇"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzY4NzQwNTg3Mw==&mid=2247485003&idx=1&sn=15dec9a52d57a20cb6c687d8a801d05c",
     "WorkBuddy落地应用实操案例！10个适合新手操作手把手教学", 1, 2, 2, 1, 3, "10个落地案例，含WorkBuddy+ima知识库授权步骤"),
    # ---- AI工具-IMA ----
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzA5MzY2NzM0OA==&mid=2650375042&idx=1&sn=29b5e5488951c1b008743b7111b0b46f",
     "ima知识库小白入门教程：从0到1打造你的第二大脑", 1, 2, 2, 1, 3, "枫哥原创，涵盖安装/建库/问答/标签/Copilot/工作流"),
    ("IMA", "http://mp.weixin.qq.com/s?__biz=MzI1MzA5MDg4MQ==&mid=2649282106&idx=1&sn=d4b8700bbb43a28308cf9d138464eb8b",
     "资料存满了内存却没真正用上？ima知识库搭建你的第二大脑", 1, 1, 2, 1, 3, "教学场景实战：八大入口/问知识库/共享库/三个避坑"),
    # ---- AI应用案例 ----
    ("CASE", "http://mp.weixin.qq.com/s?__biz=MzkxMTMyOTg4Nw==&mid=2247531812&idx=3&sn=cd645ebde41483dc1b8f644fe61b437c",
     "场景能力第26期：AI化身新帮手 助力企业降本增效", 1, 2, 1, 1, 3, "工业数字员工落地：降本30%/1人=6人/异常处理8倍提速"),
    ("CASE", "http://mp.weixin.qq.com/s?__biz=Mzg5MTg5NDkyNA==&mid=2247483939&idx=1&sn=b9e9a285c6aff79b174e4d2bc9e89e00",
     "AI智能体辅助工作实践体会及案例分析——基于腾讯WorkBuddy", 1, 2, 2, 1, 3, "6个真实案例+三问筛选+安全边界，深度长文"),
    # ---- Skill+提示词+工作流+方法论 ----
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzIzODU0NjI4OA==&mid=2247490510&idx=1&sn=059aeb839b46e80aa20b30fa0fdada94",
     "AIGC培训教程7.3 动手搭建你的第一个智能体：提示词、工具调用与MCP", 1, 2, 2, 1, 3, "Coze/Dify双方案+MCP/A2A+避坑，实操性强"),
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=Mzg3NTg5NDY2MA==&mid=2247485041&idx=1&sn=3635bceedb19ce0ca4ac367ac7e304ff",
     "ai-agent教程-09 MCP模型上下文协议", 0, 2, 2, 1, 3, "MCP协议深度拆解：角色/传输/JSON-RPC/错误码/可观测性"),
    # ---- 其他AI相关内容 ----
    ("OTHER", "http://mp.weixin.qq.com/s?__biz=MzY4MzQ3NTI0OA==&mid=2247496678&idx=6&sn=422d4571f8c51766c696932318e1c19e",
     "2026多模态人工智能基础模型平台市场报告：市场规模与行业前景", 2, 2, 0, 1, 3, "行业报告解读，全景/竞争格局/价值链/细分市场"),
]

rows = T.load_pool(POOL)
existing = {r.get("url") for r in rows}
fp = T.load_fp()
added = 0
for code, url, title, a, d, p, fr, fit, note in ITEMS:
    if url in existing:
        print("SKIP already in pool:", title)
        continue
    f = T.extract_fp(url) or ""
    total = a + d + p + fr + fit
    rows.append({
        "id": len(rows) + 1, "url": url, "title": title, "fingerprint": f,
        "folder": T.FOLDER_CODE[code], "round": "24",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

# 清理遗留候选#8：与本次WB「15个实操案例」疑似同源，保留内容更完整者
for r in rows:
    if r.get("id") == "8" and r.get("status") == "candidate":
        r["status"] = "rejected"
        r["note"] = (r.get("note", "") + " [第24轮判定：与新入池15案例篇疑似同源，保留后者]").strip()
        print("REJECT #8 同源清理")

T.save_pool(POOL, rows)
print(f"第24轮新增 {added} 条候选，池内共 {len(rows)} 条")
