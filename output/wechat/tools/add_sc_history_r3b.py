# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "history"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI2NzI5NDg2Nw==&mid=2247498582&idx=1&sn=c67534e1e22358ca1f074bc67f9e8e60&chksm=ebe44148a8f4ab1dded4590c0f85a82a0dbd40e69315788aa3b46416556059b700cfa1eb395c#rd", "11-9【企业传记】《光刻巨人》了解高端芯片的制造到底有多难?", "今图乐道读书会", 8, "ASML从飞利浦弃子到光刻巨人的创业史读书解读，人物与企业史视角，契合库定位", "history-r3-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650481045&idx=1&sn=52aeedad4f00626b4ab434a8314e7888&chksm=f3c2907217466dd25316b8b8b41c689060de698cf48102a91092cfaf2581ef3a0b37697ff202#rd", "晶体管的发明", "中科院半导体所", 9, "中科院半导体所官方号权威科普，凯利组建固体物理组到肖克利研究所兴衰的完整发明史", "history-r3-7"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk1Nzg4MDE4Ng==&mid=2247484546&idx=2&sn=b4c3da2b2299959a5c08ebb94d9e6ed9&chksm=c2f6cd8dd446ff68880f32fb2bb6de58587c9bdcb83f5faf71aef813fa29d1fe7f4634571aaf#rd", "晶体管的发明史", "Chipnex芯道", 8, "从电子管弊端到点接触与结型晶体管诞生的通俗历史叙事，人物细节丰富", "history-r3-7"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NzU0NDA3OA==&mid=2247486235&idx=1&sn=46b57e7ad941f074e233e3d7edd3fee2&chksm=eb5cacb0d0a48b6bef038e223f14a2dc33db099e260b8f44adc5385db2d2db29fed540179f3e#rd", "1956 年诺贝尔物理学奖(2)——晶体管的发明", "科学研究思维", 9, "诺贝尔奖系列科普，详实还原肖克利巴丁布拉顿三人攻关历程，原创质量高", "history-r3-8"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTQ4MjEwMA==&mid=2247484264&idx=3&sn=c3f7ac8f8e65fa3f3cc30a891d2d3806&chksm=f57a001e611fb929195b599ba585182efd87c06ec868e8237eb55a6380ba3abea5449240b014#rd", "晶体管:贝尔实验室的三个人", "寒山野老", 9, "以肖克利巴丁布拉顿三人恩怨为主线的叙事型人物史，视角与已收录八叛逆题材错开", "history-r3-8"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3NjY0NDY3NA==&mid=2247485490&idx=1&sn=ab16ca6850eeb1663476ed46ab133570&chksm=fc1eceaafd1247fb6743eef5b0ccf86b3302f2c30f14ef09dc6979e2d592dc6d34daae29db31#rd", "日本半导体产业经历了怎样的兴衰?", "鸿鹄路产业观察", 8, "原创产业史分析，从VLSI计划崛起到尔必达破产再到设备材料隐形优势，观点客观", "history-r3-9"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNzQyOTkxOQ==&mid=2247492951&idx=2&sn=78dfcf46fc5744421f7efe3137376ca1&chksm=c3a68d839cfe5b0299d2bf80178fdc77551cb8ca1a029f8b44c5c6927b1bf87785a63b47558c#rd", "从独步全球到光辉不再 日本半导体产业的兴衰史", "EEChina", 8, "日本半导体排名变迁与尔必达瑞萨兴衰脉络文，多号转载中取无广告的最干净版本", "history-r3-10"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
