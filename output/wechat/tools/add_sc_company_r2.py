# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "company"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4ODQzODkwMQ==&mid=2247484008&idx=1&sn=036cbe81e89f627c6b5e3d1162e8ed29", "知器·芯链九章06 台积电：代工模式的护城河与地缘约束", "知器芯链", 10, "系统拆解台积电模式成型过程、中立/良率数据/资本纪律三重护城河、三家追赶者格局、海外三厂成本结构与CoWoS封装约束，产业与公司研究视角", "company-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4NzQxNjU1Nw==&mid=2247484210&idx=1&sn=034be878ff08262852597d754ccc42dd", "它不设计芯片、不卖芯片，只替别人造，净利率却做到51%", "产业观察", 9, "从1987年模式设计到EUV与先进封装两次豪赌，通俗拆解台积电中立模式、良率护城河与三道裂缝，兼具科普与商业分析", "company-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzY3OTI0NA==&mid=2247484053&idx=1&sn=f0105696609e175efd2cd9459a27b48f", "台积电深度拆解：共享制造范式、四层系统护城河与AI时代的算力定价权", "深度研究", 10, "六维度拆解共享制造范式、良率学习复利、先进封装瓶颈、系统级护城河与组织能力，公司商业模式研究深度文", "company-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5MDQwMDk4Ng==&mid=2247484839&idx=1&sn=20f2299fe45755f5594118defaf52d09", "台积电：卖的是可靠性、良率、产能、保密的芯片制造，复杂制造本身就有护城河", "Acquired梳理", 9, "基于Acquired三份文本梳理张忠谋创业史、学习曲线定价与纯代工信任本质，公司竞争力与商业模式研究", "company-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTIyODUzNA==&mid=2649808814&idx=2&sn=5a053f88bb413d1e91f9638403d28a04", "1年的活3天干完，Claude大幅压缩AMD芯片适配周期，英伟达CUDA护城河遭遇挑战", "芯观察", 8, "从AI自动移植内核切入，客观分析CUDA软件生态壁垒的成因、买方多芯片策略与护城河边界，产业视角", "company-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MDAwNDMyOA==&mid=2247486753&idx=1&sn=0ef69366dc7b9f9a5c02e74911e18631", "解密CUDA：英伟达最深的护城河", "半导体科普", 9, "分层讲清CUDA软件栈、二十年发展史与500万开发者生态，解释英伟达护城河的技术与生态来源，科普定位", "company-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NjkwNjAwNg==&mid=2247489843&idx=1&sn=829a62f6151ede6774fa1dfda7551a7b", "从80%利用率看三星代工逆袭：芯片战争中的暗流", "产业深度", 9, "以产能利用率80%为切口，分析三星代工的非对称竞争路径及对 Fabless、台积电、英特尔与全球供应链的影响", "company-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMDQ0NDEwMg==&mid=2247494535&idx=2&sn=16a02d4cd908d9e21e0c3656cf18c90b", "外媒：美巨头左右为难了", "产业观察", 8, "梳理英特尔错失的三次机遇、IDM2.0转型困境、代工业务巨额亏损与出售抉择，客观公司经营分析", "company-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4NjQ4NjU3Mg==&mid=2651220029&idx=4&sn=dd24af147704a740dff479da7a4a0188", "国产芯片巨头的手机战事", "半导体产业观察", 8, "梳理卓胜微、汇顶科技、韦尔股份收购豪威、兆易创新等公司借并购扩张产品线的经营路径与协同逻辑", "company-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0NTg2NjQyNQ==&mid=2247486358&idx=1&sn=78a55d235cc6990467659038db5522db", "思瑞浦，利润大爆发财报透视·VOL.001", "Analog Lens", 10, "基于公开财报拆解思瑞浦利润结构、经营杠杆、现金流质量与光模块增量及时钟芯片布局，客观经营分析", "company-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDY5MjQ1OQ==&mid=2247485366&idx=1&sn=78ded6f50e820cc41ee98c5c78d4b765", "2027 Marvell Q3财报解读：数字漂亮，股价为什么还是不踏实", "至善者不息", 9, "深度解读Marvell数据中心增长、毛利率压力、权证稀释与Lumentum并购风险，财报经营分析", "company-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
