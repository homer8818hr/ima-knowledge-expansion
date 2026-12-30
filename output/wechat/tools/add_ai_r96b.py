# -*- coding: utf-8 -*-
"""R2：Skydive 外溢具身智能/机器人 + GPT-6 突破，公众号深度解读入池脚本（不自动执行）"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T

ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY0MDkzOTYxMg==&mid=2247494043&idx=1&sn=86d299bb165c51ef629335b20b5e7819&chksm=f0d85f4e4aae7641337b782fbe8d7249f477fb10a6b96403fcd6c29f7e127350e3663fa1ff4d#rd",
     "聚焦OpenAI Skydive机器人实测复盘:零样本接管真机,通用大模型正在击穿S2与S1",
     "OTHER", 10,
     "深度实测复盘：S2/S1/S0三层架构被通用大模型逐层击穿；系统梳理延迟从18560ms→200ms(5Hz)、成本降一个数量级；覆盖双臂/灵巧手/轮式等真机与仿真70%复测、四类失败边界(动态时间墙/二维深度盲区/灵巧手/评测隔离被击穿)，含大量定量图表与社区58条实测审校，产业视角极佳",
     "ai-r96-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTU0NjU2MQ==&mid=2247483671&idx=1&sn=c1d5f2716afb35696e625c34ef32911b&chksm=f202c5d5e28ee57af135016a01ca5e7c065664ad6118b8b5a0126ceb95623c25e1989f295032#rd",
     "同一个模型快了26倍!看完OpenAI Skydive,我觉得机器人接不住水瓶这事快被解决了",
     "OTHER", 9,
     "一线工程视角深度技术解读：以ACT/TEMPO论文(运动歧义、状态混叠)解释静态照片抓运动物体为何失败；拆解连续视频流带来的三层质变(预判落点/实时共驾/吃进人类第一视角视频)；末尾诚实划出快慢双脑频率咬合、遮挡与触觉、安全硬边界三道门槛，科普与专业兼具",
     "ai-r96-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTQ4OTY1OQ==&mid=2247483907&idx=1&sn=70345bdb91b419b7bbacddd1cd893211&chksm=f27fe1f51ed2db2d83dec35d85a57e9fa149aea13eeb237f8ee8f4e6571be0e0fd9e8c20ca1e#rd",
     "OpenAI Skydive一夜引爆机器人控制:零样本可行性验证背后的工程鸿沟应用前沿",
     "OTHER", 9,
     "应用+产业深度分析：明确Skydive基于GPT-6.1 Terra而非Astra；梳理从电脑操控到机器人界面跨越、Josh 66秒积木演示、GitHub 77项实验(含宇树G1/银河通用)；重点剖析“物理图灵测试”之外的工程鸿沟——延迟200ms vs 工业1-10ms、精度与力控、可靠性安全、端侧小模型部署，配传统控制架构对比图",
     "ai-r96-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQzNjUyOQ==&mid=2247485394&idx=2&sn=7ac0843aa49139b5839d5bb84251ce8d&chksm=f59f5dc2ffc15e268dfc59149ac7eea82a718bdf273dace2bcee9a7742ba9588bff0de867224#rd",
     "Skydive零样本抓取,关键在于它会用人的遥控台",
     "CASE", 8,
     "应用落地视角：解释零样本抓取本质是视觉反馈遥控台把抓取拆成一串点击、关节换算仍靠标定与控制器；对比VLA路线( Gemini Robotics-ER/TI-0/π0.7)；从RoboDojo仿真2→7项、小批量订单、Plus One分拣流程算“每千件人工接手次数+停机时间”经济账，结论克制(加快试用而非颠覆专用模型)",
     "ai-r96-2"),
]

T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
