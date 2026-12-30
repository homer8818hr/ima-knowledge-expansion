# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # Agent Skills 工程化深读 / 三级渐进式披露 / 编写规范
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MzY0MjUyMQ==&mid=2247483982&idx=1&sn=1fcd5989b310d32aabc9d72ea12c03e3&chksm=cffecad94ea41250dc34c48332f754bad5e051df3fb9dee00e69666a2ce4479d6e91fe729916#rd",
     "别再把流程全塞进提示词:拆解 Agent Skills,一个 SKILL.md 如何让 Agent 按需加载技能", "SKILL", 10,
     "讲清name/description约束与三级渐进披露，拆官方pdf技能并手写示例，点出描述被丢弃、长会话失忆等三坑", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjkxNTg1Mg==&mid=2247525469&idx=1&sn=4658af19f33df49be2ca58e308bd8733&chksm=9bc598978d3e19b9d61f7aa481ae46133b659af9f2a8db93df422f55201ea363cdfc5279ab57#rd",
     "用AI沉淀可复用Skill/SOP/小工具经验", "SKILL", 10,
     "按执行者归属区分Skill/SOP/工具化，给description双向写法、先评估再扩写与三步判断法，附僵尸资产防范", "ai-r104-b"),
    # WorkBuddy 技能沉淀方法论 / 五步法 / 一句话入门
    ("https://mp.weixin.qq.com/s?__biz=MzA3ODExMzkzNg==&mid=2247487712&idx=1&sn=6350cdebee102d9d96694189dff12c14&chksm=9e8406f2e6673e7b5b2c7072c49cdca40c9c251fa01f33129aa429c49204fb619fa07011b2c4#rd",
     "腾讯WorkBuddy-进阶16-把经验沉淀成可复用SKILL", "WB", 9,
     "沉淀5步法：找高频场景、拆3-7步、写大白话触发词、按项目/用户级落盘SKILL.md、换新会话验证，附5条避坑", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNjMzMjg0Ng==&mid=2247494887&idx=1&sn=c8168cadd2c9430ea754f74c48eaa0f1&chksm=963bff762542c40fab7dc7ebd7169b79201cab2470d40cdcdb24d7112b1e3fde72a28a4914ee#rd",
     "一句话把日常工作沉淀成Skill:真正的小白入门法", "WB", 9,
     "主张先干完再复盘，对WorkBuddy说一句总结经验写成Skill，以发票整理四步实演，再搜同类Skill对照补边界", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTMxODk5Nw==&mid=2247484106&idx=1&sn=6538d271c3f50afd9273afda86cfa4d8&chksm=c3402f6d85235acef2cede3ae792ab08dbfa7ac8cdb08a65399963b8fafbac778a7f4d48d656#rd",
     "打工人必备效率神器!WorkBuddy Skills 固化方法论保姆级教程,这套爆款打法让经验一次沉淀永久复用", "WB", 9,
     "拆对话生成、面板填空、手动配置三法，强调小写连字符命名、描述写双向场景、加agent_created字段与新会话验证", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTM5NTQzMw==&mid=2247484440&idx=1&sn=9413b00ba2f7a5551952ca80faadd107&chksm=f5fa1e68ab3dc4271dd719855791005beb1fe7adaa2ba9542273066ee56fab7f8076b796017f#rd",
     "把方法做成工具:AI Skill 如何把个人经验沉淀为可复用的专业能力", "SKILL", 8,
     "把Skill当工作说明书，示范输入-学习-确认-验收-沉淀五步闭环，靠项目文件续接进度，用RAG案例固化核查规则", "ai-r104-b"),
    # 技能库 / 技能市场 / 安装安全与选型
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MzU1Nzc1Mw==&mid=2247522726&idx=2&sn=14e1bcf3da2f129c2b6c380ccd28674a&chksm=c1cc789bad68e715d506b2c9c13b013cba30419fccabd1c8d2a999e0898c3e183e06e0741305#rd",
     "GitHub 爆火!3882 个 AI Agent Skills 开源集合,开发者的技能工具箱来了!", "SKILL", 8,
     "介绍3882+个SKILL.md技能库与AAS Core筛选固化清单，提醒校验仅查结构版本，装前须审脚本权限与许可证", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4ODUwNjUzOA==&mid=2247484032&idx=1&sn=3ba6aa93d8b63627601f4a8fbda156aa&chksm=f21f9322c15ebd8ae9adf76be5c5f16cb56697bc7e3e862d82ce6ac4cb85887fe23ea907034f#rd",
     "Agent技能库上新:3858个Skill,装前先看这条", "SKILL", 8,
     "以AAS新版为例讲装Skill前安全三看：读SKILL.md核权限、认清validation边界、用AAS Core预览执行计划", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjMxMjIyMw==&mid=2247484669&idx=1&sn=cacea8c8aba3a913fb2500922129c657&chksm=f52d09de9701e9829602e62587f76b47437818688a412662f14f065fc11e0b0fa8e7f7509310#rd",
     "我从15.4万个Skill里,筛出7组普通人最值得装的Workbuddy Skills(附提示词及实操教程)", "WB", 9,
     "按职场需求筛7组WorkBuddy技能，逐组给用途、安装路径、可复制提示词与验收清单，主张按任务装配不盲装", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDUyMTI2Mw==&mid=2247483805&idx=1&sn=7daca9906c39450cb7e092183089ece1&chksm=f2c984bec7cf0138f34193ad1b61ef9f71119629b587866d7379f3d64bd7b1389678d2b7b439#rd",
     "WorkBuddy 效率秘籍:17 个实用 Skills,教你从找技能到沉淀专属自动化流程", "WB", 8,
     "总结找技能、正确调用、沉淀专属Skill三步，补清文件格式与输出要求，把周报模板与核对规则固化为个人工具库", "ai-r104-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDY1MzQxNw==&mid=2247484127&idx=1&sn=a1d18da0cc16b4e5e261b9077a3f7900&chksm=c53a6f10babe1c8205b0adbb75fc6a79beceae52339190f856cd0f24f9459f0b7bdc6ce8faf7#rd",
     "WorkBuddy装这15个Skill,一周工作3小时搞定(附完整实操指南)", "WB", 7,
     "区分专家与技能分工，示范斜杠调用，列15个技能及安装路径，提醒技能别装太多以免挤占上下文窗口", "ai-r104-b"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
