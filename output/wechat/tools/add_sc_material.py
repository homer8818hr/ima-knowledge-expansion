# -*- coding: utf-8 -*-
"""半导体材料文件夹5轮：11篇候选入池"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T

ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MzAwNjc3OQ==&mid=2247484978&idx=1&sn=d5a9fcf85df30bb47333e5cbca7df7c0", "半导体核心细分材料深度研究:硅片、光刻胶、特气、靶材四大卡脖子赛道", "券商研报整理", 10, "四大材料占市场65%以上：硅片9N纯度/12英寸国产化<10%；光刻胶日本垄断90%高端/国产<5%；特气四大寡头95%/单线120种；靶材替代最快；替代进度靶材>特气>硅片>光刻胶", "material-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NjA3MjQzMg==&mid=2247508018&idx=1&sn=0a08363efeab7a1e83dee21830271f34", "半导体四大核心材料全解析(硅片/电子特气/光刻胶/湿电子化学品)", "行业科普号", 9, "四类材料核心作用+格局+龙头：硅片占晶圆材料30%/12英寸国产20%；特气纯度9个9/华特ASML认证；光刻胶分级GI→KrF→ArF→EUV/ArF不足5%；湿电子化学品SEMI G5级", "material-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTcxNjQ4NA==&mid=2247483806&idx=1&sn=feaeea4139bdb7953b9bffd620737d77", "半导体材料深度梳理(二)——电子特气、光掩膜版、光刻胶", "产业链研究号", 9, "电子特气2025-2030 CAGR 31.2%/六氟丁二烯现货涨200%；上游氟化工原料+纯化设备+气瓶配套全链条；掩膜版28nm以下国产化<3%；全球三大寡头80%份额", "material-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0ODYwNjk4NQ==&mid=2247494992&idx=1&sn=2dd955042da021f69d24344bf23fa85d", "新材料和新能源赛道:2026光刻胶深度分析", "产业研究", 10, "光刻胶定义/构成（树脂40-75%成本）/分类/市场空间（2024全球64.28亿美元）；日本占我国进口76%；2025年11月日本将EUV胶纳入出口管制逐案审批90天；客户验证2-3年壁垒；国产G/I线突破ArF不足1%", "material-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MzU3ODM3Ng==&mid=2247516933&idx=6&sn=f25b2d9ad28d9fe27d07d292263de85d", "2026-2032年半导体光刻胶行业深度调研及投资前景预测报告", "普华有策", 8, "全球市场2025年297亿元+15%/前四大日本企业87%份额；KrF 79亿ArFi 76亿；国内2024年80.5亿+25.39%；技术趋势高端化+AI辅助分子设计；产业链协同深化", "material-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDIwNDg1Nw==&mid=2247484814&idx=1&sn=ceb65762e64a314c3ed8b1f66f85a99f", "国产半导体材料(深度解读)科普边听边读", "捷哥的行业宇宙", 10, "盖摩天大楼大白话比喻：硅片=地基/光掩模=施工图纸/光刻胶=感光涂料/湿化学品=清洁剂/抛光材料=砂纸/特气=化学药剂/靶材=喷涂机喷嘴，后道封装材料五类逐一科普，产业链逻辑表", "material-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNTY5MDg1Mg==&mid=2247485644&idx=5&sn=1ff90b1087e346ccbd9edcee8eb9a608", "卡到硅片了!日本给中国硅片涨价22%还配额,中国12英寸自给率只有15%", "科技有温度", 10, "SUMCO配额分货；12英寸全球前五占85%而中国出货仅4-5%；长协价致SUMCO卖多亏多（亏44亿日元）；AI服务器硅片消耗3.8倍/HBM 3-4倍；月缺口168-180万片；2027年70%目标与认证12-18个月时间差", "material-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzODg3NTQzOQ==&mid=2247488277&idx=1&sn=01815754ff4b3fdf371bc9f2e3a9b676", "芯片地基12英寸大硅片:百亿并购背后的国产化冲刺", "固态电池新材料", 9, "12英寸出片率8英寸2.5倍；前五厂商90%份额；国内自给<20%；先投后控并购模式（3.8亿参股28%→全资）；标的通过长江存储认证进入中芯供应链Q1营收+62%；行业量价齐升周期", "material-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0ODYwNjk4NQ==&mid=2247495098&idx=1&sn=c794d3f9197bd938b07d18ba444e5d35", "第三代半导体材料梳理:碳化硅氮化镓氧化锌氮化铝金刚石", "凌云研投", 9, "三代半导体演进图；2025我国第三代半导体功率市场227亿元+28.6%；SiC衬底成本占47%外延23%/2024-2030 CAGR 39.2%；GaN主攻650V以下高频；超宽禁带氧化镓金刚石被视为后硅时代关键", "material-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjQ1MTgxNw==&mid=2247485486&idx=1&sn=01a8ab31e414e66962831fb527ca3c0f", "一篇读懂一门芯技术:碳化硅SiC(第三代半导体入门)", "业内芯解", 10, "科普标杆不堆公式：禁带3.26eV/击穿场强10倍/热导3倍/漂移速度2倍→耐高压高温低损耗高频；SiC MOSFET vs 硅IGBT（无拖尾/100kHz+/效率99%/体积重量减三四成）；应用版图与三盆冷水（单价/长晶良率/栅氧可靠）", "material-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTM2NTYxMQ==&mid=2247483821&idx=1&sn=aac0c88afef63af9d565b6332dd37b52", "封装材料:芯片的外骨骼——ABF载板、键合线与塑封料", "产业科普号", 10, "ABF载板=骨架/键合线=神经/塑封料=铠甲，三者占封装成本40-60%；味之素ABF膜95%垄断/大陆载板份额4-6%；铜代金（铜线占70%+）；EMC一代封装一代材料；微笑曲线配方40-60%毛利vs中游15-25%", "material-5"),
]
T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool()
for u,t,auth,note,rnd,score in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"material"})
T.save_pool(rows)
print("material added:",len(ROWS))
