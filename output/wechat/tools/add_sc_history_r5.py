# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "history"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI4MTQyOTIwMA==&mid=2247487605&idx=1&sn=2615e5d9988a822b9f0ad7b0781b1125&chksm=ea83298746f4055bcb504b0268a4f074c221f2d554d4c4c9139d31acddd28dcb90ba10f12cbc#rd", "万字盘点：黄仁勋30年的来时路 读《英伟达之芯》", "未署名", 9, "基于两本黄仁勋传记的万字读书笔记，梳理寄宿少年、AMD与LSI生涯、Denny's创业、NV1失败、RIVA128翻身、CUDA豪赌与台积电合作，人物细节丰富", "history-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MDQ3NTY4Nw==&mid=2247486004&idx=1&sn=c43120537aff844133c9272de06ef199&chksm=e81a49218a8887c4fae0d8953f50cb7547ebf5ef65fd00895a0edff2eb4442a6f8b8c8f74dc2#rd", "企业家故事：黄仁勋——从寄宿少年到算力帝国掌舵人，英伟达NVIDIA硬核科技突围之路", "未署名", 9, "人物长文梳理黄仁勋从寄宿学校洗碗工到算力帝国，提炼“离破产三十天”危机意识、CUDA长期生态、绝境诚信三条经营底色，叙事干净", "history-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0OTIzNDQxNQ==&mid=2247484093&idx=1&sn=93ab38b27dc365900fd5a68f72f47e8f&chksm=c2d56e0abcd9642a5a86983651f74ac6bd54fa48e48e6d180bcfe66379cbd82efd87211c7705#rd", "黄仁勋是怎么熬过来的，英伟达差点死在第一款芯片上", "普通东西研究社", 8, "科普向人物故事，从洗碗工、餐馆创业、NV1路线错误到CUDA生态，客观复盘创业33年起伏并简述2026年辞职回归风波", "history-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTY3NjE3Nw==&mid=2247483925&idx=1&sn=d2a0e02cd109c6c9e43ab49fe317ba9e&chksm=f14b72e7f69300839020d2075d5f87512c47a897acdcc6a49891e21613bba18d65b615c0ea80#rd", "第09集 晶体管的破晓：肖克利与硅谷的八叛逆", "人类算力简史", 9, "《人类算力简史》第09集，以1947年贝尔实验室点接触晶体管诞生与1957年八叛逆美元纸币签名为双线，讲肖克利偏执管理催生仙童与硅谷，芯片简史事件新角度", "history-r5-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
