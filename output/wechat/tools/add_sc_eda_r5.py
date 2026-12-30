# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "eda"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzU2ODU5NzMzNw==&mid=2247588928&idx=2&sn=e632e27a88de9bfdd7264d10784ef8ff&chksm=fd9c6cb14a78cd20aa2586c6036b9857a2540236ff3add174e1ece620eaf504e8c6c98096d7b#rd",
     "芯人必读 | 芯片从图纸到量产:EDA工具全解析", "芯师爷", 9,
     "EDA细分工具与格局:三巨头70%与全流程捆绑销售模型、华大九天/概伦/广立微点工具定位、AI工具链(Synopsys.ai/Cadence.AI)、云化分工与Chiplet驱动的3DIC Compiler封装设计一体化,无代码。文末沙龙报名导流,主体扎实扣分保留", "eda-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxODc0MTUxNg==&mid=2655661416&idx=1&sn=27ad14d360a6b79d84d3a7bfafdb5b0d&chksm=819c167433838381ac07d0bfcee09e381acbace4948ac0345f7e6025be8c4253e905b0d5169d#rd",
     "国产EDA:“画”出中国芯的底气——从“缺芯”到“有器”,覆盖5nm到底意味着什么?", "产业技术解读号", 8,
     "国产EDA新品+产业动态:画板+计算器+质检员类比,拆解5nm全链路四步与华为韬定律V2逻辑折叠/混合键合换道逻辑,并泼冷水指出不等于大批量产、EUV与制造仍是短板、生态比单点更重要。无代码,声明不构成投资建议", "eda-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NTYxMzEyNg==&mid=2247485172&idx=1&sn=ad59de155e9d6a62d1316cbf3d5744d4&chksm=cef1870ee282ebaf63fdf509a90169fa9f5c677e1e6cfa94bcd79189f8e575c437300ce99334#rd",
     "彻底搞懂EDA:芯片产业链核心上游赛道", "产业科普号", 8,
     "EDA通识科普:盖房画图类比讲透EDA是什么与上游定位,电路仿真验证/智能布局布线/工艺合规校验三大作用,成熟制程已完善、先进制程与全流程仍有结构性缺口,本土单点突破梯队梳理。无代码无导流", "eda-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjg1MTUzMA==&mid=2247484639&idx=1&sn=e46ec575ec1998ffdab71acea0fb300a&chksm=f1fd655f9793ee8fe7d03ee2920b3383548de39536fae5afe78969662ce7916122646a58c6da#rd",
     "工业软件才是制造核心!国产EDA、CAD逐步替代,真实差距拆解", "产业观察号", 8,
     "EDA细分工具格局:基于工信部/赛迪/科技日报资料拆解CAD/EDA/工控三线,华大九天数字EDA覆盖约80%、上半年新推7款工具、28nm国产化突破、三巨头74%份额,及技术内核与生态两大短板。产业科普,声明不构成投资建议", "eda-r5-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
