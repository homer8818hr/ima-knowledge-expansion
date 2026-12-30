# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "fab"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NDY3MzEyMw==&mid=2247486667&idx=1&sn=429e81cf5d2a30b82bf8cdba5df62020", "中芯国际:一张产能表的背面③成熟制程不是“过剩”:28–90nm与8英寸的结构性缺口", "拾用志", 9, "产业观察视角拆解成熟制程与8英寸产能的结构性缺口,数据与逻辑清晰,贴合产能供需科普", "fab-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjM2Njk2OA==&mid=2247484640&idx=1&sn=20804943196db2f55cf1db61c952053e", "中芯国际如何在晶圆代工行业拼出一条路?", "无尘室笔记", 9, "中芯国际公司全景深度梳理,历史/财务/基地/平台/风险均有公开来源支撑,公司案例视角佳作", "fab-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjA2MDUyOA==&mid=2247484861&idx=1&sn=56738c913a2d8b473d88a7cfa752edfb", "扩产、提效、增利,中芯国际熬过扩产阵痛", "未来科技界", 8, "从量价齐升、折旧与资本开支角度解读中芯扩产周期,产业/公司视角,无荐股导流", "fab-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MzgxNTQxNg==&mid=2247528954&idx=1&sn=732d8788895f496a9acf0e15accb0c74", "晶圆厂建厂投资对比?", "芯盟", 8, "美欧日东南亚中国大陆建厂成本/工期/补贴/供应链七维对比,晶圆厂选址科普稀缺角度", "fab-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNjYzNDUzNw==&mid=2247485672&idx=1&sn=b7bc2867c93bd4379110a64980171005", "晶圆厂建设详细流程", "泛半导体厂建分享", 8, "从选址、设计、施工到验收试产全流程讲清晶圆厂怎么建,产业基建视角补充厂务知识", "fab-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3ODU1OTM2MA==&mid=2247495622&idx=1&sn=d1b55d3ba65d60afcb8a54ae7912efb6", "芯科普|Wafer晶圆半导体制造流程图解", "深圳先进电子材料国际创新研究院", 9, "从沙子到晶圆测试的经典图解科普,八阶段流程直观易懂,制造工艺入门佳作", "fab-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNjY4MzUzMA==&mid=2247483692&idx=1&sn=eaedcd66ecd72716db4b36f3c2c6cbe6", "一文看懂半导体制造全流程", "半导体投研", 9, "晶圆加工/氧化/光刻/刻蚀/沉积/互连/测试/封装八步全流程科普,含先进封装延伸,体系完整", "fab-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjI4ODAxMw==&mid=2247579605&idx=7&sn=74d644967f53adfed058d89e873fa3ab", "这可能最简单的半导体工艺流程(一文看懂芯片制作流程)", "半导体工程师", 8, "以8英寸非先进制程为例讲CMOS流片步骤,口语化零门槛入门,与图解类文章互补", "fab-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5OTM2NjgxMw==&mid=2652697618&idx=1&sn=d1cfe2e8269d50081fb4a97a0c6dcf88", "2026年Q3全球纯晶圆代工同比增长36%,中芯国际创纪录守住第三", "国际电子商情", 8, "Counterpoint Q3份额数据新闻,代工格局与涨价动量的产业快讯,数据权威", "fab-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MzEyNzEwNQ==&mid=2247852722&idx=1&sn=00a577d4466ad8b710146f037cb77e0d", "多家晶圆代工厂,酝酿涨价", "财联社", 8, "联电力积电等成熟制程厂涨价与稼动率走高报道,AI配套需求拉动成熟制程结构性回暖", "fab-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjIyNzU0MA==&mid=2247808844&idx=4&sn=eab7803150a2644e609e458e49174d2e", "2026年晶圆代工,产值年增24.8%", "半导体产业纵横", 8, "TrendForce产值预测叠加晶合集成涨价公告,先进与成熟制程分化脉络清晰,产业数据向", "fab-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMjIwNzYwNg==&mid=2247487832&idx=1&sn=63706e6204139b70aa3e9b0e01f80832", "涨价从8英寸开始,但不会止于8英寸:2026年晶圆代工价格趋势观察", "硬件起源", 10, "以ASP/稼动率/毛利率验证涨价的深度产业分析,三条价格曲线框架清晰,无投资导流", "fab-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTM3ODk2Mw==&mid=2247485096&idx=1&sn=c60be6c57f8d4a30b3406fd557b4ef5c", "2026Q4全球成熟制程晶圆代工产量利用率将达91%,2027Q1全面涨价", "赛米半导体网", 8, "Sigmaintell分节点报价与稼动率预测,成熟制程价格走势数据翔实,产业视角", "fab-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MjM0ODQ2MQ==&mid=2247484652&idx=1&sn=b7badab6c93749e113ee58a5f82d7e26", "全球首座12英寸氮化镓产线开建,第三代半导体进入大尺寸量产时代!", "半导体科普", 10, "英飞凌12英寸硅基GaN产线深度解读,技术难点/成本逻辑/竞争格局兼具,第三代半导体产线标杆案例", "fab-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NTg0MTE0NA==&mid=2247499355&idx=1&sn=fc34d5ea9b15515a16095a84f2ca2644", "五百万颗硅基氮化镓射频芯片交付背后:第三代半导体产业重构、资源管控与全球AI、6G格局变迁", "中天科技评论", 8, "55所硅基GaN射频芯片量产交付案例,串联镓资源管控与产业格局,国产化案例视角", "fab-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
