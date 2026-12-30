# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "fab"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkwMDQ0MzgxMg==&mid=2247485445&idx=1&sn=e9f7fe4c637df1a6b04af5dfaceed877&chksm=c1e2049932bcfa6e4eb3c1c1252ebaca46beff2f100c8c0c45d517910e894b55b2ee46c68b72#rd", "进了 fab 到底有哪些岗位,每天都在干什么", "半导体职场科普", 9, "用岗位地图讲清PE/EE/PIE/YE/MFG/厂务分工与学历入口、倒班现实,零门槛晶圆厂运作科普", "fab-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjI4ODAxMw==&mid=2247625241&idx=2&sn=4549a07f959dc01f535e8188bb6d197c&chksm=c0cbf190ae4743bb802f28f353fd84f1e3132c1887d68a64d1a607a3cbdd75383ed7ff74ebe8#rd", "芯片知识科普:第5章 从晶圆到芯片:制造流程全景", "半导体综研", 9, "以一片晶圆的三个月为主线讲无尘室、天车FOUP、黄光区与前后道循环,晶圆厂运作科普佳作", "fab-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTUxNzIyMw==&mid=2247483828&idx=1&sn=8a920ec5c4206e8bdba77787f8b04bd1&chksm=f5d9cd105e492ffe8e702d4b5aa4acc9e4d3ba555668858e62e4625d189a860642c7b3acc8c1#rd", "2nm、3nm、5nm 到底代表什么?先进制程命名真相", "半导体技术前沿", 10, "讲透节点数字不等于实际尺寸、多厂商命名无共识及PPA比较口径,多信源核验的制程演进解读", "fab-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4OTg4MzUwOA==&mid=2448268038&idx=2&sn=88457b7f0c99393fab956f0636fdb295&chksm=85b2361ace083a176c8793309cbc9bf5e3e9eb4faf7598dd75711ebdf2c024a37aab9c9fd9c9#rd", "先进制程国产替代提速:晶圆代工(Foundry)产业及厂商梳理", "产业梳理笔记", 9, "系统讲清IDM/Fabless/Foundry/OSAT模式与代工业务流程、先进成熟制程厂商格局,声明不构成投资建议", "fab-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjg0NjU1OQ==&mid=2247522087&idx=1&sn=24d53aabd518c737bda1097a51c20506&chksm=9ba583dba71169b80439a0f0e3ec9763731418cb55b3175607d64f41a8454c55d99b29e9b24e#rd", "江苏“芯”力量一文看懂省内主流晶圆制造工厂(Fab)", "集成电路产业观察", 8, "盘点点江苏存储、特色工艺、功率与三代半晶圆厂,呈现多层次Foundry格局,行业科普无荐股", "fab-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzk5NTgwMw==&mid=2247483676&idx=1&sn=2eed06d3f672b32605550c8bcd5dc6b6&chksm=f141fc081d99865790aa523ed0c5ee65d9858d50fd7fe2554073efbe9c3fffcef4d9441c9077#rd", "一座晶圆厂如何持续运转?先看懂半导体Fab厂务全景", "POLARIS HUBTECH", 8, "用四条流加一个控制层讲清供配电、洁净、超纯水、特气等八大厂务系统,厂务科普扎实但有轻微品牌导流", "fab-r4-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMjYyOTMwNw==&mid=2247484836&idx=1&sn=5fe2871771897152c0f2bc4da8ab1e66&chksm=c1a0b15703d0ea87352ac7ea342351c5ddef9d85df088274b3d9812d3c74482f6289e4761774#rd", "洁净室:晶圆厂里最贵的那口“空气”", "厂务技术分享", 8, "从换气次数、FFU气流、ISO等级讲到马斯克微环境路线,洁净室运作科普透彻,末尾产业链个股梳理扣分", "fab-r4-7"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0NjkyNjYwOQ==&mid=2247578715&idx=1&sn=b0a8dc8ba621bf88eca75638cb9ace7c&chksm=fa59dc471c220738f121280aa09bf0355f21b03155549104d9bfc4d35f6734db440e69f66e9b#rd", "台积电宣布:全球最先进的 2nm 芯片,要在美国得州量产", "芯科技观察", 8, "借得州建厂讲清FinFET到GAA纳米片结构演进、PPA增益与NanoFlex,制程节点解读与格局兼备", "fab-r4-8"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
