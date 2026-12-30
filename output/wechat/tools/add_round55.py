# -*- coding: utf-8 -*-
"""第55轮：Agent编排与MCP生态深挖（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzY5OTM4Mzk0MA==&mid=2247484139&idx=1&sn=f325d60b3a4ac2d812b33508c4bd692e",
     "ClinicalAgents:基于双记忆的临床决策多智能体编排(KDD 2026)",
     "港理工/港科大学术论文深度解析：MCTS动态编排+双记忆架构（工作记忆/经验记忆）+证据缺口回溯机制，含完整消融与效率数据，多智能体编排前沿", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA3NTk0MTgwOQ==&mid=2454278741&idx=1&sn=febf8bcd9c9bd8baedcb0603b2c83796",
     "CrewAI:多智能体团队协作编排框架全解",
     "44K star框架系统解析：Agent/Task/Crew/Flow四层抽象、双模式（自主协作+事件驱动）、三层记忆系统、MCP+A2A协议原生支持，含完整代码示例", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzE5OTM3NDQzMw==&mid=2247483688&idx=1&sn=459cb51b773438643b6a59b8a1e176b9",
     "SPELLSMITH:通过安全感知工具描述缓解MCP服务器污点型漏洞",
     "同济大学团队100个MCP Server/1856工具实证：污点型漏洞占81%、75%暴露于工具调用阶段，协议原生文本级防御框架攻击成功率56.61%降至0.04%", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzU0NjM5MTgwNw==&mid=2247490620&idx=3&sn=04934505c4688b1a3685de03d6f91c9b",
     "343个AI智能体MCP工具发现253个漏洞 覆盖118个服务器",
     "大规模安全审计深度分析：五类漏洞（认证缺陷/输入验证不足/信息泄露/不安全默认配置/供应链风险）+企业六项安全建议，MCP安全现状全景", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "55"
T.save_pool(POOL, rows)
print("round55 added:", len(ROWS))
