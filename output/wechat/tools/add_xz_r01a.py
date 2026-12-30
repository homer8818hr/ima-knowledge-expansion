# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # 校招节奏与时间轴、目标院校与预算渠道
    ("https://mp.weixin.qq.com/s?__biz=MzkzMTc5MTA2Nw==&mid=2247486551&idx=1&sn=e711cc46951afc913479b2272bb17b6a",
     "中小企业怎么做校招？这里给点务实建议", 1, 9,
     "附社招与校招核心差异对比表，给出岗位描述具象化、应用型院校锁定、暑期实习预科班、一周内快响应四条落地策略", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1ODc2MTY4OA==&mid=2247489887&idx=1&sn=601b705457d4713b57dc31aca30aeb96",
     "如何制订校园招聘方案？", 1, 9,
     "完整校招方案框架：招聘分析、工作说明书、择校五要素、招聘人员培训、日程表、校方沟通到录用评估，附企业方案样例", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MTU4MjEyNA==&mid=2247518564&idx=1&sn=c9568aeb95a6cc7c1a893a04d833cdbc",
     "HR干货｜招聘渠道复盘指南", 1, 8,
     "复盘内推、网络、校招、现场四大渠道优劣势，以最终入职转化率检验渠道价值，按季度统计并动态调整招聘预算分配", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTYzMTg2Nw==&mid=2247504118&idx=1&sn=b8dbd1f96dbc4f318e0db9256819fb4a",
     "9月，HRD进入“五线作战”：秋招、预算、调薪、绩效、盘点全变了", 2, 9,
     "HRD视角拆解秋招提前批前移与招满即关、岗位结构向AI倾斜，叠加人力预算投资化与稳岗扩岗补助对冲成本", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMDMyMjQ2OA==&mid=2247484737&idx=1&sn=529bdb6c24093baa26e755c9ccfa1e34",
     "AI时代的招聘交付拼“手速”，运营拼“留量”——工具越快，校招HR为何越要“慢下来”？", 2, 10,
     "校招HR四步闭环：拆解就业质量报告定靶心院校、AI初筛、私域沉淀校友内推、关键面留真人，预算降25%简历增120%", "xz-r01-a"),
    # 校招计划落地、SOP与复盘
    ("https://mp.weixin.qq.com/s?__biz=MzkyMzIyNjgyMQ==&mid=2247561124&idx=2&sn=5e86351886e75ce60be340bde395a0bf",
     "校招全流程：从宣讲会到offer发放的SOP", 1, 10,
     "筹备期需求表与5-8所核心院校锁定、宣讲前中后动作、简历硬门槛红线、结构化+STAR面试及offer三步沟通与签约保温", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2OTU3MjgxOQ==&mid=2247483885&idx=1&sn=7e2c16acb5dac426da0facbe1a10c3dd",
     "校园招聘常用方法", 1, 10,
     "引前程无忧2026白皮书拆解秋春招节奏前移与周期缩短，给出六类渠道及四类企业渠道组合表、预算与启动落地提醒", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwODI2MDg4NA==&mid=2247485314&idx=1&sn=de2f5da1c8b1353cc4e0efbbf894d819",
     "6000份简历，150个心动Offer——校招RPO的90天复盘", 2, 9,
     "90天校招项目四关复盘：三类岗位画像澄清、真实内容触达28所高校、面试排期看板、offer接力，附四层转化率指标", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjQ2NzkzNQ==&mid=2247483788&idx=1&sn=346fc82d2144991a95f4eedaf115a711",
     "秋招复盘：AI初筛之后，offer转化率为什么反而降了", 1, 9,
     "结合三份白皮书复盘筛后流失超40%与每日拖延增12-15%流失，给出初筛口径回收、48小时约面、JD写准及漏斗自查表", "xz-r01-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzIwMzc0MQ==&mid=2247484321&idx=1&sn=1a6ec66a0c7be031943db23215cc1992",
     "HR黑话指南：45个术语，按8个模块讲清它们落到工作里是什么", 1, 8,
     "系统讲清HC编制与预算审批、RC需求、JD、人工成本口径及面试官评分统一等术语的实际动作与常见错位", "xz-r01-a"),
    # GitHub 优质仓库/文档
    ("https://github.com/TravisLeeeeee/awesome-openclaw-personas/blob/main/personas/hr/recruitment-specialist/SKILL.md",
     "GitHub｜招聘专家能力手册：校招秋春节奏、目标院校与渠道预算报表", 1, 9,
     "覆盖秋8-12月春2-5月节奏与校招日历、985/211目标院校、宣讲会策划、管培生带教及月度渠道成本ROI报表", "xz-r01-a"),
    ("https://github.com/anthropics/knowledge-work-plugins/blob/main/human-resources/skills/recruiting-pipeline/SKILL.md",
     "GitHub｜招聘漏斗管理与阶段转化指标（Recruiting Pipeline）", 2, 8,
     "六阶段漏斗与五项复盘指标：阶段停留天数、转化率、渠道有效性、offer接受率与填补周期，适配校招年度复盘计划", "xz-r01-a"),
]
X.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows = X.load_pool()
for u,t,auth,score,note,rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":auth,"depth":2,"practical":1,"fresh":2,"fit":2,
                      "total":str(score),"status":"approved","round":rnd,"note":note})
X.save_pool(rows)
print("done", len(ROWS))
