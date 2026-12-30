# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3MDM4ODYzMw==&mid=2247483979&idx=1&sn=c3801b86cf160705b50305bf8726f373", "校招全流程SOP(14步完整版)组织校招必看清单", 1, 10, "给出校招14步流程与7个汇报节点，附需求、预算、薪资策略、物料清单及全链条模板、4条防坑提醒。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MzA0MTcyNw==&mid=2257483816&idx=1&sn=7e17e30f5373678f143f6fc2bb6e6024", "忙完校招,校招全流程分享出来给你看看", 1, 10, "将校招按项目管理：9模块方案与需求收集表字段、5组工作架构、倒排进度表、周例会红黄绿灯与面试排期节奏。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTUzOTc3Mg==&mid=2247484808&idx=1&sn=a752805d11c9c0541748b177ce3f109a", "人事及行政各岗位工作流程详解", 1, 9, "SOP版含HR岗位交付物定义、招聘全链路6步漏斗+SLA控制点、四条跨岗位协同主链路及总部/分子公司套用说明。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NzQ5MzA0NQ==&mid=2247485775&idx=1&sn=2e745ad15fe87ebee0798215429bd728", "人力资源总监2027年定岗定编PPT", 1, 9, "给出招聘授权台账(编制批复→需求→开放→录用审批→入职落编，含控制要点与必备记录)、补员预算测算与RACI矩阵。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwODA2MDE5OA==&mid=2247598909&idx=2&sn=5188149e7b0a429399f3f35947c0e24c", "人才组织经营分析", 1, 9, "含编制达成与渠道ROI数据、薪酬预算、周度经营例会流程与红黄绿升级规则、6项跨模块动作表(牵头/协同/指标)。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQ2NzQyOA==&mid=2247484814&idx=1&sn=b4e9147ac6d61dc563c0f2942d1db84a", "HRBP工作流程链条", 1, 9, "7大工作流54项子流程，招聘配置链逐项列出工作内容、执行频次与协同方(业务/财务/法务/薪酬/行政/IT)。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3MTkwMTkwMw==&mid=2247484154&idx=1&sn=b8f3066ade95ec64bae7208ec80baa38", "告别孤岛:打破\"六大模块\"枷锁,重新认识\"三支柱\"", 1, 9, "以校园招聘为例拆解COE、HRBP、SSC三方分工与六大模块×三支柱协作矩阵，附不同规模企业落地形态。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzIwMzc0MQ==&mid=2247483879&idx=1&sn=479f03fbf2735e37ae92bb02c349e04e", "07-3期 · WorkBuddy HR实战分享 · 看板的搭建篇", 1, 8, "实操讲解招聘进度共享看板搭建：字段口径与状态枚举设定、多渠道候选人去重确认、周摘要汇报及判断权留人。", "xz-r16-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTg0ODA1Mg==&mid=2648847400&idx=1&sn=ec684b3ffa34871f9d2d2210a7e6cfd1", "全套HR标准化SOP手册", 1, 9, "25模块SOP手册，招聘需求提报审核列5步骤、时限、责任岗位与禁忌，简历筛选面试与录用背调均含逐条留痕要求。", "xz-r16-a"),
    ("https://github.com/0HeiMao/AI-HR-Agent/blob/main/docs/02-%E9%A1%B9%E7%9B%AE%E8%AE%A1%E5%88%92%E4%B8%8E%E5%B9%B2%E7%B3%BB%E4%BA%BA%E7%9F%A9%E9%98%B5.md", "GitHub｜项目计划与干系人矩阵：RACI、里程碑与风险台账模板", 2, 9, "完整PMO治理模板：组织角色职责、RACI矩阵、M0–M7里程碑准出标准、10项交付物清单、会议机制与7条风险台账。", "xz-r16-a"),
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
