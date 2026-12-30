# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # PPT 自动生成与美化（深度实操，去AI味/多模态/六步法）
    ("https://mp.weixin.qq.com/s?__biz=MzIyNDQ4MDA4OQ==&mid=2247575008&idx=1&sn=e77621cabeda2c0aa20f863da342f25a&chksm=e92c30e6c11547c761cd5f17bc94f113b5360aad2c6b9076d45bb25cc744eb493aa75fc65e7b",
     "用 WorkBuddy 生成高质量 PPT，保姆级教程来啦", "SKILL", 9,
     "资深工程师去AI味PPT全流程：Ask盘点材料、反向追问受众与决策、Plan审观点型大纲并串联校验、PPT专家Skill逐页生成与迭代，数据标源不编造，方法论深度可复制", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzQ1OTE3Mg==&mid=2247484296&idx=1&sn=a1070b810179e2c6efa7422d6ebac806&chksm=f2bab4f7a0598e09fd3fdf8e4b9b4cb51da81304243a640a1a34fc34c913a71fdfbea6d6655f",
     "6 步搞定一份 PPT【WorkBuddy 实操教程】", "WB", 8,
     "六步法落地：挂载PPT技能备素材、全要素指令一次下发、逐条审大纲、逐页生成要点加口播稿、补排版配图方案、导入WPS美化定稿，模板与检查项可直接抄", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTMyOTY0Ng==&mid=2247486739&idx=1&sn=95fc1821a98791d4c47eca13e976741f&chksm=f53b272d689bf7f6bf6b7e4f3f3e84a68a6e5586b9cf1f18afaed15a382e9a99ee2bebe71936",
     "【WorkBuddy教程】上传图片+粘贴文本，一键生成可编辑 PPT", "WB", 8,
     "多模态图文生成PPT实操：AI读截图图表与照片信息、自动拆页嵌入、输出原生可编辑pptx，附汇报通用版与图表专用版两套提示词及图片模糊等避坑", "ai-r102-a"),
    # 长文档 / 方案 / 报告撰写（官方口径+分步喂料）
    ("https://mp.weixin.qq.com/s?__biz=MzA5MTcyNjMwNg==&mid=2471404045&idx=2&sn=093e24cdb844d2c7c41994bda69141b9&chksm=877db3aafbfda9e51177ff8a5ce4ab5b001feb560f90384147f554a36f51aa270bdad4637404",
     "WorkBuddy AI 写文档教程：方案、公文、会议材料一句话成稿，附提示词与模板", "SKILL", 9,
     "回官方文档站核口径：目标对象语气结构四要素、做什么有什么怎么样三要素公式、给样板仿写与模板套用、二次改差异、验收四步与四个坑，写作场景闭环", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjUxNzk3MA==&mid=2247483724&idx=1&sn=f4597f9d83137282da6773c8294c25d0&chksm=f50f3be78a773a537fdcc6f5058f8d613e43f0bcd8045ecff2e445af2b126fa43aa488f47a94",
     "从 2 小时憋稿到 20 分钟交稿：用 WorkBuddy 写材料的六个步骤", "WB", 8,
     "需求梳理到大纲初稿润色排版复核六步拆解，每步给输入与验收标准，附四要素、三种常见误区与模板化并行化沉淀复用提效法", "ai-r102-a"),
    # Excel 表格与数据分析（深度闭环）
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzMwNjQxNw==&mid=2247484571&idx=1&sn=b75c9ce7d5005d0395b3d3cbe4396252&chksm=f2629d907b2fbd2009c51f8b925122faec25c9ff9d5afc1b373a6424b224b00ea971acbe3bbc",
     "手把手教你用 WorkBuddy 跑通数据分析：五步闭环7张图解SOP（附实操提示词）", "WB", 9,
     "切Craft模式跑通清洗透视对比趋势到五段式周报全闭环，附缺失值去重日期清洗、透视对比趋势三类提示词、交互式HTML图表、Skill封装与十万行脱敏避坑", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzI5OTczMg==&mid=2247485181&idx=1&sn=fce5af66bbe617a1a177b489e478b83c&chksm=f2df7077db0ecf2fbbb8f2a3f1deccf6cb73e568f41b2fe7fc63c968b01c96ea12044b616538",
     "财务人必备！WorkBuddy Excel 十大数据处理实用技巧，清洗、对账、汇总、分析一次讲透", "WB", 9,
     "面向财务拆十个场景：数据清洗、SUMIFS等公式、多工作簿合并台账、银行流水对账、分类汇总透视、费用结构与预算执行分析，每场景附可复制指令与人工复核线", "ai-r102-a"),
    # 邮件 / 日程自动化（连接器+定时任务+专属邮箱）
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTkzNTM1NQ==&mid=2247489818&idx=1&sn=e95a80c276b347f801e8094bba24802e&chksm=c332f8fb6c8d6868ad0257b949ef7fb0e277f58eb5f9127e20cac64555c14953d1a4cc69db68",
     "WorkBuddy 定时任务操作全流程：结果自动进邮箱+飞书", "SKILL", 9,
     "本地定时任务6步配置：分档、建专属工作空间、授权邮箱与飞书、保活、手动验链路、双通道推送，含邮箱连接器与SMTP Skill两路、排错表及完整自包含提示词", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzE1MjQ4MQ==&mid=2247484529&idx=1&sn=a25b62b96306176afdc962fad28e388b&chksm=f1154b744a7bb6449ac2c498846d30a4f173de8dbea71d93752fef108cb910d0bb9e45e0e4b1",
     "给AI一个专属邮箱：Agently Mail + WorkBuddy实战教程", "SKILL", 8,
     "Agently Mail四步安装配置与三道安全防线，给5个实战场景：发票自动归集报销、资讯每日摘要、投递简历与HR沟通、订单对账、定时巡检汇报，附定时提示词", "ai-r102-a"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MTc1NDQ3OA==&mid=2450063699&idx=2&sn=5731430ef618cdac3818bd0018bc553e&chksm=b08507fe6533f1fb9a2461489a808f4bab89575b87882a6f87d9c778ae9b406ae625f0b6299b",
     "让 WorkBuddy 替你盯日程：定时提醒与重复任务实操", "WB", 7,
     "提醒三要素（时间动作产出）写法、周报月报等重复任务固化为模板并定时触发、从会议纪要到待办提醒的自动链路，附涉密留人工与修订口避坑", "ai-r102-a"),
    # 周报月报 / 总结汇报
    ("https://mp.weixin.qq.com/s?__biz=MzI4MTQyNjU5MQ==&mid=2247487698&idx=1&sn=1d66d5dd2fc36aec4460e3b1852cb1ee&chksm=eaea284a0108654444d1dc96fc31bb0a741a4c406380596be11ee059721111dc3390d98c06fe",
     "WorkBuddy实操篇-工作报告 / 周报月报自动生成", "WB", 8,
     "建素材目录到下发指令自动汇总套模板成文校验导出五步闭环，附可直接复制的Agent模式提示词、耗时实测对比、个人周报聚合团队周报与月报OKR对齐", "ai-r102-a"),
    # 会议材料 / 全流程
    ("https://mp.weixin.qq.com/s?__biz=MzYyNDUwODc5Ng==&mid=2247484511&idx=1&sn=e7bc1c2c4f76107cf35586b2cfc48e93&chksm=f11723ef4a9f9441076881b0fe017c64273f276de6067509b523e98bd179678ab5f44d9e3362",
     "别再熬夜写纪要 WorkBuddy 会议全流程实战", "CASE", 8,
     "从日历预约发邀请、录音转写说话人分离、抽owner加what加due加status行动项、结论前置纪要分发到串成无人值守流水线，附闭环指令骨架与涉密回执避坑", "ai-r102-a"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
