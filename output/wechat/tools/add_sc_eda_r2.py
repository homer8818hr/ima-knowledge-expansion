# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "eda"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA4ODcwOTExMQ==&mid=2655825531&idx=6&sn=6208684c2093e16a45a9f729e4afcaae", "CICC科普栏目EDA是什么?为何被称为芯片的\"工业母机\"?", "中国指挥与控制学会CICC", 8, "中科大作者/科普中国出品的权威科普：以摩天大楼类比讲透EDA覆盖设计-仿真-验证-物理实现-制造全流程，并拆解先进制程量子效应/OPC/3D集成等命门与产业链PDK协同", "eda-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxNjIwODk2MA==&mid=2247485367&idx=1&sn=f201179ad5af86ec8e22794ec95a6f7e", "一文读懂芯片设计EDA工具", "芯片技术与工艺", 9, "9300字系统梳理：EDA定义与左移理念、工具分类谱系、数字前端/后端与模拟设计全流程、仿真综合布局布线签核各环节的代表工具", "eda-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NDE4OTkwMA==&mid=2247569155&idx=1&sn=d90840ab818e8ed1b48efbabfe3c21d3", "模拟和射频､器件､FPGA､数字方向和EDA的前景介绍", "半导体职业观察", 8, "从从业方向与就业视角介绍模拟射频、器件、FPGA、数字及EDA各方向的前景，契合应用层与职业发展视角", "eda-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MDU4MDk5Ng==&mid=2247484554&idx=1&sn=fee0946ea38eea92528625544777a7cc", "\"EDA算法\"入门指南(2):课程与学习资源", "EDA算法学习号", 8, "EDA算法学习资源全景：三巨头与国产EDA图谱、开源工具(YoSys/OpenROAD/OpenTimer)、国内外课程书籍与EDA算法竞赛，学习路径清晰", "eda-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTU4NTI3NA==&mid=2247493063&idx=1&sn=cb13a217f40d393a5b5c47ccbe411bf2", "深度解析:EDA 设计流程全步骤详解与关键要点", "EDA星球/电子创新网", 8, "逐步拆解设计输入、功能仿真、综合、布局布线、物理验证(DRC/ERC/LVS)到后仿真的完整设计流程与代表工具", "eda-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMTczOTExNA==&mid=2247504741&idx=8&sn=9b3781ff1a4254f4876a43802a35120b", "芯片行业知识系统学习-16 EDA工具:芯片设计的软件基础设施", "芯片行业知识系统学习", 9, "系统科普EDA软件基础设施：全流程九步与各环节工具、三巨头产品线与市占、仿真/综合/布局布线/物理验证核心工具、七大技术壁垒与国产突围现状", "eda-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjEyODE4MA==&mid=2653328577&idx=1&sn=e6bb9a72f054d335056b2b37d7d321b4", "断供阴云下,EDA概念股暴涨!华大九天､概伦电子能否扛起大旗?", "时代周报", 8, "主流财经媒体产业深度：BIS断供事件后，系统复盘华大九天/概伦/广立微并购补链路径与全球三巨头60余次并购史，含行业专家观点", "eda-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjI0OTI0OQ==&mid=2247486089&idx=1&sn=f48f2cf1a989889acb272a5cf9b6d184", "华大九天､概伦电子与广立微的\"买买买\"之路", "新流", 9, "国产EDA三强并购整合深度复盘：广立微控股亿瑞芯、概伦四次并购+九次股权投资、华大九天收购阿卡思与芯达科技，附投融资数据与行业出清判断", "eda-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NzYzNzY3Nw==&mid=2247486232&idx=1&sn=9c44cf9c0c0dd29dc513afb3953ee832", "EDA 是什么?国内主要公司有哪些?", "半导体科普号", 8, "科普EDA定义、发展历程(CAD/CAE/ESL)与应用领域，并逐一梳理华大九天、概伦电子、广立微的业务与产品定位", "eda-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3Mjc2MTc0OA==&mid=2247483924&idx=1&sn=4ca6211fa45020b8c8b32b483e3237e1", "EDA:工业软件卡脖子清单上最深的一道坎", "工业软件卡脖子系列", 9, "工业软件系列深度：用公开数据拆解国产化率6%→19%爬坡、比CAD/CAE更难的四重原因、两次断供事件、国产三强差异化突围路线与三股推力及清醒账", "eda-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjMyMjU3MA==&mid=2247483942&idx=1&sn=70c5708615fa031dca17253b6f218059", "半导体EDA/IP核(七) 芯片之母的国产突围:从被\"卡脖子\"到定义新规则", "半导体EDA/IP核系列", 9, "EDA+IP全景深度：三巨头认证壁垒、国产三剑客经营数据、韬定律3D全栈EDA换道超车窗口、RISC-V去ARM化与产业链公司一览", "eda-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
