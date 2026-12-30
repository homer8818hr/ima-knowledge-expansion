# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "package"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjUyMTU5MQ==&mid=2247483755&idx=1&sn=f743b003e0c2266c2af218603d7a0e17", "封装进化史——从通孔插装到 2.5D/3D 与 Chiplet", "芯·见微", 10, "约5200字产业科普，沿时间线梳理TO/DIP→SMT/QFP→BGA/CSP→倒装→2.5D硅中介层/3D TSV/Chiplet/扇出的演进逻辑，明确声明只讲技术与产业规律、不涉投资建议与具体公司推荐", "package-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3ODYwODU3Mw==&mid=2650721058&idx=1&sn=8ccac065776fcb9252d06c0c566edd86", "台积电CoWoS先进封装：AI算力的“总装台”", "资深半导体人", 9, "CoWoS技术原理与S/R/L三种中介层路线科普，含μbump/C4凸点间距、HBM堆叠结构、典型客户产品、AP8产能基地、行业地位与局限挑战，结构清晰无导流", "package-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDEwNDMxNw==&mid=2247485734&idx=1&sn=33958109580e4a2090e96831a4e8ffbf", "先进封装竞赛：封测6强，长电VS通富VS华天VS深科VS盛合VS甬矽", "封测产业观察", 9, "六强资本开支/稼动率/技术路线横向对比，提出投资额不等于产能的三道坎（折旧压顶、上游物料卡脖子、送样不等于量产），公司产业视角且声明不构成投资建议", "package-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5NjY5NjQ4MQ==&mid=2247492617&idx=1&sn=07cbe1f25ffacbf697aa375548813199", "全球十大芯片封测巨头：日月光独揽26%，长电科技第三，“大黑马”入围前十", "简易数智", 9, "2025全球OSAT营收排名与市占率格局科普，长电/通富/华天/智路/盛合五家大陆厂商业务与客户结构，含盛合晶微硅基2.5D中介层85%市占的来历", "package-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxODIwMzIyNA==&mid=2247486687&idx=1&sn=865de228e1e6ed6345693044ce182c23", "HBM显存制造全流程：三星/海力士/美光工艺对比，一文讲透硅中介层与TSV堆叠原理", "半导体科普号", 10, "从显卡显存切入讲带宽=频率×位宽、硅中介层替代粗糙有机基板、TSV的Bosch深反应离子刻蚀与绝缘层/阻挡层/电镀填铜、微凸点堆叠，对比SK海力士整体MR-MUF与三星/美光逐层键合，并展望HBM4混合键合方向", "package-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NDc3MDU5Mw==&mid=2247484556&idx=1&sn=6d9f9787058306765702e60a58ef957f", "扇出与面板级封装", "半导体修仙者", 9, "大白话讲透扇出去基板逻辑、Chip-first/Chip-last取舍、InFO去中介层、FOWLP/FOPLP面积利用率85%→95%与成本降约66%、FOPLP被CoWoS产能逼出来的窗口及翘曲良率难点，附普通人三个判断视角", "package-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3ODU1OTM2MA==&mid=2247507088&idx=1&sn=fd3f92c2e3561d0711eed839c60db6ad", "芯科普 扇出型面板级封装（FOPLP）技术概况", "中国科学院深圳先进技术研究院", 8, "科研机构科普：FOPLP概述、Yole面积使用率与降本数据、翘曲/芯片贴装精度/材料设备三类难点、OSAT/IDM/代工厂/面板厂参与者、工艺流程与市场规模预测，并与上篇形成技术概况互补", "package-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzI1Njc1Mw==&mid=2649710203&idx=1&sn=9755f94d0b2f2f794148a46930b51364", "玻璃基板封装，进入量产前夜", "中国电子报/赛迪", 10, "产业报道+专家访谈：玻璃载板/中介层/基板三类应用、脆性问题经四大维度解决、TGV通孔与金属化占成本超40%及LIDE最优路径、2026验证/2027订单/2028起量节奏、国内外企业进展与本土化机会", "package-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
