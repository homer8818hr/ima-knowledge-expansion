# -*- coding: utf-8 -*-
"""芯片封装文件夹5轮：13篇候选入池"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NTY5OTcxOA==&mid=2247484920&idx=1&sn=f8f709c09a4189db9526e6b2af764c79", "一天吃透一条产业链——先进封装", "银创智库", 10, "先进封装全产业链：四大功能/传统vs先进区别；Yole预测2024全球461亿→2030年791亿美元、2.5D/3D CAGR21.71%；三足鼎立格局（日月光23.7%/安靠15%/长电11.3%）；大陆先进封装渗透率仅15.5%不足全球一半；物理半径决定价值分配——逻辑代工在哪先进封装就在哪；国产算力起量打破有锅无米", "package-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMjM5MzM4Ng==&mid=2247483895&idx=1&sn=cdd02302f5a1fe0a2598541e59028e36", "先进封装产业深度研判——台积电CoWoS最新研判+国内产业链全景", "产业研究号", 9, "2026台北OCP summit信号：CoWoS供给逼近平衡但瓶颈水床式转移至ABF载板/HBM/系统级测试；技术路线图5.5倍→14倍→40倍光罩SoW-X；国内四梯队全景（长电XDFOI 4nm/通富5nm绑定AMD/华天/盛合晶微硅中介层85%市占）；五个维度中外差距（产能7-8倍/技术代差2-3年/生态控制权）；含投资标的分析但产业部分扎实", "package-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjI4ODAxMw==&mid=2247624069&idx=3&sn=171868a3a34e32438e1fc2db01d3c1b4", "芯片封装、先进封装：最全科普！这一篇就够了", "半导体封装", 9, "普通封装5问5答+先进封装5问5答：什么是封装/为何不能直接用裸片/常见封装类型DIP SOP QFP BGA COB/四大作用；先进封装主流技术Fan-out WLCSP 2.5D 3D Chiplet；Chiplet是先进封装核心应用形式；国内长电通富华天均已量产2.5D/Chiplet。注：同文另一转载版带社群+网盘引流，取本版", "package-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NTA0MDUyMA==&mid=2456705043&idx=1&sn=806f00b98cb52ed6f87c0b1d59afc89e", "一文看懂芯片的封装工艺（先进封装篇1：倒装封装）", "鲜枣课堂", 10, "小枣君科普标杆：倒装封装是传统/先进分界点；凸点制作Bumping（热超声/回流焊/热压TCB三种工艺、金球/锡球/铜柱凸点）；对准贴装与回流焊；底部填充Underfill三种方式；中道概念（凸点工艺介于前道后道之间）；键合分类（引线/倒装/载带TAB/混合/临时）；CSP芯片级封装1:1.14", "package-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NTA0MDUyMA==&mid=2456705077&idx=1&sn=575982d4fccacd7f6e8aea0753da3294", "一文看懂芯片的封装工艺（先进封装篇2：晶圆级封装）", "鲜枣课堂", 10, "WLP先封装后切割的大蛋糕比喻；扇入FIWLP（BOP/RDL两种方式、≤200 I/O小芯片）；RDL重布线层详解两种主流工艺（感光高分子聚合物+电镀铜 vs Cu大马士革+CMP）；扇出FOWLP（英飞凌2006 eWLB→台积电2016 InFO包揽苹果AP）；FOPLP扇出面板级封装（面积利用率95%/光敏材料利用率85% vs 20%）；玻璃载板成为焦点", "package-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5OTM2NjgxMw==&mid=2652696093&idx=1&sn=9f8f1c000a03ec5f3afe109c9cfd55c9", "一文看懂芯片的封装工艺（传统封装篇）", "鲜枣课堂/国际电子商情", 10, "传统封装全流程：减薄（600-800μm→几十μm）→切割（机械/激光全切/隐切/等离子）→贴片（银胶/焊接/共晶）→焊线（金银铜铝）→清洗光检AOI四次→模封（环氧塑封料EMC，我国90%塑料封装）→去溢料→后固化→植球→电镀→切筋成型→FT终测+SLT系统级测试→打标出厂", "package-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650480251&idx=1&sn=fd9af710a088f1b411294212c0dbdd12", "写给小白的芯片封装入门科普", "中科院半导体所（转载鲜枣课堂）", 10, "封装两大目的；五阶段发展史（TO/DIP→SOP→BGA→CSP/WLP/FC→2.5D/3D）；关键技术科普：2.5D硅中介层vs 3D直接在芯片打孔、HBM典型应用（内部DRAM 3D+与GPU合封2.5D）、SiP vs SoC区别、Chiplet=SiP思路、TSV硅通孔原理、RDL重布线（TSV延伸Z平面、RDL延伸XY平面）、扇入扇出WLP", "package-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyODUwMjM3NA==&mid=2247502423&idx=1&sn=71d1b381c3c1fcd904b8d6fea823327d", "雪岭·万字概览——先进封装", "雪岭", 10, "从摩尔定律失效（量子隧穿/功率墙CPU主频锁4GHz）切入；四大核心技术RDL/TSV/Bumping/混合键合；五大封装形式详解（FC/WLP/FI/FO/立体）；MCM 2D→2.5D中介层→3D有TSV/无TSV；三大玩家台积电3D Fabric（CoWoS/InFO/SoIC）、英特尔EMIB/Foveros、三星I-Cube/X-Cube；汽车领域PoP/激光雷达3D堆叠实例", "package-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTY5Njg2Mw==&mid=2247483683&idx=1&sn=828065fe7f00ad1d05ddbe0fa961e47a", "导线重布层RDL技术大揭秘", "产业技术号", 9, "RDL六大步骤工艺流程（PI涂覆曝光显影固化→溅射Ti/Cu种子层→PR光刻→电镀铜RDL→去胶→UBM蚀刻）；三大应用领域（AI/HPC 2.5D CoWoS用RDL替代硅中介层成本降30%、移动设备苹果A系列厚度减40%、汽车耐高温掺钌铜导线150℃）；五大挑战（微缩化电迁移/多层堆叠翘曲/异质集成材料冲突/工艺成本EUV/可靠性高温高湿）；TSMC InFO-PoP十层布线零翘曲案例", "package-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNTY2MjMwMA==&mid=2247484167&idx=1&sn=6c35624336e3cef14a90479cfb8be72e", "封测六家公司全景：三强（长电·通富·华天）+专精三家（盛合·甬矽·晶方）", "产业研究号", 10, "六家公司一句话定性+两个排序（确定性晶方≈长电>通富>盛合>华天>甬矽；AI弹性盛合>通富≈长电>甬矽>华天>晶方）；封测三重属性（重资产/强周期/强认证）；为何净利率4%但EBITDA率16-44%——折旧是第一层滤镜；分水岭是产品结构纯度不是规模；六家公司发展故事与关系网（长电是盛合甬矽母体）；含估值分析但产业讲解扎实", "package-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTYxMzY2MA==&mid=2247516174&idx=1&sn=8c79a3a8de2541d6ab618471a53218e8", "2026玻璃基板先进封装新趋势：TGV、CoPoS与310mm面板", "芯联汇", 9, "玻璃基板vs有机基板：超过120-140mm时热膨胀翘曲挑战突出；Intel玻璃芯基板投入超10亿美元700+专利；台积电CoPoS三种可能架构V1/V2/V3（作者推测非官方）；TGV孔径20-50μm、LIDE激光诱导深度刻蚀；310×310mm面板可排16个中介层面积利用率88% vs 300mm晶圆8个50%；关键反直觉结论——玻璃低CTE虽利于芯片侧微凸点，但PCB侧BGA焊点应变达19%/循环 vs 有机8.43%，建议CTE向PCB靠近约10ppm", "package-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzMzk1NTA2MQ==&mid=2247608227&idx=1&sn=9e877a86572e7fa3e42c8a5a162c3f8a", "2026年中国玻璃基板产业链图谱及投资布局分析", "中商产业研究院", 9, "完整产业链图谱：上游材料（纯碱2025产量3957万吨/石英砂超10800万吨）与设备（TGV激光/刻蚀/电镀）；中游显示玻璃基板路线vs TGV玻璃基板路线；下游集成电路/光模块/汽车电子/消费电子；2025我国玻璃基板市场规模371亿元、国产化率突破40%；显示领域康宁48%旭硝子23%电子硝子17%前三超85%", "package-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0Mzc0NDg2OA==&mid=2247490528&idx=1&sn=d58ac4ad8258e0a4313eb0316672f9bf", "TGV玻璃基板引爆先进封装，三大主线一文看懂", "产业研究号", 9, "木地板vs水晶板比喻；英伟达VR200 3nm/3360亿晶体管/1800-2300W功耗；LIDE工艺详解（飞秒激光150fs改性+湿法刻蚀）；三大主线：TGV精密加工（沃格光电/京东方）、核心设备（TGV激光打孔LPKF等前五占87.21%、帝尔激光2026年1月出口、华海清科板级CMP、汇成真空PVD、盛美上海电镀）、上游原片（彩虹/凯盛/天承）；含个股梳理但产业科普主体完整", "package-5"),
]
T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool()
for u,t,auth,note,rnd,score in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"package"})
T.save_pool(rows)
print("package added:",len(ROWS))
