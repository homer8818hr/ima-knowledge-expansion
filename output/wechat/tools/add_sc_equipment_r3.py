# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "equipment"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MjY1MTQxMQ==&mid=2247492254&idx=1&sn=61541b10ef64bc057548fa8a000e2cae&chksm=cfd92a98fde21035ef9d9765c5b58aa8b9e7a48c30a2ba847a15e2a4a90f20518f3abc0069a9#rd", "校地协同破“卡脖子”难题,产学研共筑半导体零部件国产替代新阵地——锡山推动海古德联合清华大学攻克陶瓷静电吸盘实践案例", "锡山科技", 9, "静电吸盘(ESC)国产替代产学研落地案例,零部件卡脖子环节的公司+政策双视角", "equipment-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjA1MzgzMQ==&mid=2247483754&idx=1&sn=7798a53f15e1615a3f4af0d1086f899a&chksm=f27a6714f080a339253a341ca77844e4765f301f00294602cfd622745ff6eed6f6afba826d31#rd", "半导体零部件:藏在设备背后的“卡脖子”环节", "金言识芯", 9, "半导体零部件六大品类科普+全球格局与国产化率拆解,产业链上游科普视角", "equipment-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MzE2MDY4Mw==&mid=2247486099&idx=1&sn=c627913cfe328dda24f71f32ae26d2bc&chksm=9e5ca1935d8f7d26512ea08f644b9a70341fe2baa56f3db3b92dd7210d9ae3f4850326aa8e17#rd", "视频、动图、图文详解:全球最先进的EUV光刻机是怎么工作的", "佰思科学", 10, "EUV光刻机工作原理图解科普,光源/反射镜/双工件台三大核心部件通俗讲解", "equipment-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzMDgwMDY4NQ==&mid=2247489276&idx=6&sn=18487b732efcea36c5eb3fe25c9f11e0&chksm=e9e110623454059433b2bf723544cbdd27d0b3fd539d416dd34d0c9317acc04ffe505175b46a#rd", "一文看懂光刻机", "IT导报", 8, "ASML官方科普转载(取最完整版),光刻机外壳功能/单反相机类比/三大硬件模组图解", "equipment-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTg4ODA2MA==&mid=2247534786&idx=1&sn=13fcb3ffd4bc5989e616edd37ad9ab3f&chksm=ce113d6556f57c6c40ef7c9f681b79b8b19d226eae8909e103e9ccca5984710802d5d41154d8#rd", "青禾晶元完成Pre-IPO轮融资!投后估值进入独角兽阵营", "IC Research", 9, "晶圆混合键合设备新锐独角兽案例,混合键合装备+HBM/先进封装产业视角", "equipment-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTM1NDI0OQ==&mid=2247484268&idx=1&sn=82b94a1c04cea3705727f90cd5245d47&chksm=f202cb38b300f2aa9359f91d0958e61590be33e00ec7892226a3f636b7899409c3374267a329#rd", "每周一家!走近上海小霸王稷以科技", "苦心孤诣", 9, "等离子去胶设备隐形冠军公司案例,市占率数据+中微/拓荆产业资本入股分析", "equipment-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MjI4MTcyOQ==&mid=2651397653&idx=1&sn=aa14c413b33b286e31b5e567fbaac68b&chksm=85037c34a94c605bc4832fcb107398d161706a3b5fab5247d9066b9b7f1bdc35a073dbb4eab8#rd", "半导体“独角兽”,启动IPO!全国第一", "企业上市法商研究", 8, "划片机设备商和研科技案例,封装精密磨划设备国产第一、全球第二的公司视角", "equipment-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDUzMjg4NA==&mid=2247484267&idx=1&sn=6b9b1d3a0b3eb85d49c058c95f2a2442&chksm=c555c605262f093d2b802af010bdfd101e52149ad32db247d980dd00e875a9c563b705affd8b#rd", "半导体真空泵Vacuum Pump及市场介绍 大色谜学习笔记", "DA SEMI", 9, "半导体真空泵分类/制程应用/国内外厂商系统盘点,真空设备科普学习笔记", "equipment-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjY1NjQ4NA==&mid=2652804186&idx=1&sn=ee494df930b52325ddae02a4dd840a7c&chksm=bcd290bb96a427ff484da158b4e65aae11c9222c882ff6e3db0b9e69ab4634ce51ce08a4a8dd#rd", "从“能用”到“好用”,国产半导体真空泵,正在打通刻蚀、沉积设备的最后一块短板", "友硕", 8, "国产真空泵替代路径分析,中科仪/汉钟精机/迈科微梯队盘点与验证壁垒解读", "equipment-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0NzczMTYzNw==&mid=2247490732&idx=1&sn=22cd8f1b298007360d35aabb85fea3cc&chksm=fa376dbad0665866ec0fceed34a88e8964d408cb8c84058aee9faf78b2a32fc2d7b1e3b220e8#rd", "半导体设备各赛道国内外龙头对比", "XA杂谈", 9, "前道/后道/先进封装/零部件各赛道海外龙头vs国产对标全景表,含国产化率", "equipment-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTM5OTY0Mw==&mid=2247542013&idx=1&sn=15ab5d06112fd89402b216acca54bf36&chksm=eb764c269a30afb2b16d3a0d41e054818195a5dbcfff86b39dc5b8eb5061f8198f54cd58ca2b#rd", "芯片领域,我们在单挑全世界!", "君莫愁", 8, "以雕像类比通俗讲解芯片制造全流程,各制程环节海外龙头与国产公司对照科普", "equipment-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
