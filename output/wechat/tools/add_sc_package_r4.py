# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "package"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzU5NzA3MDQxMA==&mid=2247667293&idx=2&sn=623e3082fd629526b18940015787f3e3&chksm=ff3093c1e8c17360eb07cc830c72809bfc555156181462be70a8068c4c4fd64b429e0d096ae5#rd",
     "先进封装来了-2.5D、3D 与 Chiplet —— 芯片“搭积木”的新时代", "旺材芯片", 9,
     "通俗科普标杆:工位/楼层/乐高三重类比讲清2.5D并排、3D叠层、Chiplet按职能拆分,附传统vs先进封装对照表与UCIe标准、KGD良率概念。文末社群导流,主体扎实扣分保留", "package-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyNzE1MzAwMA==&mid=2247515925&idx=1&sn=f2559b65ee5a92ad1101859b52810b1c&chksm=fb4243955e2c69b016df2c3a0928306278f25b73d8630edf6a0973b6cbe7052d27adacc38e8e#rd",
     "2.5D、3D与Chiplet怎么区分?看懂先进封装结构", "半导体之芯", 9,
     "概念辨析佳作:分清物理拓扑(2.5D/3D)与系统架构(Chiplet)两个维度,讲透HBM为何同时贴3D堆叠与2.5D互连标签、UCIe规范边界与已知良品裸片,配记忆卡与结构示意。无导流", "package-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0Mjg4NTMwNQ==&mid=2247487680&idx=1&sn=07418d32cf3d8ee34381ac657d29143c&chksm=c24de6bdf8322b3e9fa0693e252751f927f3465770ec0a360f5a3b5599ef1485e1493c93cf0d#rd",
     "先进封装: 2.5D、3D、 Chiplets、HBM", "半导体封装科普", 9,
     "系统梳理先进封装全貌:扇出/2.5D/3D/SiP/Chiplet分类、中介层TSV/RDL/微凸点/混合键合五种互连载体、2.5D与3D对比表、GPU+HBM带宽需求和优势挑战权衡。科普全面无导流", "package-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzNTI5MTg3NA==&mid=2247496143&idx=1&sn=92919ebc8a9113a6812c9773be89f881&chksm=fbfedc5d32aa03bdda78179321eeb6d14a82c6ba56925a831c57ff9aba2218cc6e96ca6193ae#rd",
     "台积电HBM封装暂弃混合键合,续用微凸块技术", "芯机甲", 8,
     "产业动态+技术科普:台积电HBM4前期沿用微凸块、5μm凸块2028量产、JEDEC 775μm堆叠高度上限,对比MR-MUF与TC-NCF工艺及SK海力士路线图。文末社群/知识星球导流,主体扎实扣分保留", "package-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDM2NDA3Mw==&mid=2247485118&idx=1&sn=aafe76e8d27dd080e30e690cc4a26db4&chksm=f244dc09574e406dc48571294197b5d01ec1b624797a49b98932064fa0c5dac4c459bf7d0f32#rd",
     "台积电 2026 技术论坛:制程、先进封装与共封装光学", "半导体技术解读", 9,
     "逐页精读台积电官方简报:CoWoS中介层3.3→14倍光罩路线、SoW晶圆级集成、SoIC混合键合间距与互连密度56倍、HBM带宽增长、COUPE共封装光学能效与延迟。产业动态+科普,无导流", "package-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMzMyOTY3Ng==&mid=2247556904&idx=1&sn=db85bef76106f3d631fbd00a1e8ede92&chksm=c0125d7890c4d00cfac84cf95ac892e979f5748ce9f5cbe1efac1e9865ae2d698261896bd5a2#rd",
     "2026 VLSI台积电异构集成全解析:CoWoS、SoIC、玻璃载板与CPO共封装技术对标国产路线", "未来半导体", 8,
     "后摩尔异构集成产业动态:台积电3DFabric四大技术量产实测数据,国产FOPLP长电XDFOI、TGV玻璃载板、HBM堆叠与CPO四条追赶路线对标,双路线差异化判断。文末展会导流,主体扎实扣分保留", "package-r4-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
