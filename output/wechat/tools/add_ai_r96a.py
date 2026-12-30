# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
# 元组: (url, title, folder_code, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDUwODg1Mw==&mid=2247484122&idx=1&sn=b08081414a87ce18f2e8fc807f961d75", "话没说完它就动手：OpenAI Skydive实测成绩单", "OTHER", 9, "汇总官方演示、媒体现场与第三方上手实测，拆解17倍/26倍口径及成本隐私边界，核实严谨", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656228076&idx=2&sn=1322302b35e50f5e7399ed317a3d8545", "给奇观降降温：关于GPT-6.3 Astra和Skydive的13点冷思考", "THINK", 10, "以13点冷思考为热度降温，含亲测案例与L2辅助驾驶等独立判断，深度稀缺", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NjA1MzExMQ==&mid=2247485304&idx=1&sn=1689334986f01daf042332f420485e7e", "从GPT6.3 Astra到Skydive，数字和物理世界正在加速贯通", "THINK", 9, "把Skydive视为数字具身智能与泛化VLA，论证数字和物理世界加速打通，趋势视角独特", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMzI0MzM0Nw==&mid=2649806657&idx=1&sn=0dd72b8a6c3efadaa18156880161470b", "当AI Skydive开始实时接管电脑", "THINK", 9, "从编辑改稿实例切入，深挖算力账本、职场门槛与软件商业规则，社会影响分析透彻", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjAyNDUyMA==&mid=2651121749&idx=1&sn=2ad4feed8aefebf166005cbd3409808a", "刚刚，ChatGPT Skydive重新定义AI操控电脑，苹果最担心的事情发生了", "THINK", 9, "深度解读交互范式变革，提出ChatGPT或成事实操作界面的入口战争观点", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzQzOTczOA==&mid=2247531934&idx=1&sn=bd6d69be883d61ae36823707e4184861", "实测Skydive：操控电脑快到离谱，终于能扔掉键盘鼠标了", "CASE", 9, "第一人称实机实测，覆盖网页摘要、图表圈选、地图问路与京东购物等多应用场景", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NjI3NjQ0OQ==&mid=2247593956&idx=2&sn=43da46ed7d510abda1380279cffac715", "OpenAI发布Skydive，ChatGPT能实时操控电脑了！", "CASE", 9, "以改PPT三段练习为例的第一人称上手，延伸财务对账等落地场景思考", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODMwODE2NA==&mid=2247484914&idx=1&sn=0b80e5712ca4c275ed6a479e0cf4dcff", "动嘴就能指挥电脑干活：Skydive为什么能快10倍以上，开源平替Opensky", "SKILL", 9, "手把手给出Skydive与开源平替Opensky三条实操路线及安全避坑，可操作性强", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDQ5Mjk4NQ==&mid=2247484916&idx=1&sn=4d8788057b04232beb504a25720e5323", "OpenAI Skydive深度实测拆解：速度狂飙26倍，附免费开源平替全指南", "SKILL", 9, "深度拆解持续视听流架构并对比Freefall/Opensky平替与避坑，方法论清晰", "ai-r96-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNzc2NTk0NQ==&mid=2247624245&idx=1&sn=0e5779901d72e816c095bd4e546e5fb1", "OpenAI发布Skydive，语音实时操控电脑，比之前快17倍", "OTHER", 8, "科普向梳理边听边做、画圈教学、17倍速度与额度门槛，适合快速理解新品", "ai-r96-1"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
