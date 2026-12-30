# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "invest"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDU3MTM1NQ==&mid=2247562098&idx=3&sn=1c3f9e50effdf49cb5d9e5e4d49bde95&chksm=cea536bd7064fcfb648335e57d9faf86023a3bab746056190912fc1d16e5266a665f06ed49ac#rd", "20个半导体重点项目：签约/开工/封顶/竣工/投产", "未署名", 9, "汇总无锡、西安、常州、成都、沈阳等20个半导体项目落地节点，覆盖设备、三代半材料、光芯片、先进封装、零部件，纯项目落地信息无个股荐股", "invest-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4NDMzNjMyNQ==&mid=2653501519&idx=2&sn=69bb5971c09eac5d10cc8b5d6ff53549&chksm=857c0d7644b96f140ede66edfa2e7fcb5a4e268f901cc08e6ef9ba52ba05f31da7cbe15f061d&scene=27", "半导体产业系列（一）：从产业宏观视角到项目微观落地", "未署名", 9, "以2026上半年产业投资8002亿元、前五地区集中70%资金为切入，从宏观资本周期讲到项目落地环节关注要点，产业投资逻辑框架清晰", "invest-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDIxMDk4Mg==&mid=2247484984&idx=1&sn=d99bcb4949cce996a970171ff4fd7cfe&chksm=f58f16d44e17e5bfe0f7cc9bf5ff8ad499f6a0d2fabdac677f8a6dd63205e2cabbeaf0d13ba4#rd", "绿创投研：国产半导体材料产业链全解析与投资机遇", "绿创投研", 8, "围绕CMP抛光材料、光刻胶、封装积层膜三大方向梳理国产替代进展与项目研判逻辑，引用中芯国际产能利用率等公开数据，聚焦产业投资逻辑无个股荐股", "invest-r5-3"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
