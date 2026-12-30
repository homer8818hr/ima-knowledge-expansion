# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "invest"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzk0OTQ5OTI4MA==&mid=2247540704&idx=1&sn=69719254fca0ec5f09fbd498702749d3", "国内首家，这一氮化镓相关企业，启动IPO", "集邦化合物半导体", 9, "格恩半导体氮化镓蓝绿光激光芯片IPO辅导案例：六轮融资节奏匹配产线全周期、IDM全链条量产、国内玩家图谱，公司投资视角清晰", "invest-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzAzMzkzMQ==&mid=2247493259&idx=2&sn=402ad9bf541291aec6f6108f21fd90a2", "芯闻｜合肥产投资本参与芯明智股权投资", "初芯半导体", 10, "芯明智能空间智能芯片股权融资深度拆解：地方国资接续出资、融资安排、团队履历、上下游与项目观察，投资与项目管理视角完整", "invest-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODM1OTg2MQ==&mid=2651853112&idx=1&sn=902025f2c69ac3a97aaf0d4f81bb22cd", "重磅！国家大基金三期再出手", "全球半导体观察", 10, "大基金三期9亿增资士兰集华12英寸高端模拟产线：出资结构、项目演进、卡位逻辑及2025-2026全链条出手脉络系统梳理", "invest-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDIwNDEyMg==&mid=2651214502&idx=2&sn=c76d8efd8ad4b967053437d89632dc3c", "国家大基金三期，新动向！", "上海证券报", 9, "大基金三期国投集新等受让安捷利美维46%股权：受让方明细、IC载板国产化逻辑与产业链协同分析，国家级资本投向案例", "invest-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzODk5ODYxOA==&mid=2247484569&idx=2&sn=e25a4c5b3b15458315c2927ba98ab28a", "大基金三期3440亿：国产设备采用率35%破目标", "SICA半导体产业链图谱", 9, "以产业链图谱模型拆解三期资本到位到设备国产化兑现的传导链，含IPO退出两极与成熟制程过剩风险判断，产业投资分析视角", "invest-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwOTQ0MTE1NQ==&mid=2247489850&idx=1&sn=069f3dee057c8e916cdecacc6e240dec", "深圳并购说第4期：必易微收购兴感半导体", "深圳市上市公司协会", 10, "必易微2.95亿现金收购兴感半导体完整案例：分层支付绑定四年业绩承诺、轻资产定价、核心团队锁定与商誉风险，并购整合范本", "invest-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNzM1MzA5Mw==&mid=2247506833&idx=1&sn=c06aab35306e4e0b405913346927ad19", "并购案例观察｜过去4天，三家亏损半导体标的出控，买方究竟看中了什么？", "复金汇并购研究院", 10, "雅创电子、康希通信、博杰股份三笔亏损标的控股收购对比：交易结构、PS估值与风险防范路径，亏损期半导体并购定价方法论", "invest-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNzM0NDA1Nw==&mid=2247486461&idx=1&sn=e5151eeb3a6f1b19617d39d7b573561e", "校友案例｜至纯科技6.8亿并购波汇科技：一场半导体“工艺传感”的协同实验", "复金汇并购研究院", 9, "至纯科技2018年跨界并购波汇科技案例复盘：交易结构、业绩承诺、三位一体战略与2026年视角的整合成效评估", "invest-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNzM1MzA5Mw==&mid=2247506771&idx=1&sn=6ee1aa0290082ea7ed3b91718076413e", "并购案例观察｜一周内，两家上市公司跨界取得半导体企业控制权", "复金汇并购研究院", 9, "宏昌科技与洁美科技跨界收购对比：少数股权加表决权委托与全发股两种控制权设计、跨界路径与周期风险提示", "invest-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MTY1MzExOQ==&mid=2247615436&idx=1&sn=a92da44db2a7d876ce95da1e2ffec9da", "阿里、腾讯、大基金二期集体押注，上海芯片“小巨人”冲刺科创板IPO", "独角兽早知道", 10, "集益威半导体高速互连芯片IPO深度拆解：商业化曲线、IP授权占比、客户集中度与国家队股东背书，IPO与商业模式案例分析", "invest-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzODY3NjkyNQ==&mid=2247530784&idx=2&sn=110dc845ef564efedc3c782e7b5b3a1f", "常州硅光芯片“独角兽”，启动科创板IPO", "投行最", 9, "熹联光芯硅光芯片IPO辅导备案：六轮融资历程、产品速率矩阵、收购德国Sicoya与全球化研发布局，公司投融资案例", "invest-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MzMxMjMzOQ==&mid=2247548912&idx=2&sn=4680f94fc39c0e4c4a5105bf5628cefa", "又一芯片IPO要来了，目标科创板", "PE星球", 8, "纵慧芯光VCSEL芯片IPO辅导：创始团队、9亿颗出货与150亿估值、华为大疆小米等股东阵容，一级市场融资案例", "invest-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MTM3NTMwNA==&mid=2661805150&idx=1&sn=f446296f6d9806f6353909fe360568f1", "上海又一AI芯片企业登陆科创板", "第一财经", 10, "燧原科技科创板上市与上海国投八年陪跑案例：DSA路线、产品定义、财务放量与地方产业生态资本赋能，投资视角完整", "invest-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MDc4MzgyNg==&mid=2247652144&idx=2&sn=a863ee2a6c027e1259565aaa9af3fe8f", "冲刺集成电路第三极核心区！广州南沙百亿级“芯”平台启动", "南沙发布", 9, "南沙半导体集成电路产业创新中心启动：五大功能区、中试共享平台、9个入驻项目签约与百亿级项目落地，园区招商案例", "invest-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODE5NTYzNg==&mid=2247484965&idx=1&sn=48934cab05c0c2fcce9a7f27241c25cd", "专家委观察｜5只基金5个项目同日落子黄埔：园区招商，正在从“招项目”走向“配生态”", "专家委观察", 9, "广州开发区基金加项目同场落地模式分析：招商从招项目转向配生态、链上补位与场景招商逻辑，产业园区投资方法论", "invest-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
