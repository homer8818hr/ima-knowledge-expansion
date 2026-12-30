# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "test"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkyMzY2ODIxMw==&mid=2247492046&idx=1&sn=243291c9461fbede3c55c0da7d8c4438&chksm=c008da230e0b44562738c7966d2fd763610b39f957ec1031c0f9da23652d839cd888da9699a9#rd", "AEC-Q100车规测试", "元器件封装测试之友", 9, "车规芯片测试认证新角度：系统讲解AEC-Q100七大群组41项测试、温度等级与各等级测试条件，科普性强", "test-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMzQzNTQ2MQ==&mid=2247516317&idx=1&sn=e459820decd0aa2d445a47108b995717&chksm=c0c48d2948f9afa5ff66d78d0d00851ae8be4e3db428cc44455ca3e3e56500c23b28f8a326a3#rd", "芯片良率的“终极质检员”，半导体测试设备行业解析", "汉鼎智库", 8, "测试设备产业概览：ATE/探针台/分选机三大品类分工、全球市场规模与爱德万/泰瑞达/科休寡头格局", "test-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTM2NTYxMQ==&mid=2247484028&idx=1&sn=ddbd06ab89604dce3880d36a69211181&chksm=f25fc82d191e967d8b2b70d4a42af5bfc89268526213d5aa2d8bceea2d9d48279f4ace3c03a6#rd", "半导体测试设备：芯片出厂前的｢终极大考｣——泰瑞达/爱德万主导下的国产突围", "半导体产业视界", 8, "测试设备产业链全景科普：上游板卡与探针卡、中游三件套、下游测试产能，含卡脖子评估与微笑曲线分析", "test-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMjQ1NTQwMw==&mid=2247484701&idx=1&sn=ff34692404db6a3952c804455e210979&chksm=976d8859a871626f3088e52864732eee2cd54976a5cf11a3d2a0b6f03da43312cf58fa7aa19c#rd", "半导体探针卡行业分析：AI算力驱动下的“隐形耗材”赛道", "美锐资讯", 9, "探针卡耗材视角：市场规模、MEMS技术路线、AI与存储双轮驱动、国产化率仅27%的替代空间，产业数据翔实", "test-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzM2Mjk1OA==&mid=2247485430&idx=1&sn=3d8122c419f87280ae12761c8b9c2041&chksm=f26dcdba579856df450b961f026ce57033a806349cc2e1a9a83f7482837fa29bf4de3ff136c5#rd", "先进制造系列半导体测试探针——晶圆测试的“最后一根针”，MEMS探针卡的技术分层与国产卡位", "先进制造观察", 9, "探针卡技术分层深度梳理：悬臂/垂直/MEMS三类结构、针尖材料冶金权衡、MEMS工艺壁垒与国产厂商卡位，产业与公司视角", "test-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650471175&idx=2&sn=b8346499f3a216ac886a32751bd16a86&chksm=f3c7470da79e50340cb8a5cbcddcc8cacf37a86e1de04e100c3bb6f8d35637c2fc8f8c739002#rd", "半导体工艺及设备：芯片测试及设备", "中国科学院半导体研究所", 10, "权威机构科普：CP/FT/SLT测试流程与测试机/分选机/探针台三大设备原理，浅显易懂的应用层入门文", "test-r3-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
