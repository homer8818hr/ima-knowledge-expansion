# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "primer"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzUxNDEwMDI0Ng==&mid=2247496560&idx=2&sn=dcf10f0d0f345e8acfe2628628f07968&chksm=f89ab2cd6b0d327a7d4628d00c411a5cc8c72ecd27b28c4d69b4477fc694eb48e64892689a69#rd", "搞定PN结，才算真正入门二极管！（上）", "山羊硬件Time", 8, "白话拆解硅原子与掺杂到N型半导体的二极管入门科普，系列上篇，正文扎实", "primer-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMzUyNzg4Nw==&mid=2247484119&idx=1&sn=03eaaa074aa3d44a9640308cb0818c42&chksm=c1af93f507f5fbaab40e5b0a513f2d1b713ff87f0b974d592cc8f75b978288dfd98c577e4261#rd", "PN结原理", "汽车电子实习生", 9, "从本征/掺杂半导体到扩散漂移动态平衡、正反偏与雪崩击穿的PN结系统科普，图文清晰无引流", "primer-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5Mzg2MTIxMQ==&mid=2247484429&idx=1&sn=0172a12a59d455288218b33245b408a7&chksm=c1f20a3a2dc6142e7ed71eae4184198395f27414af0c22782aebd83879e93eb573d3e1f38ffe#rd", "\u201c卡脖子\u201d技术—光刻", "有机半导体科普", 8, "用日光照相类比讲光刻原理与EUV光刻机，附权威参考资料，尾部带轻微实验室宣传", "primer-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5ODg5NDc2OA==&mid=2651811377&idx=5&sn=f93ca6f1be09d73ac02970471e4274e3&chksm=8aa52a7f41457bdab0efc72705b08a9ae2162e3959391bd6470e7bf23e1786ce1a12e7933a10#rd", "【每日科普】摩尔定律", "青浦科普", 8, "词条式权威定义摩尔定律，延伸阅读讲技术经济双因素驱动与物理极限挑战，源自学习强国", "primer-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4ODUyNzk5MQ==&mid=2650510226&idx=1&sn=76dbe1b4a0cd6a9bb8d28105b480cfd2&chksm=89446e5009c2df4f1037f0d617b0bc6f1908a2e3fc4f7734453d854053cd0578ba933ef9df77#rd", "【摩尔定律说】晶体管、集成电路、芯片傻傻分不清", "江苏科技报", 9, "用小明跑步类比讲指数增长的威力，并厘清晶体管/集成电路/芯片三者关系，通俗生动", "primer-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNjMwNTUxOQ==&mid=2247488844&idx=1&sn=52ddcbef5a7881209cd67253fbebcfa1&chksm=9bf7894cac80005a56d79d5df8e5ace6a2db8a25abd9648c1dfa4732bd22c4eb7485cc52d5a0#rd", "【工学科普】摩尔定律", "成电研究生科学普及", 9, "梳理摩尔定律三次起死回生（日本VLSI计划/FinFET/EUV）与二维材料硅光等未来出路，附参考文献", "primer-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MDE5NTEyNg==&mid=2247517102&idx=1&sn=5744d3d005893061b8ad7279070f37f7&chksm=ce94c9ad39db72cdc146b42adfd881e8fa9e62bddb51ab8dcd723999d43402abb016362b3b35#rd", "科普专栏 | 摩尔定律：信息时代的预言", "CSE信息时代", 8, "从戈登·摩尔生平到AI时代新摩尔定律的完整科普，视角新颖贴近当下", "primer-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTQ4MjYwOA==&mid=2247483652&idx=1&sn=95fcc15c433f8c1c7f7bc99dab529039&chksm=f5a65ed85307d6060971d63855458f0bfea61f45d5bf6d15f7fbaf374ff03862e056b7a9b65b#rd", "半导体产业科普｜一篇看懂庞大的芯片产业链", "芯圈Talk", 10, "上中下游全产业链零基础拆解，覆盖设备材料/四大品类/终端应用/三代半导体，附名词小词典，结构完整无引流", "primer-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwODE1NjA5OQ==&mid=2651263591&idx=2&sn=587ff6e2471656c50b1919818ee6ee84&chksm=8d93a206eb0e152e603931f880d974a521f08c14ec181d828ebbc46d4862bf9a7d6a3c3d964a#rd", "芯片知识科普：第10章 产业链生态：一颗芯片背后的全球分工", "EDA365", 9, "以一部手机几十颗芯片为切入点讲IDM/Fabless/Foundry/IP授权四种角色与全球分工格局，体系化强", "primer-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwODE1NjA5OQ==&mid=2651263044&idx=2&sn=b8a45cdb7f8c4145f69093019e3d5abd&chksm=8df211c02238cf965d56c1493e9be258a5fa77ed23355773e3aeb7ccb19211055d479ce41e2f#rd", "芯片知识科普：第3章 芯片设计流程：从想法到图纸", "EDA365", 9, "用盖楼类比讲清芯片设计8步流程与验证占70%时间的原因，通俗且准确", "primer-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2ODg2MDM1NQ==&mid=2247491347&idx=1&sn=963c4efa71278a9ab7dd4876b184d4c9&chksm=cfa7ec25b62685f4a60c004dd77e1f781950a114c283d3bd54fd9e6a2d2728e5aee9736a7e48#rd", "一文搞懂芯片的产业链划分！", "爱上半导体", 8, "用图书出版类比讲设计/制造/封测三环节分工与IP归属，正文扎实尾部带社群引流", "primer-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTE0ODE3OA==&mid=2247486543&idx=1&sn=20446b6a39d1823afa061372fdfe8cd7&chksm=c5de59f0bd5c3515b3dfdcc930381d947e13afc668edafdc6ac9536b2eece9211eaacd9218ec#rd", "\u201c电子的楼梯\u201d：用生活场景理解能带理论", "半导体小马", 8, "用楼梯类比讲能带理论与导体/绝缘体/半导体的导电差异，尾部带资料群引流", "primer-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MjA3NjE2Nw==&mid=2247483913&idx=1&sn=cb1dbe092d830c5d8399f0f84b2a6769&chksm=ce9b40023a3b0fd33e61ad968426000f12ade658f1e2a69889a6faa607647bc3fd81ee1eb39b#rd", "「导体‑绝缘体‑半导体‑半导体量子点」概念梳理", "Dara新材笔记", 8, "从三类材料导电性到PN结再到半导体量子点的概念科普，脉络清晰尾部轻微微信号引流", "primer-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwODYzNTI0Ng==&mid=2247485265&idx=2&sn=dcc0d36ccd197de9f5bd9af96f9530f8&chksm=96bdb5457259ab41b45ca71203bfe13324386499e7987beb043f09e62b40fde4b55db3b7cf51#rd", "半导体掺杂简介", "微纳能源", 9, "本征激发/共价键/N型P型掺杂与载流子的图文科普，内容干净无引流", "primer-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
