# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "primer"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI2ODE0MTQyMA==&mid=2247485384&idx=5&sn=ed29c4f66878b54c3ef9d166a70d68ea", "【科普新体验】动图加详细解说：让你看懂芯片是如何制造出来的", "佰思科学小课堂", 9, "动图科普标杆：设计/制造/封测三步拆解，晶体管开关原理、线宽与5nm含义、11个9高纯硅、晶圆尺寸演进、氧化涂胶光刻蚀刻离子注入全流程配图；结尾关注尾巴轻微", "primer-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTE4NDA3OQ==&mid=2247483657&idx=1&sn=3f66be2059db5bb0f94b5a7a854d7036", "一文读懂半导体：从小白到入门，看这一篇就够了", "半导体干货局", 8, "小白友好入门：半导体材料(Si/SiC/GaN)辨析、九个九提纯类比、光刻/刻蚀/掺杂五步、设计制造封测设备四段产业链全景，配中英对照示意图；正文扎实但含发现投资机会尾巴已折价", "primer-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTI4NjIyNg==&mid=2247483697&idx=1&sn=adcef1d70931c5903f3861c7fa1acfd8", "入门03 半导体、芯片、集成电路，别再傻傻分不清", "半导体技术芯视界", 8, "零基础概念辨析：用盖房子比喻讲透半导体(砖头原料)→集成电路(户型房间)→芯片(可入住成品)三者层级关系，附沙子到芯片极简链条与速记总结；系列连载有下期预告尾巴", "primer-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTU3MDg5NQ==&mid=2247484563&idx=1&sn=89ed9e8b95712e845955154533ab71d3", "小白必看 30 秒搞懂半导体主流运作模式，看完直接入门", "芯途小栈", 9, "产业链模式入门好文：大白话+对照表讲透Fabless/Foundry/IDM/CIDM/VIDM设计制造模式与OEM/ODM/OBM/EMS/IDH代工模式，含代表企业、适合岗位与择业建议；纯科普无硬广", "primer-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxMTU5OTExOA==&mid=2247488027&idx=1&sn=93385c57633b60138302c8b9072cf88e", "晶体管的工作原理", "电子技术科普", 10, "系统通俗晶体管科普标杆：BJT与FET两大类对比、MOSFET电场控制通道与阈值电压、NMOS/PMOS与CMOS反相器、0和1电压表示、放大机理、真实器件非理想限制、FinFET/GAAFET演进、常见误区，配大量结构示意图", "primer-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2OTkyODA4MQ==&mid=2247560089&idx=2&sn=4c028bf670c5483919296031aa8d2c9c", "科普时间 芯片为什么那么难造？", "科普中国", 10, "历史脉络科普长文：真空管ENIAC→肖克利巴丁布拉顿晶体管→基尔比诺伊斯集成电路与八叛逆硅谷→光刻技术诞生→EUV光源锡滴等离子体与蔡司镜子13.5nm→逻辑存储模拟CPU/GPU/通信芯片应用；科普定位完整无投资导流", "primer-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MTQ5MzEzMA==&mid=2247488767&idx=3&sn=b990b5c38288ef703260dbd80d68c07e", "【芯知识科普】硅光芯片科普", "北京集成电路学会", 9, "权威机构硅光入门：光工厂比喻讲基本概念、光电效应工作原理、波导光栅调制器探测器、发展历程、高集成低成本低功耗高速率四大优势、数据中心光通信传感AI四大应用；无硬广", "primer-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTg2OTgwMA==&mid=2247483673&idx=1&sn=4b421aa696580671e876dce7315dc8cf", "什么是硅光？—— 一篇文章看懂未来的光芯片", "光子芯语", 9, "通俗类比佳作：马车/卡车/飞机讲电传输到光传输演变，硅+光混动车比喻理解硅光，速度功耗带宽数据对比，数据中心/自动驾驶激光雷达/医疗传感三大场景，短期中期长期展望", "primer-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5MDQ4NTYyNg==&mid=2247491060&idx=1&sn=aeae03c132933a12531db34a306dd96e", "光芯片科普：看不见的数字高速路，AI时代的算力“隐形心脏”", "光芯片科普", 9, "应用层科普：光芯片电光转换翻译官定位、光芯片vs电子芯片分工对比、有源无源与光通信光传感光计算分类、数据中心5G激光雷达消费电子应用、InP/GaAs/硅光材料与外延壁垒、国产化意义", "primer-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
