# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "design"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzU3OTM4NTY3Nw==&mid=2247483802&idx=1&sn=eca6b610b47a4c0a6ee9ba0da071c4be&chksm=fcd4e113fb7e1c1a97dab34aa336997f43ea2b177b8218c2968e51dfccfb529d682d8bf03542#rd", "RISC-V：中国芯的换道超车", "G芯有灵犀", 9, "从RISC-V起源、模块化特性到国产厂商IP布局与生态门槛的系统梳理，产业科普视角与已收录文章错开", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2OTk3NjI0MA==&mid=2247524819&idx=2&sn=e3deebceeb94e5d8300c3855d5b8ed35&chksm=fdfc9c71f0620a1255b0d285332f039f5a0b2b7e7b14e796fcab4efd6b3664b0a78aaf411c8d#rd", "RISC-V 破局高性能计算，从IP、芯片到生态的全面进阶", "中电港", 9, "盘点SiFive、香山、玄铁、芯来等RISC-V高性能IP与落地芯片，公司/案例视角，与已收录流片指南、平头哥专题互补", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NTg3MDI0NQ==&mid=2247485000&idx=2&sn=9690f630befb3bf3395a6c2681e18308&chksm=cfa31d82f8d49494179dfee0b011f278fdb296ddffc9c7920a54b8484d901d0290b8ecab50bb#rd", "模拟芯片最强王者ADC！教你如何设计出ADC芯片！", "凡亿课堂", 8, "ADC原理、架构类型与前端驱动电路的通俗科普，填补模拟IC设计入门角度", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxNjQ3NjE1NQ==&mid=2649606500&idx=1&sn=f2d4a775a05c23810bd74d7913cb53a7&chksm=8257193f24e7df50f24b2c5a7fa4784e1d5d97f90180670ba06bb355c5861a95d0d539894cda#rd", "射频前端芯片：通信技术的核心，国产替代的挑战与机遇", "雨飞工作室", 9, "射频前端器件构成、产业链格局与15家国产厂商案例盘点，国产替代视角的新角度", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MzUxODIwMA==&mid=2247485652&idx=1&sn=f405afe18315b64bb7bce54897065e3b&chksm=fdbbd65e4bb72e7ac6fd03ffb3316e82b4ee826256e6eb0959e8db3b522c0c9f37faa09c3029#rd", "芯片设计系列 Vol.06 验证与DFT：为什么团队大量时间都在“避免失败”", "小南微", 10, "讲清功能验证与DFT的区别、验证链条演进与流片风险收敛，通俗准确，填补验证方法学科普空白", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMjQzNTQ1MA==&mid=2247633026&idx=4&sn=20b13870bec9efd4b2d41c3046d803a9&chksm=c3202f652fb75139e5066a469c5115b279a5c4af6961efcdbd58b79d141db7f1a4b2f8cba244#rd", "芯片仿真，三条路线", "半导体芯闻", 9, "硬件仿真器三种架构（处理器式/定制FPGA/商用FPGA）的发展史与厂商格局，技术史+产业视角", "design-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NjY2MjU3Mw==&mid=2247484056&idx=1&sn=1e4583c9820ed98c9783c55b3ff06316&chksm=ce2920e667de2fbe6af581686d56b6b0cc02dacffbd36ef3ecddeb0d2bb38cdb05a3055b8db7#rd", "到底什么是芯片验证，芯片设计验证工程师是做什么的？(附verification plan万能模板)", "长点芯", 9, "验证工程师岗位职责、验证目标与层级划分的入门科普，内容无引流", "design-r3-1"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
