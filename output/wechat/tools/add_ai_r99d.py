# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 制造业AI落地实战案例（真实企业+可复制方法论）
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTk2MTg3NQ==&mid=2247485275&idx=3&sn=0250f94a34d7bb180aed3cb2ce06a12f",
     "AI落地案例拆解：100多名女工24小时质检的岗位，被AI接手了", "CASE", 9,
     "圣泉集团陶瓷过滤网AI质检真实案例，三道坎/三步解法/四组效果数据齐全，沉淀先扎进车间、攒真实缺陷样本、挑人眼极限场景、连MES、先打透再复制五条可抄方法论，文末协会导流轻微扣分", "ai-r99-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTk2MTg3NQ==&mid=2247485307&idx=3&sn=34f4b5411192f1fb8e38c7ba02138e10",
     "AI落地案例拆解：存量产线AI质检，不新增用地，年省400万人力", "CASE", 9,
     "传艺科技笔电键盘存量产线不停机改造，微创手术四步法与设备/系统/平台三级解耦架构讲透，附0.01毫米识别、提效40%、漏检<0.01%等硬指标及谁能抄的三前置条件，文末导流轻微扣分", "ai-r99-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTk2MTg3NQ==&mid=2247485157&idx=3&sn=716873e1db482ed233ecc9a6020cebc9",
     "AI落地案例拆解：误检率从30%到2%，蓝思科技AI质检的方法论", "CASE", 9,
     "以误检率vs漏检率跷跷板切入，拆蓝思AOI眼+六轴机器人手+算法脑协同闭环，给出选能算账场景、眼手脑协同、数据训练判断力、人机协同四点可复制方法，视角与速度篇互补", "ai-r99-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NjUxNjg4NQ==&mid=2247681502&idx=1&sn=6690c1cdb269852097eb17cc21173d0c",
     "【优秀案例】AI制造零样本质检重塑高端制造：让AI生而会看", "CASE", 8,
     "行业协会收录的华东新材零样本质检案例，450万投资/8个月四迭代完整复盘，含多模态融合破光照、红外加权除误判、边缘硬实时剔除等真实问题解决过程，文末供需平台与大赛导流扣分", "ai-r99-d"),
    # 教育+AI落地方法论
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MzU0ODI2OA==&mid=2247485029&idx=1&sn=f86ce950f49325be4d68983e6d6b2dee",
     "国培计划校长培训研学纪实：AI赋能校本研修的路径与方法", "CASE", 8,
     "提出数据实证教研、学科知识库共建、智能体工作台、数字素养四 PATH，含小溪智研/IMA知识库/WorkBuddy实操、RICBO提示词法则与8.6万教师调研，三阶段推进建议可直接落地", "ai-r99-d"),
    # 内容创作实战工作流
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NjYxOTcwNA==&mid=2247488921&idx=1&sn=3e75357bebd1310b06a61e052ea2521c",
     "Day18 打造自媒体内容生产流程：让内容供给从灵感波动走向稳定可控", "CASE", 8,
     "用WorkBuddy把自媒体拆成选题/写作/分发/沉淀四步闭环，含腾讯文档连接器授权、每周热点选题自动化任务完整提示词、复盘迭代与素材库结构化，保姆级可复制工作流", "ai-r99-d"),
    # IMA+教育实战
    ("https://mp.weixin.qq.com/s?__biz=MzkxNTMxNTU3Ng==&mid=2247484892&idx=1&sn=304589a84bd44a01f041b4c264d76094",
     "数字教研：AI工具赋能地理教学应用案例分享IMA五讲搭建个人教学系统", "IMA", 8,
     "以《矿产资源》为例逐条拆解教师六大备课痛点，IMA五讲（建库/专属Copilot/装Skills/理错题本/写论文）五步实操全程可跟，凝练AI负责0到60、教师负责60到90的人机边界", "ai-r99-d"),
    # WorkBuddy办公实战案例集
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTg2NTA3NA==&mid=2247485100&idx=1&sn=4f224a668f58a0fac00fb2111f34ef6e",
     "拒绝无效加班！WorkBuddy 10个实战案例，手把手教你搭建AI工作流", "WB", 9,
     "10个真实办公场景从个人工作台、Obsidian笔记同步、飞书消息汇总、ima知识库到简历面试/Figma原型/Excel/生图/Agent/多人协作，每例标注核心场景与验证重点，保姆级可照做", "ai-r99-d"),
    # WorkBuddy保姆级教程（办公效率）
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTM4OTA0OQ==&mid=2247484080&idx=1&sn=617b2a0842440fe2cc59d3e44142590c",
     "2026最新WorkBuddy保姆级教程，看完我奶奶也会用了", "SKILL", 9,
     "从零到工作流架构的超详尽攻略，给出planner/memory/tools/knowledge等十层工作流目录结构、十大模型按岗位选型表与17个实战案例，附复刻胡楚靓AI工作台的拆解思路", "ai-r99-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjUxNDQxNg==&mid=2247483824&idx=1&sn=0defd3345d8550c653a50144c977ca3f",
     "WorkBuddy保姆级教程：从入门到精通，全流程实战", "SKILL", 9,
     "覆盖定义/8大场景/Mac与Windows双平台安装/登录三场景三模式/进阶专家技能连接器，末尾5个实战场景指令可直接抄，并给出说清楚、分步走、先稳后快三句心法", "ai-r99-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTI4MzY5MA==&mid=2247675192&idx=1&sn=d87bf3fe645825cf11a574974f77636d",
     "WorkBuddy到底该怎么用？看完这篇你就懂了（保姆级教程）", "SKILL", 8,
     "秋叶出品，讲清执行/计划/仅问答三模式、工作空间习惯与专家/技能/连接器三件套，附发票批量重命名报销表、飞书表格数据复盘报告两个完整实操，文末免费实战营导流轻微扣分", "ai-r99-d"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
