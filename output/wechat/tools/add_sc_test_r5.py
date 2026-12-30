# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "test"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg5NDg0NzQyMA==&mid=2247491993&idx=2&sn=5017f9e5f64b30544df547b8172dda35&chksm=c1a6dbb02a498ee2bac40a8372445e2608ca196afd39085ded545cdb1bfe524f9fd32de19ef4#rd", "AEC-Q100到底测什么?车规芯片需要经历哪些可靠性测试?", "可靠性试验科普", 9, "讲透AEC-Q100资格验证、Grade温度等级与TC/THB/HAST/HTSL/HTOL及任务剖面,应用层科普,末尾设备商导流轻微扣分", "test-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQxMTkyOQ==&mid=2247483728&idx=1&sn=4742dded80437768e52aa57434fcd669&chksm=f56b7fa24eaf0fe3501c41a8d889b726dd2cd23d4805cf5d35709d8619e7c3c94f4d1dbbad73#rd", "芯片可靠性测试全流程(一):从方案设计到失效判定,一颗芯片要经历多少道酷刑", "可靠性与失效分析一线", 9, "失效分析工程师视角梳理环境应力与寿命类测试、失效机理与0h基线/预处理/失效样品分析闭环,主体扎实、服务导流轻微扣分", "test-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQxMTkyOQ==&mid=2247483732&idx=1&sn=ac63b032b3dcada8b07bba362c8f5713&chksm=f5b413a85da60d5797ad91256ec96e9c0ac5d052f5bd05122e59e3d41c9aaa3f019fb869f718#rd", "芯片可靠性测试全流程(二):振动、跌落、可焊性、ESD、闩锁——这些酷刑到底在做什么?", "可靠性与失效分析一线", 9, "与上篇同系列,讲清机械应力、封装工艺、静电与电路抗扰类测试的失效机理与判据,与(一)互补非转载,服务导流轻微扣分", "test-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NzUzNjkyMg==&mid=2247484235&idx=1&sn=a210e156d5d01b8783718e69a42664a3&chksm=cfea9d3af6ea312695fcabd5db4dcaa6383df8ad256033516fa1c1951ee7354b30c047ad9ceb#rd", "半导体国产替代之半导体测试分选机", "半导体测试科普", 8, "讲清ATE定位、CP/FT环节与测试主机+探针卡+分选机系统构成及SoC/模拟/功率/存储机型分类,含华峰测控案例,声明不构成投资建议", "test-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MzQ4MDQwOA==&mid=2247484835&idx=1&sn=cc29986b0932e6301f3b1745c6052091&chksm=f2e2bddf46e0b68fbf32460a39932a23742994d1c8d517b7b86d81b425238a56c374641543c3#rd", "测试机/分选机/探针台 比较赚钱的6家国内公司", "测试设备产业梳理", 8, "用信号测量、定位接触、温控并测、程序验证四环节讲清测试机/分选机/探针台分工,主体为设备科普,公司财务数据较多扣分保留", "test-r5-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
