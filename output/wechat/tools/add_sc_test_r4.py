# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "test"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkyNDY0Mjc3Mg==&mid=2247507399&idx=1&sn=8bf59e277bcc617598c4b4465ec16dd2&chksm=c06380e3cd4c229dbb8c84dd80eb7adffc4acf4a90d2e8efa5222f7bf2487eaaf0335c11f5d7#rd", "芯知识科普——读懂芯片测试的价值与流程", "南京信息工程大学集成电路学院", 9, "用体检类比讲清功能/耐压检查、CP与FT两次体检及ATE工具,测试流程入门科普", "test-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQwNjA0NA==&mid=2247483884&idx=1&sn=da815ad34ee1233036e2c30cc3b65280&chksm=f2babfba19d2e4da7c76aa8fba945bd52c1a4f7cb4888ebe01319bd33cff567364f4c7446f17#rd", "晶圆测试已经通过,芯片为什么还要终测和老化?", "芯晶粒", 10, "讲透晶圆测试/终测/老化三者分工、浴盆曲线与常见误区,引用权威信源的应用层可靠性科普", "test-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTM5Nzg0Mw==&mid=2247485537&idx=2&sn=ad1bc227b75f5006b6d938fc192b8558&chksm=f28762cace9cb3a57324d3f0cfccd1ffd0d776cd644cb6aad0aa1fe769a40dae597423cce116#rd", "科普晶圆还没切开,怎么知道哪颗芯片是坏的——CP测试", "如此制造", 8, "讲清CP探针测试、晶圆图八类斑型与根因判读及数据回流,CP流程科普含少量工程数据", "test-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMTQzMjkwOQ==&mid=2247484170&idx=1&sn=083910194c4eda5b9045d1c4404e4dc7&chksm=c0a567c952453aea727d85987b52c5a583f285567535fab7816f4f76f34fdc411a82861e733e#rd", "今日学习:ATE(半导体自动化测试设备)", "芯测学习笔记", 8, "讲清ATE系统构成、晶圆测试与成品测试两大环节及三大机型国产化率,声明不构成投资建议", "test-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650484456&idx=2&sn=c1e58dfc63105e56e284bb9ee2c2b225&chksm=f367c62609dd2ae4d7ec601ce2482a6d89a09bb2da6a59b609d50512831be66e1e4353047cf1#rd", "芯片ATE测试介绍", "中国科学院半导体研究所", 9, "机构号编译,简明讲清ATE定位与CP/FT/BI老化三类测试,浅显易懂的应用层入门", "test-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0MjU1MjgyMQ==&mid=2247628649&idx=4&sn=346b226c31cf52ee5db7f9bdb6cf87eb&chksm=fa0ddbc346e6d4782725434b6e4c0e15d300330b8ef7c3779fa55bee23894e084b48731d2b64#rd", "一片硅片的 9 道质量关卡:读懂芯片良率流失到底发生在哪一环", "今日光电", 8, "梳理从硅片来料到FT的九道关卡及前后道良率口径差异,良率常识科普,有轻微会员群导流", "test-r4-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
