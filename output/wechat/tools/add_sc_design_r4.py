# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "design"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzUyOTg1NDM2Ng==&mid=2247498457&idx=1&sn=1fccfcd50e25ded287ed3ce53dde22e9&chksm=fbe79b893c57f18cc2bed5cdcbb420cac4c8c02a942168b9ba26bfa18064c99017102d75904d#rd",
     "芯片知识科普:第3章 芯片设计流程:从想法到图纸", "半导体行业数据研究号", 9,
     "盖楼类比讲透设计8步与五层抽象,验证占70%时间的代价、逻辑综合/布局布线/时序收敛/GDSII、流片成本与MPW拼车、fabless/Foundry/IDM分工、SoC与IP复用,配术语表。文末知识星球导流,主体扎实扣分保留", "design-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzODk5ODYxOA==&mid=2247484743&idx=2&sn=bcc6424084af491e5175a650a5f1b964&chksm=f1d6e02cac9f371e62015229d9420ae1451d99ea1e4d36ac9d9a0d34b87d3e57a9a512906965#rd",
     "RISC-V第三条路线:门槛不在造芯片在做生态", "SICA半导体产业链图谱", 9,
     "十五五规划视角辨析RISC-V真正瓶颈在编译器/工具链/软件生态而非造芯片,五层产业链拆解、25%份额与100亿颗出货辨析、三个观测点。与已收玄铁C950/百家谱角度错开,产业科普视角", "design-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwOTQzMTE0NQ==&mid=2247489977&idx=1&sn=8351609adfa188a408cf4121f453d290&chksm=c004fe5bd33101c50d52bc5d8ce6b50658960abf2d728ce4298c0b2cd4f360e516d4dbdf7d80#rd",
     "RISC-V百家谱第2期:从IP核到量产芯片,谁在“地基与躯体”上跑得最快", "RISC-V产业研究", 8,
     "聚焦IP核/架构层与芯片设计层,盘点平头哥玄铁C950、赛昉NoC+CPU双自研与700万颗出货、进迭时空K3、元石智算四种位置,含审慎风险视角,IP核授权到量产的产业链科普", "design-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTU4NTI3NA==&mid=2247494190&idx=1&sn=1a2e758051ff192fe4003f8b8b314c4e&chksm=cf1d6f8edea6522aad399399fdb3db7e8d98383c0bc0531afa1345856a6c4d8ac6181072334d#rd",
     "真正搞懂 IC 设计:芯片从需求到流片完整流程", "EDA星球", 8,
     "从EDA使用角度梳理数字/模拟/射频三大赛道,数字前端RTL、DFT、后端物理设计全流程与PPA/PDK/时序收敛等术语,讲清EDA工具与电路原理关系。文末加群导流,主体扎实扣分保留", "design-r4-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
