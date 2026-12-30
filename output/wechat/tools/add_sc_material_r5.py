# -*- coding: utf-8 -*-
"""半导体材料 R5（前缀 sc-r5-2）：6 篇科普/应用层候选入池"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "material"
# 元组: (url, title, auth, score, note, rnd)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MDU1MTU5MA==&mid=2247484127&idx=1&sn=f4e9eabe0dc25f3bf9f01e3511449ed1&chksm=cea8b20b9e24ef06832411ba7ecfa8f18f911b52f7bc98047df23b5f9dbabb5c67b6a410e5f4#rd", "光刻胶:芯片光刻的\"底片\",国产替代分层突围", "半导体材料观察", 9, "光刻胶品类科普：按g/i线、KrF、ArF干式/浸没、PSPI、EUV分代讲透用途与认证壁垒；CEMIA 2024国内晶圆胶53.54亿、KrF占近半24.84亿；东京应化/JSR/信越等五大日企垄断70%+；国产低端自主、中端KrF批量放量、ArF/EUV仍攻坚；免责声明无导流", "material-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjkyMzI2MA==&mid=2247483898&idx=1&sn=361b696a117dea63eaf01c9d5c9f9e8d&chksm=fef69f3f5c3c4121c713cd4e3ddd5341880ab00f20695b22a2868cd0be72e8103cc360b40a3e#rd", "高端国产化率不到3%的光掩膜版:清溢光电、龙图光罩、聚和材料如何撕开日美垄断——【精密加工装备】系列分析(三)", "精密加工装备", 9, "掩膜版(光罩)品类科普+产业链：成品版与空白基板两层结构、CD/OPC/电子束写入机/认证资金四道壁垒；2025全球约89.4亿美元、国内187亿元；整体国产化率约10%、28nm以下不足3%、EUV基板近乎全进口；清溢/路维/龙图/聚和分层突破，无导流", "material-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNDgwNjM1NQ==&mid=2652404897&idx=1&sn=41e7249d36d39503f3b5f4ed67d37eb7&chksm=816d4ac40022c331359c5c572da8093b00282737b954a745d83fc09bd764c8955dc9dcfb8e5c&scene=27", "先进封装材料:环氧塑封料(EMC)产业链解析", "电子化工新材料产业联盟", 8, "封装材料科普：环氧塑封料EMC占全球塑封材料90%+，按固态/GMC颗粒/液态LMC三类讲用途；上游填料占成本70%、日系住友电木居首；国内华海诚科GMC进HBM验证、飞凯/中科科化三级梯队；HBM与车规高端认证18月+供需紧，仅科普无荐股", "material-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTc4OTU1Nw==&mid=2247485102&idx=1&sn=032784d8572fa3ce31c98582fcc9d429&chksm=f15239085b113c40a0991bd93be253ac5eb26b97b6a1203d436cb07f704cf8b49a105255e9a6#rd", "半导体材料12讲(七):前驱体材料,CVD、ALD、High-k,以及雅克科技、南大光电、正帆科技", "半导体材料12讲", 8, "前驱体材料科普(电子气体新品类)：CVD/ALD/High-k的化学源作用，前驱体纯度/挥发性/残留决定膜厚均匀性与缺陷；ALD自限制逐层生长适配3D NAND/DRAM高深宽比；雅克科技/南大光电/正帆科技/中巨芯布局，免责声明产业科普", "material-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0MjU1MjgyMQ==&mid=2247624938&idx=2&sn=7d075efd100727f04bf9f05a7956e919&chksm=faaca1deb4b18593897b6a4a1a5d2e251420cbcd5096b8339197c526e1bbd587d1c68d8df6d6#rd", "【光电集成】一文分清衬底、外延片、晶圆、芯片", "今日光电", 7, "硅片品类科普：用建筑类比分清硅片→晶圆→衬底→外延片→芯片五层关系；衬底承载散热与晶格模板、外延层隔绝原生缺陷并定制电学参数；SiC同质/硅基GaN异质外延两条路线、8寸硅衬底降本；文末投稿邮箱与图书广告导流(轻微)扣分保留", "material-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0ODcyNTIyMA==&mid=2247485778&idx=1&sn=9acdac71d4356bbee8ab02a110603141&chksm=c21216bccb575cdf6d58f1efe54102fd69659b2532a5309ad59073cfea54e723d409a870e042#rd", "行业报告  亚太集中度最高,电子级多晶硅区域需求格局解析", "行业研究报告", 8, "硅片上游材料科普+市场格局：电子级多晶硅为300mm硅片最上游原料、改良西门子法为主；直拉用为主、区熔用属高附加值专业市场；2025全球约126.5亿→2032近190.8亿(CAGR6.1%)、亚太最大消费区；客户认证+超高纯工艺构成壁垒", "material-r5-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
