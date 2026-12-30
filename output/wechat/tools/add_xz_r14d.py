# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA4NDQ4MjUzOA==&mid=2653388337&idx=1&sn=ae33d4bbeb910b0afd5164d4c90032bf&chksm=85883d77a1e89264976e0069919c961c8920dfcd8d4b80fa50824f9401a9bc847131eeeea531", "任职资格体系六步建设全流程实践", 2, 9, "六步建任职资格体系，横向划管理/技术研发/营销/职能/生产操作五大序列并纵向分级，含岗位盘点清单。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMTczOTExNA==&mid=2247508128&idx=8&sn=889c0c88d0bd4b453d0127ad74c61f1e&chksm=97d7c8f04f2010e5af4010cd2c3585fdeca2972041613eacade41ea0d368844b831280be4fdf", "16、源头活水：青年干部培养与四级人才链收官", 2, 9, "校招24名青年干部按研发16/销售4/质量运营4分层，两年轮岗配双导师分阶段筛选，接通四级人才链。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNzUzNjY1MQ==&mid=2247490341&idx=1&sn=cdd07f0216db7d4688870654b4fa7516&chksm=c310497460d7c6caa40821fd70d1f3fa28a98ae052e849590b567fd63affccf0dbf020ebea70", "精密光学行业人才供需清单", 2, 9, "基于2025-2026招聘数据列研发/销售/技能岗供需清单，指出错配并给分层解决方案，可参照做技术岗分层。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjg2NjQ4OA==&mid=2247499704&idx=1&sn=b26aabfe002d540626cf1d10937954b1&chksm=f10a8f64cca5eed1019f56fdde50b216d8283d478d22a45992c73fde3fd54ae20ae251c65ab4", "HRD必读｜基于未来3年规划的“人才梯队与内部造血”全景指南", 2, 10, "拆1200人缺口方案：三大人才池、金字塔院校分层校招、订单班vs非订单班对比表及1年加速器30%提拔率。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxNDI0MjgxMQ==&mid=2649626167&idx=1&sn=d0ec5ef5ce4eb110d11facb5d7197588&chksm=8e72592f3340279d07e4fd79d6019091285b3d4f6b22bfc3c731135ff17ef1957d45e1f9b227", "培养的第一步不是上课，是“看清楚人”", 2, 9, "绩效×能力二维盘点识别高潜，反向注入校招按主动闭环/敢担当/自驱学习筛、问行为不问态度，附名单四列模板。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwODcwNTY1MQ==&mid=2247487897&idx=1&sn=7a0f8a9942bb6e58b1ea2dd0e1def9c3&chksm=c181f91d9829c859aedbfb142a306c23dbfdd568dcc5b50ebbe37b387bd4f4ec054faa1b90f1", "未来产业人才变革！", 2, 9, "三维盘点+领军专家/核心骨干/青年高潜三层梯队，配A/B/C三档薪酬75-90/50-75/中位分位策略。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwOTQ2MzU1NQ==&mid=2247486551&idx=1&sn=9a15eab324ad7548a9323dac7fa0bd80&chksm=960fbbb360c6dbd36155d274c63cf3fcc9a965b407cfd1bb6477f8cea3ee0199a9bda73523c5", "企业选人，做对这件事", 2, 9, "校招20人留6人复盘，简历+面试+测评三角交叉，动机型配销售、构思型配研发，附团队互补与三条边界。", "xz-r14-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDk3NTY4OA==&mid=2247484066&idx=1&sn=d4e105791f4b8d70426c151995430083&chksm=ce10be1fb49ede7774c82cf903206d77b4b6d4d038d25e5305d1d745effb29f8ecb5f117deba", "行业速查指南·半导体 人才篇", 2, 8, "HR视角拆半导体研发为主用工结构、芯片架构稀缺岗与强周期薪酬逻辑，对标英伟达技术职级体系。", "xz-r14-d"),
    ("https://github.com/borghei/Claude-Skills/blob/6ac3bdbc351893d18d1a76aeb405901e7a6ba943/engineering/interview-system-designer/references/competency_matrix_templates.md", "GitHub｜borghei/Claude-Skills：工程角色与级别胜任力矩阵模板", 2, 9, "1437星非fork，含不同工程角色与级别胜任力矩阵模板，可设计角色差异化面试轮次与分级评价标准。", "xz-r14-d"),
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
