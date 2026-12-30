# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "equipment"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI4MzMyNTMxOA==&mid=2247494160&idx=1&sn=b08cf9ed8fe8346176352ac3ecc6f03e", "国产光刻机再进一步:上海微电子夯实芯片制造根基,助力破解算力卡脖子难题", "清友创联科创AI", 9, "区分干式/浸没式/EUV技术路线,拆解全球光刻生态与国产化短板,产业分析视角清晰", "equipment-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTEzNzUyNQ==&mid=2247530775&idx=3&sn=5e1f4ed3189e25bbe431c1e5e7480a39", "“半导小芯”成长记:从晶圆到芯片的灵魂环节", "科普重庆", 8, "以拟人化科普串联光刻/刻蚀/掺杂/薄膜沉积/CMP全流程并点国产设备,契合应用层定位", "equipment-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NTQyNDQzOA==&mid=2650091671&idx=2&sn=0fae2ce31bab72a1caa8282a37a2bfb3", "国产刻蚀三巨头,中微、北方华创、屹唐,谁离“全球顶级晶圆厂”最近?", "疆亘资本", 9, "以客户验证周期为切入点对比三家刻蚀企业技术、客户与国际化路径,产业与案例视角兼具", "equipment-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNDY0ODQzMg==&mid=2247528395&idx=1&sn=aa772885b77a67e706582898293f84ad", "破局!量/检测设备的“中国速度”", "产业研究号", 9, "系统梳理量检测全球寡头与中科飞测/精测/东方晶源/新凯来等国产玩家的技术突破与装机进展", "equipment-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NjI3NzIwOQ==&mid=2247498284&idx=1&sn=1ac21e80bb1379063c4458bb74d433ca", "国产半导体量检测设备迎来重要窗口期", "芯思想", 9, "回溯KLA/Tencor技术演进并结合窗口期三大动力分析国产量检测替代路径,产业深度足", "equipment-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3OTgwMTIzMw==&mid=2247484522&idx=1&sn=53530f8b19e5aaa5ef8377cb7c3e1420", "一文看懂 KLA 缺陷检测:明场、暗场与电子束", "半导体工艺控制", 9, "用图示讲清明场/暗场/电子束检测原理与KLA六条产品线及数据链护城河,科普+产业结合", "equipment-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMTE3ODA5NQ==&mid=2247486940&idx=1&sn=10e70d9c821f601bd27199465a675984", "半导体产业链拆解(设备篇):量测与检测设备-国产化率最低的一个环节", "模仿就是妥协", 9, "拆解量检测“最低国产化率”成因、KLA生意模式与国产替代进度,科普与产业分析兼备", "equipment-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMTE3ODA5NQ==&mid=2247486966&idx=1&sn=c44095f1d5c52870bf1850d1a02ae1d8", "半导体产业链深度调研(设备篇四):清洗与离子注入深度拆解", "模仿就是妥协", 9, "用通俗类比讲透清洗与离子注入原理、全球格局(分散vs双寡头)及国产化进度", "equipment-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTE5NjM1NA==&mid=2247483849&idx=1&sn=1d4e3eceee6d059bbf6348f5e070b021", "给芯片“定性”的两道工序:离子注入与退火,国产替代走到哪一步?", "晶圆制造研究", 9, "以打针/修复类比拆解注入与退火协同关系并结合扩产线型分析国产替代机会", "equipment-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NTY5OTcxOA==&mid=2247484878&idx=1&sn=d9871079c198fa1f456c99d1cfd77820", "一天吃透一条产业链——半导体设备", "产业链研究", 9, "按零部件/前道九大设备/后道封测逐层梳理市场规模与国产化率,产业链入门框架完整", "equipment-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTM3OTk0Ng==&mid=2247483761&idx=1&sn=425d000c86b2de7c9de3050a4e6a9810", "每天了解一家半导体公司03 泛林半导体:芯片制造的“雕刻大师”", "半导体公司观察", 9, "从发展历程、核心壁垒、风险与产业链坐标多维刻画泛林,公司案例科普视角", "equipment-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4ODI2MDI4MQ==&mid=2247483860&idx=1&sn=ea11291496a164f7a0263f44087fb2cc", "全球半导体设备产业全景:产业链地位、行业性质与全球竞争格局(多图表)", "产业研究号", 10, "系统呈现设备行业价值与技术壁垒、周期成长双属性及美欧日韩中多极竞争格局,框架完整", "equipment-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNzU5NjkwNw==&mid=2647723915&idx=1&sn=154cb63b64569bb0cc51efac1c8dc1d8", "半导体设备全产业链深度分析(仅分析)", "产业观察", 9, "覆盖上游零部件到下游客户全链条、国产化分层进度与2026-2030发展路径,产业分析视角完整", "equipment-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
