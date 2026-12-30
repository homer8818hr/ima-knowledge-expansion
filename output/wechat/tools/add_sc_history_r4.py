# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "history"
# 元组: (url, title, auth, score, note, round) —— 换新人物/新角度，避开已收的八叛逆、张忠谋、张汝京、黄昆、何庭波等
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzIzMjEzMjY4OQ==&mid=2651278700&idx=1&sn=91215ef2db4585e4da9f3a9ef56cd0ac&chksm=f294b54997708240bf8693fa414c639e440aad376daaec156c9266ab3f5a6bf99e043efd2167#rd", "半导体人物志之尹志尧：花甲归国，逆风突围的刻蚀拓荒者", "人物志", 10, "全新人物：中微创始人尹志尧60岁归国造刻蚀机，从硅谷二十年到净室研发打赢国际专利官司，史料扎实细节丰富", "history-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxMDEwMjE0Mw==&mid=2452041999&idx=4&sn=d6439f0d0cb5e32939ee53993578fcdc&chksm=8dea7201fd0c48e1af7be3c4808ee007a0e6f398d3d63da00d0153f13fea6a3897991d77629c#rd", "超威半导体董事长苏姿丰：从2美元到万亿美元，把一家边缘芯片厂带进万亿俱乐部", "投资者网·商业人物档案", 9, "全新人物：苏姿丰从濒临破产接手AMD到万亿市值，Zen架构押注与数据中心跃迁叙事完整，声明不构成投资建议", "history-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTI5OTMxMw==&mid=2493089490&idx=1&sn=d43f3e98128fd53d469179dbeae1cfbe&chksm=8fd36ae209f2bfd36fbd3d50b93846da8534aa51792623e74509feb99b19f45eb858bd115df4#rd", "长鑫朱一明的芯片帝国：从0薪创业到A股之王", "职心眼儿", 8, "全新人物：朱一明从NOR边角料到零薪攻DRAM十年，合肥制度容错与股权激励故事完整；尾部导流轻微已折价", "history-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTQwMzk4NA==&mid=2247487636&idx=1&sn=740a99a4a9695fdedcc3f9496b0caa18&chksm=f50c43799e5e8b31351fac385543ca19ab0a7f0310832e98ee8d9dde8242007dd07f5fe53f67#rd", "中村修二：蓝光LED的关键一步，是先改造那台长晶体的机器", "超材智构", 9, "新人物新角度：以工程实现视角讲中村修二改造两流式MOCVD攻克蓝光LED，配诺奖权威参考，科普向无公式堆砌", "history-r4-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS]); rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows); print("done", FOLDER, len(ROWS))
