# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "fab"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3MzkzOTM1Ng==&mid=2247499735&idx=3&sn=1d8f2b4dac40b3b08723fe6092e1d073", "台积电最新扩产计划:2/3nm全面提速", "经济日报（转载号）", 8, "披露台积电2/3nm至2027中的产能规划、GAA架构切换与High NA EUV铺路，产业与资本开支视角", "fab-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMTMyMjE5Ng==&mid=2247485761&idx=1&sn=590637040b15524e4d55c3ec9552ec73", "台积电(TSMC):从纯代工模式的开创者到先进制程的“单极”核心", "芯智设", 9, "系统拆解纯代工模式、节点演进、3DFabric与客户结构，2025先进制程占晶圆收入74%的公司深度研究", "fab-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyMTAwNTQyNQ==&mid=2247484725&idx=1&sn=a8c3541d205bb2e9886b1de8c1ecc2e4", "台积电2nm一片3万美元:先进制程怎么就变成了配额制", "产业科普号", 9, "以2nm单片3万美元切入讲透GAA、良率爬坡与买卖方反转，科普与产业应用层兼具", "fab-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NjQxMTgwMg==&mid=2650915555&idx=1&sn=87bd731b0d534d938ed072e2734c7460", "先进制程与成熟工艺分化:全球晶圆代工格局里的份额、含金量与赛道之争", "吴老师（ccnu_5G）", 8, "Counterpoint 2026Q3代工份额75%数据的深度解读，提出先进制程与成熟工艺两条赛道分化的独立判断", "fab-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxOTUxMDAyNA==&mid=2247518717&idx=4&sn=8e3d6b172d2b765061e96fec5b4d1e5a", "财通建筑 洁净室专题(一):海外半导体资本开支梳理", "财通证券建筑", 8, "测算2026E全球半导体资本开支1894.8亿美元与洁净室建设产值，典型投资与项目管理视角", "fab-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTM4NzYyOQ==&mid=2247483773&idx=1&sn=d6f6753a1e589ff40f59564773824aa9", "芯事知多少 Vol.09 晶圆键合与先进封装:当摩尔定律撞上物理极限", "芯事知多少", 9, "科普后摩尔三条路径与七种键合方式，配CoWoS/HBM/Chiplet/面板级封装全景，契合科普与产业应用层", "fab-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
