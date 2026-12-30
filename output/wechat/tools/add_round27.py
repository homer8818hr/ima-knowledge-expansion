#!/usr/bin/env python3
"""第27轮候选入池（WorkBuddy连接器/MCP + Skill提示词 + IMA架构方向）。"""
import ima_tools as T

POOL = T.POOL_DEFAULT

ITEMS = [
    # ---- WB ----
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzIzNjM2NTYxMg==&mid=2247531882&idx=1&sn=c4aabccfbffeb40ee9997e99a336147b",
     "用AI操控QGIS：WorkBuddy+QGIS MCP全流程实战", 1, 2, 2, 1, 3,
     "80+API；插件安装到自定义连接器；7步实操 extraction筛选重投影导出；执行验证闭环"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=Mzk0ODY3MTMzOQ==&mid=2247496737&idx=1&sn=e6494e50bfc0ca740ba3b8030727c2c3",
     "WorkBuddy连接器(MCP)让我实现公众号写作热点自由保姆教程", 1, 2, 2, 1, 3,
     "品薇原创；预置连接器+自定义MCP配置+用户级/项目级区别+GitHub找选题素材卡"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzI2NTg2NzE1Ng==&mid=2247499686&idx=1&sn=ce21ce5c77ae7078e5fea9bb9777110d",
     "WorkBuddy & ERP MCP安装与使用教程", 0, 2, 2, 1, 3,
     "ERP MCP连接+Token安全+统计口径确认+结果页筛选导出+3个操作案例+常见问题"),
    ("WB", "http://mp.weixin.qq.com/s?__biz=MzcwMzM1ODAzOQ==&mid=2247483798&idx=1&sn=fc46b890737209e5b32ab27aa099f640",
     "WorkBuddy入门教程(五)：连接器(MCP)，让AI真正进入工作流", 0, 2, 2, 1, 3,
     "MCP=连接器本质；三类能力+预置/自定义+4大实用场景+5条安全原则"),
    # ---- SKILL ----
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzIwMjU3MDAzMw==&mid=2247487440&idx=1&sn=321a45230ba4b5df42e9fee3252956e7",
     "2026提示词工程(Prompt Engineering)实战指南", 1, 2, 2, 1, 3,
     "5大黄金法则+预填/CoT/链式+GPT-5.6时代减法艺术+排错诊断表"),
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=Mzk2NDcxMDEwOA==&mid=2247483922&idx=1&sn=f8538fb121aa17106e81f6a49b946a45",
     "LangChain提示词工程全指南：从角色设定到结构化输出", 1, 2, 2, 1, 3,
     "系统提示词四要素+Few-shot+Pydantic结构化输出+完整代码示例"),
    ("SKILL", "http://mp.weixin.qq.com/s?__biz=MzA5NzU3Mzc1Nw==&mid=2247497860&idx=1&sn=9caef21941438577e40a5df823fde9c1",
     "十二章：零基础学AI之提示词工程进阶与上下文工程", 0, 2, 2, 1, 3,
     "思维链/结构化输出/迭代优化/自洽性/上下文三层次；含4个对比实例"),
    # ---- OTHER ----
    ("OTHER", "http://mp.weixin.qq.com/s?__biz=MzAxMjQyMDY3Ng==&mid=2247485160&idx=1&sn=945c21b4972c292587496579f0a3747e",
     "企业级RAG全流程：从知识入库到检索增强生成知识地图", 1, 2, 1, 1, 3,
     "七层知识地图；三代架构/离线入库/在线检索/生成/工程治理/扩展技术"),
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
        "folder": folder, "round": "27",
        "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
        "status": "approved", "date": "2026-11-27", "note": note,
    })
    existing.add(url)
    added += 1

T.save_pool(POOL, rows)
print(f"第27轮新增 {added} 条候选，池内共 {len(rows)} 条")
