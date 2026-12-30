# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "package"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTM5Nzg0Mw==&mid=2247486649&idx=3&sn=5bcfd6a9357b91da44c0d95da3a6b47f&chksm=f2871e518e00e9b241b7ceafc530568bca7659d3f9db7d1ba8aea88d3e7a2ea270a958cee9d6#rd",
     "科普:3D堆叠的三层结构——从并排到零间隙", "封装科普号", 9,
     "3D堆叠科普标杆:三层楼类比讲清2.5D微凸点并排、TSV垂直堆叠到混合键合零间隙,逐层给出节距/带宽/散热量化指标与HBM代际演进,并用带宽定上限、良率定返修、成本定节奏讲选型逻辑。无代码,附行业口径参数来源", "package-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNDkyMTM3MA==&mid=2247491905&idx=1&sn=c895a9de7d8202bf4c8a1af15c63205f&chksm=c31fdac22935ca926351e76810e2db15a49425acd85c7b1c7060a2ff00edcf5cf4dac6ac2893#rd",
     "混合键合:后摩尔时代的芯片堆叠新解法——全梳理", "产业科普号", 9,
     "混合键合产业科普:三句话讲清定义/价值/重要性,互连密度/功耗延迟/散热三个数字看代差,CIS/3D NAND/3D V-Cache已量产场景,HBM4推迟的良率成本逻辑,及国内设备/封测/材料产业链梳理与三个观察维度。声明不构成投资建议", "package-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NjU2MzYyMA==&mid=2247515051&idx=1&sn=cbe68bb165af21c1cc37837b986a0786&chksm=91d3844073b115ddc79f66a74ce7b6db2dae4015c94df58b5332b17077c9662380ebd28c7349#rd",
     "CPO详解——共封装光学如何改写数据中心的“光进铜退”", "光通信科普号", 9,
     "光子封装CPO科普:从AI集群功耗墙讲为什么需要CPO,可插拔→LPO→NPO→CPO→OIO演进路线,外置激光源ELS设计,良率乘法效应/光纤耦合/可维护性三大难点及全球格局与国产化进展。无代码,科普全面", "package-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNzgwMTQ2Nw==&mid=2247484582&idx=2&sn=b3072a583994f36839a79a6c925782ab&chksm=c12f00624f488d360ce54a300f6d22ec7a619c77d3af26c0b4034fc2a1f94a8c40967ca73508#rd",
     "AI芯片为什么开始用玻璃做基板?看懂先进封装中的玻璃芯TGV和产业链", "先进封装科普号", 9,
     "玻璃基板科普辨析:分清显示玻璃/临时载板/玻璃中介层/玻璃芯四种用途,讲透TGV与RDL/SAP/mSAP关系、10倍互连密度口径真伪、热稳定≠散热,及A股各环节进展与商业化证据框架。原创示意图,声明不构成投资建议", "package-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650486054&idx=3&sn=712412aca8f3be0d1945356646896d20&chksm=f31035b79c22a11443874c7af67bc5a0b8b8745d95eb3637599aa5ddd4b6614a0eba75664a4d&scene=27",
     "扇出型面板级封装(FOPLP)的铜电镀难点", "先进封装工艺号", 8,
     "面板级封装科普:讲清FOPLP在矩形面板上同时制作多个封装单元、RDL把密集连接点引到芯片轮廓之外,及半加成法形成铜线路与铜电镀均匀性难点。工艺科普向,时效性新", "package-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MDU1MTU5MA==&mid=2247484083&idx=1&sn=0a32a3057b59c569e58a277c630a15b4&chksm=cef087cdddb8e3261e6aec013fdc1a38625933cba6b6b94640d73ce6948c70799f328f19491e#rd",
     "TGV玻璃基板:AI先进封装的下一代核心载体", "产业链研究号", 8,
     "玻璃基板产业链科普:讲清TGV玻璃通孔替代硅中介层/升级有机基板的技术动因,上游原片设备-中游加工-下游封装三环节拆解,CTE/介电损耗/面板级大尺寸优势与应用边界,及市场规模与国内外竞争格局。声明不构成投资建议", "package-r5-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
