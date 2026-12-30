# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "industry"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzUyNjU5ODEwMw==&mid=2247647584&idx=3&sn=9f736ea965b6eeb7b6c41c166183c38b", "2026半导体超级周期：1.5万亿美元的繁荣与结构性焦虑", "未标注来源", 10, "稀缺的独立批判性深度分析：拆解WSTS 89.9%增速含金量（存储涨价贡献82%增量、剔除价格效应实际增速仅35-40%）；穿透AI芯片以不足0.2%出货量贡献约三分之一收入的统计口径；三大结构性矛盾（HBM挤占DDR反噬终端需求、算力金融化MBS/CDO式残值风险、地缘安全冗余与成本失控）；辨析HBM缺口50%超额订购与5%真实需求两套口径；预警2027年HBM产能翻倍后的库存修正。产业+投资双视角的反思型文章", "industry-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDIwNTgwOQ==&mid=2247507328&idx=1&sn=cb8f4e27477c1cf679edb6be42c9fe23", "【普泰视点】AI算力驱动半导体重构：HBM与先进封装成为竞争焦点", "中航私募 普泰投资", 9, "以SEMI 2026年中预测为骨架的全产业链梳理：设备投资1659亿美元同比+23.2%、WFE 1439亿美元；300mm存储设备投资首破520亿美元（DRAM 370亿/NAND 140亿）；先进封装设备2028年增至86亿美元、全球820余座封测设施中170余座以AI/HPC为重点；玻璃芯基板2028-2040年CAGR 67.2%；并延伸至EDA/IP与材料端协同升级。数据注明来源、结构清晰、无荐股导流", "industry-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NDgzNTQ4MA==&mid=2247810972&idx=1&sn=be4edd20790c05796e1b5dd1662003f9", "全球半导体，最新展望", "未标注来源（德勤观点编译）", 10, "德勤全球半导体展望深度编译：高价值AI芯片贡献约半数收入但销量不足0.2%的结构性差异；前十大芯片公司市值9.5万亿美元三年增181%、前三家占80%；逐条拆解2027-2028年四大风险（数据中心投资回报缺口、92GW电力缺口、芯片效率跃迁、低价竞争通缩）；系统级性能之争（Chiplet、CPO/LPO降低功耗30-50%、HBM近置）；垂直整合与循环融资；先进封装人才短缺。文末战略问题清单对产业分析与项目管理视角极具参考价值", "industry-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3ODEzNDU4NQ==&mid=2650598249&idx=2&sn=0ae8e4ea524944232ffe16a708ed51fb", "印度、越南、马来西亚抢芯片产能：全球半导体版图正在“三国杀”", "未标注来源", 9, "产业转移三国路线对比清晰且有独立判断：印度塔塔110亿美元28-110nm晶圆厂满产仍只能满足本土不足10%需求；越南承接英特尔18A工艺封装线与三星40亿美元投资但无本土设计、天花板低；马来西亚OSAT出货占全球13%却坦承先进封装处于零、以HBM4试验线起步；SEMI预计2029年前全球新建89座晶圆厂东南亚仅6座。拒绝PPT叙事，契合案例与项目管理视角", "industry-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MTIwMjY1Mg==&mid=2650073831&idx=1&sn=6b2772197cf4e25f19861619dab00aeb", "透过印、泰、马三位CEO专访看亚洲产业转移", "EE Times（编译转载）", 9, "EE Times授权编译的一线CEO访谈案例集：印度Kaynes Semicon投资4亿美元建功率模块封测厂、2025Q4投产并目标五年内贡献母公司30%营收；泰国Silicon Craft深耕22年RFID无晶圆厂、动物身份识别贡献2024年57%营收；马来西亚SMD推动砂拉越成为设计中心及2.5亿美元Arm十年协议（培训1万名芯片设计师）。一手案例视角，补足产业转移的实操层面", "industry-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzE5OTczOA==&mid=2247484187&idx=1&sn=eabd0dab7dc9629d5542dab1867d1119", "【政策解读】借助马来西亚半导体生态优势形成高效协同", "企业国际化顾问", 8, "马来西亚国家半导体战略（NSS）三阶段与十年5000亿林吉特目标；税收工具表（先驱地位5年70%减免、ITA、MSC十年免税、关丹产业园最高15年全免）；客观列出人才外流超50%、劳动力成本高20-30%、设备材料依赖进口等五大风险；并给出前道研发留国内后道封测落马来、合规采购通道、工艺去敏感化、供应链备份四条中企协同路径。政策+投资落地视角", "industry-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NTA2NzE0Mg==&mid=2247582781&idx=1&sn=26b6312408b9665a6f331daf685b77e1", "出货超50亿颗的深圳MCU独角兽拿下五大行亿元融资", "是说芯语", 9, "公司案例与融资视角：航顺芯片获五大行合计亿元融资，与此前D轮约10亿元股权融资形成互补，股东覆盖深投控、深创投、汇顶、顺为、中电科等产业资本；HK32系列29大家族300余款覆盖Cortex-M0/M3/M4及RISC-V并获ASIL-D与AEC-Q100 Grade1认证；累计出货突破50亿颗、2026前三季度全品类营收同比+48.9%；提出MCU竞争从替代料号数量转向车规交付记录+方案完整度+生态工具链的下半场判断", "industry-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
