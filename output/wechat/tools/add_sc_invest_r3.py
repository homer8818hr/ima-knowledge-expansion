# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "invest"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkxNTY5MTE4Mg==&mid=2247487146&idx=1&sn=8bae79e8a47512dac04b35b8781b88b9&chksm=c08a351a79c078efc2e082bcbb2d90af1f43d08ccf67a57e2ca6116eda11506aa11241ae4cd5#rd", "2026年6~7月半导体赛道股权融资：国产替代\"确定性机会\"与技术代际切换的\"范式红利\"", "荆茂资本", 8, "拆解214起半导体融资事件：区域分布、轮次结构与AI算力/光芯片/车规/设备材料/EDA/前沿技术六大赛道资本逻辑，融资事件报道可保留", "invest-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MzczNDA4MA==&mid=2247501866&idx=1&sn=24146b6fb5dc72d28d18c3dbbc7012df&chksm=c29c05dc08839ede166b9fd982431e0fc0db3950cec53a0376809ef9cbf3d6781209c2dc6808#rd", "VC\"新贵\"，排队进场", "中成博泰", 9, "长鑫科技、沐曦等硬科技龙头以CVC/LP身份密集布局一级市场的产业资本新趋势案例", "invest-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTI1NDkwNA==&mid=2247489426&idx=1&sn=38404c3dbd25f11128815be1a3910b94&chksm=f1de6e1112828ec433edb3fbfea3196822f2a3b08e664b123d82f295a5046c455377a9ad8f4a#rd", "媒体聚焦硬科技投资呈现\"一九格局\"苗头，长三角科创投资走向长效协同", "上海国智科技创新协同发展研究院", 9, "新华财经综述：硬科技投资供需反转与一九格局风险，长三角国资/引导基金投早投小与协同机制的案例与观点", "invest-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODMwNzQ0MA==&mid=2649982790&idx=3&sn=491de83079f4be3b925f03d5e7d998c0&chksm=bf180af46c549dcbeeea8047212b1da02e131152f2b40d7cb7c0e9e15daf3f41fa51a07cbaa4#rd", "招商局创投：央企CVC平台的硬科技投资", "商学院", 9, "央企CVC投资方法论深度案例：招商局创投投早投小投硬科技的判断逻辑、产业协同落地与耐心资本机制", "invest-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NjM5MjIwOQ==&mid=2652270955&idx=2&sn=c8ad3ac3a9dec7ff3408f56c0b8ade59&chksm=851c2a798021f80b0b665bd31067e35bcead2d17566d18464b62b254798e608451e86617190e#rd", "硬科技创投圈格局生变：银行AIC提速，上半年已投项目超58只", "券商中国", 9, "银行系AIC股权投资提速改写硬科技创投格局：长鑫/长江存储股东阵容、9家AIC赛道偏好与股债联动模式", "invest-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMTQ5NjMwNQ==&mid=2247486987&idx=1&sn=f6e7dcf64b82d96b838106f0424658ce&chksm=fe540b9b9fc48ecc5e0f29b363bd21b9c9d02091935364a6568b381310ed5e245c4b1b14f502#rd", "【国庆特辑】国产半导体设备IPO：从龙头再融资到撤单案例，拆解五大核心风险", "科壹观察", 10, "半导体设备资本化全景案例：北方华创/中微再融资、12家在审IPO与北京通美撤单启示，拆解五大审核风险", "invest-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDAzODE4Nw==&mid=2247485629&idx=4&sn=cec1d07576a687d1fbdd7baab66e7d74&chksm=f21e35892b27d697d453edb5924c4f85623eab9c8dd981998ba19146e5e6c51bdf28e37b29f5#rd", "同一日的两份融资公告：微导纳米49.44亿元定增与\"微导转债\"不提前赎回的教学案例", "付伟V", 8, "半导体设备公司再融资教学案例：定增与可转债不赎回同日披露的筹资工具选择、稀释效应与资本成本分析", "invest-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTEyNzc4Mg==&mid=2247627488&idx=1&sn=2a37d1b56de5c9baccb2429045dce4bb&chksm=cef2e60731e30b043c1e047c305953e17c30484b000e7d67d2d13aa236d7fd8d09eda6043f99#rd", "存储芯片大厂，资本开支暴增270%！", "科创板日报", 9, "存储扩产资本开支动态：南亚科史上最大手笔、美光收购力积电厂、SK海力士提前投产与长约锁定", "invest-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MDM4MTEzNw==&mid=2652035960&idx=3&sn=f261b9e002faa812788609bc0eef467d&chksm=8598bebbcb673c590b5ef5dd8f20fe8677eb0e21f84d9863c26a7b2f380af3a0869426a595d6#rd", "粤芯半导体IPO过会！广州芯片产业迎高光时刻", "广州科技创新", 10, "地方产业基金+耐心资本陪跑晶圆厂IPO典型案例：粤芯创业板未盈利过会、募资75亿与股东资本结构拆解", "invest-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
