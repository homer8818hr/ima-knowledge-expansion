# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "eda"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkzMzM2MjE0NQ==&mid=2247506976&idx=1&sn=f009a9302e89441fabb2514ff4ae3385&chksm=c328c6ffa603f3b91cd5164bfcb440e655c49fc676d59a59220ba204ff10c1a70f0338604960#rd",
     "【“中国芯”科普】EDA与IP:芯片设计的“画笔”与“积木”", "中国芯产教融合共同体", 9,
     "面向大众的双科普:EDA画笔/IP积木类比,EDA六环节全流程、三巨头74%格局、熊猫系统到加速突围、IP核软核固核硬核分类与自足率不足10%,附EDA/IP人才三层塔。纯科普无导流", "eda-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTc4OTU1Nw==&mid=2247484743&idx=1&sn=ceabea1eff3a509766ce640bae2cf6be&chksm=f1304ec3a3050c4e06035830ef7cb0eccb2519d12d56f2635169068661ac85542d74688be88b#rd",
     "半导体科普一 10讲(二):EDA是什么?Synopsys、Cadence、华大九天、概伦电子与芯片设计工具", "半导体科普系列", 9,
     "系列科普第二讲:EDA工具链按流程/对象分类、数字vs模拟EDA差异、全球三强坐标、国产华大九天/概伦/广立微定位,讲清如何看EDA公司财报与国产三层进阶,图表丰富且无导流", "eda-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MTg0NDY1Mw==&mid=2654034498&idx=1&sn=82ed2628249d24ece27bf11d64d9e335&chksm=bcbd1600751b941d85cd99be60900be78ad9d4352a21a6e406a495dfd8d426c1c0253b1a0f49#rd",
     "创业故事·从单点突破走向国产EDA全流程——华大九天“啃”下硬骨头", "证券日报", 9,
     "官方媒体深访式创业史科普:熊猫系统火种、模拟/FPD单点突破、95%面板市占、特色点工具+定制化打法、做全做优做生态,及工艺分叉/三维集成/AI+EDA三条新赛道。产业视角客观无导流", "eda-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODcxNTEzMw==&mid=2656292131&idx=1&sn=ee55695e4a2716fe4ee65ba66cc177f7&chksm=bcf89f6d7113d9ab70349e2615b8046c645b0ba4a3297253057224fa61235c953e22d67229f9#rd",
     "国产EDA软件深度对比评测:谁在领跑?谁在追赶?", "海比研究院", 8,
     "六力评估模型科普EDA格局:国内33家厂商分全流程/细分专精/点工具/集团延伸四阵营,华大九天/芯和/英诺达三家在产品技术安全等维度对比,含四阵营生存逻辑与五大趋势。含采购提示轻微导流,主体扎实", "eda-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0Mjg4NTMwNQ==&mid=2247487467&idx=1&sn=f01b24f49b6812f0174a6fa9164bd9ca&chksm=c27567a76d5066eeca3317e8af52e7d10b5caca0e586946649358a4e23b574dcf53dddec301d#rd",
     "读懂 EDA:核心企业盘点与 2026 产业进展", "Flink未来产链", 8,
     "海内外核心EDA厂商系统梳理+2026最新进展:华大九天Argus 3DIC、概伦EDA+IP并购、广立微SemiMind、芯华章/合见工软/芯和突破,及三巨头Agentic布局与三大趋势。文末加群导流,主体扎实扣分保留", "eda-r4-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
