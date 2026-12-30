# -*- coding: utf-8 -*-
"""EDA文件夹5轮：12篇候选入池（半导体库）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T

POOL = T.POOL
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA4NjQwNjMwOA==&mid=2650553454&idx=2&sn=92d023b1232f3e2a3519f095c2957a73",
     "国产EDA杀入Agent赛道!华大九天让芯片设计7×24小时不熄火", "电子技术应用", 10, "HUG2026大会全景：.aix系列AI智能体平台四大案例量化（Bandgap IP数周→7天/FPD一周→一天效率7倍/CPU 200单元118正收益/Manufacture数天→半小时）+引擎升级VX系列+3D IC全流程+四大生态签约", "EDA-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk1Nzk0Mjg5OA==&mid=2247485290&idx=1&sn=55a4d3d39bf51cdd05aa484a9fffccfc",
     "EDA行业简要分析一:概况及华大九天", "行业分析号", 9, "EDA是什么通俗讲透（需求→设计→流片→制造→封测全流程）；卡脖子本质=Sign-off误判损失数千万流片费+客户黏性；护城河=算法+PDK+晶圆厂认证+历史流片案例；全球格局Synopsys/Cadence/Siemens；华大九天估值与研发费用率分析（产业部分为主）", "EDA-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5OTEzNTYyMA==&mid=2247485315&idx=1&sn=c0f93664df9396485aaac2a9c01a9761",
     "华大九天:国产EDA龙头的探索、升级与挑战", "和君咨询", 10, "五章深度：行业透视（1970年代手工设计→EDA诞生/2026全球183亿美元中国185亿元）；企业复盘（863熊猫EDA传承/CEC实控/模拟EDA市占50%/FPD全球90%现金牛/海外收入+127.5%）；护城河四维辨析；四大困境（数字EDA短板/高研发/生态悖论/海外阻击）；三重启示", "EDA-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTQyNDk2MA==&mid=2247484251&idx=3&sn=4b041bc53f6f52e3650dae954d8b14dd",
     "公司调研华大九天:AI深度赋能EDA,外延并购稳步扩张", "伏白的调研纪要", 8, "机构调研纪要：.aix四产品量化效果+并购四家企业补齐数字/光电短板+OpenAI与新思GPT-Synopsys开创AI EDA时代+2030年50亿收入目标（注：含知识星球导流但正文调研内容扎实）", "EDA-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3NzIzNDgwMg==&mid=2247483696&idx=1&sn=1bc83c5e925b40347cdf2aa883545c1d",
     "EDA与IP,芯片之母,最难啃的产业链高地:国内头部企业深度梳理", "观芯茶局", 9, "EDA+IP五家标杆（华大九天/概伦电子/芯原股份/广立微/芯耀辉）优劣势投资看点；国产EDA替代率15%/IP自给率8.5%；生态绑定vs订单交付的赛道本质差异；AI算力拉动高速IP需求窗口", "EDA-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjUyODc4Mg==&mid=2247483893&idx=1&sn=0de4a2fb40a015f1a690deee07d61412",
     "国产EDA行业趋势解析:从卡脖子到换道超车", "行业研究报告", 10, "9章31节17图深度报告：三重飞轮商业模式；三巨头74%份额85%控制力；国产梯队120余从业者；2025年5月BIS全面停服事件；AI EDA增速3倍/3DIC/RISC-V换道；细分机会矩阵与关键观察指标", "EDA-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTk5MDEzOQ==&mid=2649784187&idx=1&sn=2225f6f31cee25041d076dd673aa81a9",
     "上科视点丨芯片之母EDA:从工具到平台,重塑半导体设计的底层逻辑", "上海科创银行", 9, "科普+科创金融视角：EDA=建摩天楼的电子版图纸；流片成本成熟几十万至先进数千万美元；EDA占研发支出9-12%；三大结构性变化（AI工具→平台/点工具→系统竞争力/机会型→生态型并购）；EDA企业成长五维评价体系（人才结构/工具覆盖/客户验证/工艺适配/研发投入）", "EDA-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NDc3MDU5Mw==&mid=2247484020&idx=1&sn=3dc43597044277d4af61e95c0dd4f84d",
     "半导体专业知识⑨:EDA与芯片设计流程", "半导体修仙者", 9, "大白话科普：规格→架构→RTL编码→功能验证→逻辑综合→布局布线→物理验证→签核→GDSII完整流程；EDA三块（前端/后端/验证）；验证为什么最烧钱（占项目一半/流片百万千万）；数字IC高度自动化vs模拟射频靠经验；DTCO趋势", "EDA-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMzEzNTg0MA==&mid=2453965240&idx=3&sn=27087854301a60787d34ec3c4f40cf9d",
     "【科普】为什么说EDA是芯片之母:国产工具串链成功,到底突破了什么", "懂机派", 9, "华为+行芯韬EDA串链新闻科普：建筑师画图工具类比；EDA四环节拆解；串链≠全面替代的四条边界（官方口径缺第三方验证/生态不等于工具）；判断尺度三问（单点还是串链/有无实战验证/覆盖多深）——理性科普标杆", "EDA-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNDYyMDAzOQ==&mid=2247501641&idx=1&sn=8ea167048e9e6ef18dbcbce91943baa1",
     "EDA与IP产业研究报告:全球格局、中国进程与中外头部企业对比", "产业研究报告", 10, "EDA+IP 2025合计263亿美元仅占半导体3.32%却撬动全链；Synopsys年研发24.8亿美元>国产四家上市以来总和（9倍体量/38倍华大九天）；Arm IP份额49.4% CPU IP 93.3%；出口管制时间线；RISC-V换道（SiFive+34.6% vs Synopsys CPU IP-27.3%）", "EDA-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNjkzMDEyNg==&mid=2247569891&idx=2&sn=c35056132a877e37c5af17f21dc8f861",
     "EDA行业研究报告(2026):国产替代加速,EDA产业生态重构", "锦研视角", 9, "报告图文版：EDA四阶段发展历程；设计/制造/封测三类工具分类表；波特五力分析；境外三巨头与中国主要企业介绍；产业链四方协同闭环（EDA厂商-Fabless-Foundry-OSAT）", "EDA-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyODgzNzMyNg==&mid=2247503878&idx=1&sn=71dfde09c8ccdd8f07c4c4cba8990156",
     "EDA行业研究报告(2026):所有国产EDA加一起,等于一家西门子", "报告解读号", 9, "国产阵营13%份额=一家西门子；全球增速9.3%vs中国18.7%但增量不归国产；六家国产企业分工；区域分工（北京全流程/华东器件建模/华南数字后端）；卡住国产的三件事（全流程/工艺绑定/复合人才）；2028窗口期判断", "EDA-4"),
]

T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows = T.load_pool()
for u,t,auth,note,rnd,score in ROWS:
    for r in rows:
        if r["url"]==u:
            r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"eda"})
T.save_pool(rows)
print("eda round1-5 added:", len(ROWS))
