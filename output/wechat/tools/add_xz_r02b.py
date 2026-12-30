# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # 宣讲会策划执行与物料
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjQyNzEwNA==&mid=2247483729&idx=1&sn=4bf6bf724e871e510940df756095aa39",
     "校招宣讲会策划SOP+物料清单", 1, 10,
     "笑招OKK出品，T-30到当天倒推SOP、90分钟宣讲流程、可打印物料清单与到场/投递/面试预约数据跟进", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjQyNzEwNA==&mid=2247483703&idx=1&sn=c1e9ce7c29de14a02b249d4f1c366445",
     "校招复盘:秋招只做3场宣讲会如何招满50人", 1, 9,
     "15万预算中型制造企业案例，3校精细化投放、宣讲前中后三段执行、当场锁面试与到场投递签约到岗全漏斗", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjQyNzEwNA==&mid=2247483687&idx=1&sn=56e6d75e36863567d1be4991d84e2246",
     "校园招聘全流程时间轴清单", 1, 9,
     "5阶段18个里程碑倒推表，含宣讲物料与档期节点、社群话术库及预算审批、面试官培训、offer后维护三大坑", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxOTYwOTIzNw==&mid=2247485393&idx=1&sn=4670bad0e10696c83538901f270db84d",
     "校招全流程设计:从宣讲会到offer发放的40个细节", 1, 8,
     "拆解筹备期8细节与宣讲会12细节，含提前3天预热、扫码签到、校园大使数字化管理与宣讲后24小时跟进", "xz-r02-b"),
    # 校园大使、校企合作与进校流程
    ("https://mp.weixin.qq.com/s?__biz=MzYzNDA3MjUxMA==&mid=2247485219&idx=1&sn=50e822026f10c8658bc564d040518d01",
     "经济转型期HR校招渠道拓展指南:供需反转下的精准破局之道", 1, 9,
     "山西HR成长学社，院校三梯队分层、校园大使计划、订单班与校友内推，附院校分层评估表及渠道ROI核算模板", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNDgzNTg4MA==&mid=2247538563&idx=2&sn=d02985e97e8b1cad397e3b04c21177e8",
     "史上最全:HR工作流程图全集", 1, 7,
     "含校园招聘流程图及年度预算、内推、入职等流程，覆盖宣讲、简历筛选、面试到实习协议全链路节点分工", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NzM0MTIyMg==&mid=2651029532&idx=1&sn=d7ee221a5bdc919d4d63777f463beb27",
     "@用人单位,温州大学2026年秋季校园招聘宣讲活动安排请查收", 1, 7,
     "面向用人单位的进校流程说明：宣讲预约时段、场地服务、爽约规则、名企小班行与入校申请流程", "xz-r02-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzUwOTM1MjIzNA==&mid=2247546661&idx=1&sn=127b56900a867cb7332deb6d47ef177f",
     "浙江中医药大学2026年秋季学期校园招聘服务指南", 1, 7,
     "面向用人单位的进校与宣讲申请流程，含提前申报时限、进校人数与报备规则、职业规划讲座及校企多元合作", "xz-r02-b"),
    # GitHub 优质仓库/文档
    ("https://github.com/infometa/workbuddyskills/blob/main/experts/campus-event-navigator/skills/campus-event-playbook/SKILL.md",
     "GitHub｜Campus Event Playbook 校园活动策划执行手册", 1, 8,
     "提供活动Brief、RACI分工、预算物料、宣传报名、Run of Show与复盘模板，可复用于企业宣讲会全流程执行", "xz-r02-b"),
    ("https://github.com/md2wechat/md2wechat-templates/blob/main/templates/employer-brand/template.md",
     "GitHub｜雇主品牌公众号内容模板", 1, 7,
     "雇主品牌内容结构模板，含团队故事、岗位匹配、FAQ与CTA，服务于宣讲前后传播触达与宣传物料准备", "xz-r02-b"),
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
