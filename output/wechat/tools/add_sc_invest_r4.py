# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "invest"
# 元组: (url, title, auth, score, note, round) —— 只收产业投资逻辑/项目落地，明示不构成投资建议
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTYwNjA0OQ==&mid=2247487620&idx=1&sn=02519ca77c30c1a50b9db4dba5234d5a&chksm=f15296867f2aa35b48d0601946aa1327d896c69690ab589ea8c28144e2eb09603d540f4e9bbd#rd", "豪威84亿买镭芯：南京基金七年6.8倍，退出不走IPO", "中湛资本", 9, "并购退出产业逻辑新角度：拆解硅光激光器芯片补链价值、估值问询与基金退出路径，声明不构成证券买卖建议", "invest-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTQyNzY3OQ==&mid=2247484552&idx=1&sn=37819a0ba4cbbc6f6e318b17eb776e81&chksm=f580ddc48c5e6169d989fae561db3a6599c26358b7a7cbc502597ea6b2e56a84460d5ad93430#rd", "本周并购发审募资：三张温度计", "合洽资本", 8, "武汉奕材50.77亿增资12英寸硅片、羲禾硅光芯片申购等案例，钱押产线可验证环节的投资逻辑，声明不构成投资建议", "invest-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4MDA3MDE2OQ==&mid=2649612938&idx=1&sn=b87a429eaa39be6730fa82a7273354cf&chksm=f208914590fd4f276e462c1af8ae7877dacab2cf71cbb00ba4df3155df3663baa0a47aa8e5f2#rd", "3.9亿元罚没与16天注册，并购审核劈开两条通道：12月第三周资本观察", "宇端资本", 8, "以并购审核一紧一松解析产业逻辑清晰交易的快车道，含半导体基材专项基金与商誉风险提示，仅参考不构成投资建议", "invest-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzUwOTc3MjExOQ==&mid=2247534173&idx=4&sn=c7ff36445bdd936df42619845ce6bc9f&chksm=f85ab7d5486214d4edddca8914f584b41b80b23bc027f7bd6ab0fcbad06ab2c62b2fa8836cac#rd", "强化创新引领 聚力生态强链 加快培育壮大新一代信息技术产业", "青岛发改", 8, "地方集成电路产业培育样本：200亿产业基金以投带引、芯恩与物元等项目落地及全产业链补链强链，项目落地分析视角", "invest-r4-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS]); rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows); print("done", FOLDER, len(ROWS))
