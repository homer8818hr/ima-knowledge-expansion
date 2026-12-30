# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "material"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjM2MDk4MQ==&mid=2247485074&idx=3&sn=ad5aa710feff8692af51824860c94572&chksm=f583b60b5cda2559b8dff66c6ce4b64ebaaf555557afcd7a15b087acecc2cbc73e3618c37eda#rd", "清溢光电加码高端掩膜版,国产光罩冲刺 28–14nm 赛道", "电子专用材料", 8, "国产掩膜版龙头扩产公告解读，覆盖28-14nm节点攻坚与行业扩产周期，公司案例视角", "material-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzAxOTU1OA==&mid=2247485383&idx=1&sn=91490f544c5a6ab905f3f22e1c52c429&chksm=f2110cf5e69eeebf8a630a4f4b94cb8fc2d828d2f47d40c11489bbc3da3fac535f5946c4b867#rd", "半导体掩膜版(Photomask / Reticle,光罩)定义:光刻的图形母版,相当于芯片制造的\u201c底片\u201d", "科研服务技术", 9, "掩膜版分类、制作流程、关键指标与国内外格局的结构化科普，含空白掩膜版国产案例", "material-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NTA4ODI4NQ==&mid=2655374278&idx=1&sn=e3a2c9bb74ab3946fab80a775454ceeb&chksm=bce2c1a1815560ac1e157541916bac8b73e7ec8bf44f531ea6a1a776f51ac2372f5048481750#rd", "睿动态丨睿晶半导体:国产光掩膜版破局者", "华睿投资", 9, "第三方光掩膜厂从180nm到28/22nm的高端化路径案例，讲清认证周期、数据安全与客户绑定", "material-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzODg3NTQzOQ==&mid=2247484448&idx=1&sn=a75c8a0b9672694d59c6208bd8ed0f95&chksm=c3081a54c6b9886834e333297627635d3d1b4b9347b01d7ab0c793b532b3cf9fc67848cbd267#rd", "半导体封装关键材料-键合丝详解", "半导体新材料产业", 9, "键合丝材质分类、制造工艺、市场格局与国产企业梳理，封装材料科普角度", "material-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MjkyMTE5NQ==&mid=2247491131&idx=1&sn=28ab17e93e9ac21daa926ece93c98fd2&chksm=fd9927ee333c0ebe0dc0f9fe23c6207a5644ab0633985e0c0f73cec731e6e6c5c706b3245f6c#rd", "引线框架､键合丝与塑封料:芯片出厂前最后一道工序的隐形骨架", "半导体行业观察", 10, "封装材料体系化长文：框架/键合丝/塑封料/气密封装/先进封装材料需求与国产化率，产业视角完整", "material-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MjkyMTE5NQ==&mid=2247490116&idx=1&sn=5d11a858231acf122d6e10f1b33b2e6b&chksm=fd3a7751577bae0e9747c02765da1ed4be38035955a633056015e57a4d1b5c9b7d376e168473#rd", "环氧塑封料:给芯片穿衣的材料,一篇讲透", "半导体行业观察", 9, "EMC组成、关键指标、难点与国内外厂商的简明科普，补齐塑封材料认知", "material-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5OTMwMDkzNg==&mid=2247483917&idx=1&sn=7acab54937943b00b46015bcfb492ce6&chksm=f5ce5e04d6d360b106ada7f85ece2d556a0470637d76468363c31c8ab3506986a16e2e11fd12#rd", "半导体材料,时间是最难复制的壁垒", "甲子申", 10, "从配方数据库、ABF供应链、8英寸衬底、ASML认证排队讲透材料认证壁垒与量产一致性，视角独特", "material-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzODg3NTQzOQ==&mid=2247488497&idx=1&sn=565512bf4902fd5788aca9be953ba4af&chksm=c3fe48dd874ccb07d4be2426c5ce57a72cbd75f166f9d73baedf73f013143422c65b86a3a92c#rd", "半导体材料周报:涨价潮全品类扩散,国产替代从\u201c验证\u201d走向\u201c放量\u201d", "半导体新材料产业", 8, "材料行业周度动态：涨价传导、封装粉体/电子级氯化氢等卡脖子环节进展、政策与产业活动", "material-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTQxMTU3Nw==&mid=2247484267&idx=1&sn=440eaa8241ecd693e72ad0c4cec7f268&chksm=f2e8c337f229b3299f5d2717461c9fc0c218b172742bc32fe460bec6ef5312465b55e9e966ea#rd", "超 30.98 亿的新锐光掩模广州黄埔高端掩模升级项目落地", "ICAI芯智汇", 8, "新锐光掩模超30亿高端掩模产业化项目解读，国产高端掩膜供给补短板的项目案例", "material-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4Nzc3MjQ0NQ==&mid=2247522649&idx=2&sn=8ef0b36d7d982c6f45bf83701450a47d&chksm=cea9df69d604c00bee528d710c9dc60434223d975dbe59e126793c37ebe67947a57e73d88909#rd", "IC材料IPO/拟IPO公司信息一览表(2026.11.17-2026.11.24)", "集成电路材料创新联合体", 8, "IC材料公司一周IPO/融资/验证进展汇总，覆盖光刻胶、电子气体、前驱体、湿化学品等公司动态", "material-r3-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
