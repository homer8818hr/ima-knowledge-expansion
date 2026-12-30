# -*- coding: utf-8 -*-
"""半导体设备 R5（前缀 sc-r5-2）：7 篇科普/应用层候选入池"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "equipment"
# 元组: (url, title, auth, score, note, rnd)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTM2NTYxMQ==&mid=2247484134&idx=1&sn=22fbea0be63426536899f777cee3938a&chksm=f20c328c7bea052323d4f26885a2e90abece10e68e14219e6cef3df862f2a5fc71a8a237c317#rd", "离子注入机:芯片掺杂的\"隐形雕刻师\",一场两强对三家的攻防战", "芯机计划", 9, "离子注入设备品类科普：以\"扎针\"类比讲热扩散vs离子注入、五大核心模块(离子源/质量分析/加速/扫描/工艺腔)；低能大束流是走量王、高能注入是技术高地；AMAT+Axcelis约八成份额，凯世通40台交付/500万片过货、中科信/芯嵛三强突围；免责声明仅产业科普", "equipment-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NjUyODQyOA==&mid=2448305144&idx=1&sn=20d97307cedd589539304b21b7493157&chksm=85522dab99fd82d4b3328ac2def20081b8027285d1493a13dbf7fbf89ac6d8344568d856896d#rd", "4.05亿元收下混合键合设备:先进封装最难的一环补位了", "硬核价值", 9, "键合设备科普：从北方华创4.05亿收购诺合键维切入，讲清混合键合=上下芯片铜-铜直接贴合、套刻精度四误差(平移/旋转/扫描/残留)、芯片对晶圆极限约300nm；AI/HBM驱动三维集成，北方华创HPT30百纳米级完成客户端验证；逐条标注来源、不构成投资建议", "equipment-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NTE3MjY4OQ==&mid=2247528835&idx=1&sn=11a41a50412016bff04b0f6b04550491&chksm=eb2bc6d6cbeac95ffccf32f852e17727fd3bacc9203d001ca481e29122527ae93880f3d67611#rd", "【深度】半导体量检测设备市场需求持续旺盛 我国国产替代迫在眉睫", "新思界产业研究中心", 8, "量检测设备品类科普：检测(颗粒/划伤/开短路)与量测(膜厚/形貌/CD/刻蚀深度)分工；量检测占半导体设备市场超12%、为第四大细分；KLA龙头、高端国产化率不足5%，中科飞测REDWOOD-900达10nm级破14nm以下垄断；文末咨询联系方式导流轻微扣分保留", "equipment-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NzUzNjkyMg==&mid=2247484205&idx=1&sn=69f7328fd050c16f4ad42a46fc9fda26&chksm=cfda6bfab909dfaf0fa75551ed7300518c822874264e2b7edbdba031f49940c68fad98733728#rd", "半导体国产替代之清洗工艺设备", "产业科普研究", 9, "清洗设备科普：清洗工序占晶圆制造约30%、90nm约90次→先进制程200-300次；湿法(占80%+,槽式/单片)vs干法、单片适配28nm以下与HBM；盛美SAPS/TEBO兆声波原创专利、国内高端12寸单片32-38%、唯一向海外存储大厂批量出货；免责声明仅产业科普", "equipment-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NzIzNDU3OA==&mid=2247483921&idx=1&sn=b4dffdda763966a64c2fd09d327fbd3d&chksm=f539d105fa5e6a398538ed9e2bec037e4d23d283ee8f6e3a30ba5ec1498cf3887c8ad048239a#rd", "半导体后道设备,将重新洗牌", "芯观察", 8, "后道设备市场格局科普(Yole)：2026全球约95亿美元、2031 CAGR6.3%；先进封装/TCB热压键合(Hanmi/ASMPT标杆)、混合键合需清洗+量检测+对位协同；DISCO主导切割、KLA/Camtek/ONT做量检测；双轨格局下国产在贴装/键合/切割持续突破，科普不构成建议", "equipment-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0MjU1MjgyMQ==&mid=2247628494&idx=3&sn=3434dee9720e0ab6085cadcf4285f487&chksm=faaf5e48178460aeecbe18ca687ac52621c3d02a51ac6c3309b878efaa922e67a7572ee8987c#rd", "光电集成光刻机深度解析:结构、原理、核心指标,分清 DUV 与 EUV", "今日光电", 8, "光刻机结构原理科普：由光源/照明/掩模台/晶圆台/投影光学/对准/控制七大子系统构成，光学投影4-5倍缩小成像；DUV(193nm透镜/浸没)与EUV(13.5nm多层膜反射镜/真空)两路线对比；分辨率/套刻1-2nm/NA/产能200-300片时等指标，VIP群导流轻微扣分保留", "equipment-r5-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzIzNTczNQ==&mid=2247508984&idx=1&sn=fcadfc7a04a251751019f40ecbec9d50&chksm=f5be0294d3ff6e2dab184f63cd4fd7fca5ae51ddc88bdf32843adc410b5e8d583c43f06bdb82#rd", "华海清科如何做国产CMP设备", "微纳米工坊", 8, "CMP设备科普：从化学机械协同讲晶圆全局平坦化必要性，四大控制(面内均匀性/抛光垫状态/终点检测/缺陷)、CMP非越快越好；华海清科Universal-S300叠层布局、H300八分区+多终点检测、第500台12寸出机；国产化比拼可复制的量产工艺闭环，文末交流群导流轻微扣分保留", "equipment-r5-7"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
