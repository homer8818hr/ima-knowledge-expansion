# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    # Offer 法律效力、条款设计与审批发放
    ("https://mp.weixin.qq.com/s?__biz=MzI4MzUyMzEwOQ==&mid=2247495046&idx=2&sn=207f1f3ec256153c4eda9c08c21d439a",
     "Offer发出后,HR如何避免踩坑?这份指南请收好!", 2, 10,
     "顺德劳动保障促进会，从法律角度拆解Offer要约效力、核心条款、送达接受、背调体检、撤回撤销限制与内部审批", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk5MDUyNzcyOQ==&mid=2247493831&idx=1&sn=a201133c65d287e1c15dd0a2af0d2315",
     "国颂观点｜录用通知的效力规则与条款设计", 2, 10,
     "律所实务，讲要约承诺预约定性、撤回撤销边界、完备录用通知八项要素、附条件录用与先审后发五原则及合同衔接", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMDY0Nzc1Ng==&mid=2649725308&idx=1&sn=b00c9352138cbc39437833d4a6445330",
     "第274讲:VBA和Python双方案:Offer审批流程自动化与进度跟追", 1, 9,
     "拆解Offer审批痛点，给出编号生成、Word模板渲染、审批邮件触发与状态看板的Python/VBA双方案", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTkzODIzOQ==&mid=2247485564&idx=1&sn=42b51438055029906b584656cb3b60d3",
     "录用通知发出后反悔?公司被判赔偿万元!", 2, 8,
     "师正律师以案说法，阐明录用通知法律约束力、候选人信赖利益与发放前完成审批的合规要求及缔约过失赔偿责任", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzQ1NDkxMw==&mid=2247483777&idx=1&sn=3143f51e7e23cacc212387d4e9bda8c3",
     "校招最大的浪费:招满了人,却留不住人", 2, 9,
     "德锐咨询案例，含院校分级+渠道清单、识别前置到Offer前、Offer保温方案及签约至入职的持续跟进与复盘框架", "xz-r07-b"),
    # 三方协议签署流程、违约金与劳动合同衔接
    ("https://mp.weixin.qq.com/s?__biz=MzI5MzQ4MjEzMg==&mid=2247681794&idx=4&sn=da6c288c6062a0bbccc34a57be9157ad",
     "毕业生一站通｜用人单位发起三方协议网签流程", 1, 9,
     "面向用人单位的三方网签全指引：平台注册入驻、发起签约、电子签章、生效时点及信息修改解约等常见问题", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MDIyMTQzMA==&mid=2247548584&idx=2&sn=7d49fc7767ca1df869814147be5b3fc0",
     "就业导航｜三方协议签约步骤", 1, 7,
     "讲清三方协议定义、内容、生效与劳动合同衔接，附线上电脑端/手机端及线下纸质签约步骤，便于HR理解签约口径", "xz-r07-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MTI3NDQ0OA==&mid=2247483755&idx=1&sn=404ebc627dcbc93fae1c6ea317640dc8",
     "三方协议约定高额违约金合法吗?劳动律师解析", 2, 9,
     "劳动律师解析三方协议民事预约性质、违约金与实际损失挂钩及合理区间、企业招人成本与单位违约缔约过失判例", "xz-r07-b"),
    # GitHub 优质仓库/文档
    ("https://github.com/thy872-a11y/hr-practice-kit",
     "GitHub｜HR实操模板库:offer审批核对表、薪酬沟通话术、劳动合同审查表", 1, 9,
     "60份可填HR模板，含offer审批与发放核对表、薪酬沟通话术、劳动合同关键条款审查表与入职材料清单", "xz-r07-b"),
    ("https://github.com/smartwatermelon/claude-code-workflows-agents/blob/main/plugins/hr-legal-compliance/skills/employment-contract-templates/references/details.md",
     "GitHub｜HR法务合规:Offer Letter与劳动合同模板及范例", 1, 7,
     "HR法务合规模块，提供Offer Letter与劳动合同完整模板范例，含薪酬、福利、附加条件与接受确认条款结构", "xz-r07-b"),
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
