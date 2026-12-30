# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "eda"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTU1ODk2Ng==&mid=2247485817&idx=1&sn=2887bacb5b22aaecec443bd4ab1f7898&chksm=97ab1833099ac173a276fc4a7e11732f688be75f8a812e3c711f1443c02123c2bdf7dd045adf", "EDA的AI革命从辅助工具到Agentic自主设计,AI如何重写芯片产业的\"母机\"", "古擘科技", 9, "AI+EDA全景深度：三级范式跃迁(辅助/优化/Agentic自主)、三巨头AI路线对比、华大九天.aix与合见工软/芯和智能体落地案例、五大落地场景与幻觉/安全挑战及趋势研判", "eda-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MTQ0OTc3MA==&mid=2247484123&idx=1&sn=6f7b235c692b3ea95761598357ca7c5e&chksm=c3cb41c9d1754dc420428ece8422098aec5c850c464ef9206a06816907a5e342395250225d4b", "模拟IC设计中的软件操作:Cadence Virtuoso Layout 版图绘制的使用技巧及其相关快捷键", "大美迅恒", 8, "Virtuoso版图绘制实操技巧手册：版图前准备与设计流程、鼠标/键盘快捷键全表、层次化与进阶操作、XL前后端联动功能，模拟版图入门实用参考", "eda-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NzY5Mjk5NQ==&mid=2247483832&idx=1&sn=27b703aa53c36ee7788a66dc5564a689&chksm=ce0b82213fefa990f11abdaf4de587482f1c41a4c09d9db2a17691f6184d3df1f985b3f70111", "模拟IC学习心得(二):Virtuoso的学习使用经验", "模拟IC设计", 8, "一线工程师视角的Virtuoso入门路径：从最简电路走通原理图到后仿真全流程、四类问题解决方法(问人/上网/查help/论坛)，贴近新人的学习经验分享", "eda-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NjA0MTU1Ng==&mid=2247487235&idx=1&sn=f79ab19df44f30b355f08a8c581bf639&chksm=ce9df92937c1dceb532e45c90deab568236dab0cf34062d5d6e0d6bc1d4a0ed00350986a394f", "UVM 验证方法学全景:从 Testbench 架构到 2.0 范式转移", "Nex芯世界", 8, "UVM系统性认知框架：分层架构与类继承体系、Phase生命周期与TLM通信、UVM 2.0三大变革(微服务化/Python绑定/桥接迁移)及厂商支持时间表与学习路径", "eda-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5OTIwNzgxNw==&mid=2247486589&idx=1&sn=55b245c90856fb437ca432c47eeb3afb&chksm=97fd6baef232e8d9071af6374e3c90e2d1767067078b37bf13e54710e3f627f349c316e84700", "验证方法学入门:测试平台､覆盖率与 UVM", "智羽工坊", 9, "验证方法学思想性入门佳作：定向测试的结构性天花板、约束随机补盲、代码/功能覆盖率互补关系、UVM组件职责分离架构与Phase契约，讲透\"验证不是写几个testcase\"", "eda-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzk3NjkwNA==&mid=2247484730&idx=1&sn=e90500f0a60fb72f951a3c4a24bd0cc5&chksm=f1b5c6409f7a8ab41f3c11b29f3de3717dd999df6f82b609bf6274b60913188aac58da36c8a1", "UVM Primer·UVM 入门指南(上)· 第1章 第14章", "Hope IC验证小站Vrfy-lab", 8, "经典UVM Primer第1-14章导读：以TinyALU为例从传统测试平台起步、interface/BFM模块化、OOP与工厂模式，逐章拆解到UVM测试与环境的渐进式改造路线", "eda-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NTI0NDI4Ng==&mid=2247483685&idx=1&sn=003d98efd85f45d698633021c1e73db2&chksm=c2ee2a2f160bb28f71b7a50f6ead07714250de83e87bf933bd3bb786d0f5519283c2461cff24", "从VMM到UVM:芯片验证方法学的来龙去脉", "IC小白成长课堂", 9, "验证方法学演进史科普：AVM/VMM/OVM到UVM的行业收敛脉络、方法学本质=对验证对象的高层抽象、SystemVerilog与UVM关系及UVM相对VMM五大优势", "eda-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMjUxMzM0Nw==&mid=2247484791&idx=2&sn=cf8dcc5d7889ba1997d1ccfdf921719a&chksm=c10f52094164bdcc86018b3dbefe78ee1506d78e03c94fb8a529a10f4115b56253fef05f5b90", "20世纪80年代电子设计自动化(EDA)先驱:三巨头技术演进与战略决策的深度解析", "工业软件产业发展探索", 9, "EDA前史深度考据：CAE时代DMV三巨头(Daisy/Mentor/Valid)兴衰、专有硬件vs开放平台战略分野、SCALD层次化设计思想传承与寡头整合循环规律，引用EEJournal等一手资料", "eda-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTA0MDQ5NQ==&mid=2247600962&idx=1&sn=e2885cceaa1b53520a837d5353b38725&chksm=f2619ac92b160bb138ce91c53e162b315bd1404817517ba2a0e5fd71dfa03ff2c555312348be", "中国芯迎来历史时刻!三大国内EDA龙头疯狂扫货", "电子发烧友网", 8, "国产EDA并购浪潮产业观察：概伦收锐成芯微、华大九天购芯和、广立微DFT布局，回顾熊猫系统到三强格局与三巨头70余次并购史，指出从单点补充转向全流程生态构建", "eda-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjczNjk1NQ==&mid=2650289171&idx=1&sn=9d185dba0ef01cdd7164e60559732b13&chksm=bf7493ffb86bc950ba297ae5c0ec7b4cc8f5793b72ad043e8f730c231321d9850cfed350c3a9", "2500亿!Synopsys收购Ansys:全球EDA产业格局将何去何从?", "半导体行业观察", 9, "EDA史上最大并购案深度解析：350亿美元收购Ansys动机(多物理场仿真/系统级延伸)、双方并购史复盘、芯和等业界专家观点与EDA-CAE融合趋势研判", "eda-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MzQ3NzQ0MA==&mid=2649253332&idx=1&sn=ea0fe5e675a454dcf35724d33f999136&chksm=861d898e57f0d1331bca93c71f0a129180050128f7f5b33653755819b9306b9b3d49cfe7c7b7", "工业软件公司100-No.18.Synopsys:那个\"发明了芯片设计的'高级语言'\"的EDA大哥大", "Amy职业探寻", 9, "叙事型公司史科普：从GE逻辑综合技术创业、Design Compiler黄金标准、历年关键收购到350亿美元购Ansys与换帅，含Aart de Geus人物故事与中国区布局", "eda-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
