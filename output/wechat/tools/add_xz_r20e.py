# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkwMzQxNzA0OQ==&mid=2247486429&idx=1&sn=14e2a83b2be20568ca48c0cf531f115f", "35元一次的AI面试,认不出下一个张一鸣", 1, 10, "拆解43亿市场与35元/人次招标价、厂商面试量级，辨析90%一致率口径，给分场景使用边界、反画像通道与半年绩效回溯。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzkxNzg3Nw==&mid=2651486349&idx=1&sn=2f06b83a1e384f7d822251fcdf02c20a", "《HR-FDE:AI时代人力资源协同实战指南》——说不清ROI的AI项目,会很短命", 1, 10, "全成本四类、效率/质量/风险/战略四层价值模型、ROI公式与27万成本/33%实例、周月季评估节奏及对照组归因。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzYwMDY0MA==&mid=2649823290&idx=1&sn=3bb18b028452c92a18be05e6cea8b0f3", "重构AIHR流程 该避免哪些事? 怎么自测当前业务流程是否合适", 1, 9, "归纳五种失败模式与四档成熟度自评，附八项检查清单及快消校招删环节重构案例(招聘时间减约3/4、成本省千万级)。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjQ0MjEwMg==&mid=2247486011&idx=2&sn=07b696759fadd750d9f60e778cb00361", "AI 面试官接走了那一轮,HR 反而更忙了", 1, 9, "按五段校招流水线定位AI面试，给批量初筛/专业追问/录用前复核三种放法与解释话术，上线前定四件事、复盘三问。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNTc1MDc3Mg==&mid=2247497140&idx=3&sn=10a46b38cbe33f1506784ba4279d8a77", "AIHR的胜负手:从算力竞争走向数据治理能力", 1, 9, "六类HR主数据底座与系统集成路径，合规/公平/可解释/可追溯四维治理、ROI公式及试点-标准化-平台化三步落地。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY0MDI3Nzg1Nw==&mid=2247486678&idx=1&sn=cc955803ad958d33c0f9e4d62fed1d94", "HR用AI不能只懂工具:劳动用工、数据隐私与算法公平怎么结合", 1, 9, "按场景列AI与HR决策责任表，含数据清单6项、简历配对偏差测试法与试点四份成果(评价表/清单/偏差记录/复核规则)。", "xz-r20-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NzMyMjUxMw==&mid=2653021168&idx=1&sn=cddcddaa0072c92211b0d4267fbd18af", "AI面试广泛应用,误判了怎么办?", 2, 9, "新华社调查：65.3%校招用AI、AI承接83%初面、周期缩70%成本降50%、一致性约90%，剖析误判与人工复核申诉。", "xz-r20-e"),
    ("https://github.com/yuweian195/hire-agent/", "GitHub｜HireAgent：智能招聘筛选Agent(六维评分+JD合规检查)", 2, 9, "简历六维加权评分与8.0/6.0阈值路由、JD歧视条件剔除、PII脱敏、面试回答四维评分、Java ATS集成及测试。", "xz-r20-e"),
    ("https://github.com/qinjobs/HRClaw/blob/HEAD/README.zh-CN.md", "GitHub｜HRClaw：开源招聘初筛闭环(JD评分卡+试点SOP)", 2, 8, "JD转硬筛/必备/加分评分卡与红旗信号，批量简历解析打分、浏览器采集、本地部署与内网实施清单及试点SOP。", "xz-r20-e"),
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
