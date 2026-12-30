# -*- coding: utf-8 -*-
"""第59轮：LLM后训练与超级个体收官（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzE5MTM1ODE4Ng==&mid=2247488622&idx=1&sn=e2caf7bfbc155bbe87f3a6212fb769cd",
     "大模型对齐核心技术拆解:RLHF强化学习、PPO优化、DPO偏好对齐的差异与实践",
     "三代对齐方案递进关系+SFT前置基础+RM奖励模型训练+PPO裁剪与KL散度约束+奖励黑客问题+DPO数学推导轻量化平替，对齐技术体系完整", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzIwMzQwMjYwNw==&mid=2247493043&idx=1&sn=11f160b675b5ebeccf0c99d0f19cbce9",
     "AI时代个人商业新范式:超级个体",
     "商业环境七大变化（AI问答入口/个人垂直智能体/货找人/P2S2B2C）+超级个体与OPC关系+内容带货知识服务双模式+平台Claw/业务Harness/项目Skill架构", 8),
    ("http://mp.weixin.qq.com/s?__biz=Mzk1NzU3OTI3OA==&mid=2247487431&idx=1&sn=48ad738f18f9947c657089ff83097d46",
     "涨粉20万从0赚到7位数后,AI超级个体做到100万主要有3条路",
     "收入=客单价×成交人数×购买次数三路拆解：低客单刷流量（李一舟199元25万套样本）/高客单刷信任（退休陪跑案例月8万）/产品化刷复购（一千铁杆粉丝）", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzA3NTkwMDMzMg==&mid=2247490526&idx=1&sn=2cdc34d9419cba36ab653f0429ec9986",
     "AI赋能OPC一人公司:超级个体轻资产商业模式构建与风险管控",
     "论文式体系：四大杠杆（产品/工具/流量/协作）+六大赛道逐一拆解（垂直咨询/AI数字服务/知识IP/本地居间/无货源电商/独立技术）+十步法+三条红线，含6篇参考文献", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzA4MjM4MTg1MA==&mid=2472461628&idx=1&sn=4560026d53e472cc0dab449b6c8154e5",
     "WorkBuddy普通人AI副业:一句话生成的50个搞钱变现神仙应用",
     "WorkBuddy×ima 50个副业应用清单：知识付费咨询/内容创作矩阵/轻定制接单/效率工具产品/电商数据辅助五大类，每项含功能方法方案关键四要素", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "59"
T.save_pool(POOL, rows)
print("round59 added:", len(ROWS))
