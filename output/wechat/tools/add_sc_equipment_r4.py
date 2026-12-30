# -*- coding: utf-8 -*-
"""半导体设备 R4（前缀 sc-r4-2）：7 篇科普/应用层候选入池"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T

FOLDER = "equipment"
# 元组: (url, title, auth, score, note, rnd)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQ1NjE0Mg==&mid=2247483754&idx=1&sn=f56d7d33b88bd52c110ee9dd5068b396&chksm=f2e6de5f42314697a2a1883cbb36f3c749f21089005e03a682638e949b9f8fa50a8534ce1184#rd", "涂胶显影机:把光刻机夹在中间的设备", "科金杂谈", 9, "半导体设备系列科普：涂胶/曝光/显影三联机in-line联机，3000-5000转甩胶膜厚误差<1纳米、95%胶被甩废；ASML收购SVG失败后绑定东京电子的商业案例；黄光区冷知识与国产芯源微一步一台阶追赶", "equipment-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0MjU1MjgyMQ==&mid=2247627499&idx=2&sn=1c94f2623fbee79569bebc7f8b0de2d5&chksm=fa122f53bc32de58481eb91ce3c747e14680d98d97c715e75b64a1c174baf3a841c5d7a00d12#rd", "芯片是“堆”出来的:PVD、CVD、ALD三大薄膜沉积工艺一次讲清", "今日光电", 8, "用“溅/长/摞”大白话讲透三大沉积：PVD溅金属快但台阶覆盖一般、CVD化学生长介质是量产主力、ALD原子逐层先进制程刚需；约80%漏电短路与膜质相关、需量测闭环；沉积是国产化确定性最高赛道之一", "equipment-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNTYxODc4NQ==&mid=2653384033&idx=1&sn=82c61cded589a1418b38d8f850e84520&chksm=81c3c5be2dcf392910404fdccb4dae66ad49914952b36baa97c994450440e1d0778e4e572d61#rd", "刻蚀CCP/ICP、薄膜沉积PVD/CVD/ALD,国产化的真实位置", "AI产业链研究", 9, "用“减一层加一层”讲透刻蚀沉积：CCP啃硬介质/ICP刻软材料/ALE层层剥；国产化率三口径辨析（存量35%、当期采购21%、新线招标55%）；北方华创/中微/拓荆/盛美四家分工与结构分化", "equipment-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQ1NjE0Mg==&mid=2247484098&idx=1&sn=6ac11155e304de69fd50378f18060974&chksm=f24f94b265da97cb4430e651a3a5ef990b81da3118163582def56f413eaf4ca1fb1a0af33724#rd", "中微与国产刻蚀机的二十年", "科金杂谈", 8, "以米粒刻十亿汉字类比刻蚀精度，梳理中微二十年三级跳；双反应台结构创新省30%材料成本而非压价；全球份额3%-6%与国内CCP超60%两个数字对照呈现国产替代真实坐标", "equipment-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTc4OTU1Nw==&mid=2247485091&idx=1&sn=2149cad4f057c6184e49947fcdefdab7&chksm=f1431062b25a85021be2322d0c7eed67001b924a028511ce462d44167c7f4ccde04a13eeee57#rd", "半导体设备12讲(九):热处理设备,氧化、扩散、退火、炉管,以及北方华创、盛美上海", "半导体设备12讲", 8, "热处理设备品类科普：氧化/扩散/退火/RTP用途对照，炉管批量稳定vs RTP秒级低热预算；逻辑/存储/功率下游工艺窗口差异；北方华创平台矩阵与盛美从清洗 extend 到炉管，文末声明不构成投资建议", "equipment-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDUzMjg4NA==&mid=2247484599&idx=1&sn=1f3979484a24dab67bedda95890c008e&chksm=c564ab182553eeab4ef00fb84d15e9fe7374a4a2b9d36feb3a74b45586b436e52ce4dad9c5e1#rd", "交期100周、订单850亿:今天又缺料替换了么?", "大色谜", 8, "从“缺料替换”切口讲设备供应链卡点：MFC/真空阀交期拉长至100周与16-18个月；长鞭效应下VAT订单+75%收入仅+3%；MFC/射频/ESC/真空阀国产化分档与12-18个月认证壁垒，仅供产业科普", "equipment-r4-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzQ4MDQwOA==&mid=2247484817&idx=2&sn=49e81b4a7507e1f255d851d1649b3831&chksm=f294ab39dc27458cf1b8589a5cabc839097a56c6f274dd9db8436b141fe1c247fe1240384e76#rd", "高端光刻配套需求激增,国产浸没式涂胶显影设备正啃下前道最后一块硬骨头", "半导体设备观察", 8, "前道Track国产化率个位数、被海外垄断近九成：与光刻机联机的WPH木桶效应与毫秒级PED锁良率；芯源微KrF验证转规模采购、盛美Ultra LITH湿法跨界第二条路线", "equipment-r4-7"),
]

T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
