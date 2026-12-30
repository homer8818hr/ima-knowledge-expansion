# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTg1OTE5NA==&mid=2247483997&idx=1&sn=6fa14f115640e2cabd44d7f68da9c8c0&chksm=c36e93b6f2339c4d696af7f4a8d1fb438c881f739a14f837b2964c67d3dfce7b21a9495acc81", "大厂试用期批量“卡人”:超招30%应届生、转正前裁员——HR,你的公司在踩红线吗?", 2, 9, "援引劳动合同法第39/19/87条与超招30%案例，给出录用条件量化签收、带教与改进书面留痕、违法解除赔偿测算三项纠偏。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzQzMTgyMA==&mid=2647742371&idx=3&sn=8e1dfd8e275c3645244d83ca77255c4f&chksm=bfcc46f7550f65174be01f3ae4a719b4fd7b8d18cb9336b16bb3bcc8092333b71bfe3be3ef39", "AI做新员工入职引导方案怎么做?HR从招聘到转正5步法,4个Prompt模板", 2, 9, "含Day0至转正7环节清单、4个Prompt模板、前30天必学20/30/40/10配比、转正答辩评分维度与4类避坑。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NzUwNTMzMg==&mid=2247486936&idx=1&sn=4998d604934c4269bb8fef325a903c74&chksm=e86c84cdb835bf481eedb55fe4a480d67f58170e13d6aaca90a160b6e51b45bb444aaea769f0", "半年走了一半:如何用优势工作坊留住00后校招生", 2, 8, "引35%撑不过试用期、44.6%预期不符等数据，拆入职2-3个月四道坎，给优势工作坊60-90天时机与五步试点路径。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NTI5Mjg5Mw==&mid=2653119777&idx=2&sn=038886e258e76197a6af12f0c89dc084&chksm=bcd1f8407d08681d03c06cbde7cb1b182086c53f3d8b485fdc112d5965604034e65555a179e1", "如何设计一张“进可转正、退可合法辞退”的试用期考核表?(附模版逻辑)", 2, 10, "四步证据闭环：入职签录用条件确认书（开发≥5客户/回款≥10万）、KPI量化与行为锚定、月度签字+PIP、解除文书清单。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxNzc4MDcyMw==&mid=2247492473&idx=1&sn=3146f698168b2f50d80de0502c4798ea&chksm=c0bf4be690efb8e0ccf71fd9b332b9af5c571ff88298bae0001808c9768799e1d9486f53855b", "员工试用期管理的法律风险与防范——从录用条件到转正考核全流程指引", 2, 9, "含试用期法定上限与80%工资表、五大风险案例、考核表40/30/20/10权重、12项合规自查清单及7份操作文件清单。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2MTE2MTQ5Nw==&mid=2649769065&idx=1&sn=346d5c673f6197ec3b0c55bce30de3a8&chksm=f37fa9f39ba49231118a490da2be3641badb2f80eb763b5c20fa96c648611004c1be5d448ff0", "试用期考核,合法解除怎么做到", 2, 9, "明确3个考核节点（第1周定目标签确认书、过半中期面谈、期满前15天转正评分）与5步解除程序、完整证据链及避坑清单。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MTYzMjc3Mw==&mid=2247483937&idx=1&sn=26da54c7e21baa005b44a9ae733bfa5b&chksm=c3f32c28b4f85b1b06fa30e0327bbbae4f2dd3db9db315a4958407484ff672ea11a0ad5b976a", "HR如何推动企业自建 AI Onboarding?", 2, 8, "四阶段路线：入职权限预开、1-4周个性学习路径、Mentor第7/30/转正前提醒、脉冲调研与试用期流失预测看板。", "xz-r17-b"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjkzOTg3NA==&mid=2257483938&idx=1&sn=2e8213f936ded4ac0ecfd8ede1d2b3ad&chksm=a451c4887bd170864770ec8f27d5c8fadf167fda12a594256550b8351c5c0f3ca496c21edae4", "方向大致正确,组织充满活力", 2, 8, "毕业生培养：集训配导师、三级分层培训、月度培训/季度恳谈/年度谈心、《校招生成长地图》动态追踪、述职答辩与轮岗。", "xz-r17-b"),
    ("https://github.com/dingtalk-fde/onboarding-handbook", "GitHub｜dingtalk-fde/onboarding-handbook：新人入职手册与试用期管理知识库", 2, 9, "含首日/首周清单、30/60/90天量化目标与岗位示例、中期评估及4-6周PIP、Buddy导师制，附RAG问答。", "xz-r17-b"),
    ("https://github.com/wyang-design/agency-agents-zh/blob/main/specialized/hr-onboarding.md", "GitHub｜agency-agents-zh：HR入职管理专家（预入职到转正全套清单模板）", 2, 9, "含预入职清单、首日分时段日程、30-60-90天计划与签到节奏、合规培训追踪、经理指南及90天留存率等成功指标。", "xz-r17-b"),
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
