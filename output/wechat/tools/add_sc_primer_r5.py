# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "primer"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA4MTI1MjA3OQ==&mid=2247491231&idx=4&sn=0100c341c62a453a3e494d234c0a6241&chksm=9ef2185da236083187b0916c30fb9298b722fdbb9bc7cbabb42cda6a62466b42d863c71a7898#rd", "半导体行业04篇：光刻机为什么这么难？", "把半导体真正讲明白", 9, "系列第4篇，用盖城市类比讲清光刻定位、光刻胶、涂胶显影、DUV浸没、EUV真空反射与High-NA，公式即讲即释不深，科普标杆", "primer-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDM5MjQ5MA==&mid=2247483862&idx=1&sn=4d0ae0777557fb12cebf24ccaa8a80f5&chksm=f2002d2e9bfb49f10c8e7b3cac9d9b343cf45e85ff31c27463a0f3737e5bfbbd7de2b8373f1c#rd", "半导体芯片专场：光刻机，凭什么卡住芯片制造咽喉？", "未署名", 8, "以镀膜-涂胶-曝光-显影-刻蚀-剥膜流程表与DUV/EUV/High-NA三代对比讲原理，附ASML份额与国产化进度，明示非投资建议", "primer-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMjUyODY3MQ==&mid=2247484624&idx=1&sn=5630bb16d04afe61bf75df0009a78c79&chksm=c17245a110e523f1ca3a727879107a6a05d611e663904f7cfaa617cf25916e2358e786c8e423#rd", "科普专栏：芯片半导体摩尔定律的前世今生与未来趋势", "未署名", 9, "完整拆解摩尔定律三阶段进化（丹纳德缩放/多核/后摩尔）、台积电英特尔乐观派与黄仁勋悲观派分歧，并科普黄氏定律、科米耶定律、华为τ定律等替代法则", "primer-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3MzE3OTI0Mw==&mid=2247608226&idx=1&sn=f17da621258a3df3676b8a91148f0f89&chksm=ea8afff2f407232447a1d22a544c2da1d6dcc58073dcf91bc7e4b7d627366c51243f10c19431&scene=27", "陈小龙院士：芯片、激光、量子计算机，都离不开它", "科学大院（陈小龙院士）", 9, "中科院科学大院公众科学日报告整理，以长跑/短跑/障碍赛/极限运动比喻四代半导体（硅、砷化镓、碳化硅氮化镓、氧化镓金刚石），通俗权威无导流", "primer-r5-4"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
