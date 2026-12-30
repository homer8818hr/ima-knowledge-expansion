# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "test"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQ1NjE0Mg==&mid=2247483856&idx=1&sn=f59303335f7f68c6108245fa0a0b41a2", "测试设备之探针台、分选机与测试机", "科金杂谈", 9, "后道测试设备角色分工与国产替代路径科普，含ATE/探针台/分选机分工及长川、矽电产业格局，附不构成投资建议声明", "test-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650477579&idx=3&sn=18cd26abfc902bbb8555033205b3f815", "功率器件晶圆测试及封装成品测试", "半导体科技（中科院半导体所）", 8, "中科院半导体所转载的CP/FT流程与测试系统科普，含SiC功率器件晶圆等级MAP与FT全流程，属应用层知识", "test-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzOTUyODQxNA==&mid=2247484595&idx=1&sn=4853854eb8893692a53022cf201d8a19", "本周复习晶圆良率、芯片良率与良率爬坡", "半导体经营复习号", 9, "以术语解析加问答形式讲透三段良率乘法链及其对单位成本与利润的经营影响，契合产业与项目管理视角", "test-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650485301&idx=2&sn=14538b998aa9fec2a010ecdd3e0fcba9", "芯片上千道工序，良率是怎么守住的？——晶圆量测与检测的点位、技术与国产进度", "半导体科技（中科院半导体所）", 8, "沿产线梳理七道量检测关卡与光学/电子束/原子力三种技术分工，含国产替代进度与AI检测趋势，产业视角完整", "test-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NzQyNDg0OQ==&mid=2247520964&idx=1&sn=6f6e00ce105dfcb738f2a17328bd9521", "DMAIC 提高晶圆测试良品率--98.6%", "制造质量", 9, "六西格玛DMAIC改善晶圆测试良率的真实案例，从8寸转12寸良率下滑到定位测试程序等待时间根因，典型项目管理视角", "test-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzM5MzYyMg==&mid=2247486594&idx=1&sn=6db6161b5f2245e47c2bfa9ef3ad1c2c", "芯片会怎么“坏”，又怎么“查”？失效模式·CP/FT测试·无损检测——芯片可靠性的完整闭环", "芯知·从沙子到芯片（阿塔米）", 10, "以浴盆曲线、六类失效模式、CP/FT两道考试、无损检测三剑客与失效分析闭环串起可靠性全链条，比喻生动的系统科普", "test-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxMTE0NjA3Ng==&mid=2648673455&idx=1&sn=4e672297c597067d9bf81a39d35da423", "芯片可靠性(RE)性能测试与失效机理分析", "可靠性测试技术号", 8, "系统梳理可靠性失效机理、HTOL/TC/HAST/ESD/Burn-in测试方法与JEDEC/AEC-Q及2025国标体系，覆盖面广的综述科普", "test-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyNzE1MzAwMA==&mid=2247516005&idx=1&sn=ceffeac1139073bac2cfc19630c95f15", "成品测试、老化与失效分析：芯片怎样完成最终验证？", "半导体之芯", 9, "讲清成品测试单元构成、结果分档、老化边界与失效分析闭环，强调测量系统可追溯与复测规则，方法论严谨", "test-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NDc3MDU5Mw==&mid=2247484486&idx=1&sn=42af680c195e24f3a0aa986bf98e9241", "IC设计：DFT可测试性设计", "半导体修仙者", 9, "以大白话和经济账讲透DFT扫描链/BIST/JTAG，含测试机按秒计费、测试成本占比及车规覆盖率门槛，兼具科普与产业视角", "test-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTg1MTM4MA==&mid=2247483692&idx=1&sn=e01bd76b1a800e52912c55044a280c0f", "检测服务的时代开启及国内外知名的半导体第三方实验室", "半导体检测观察号", 8, "梳理第三方测试与实验室检测的产业演进，列举赛宝、九峰山、宜特、闳康、胜科纳米等国内外实验室，产业地图价值高", "test-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2NzU0MTEyMA==&mid=2247487906&idx=1&sn=930489abd4159178b21412b0cdee0fd7", "良率刚需爆发，半导体检测厂商谁潜力最大", "产业研究号", 8, "从产业链结构切入梳理伟测、胜科纳米、华岭、利扬等检测厂商定位与营收，附不构成投资建议声明，属产业分析", "test-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5NTYwODMyNQ==&mid=2247485770&idx=1&sn=160120afa1632cd037ea3d893297d6b0", "半导体检测分析行业备忘录", "行业学习笔记号", 8, "基于胜科纳米招股书系统科普前道量检测/后道检测/实验室检测差异与Labless模式及竞争格局，产业知识密度高", "test-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
