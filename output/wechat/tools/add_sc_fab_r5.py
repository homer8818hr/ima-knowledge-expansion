# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "fab"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkzNDY0ODQzMg==&mid=2247533443&idx=1&sn=8a95c6220eedb048cfa68e78f1cb187a&chksm=c3b56cfbb27342663c6b505e25313a8fc904efb52b210ae1223ef267565fc9b9c6b254314ed7#rd", "日本出资、美国持股、GF运营:210亿美元晶圆厂计划的利益分配", "半导体产业研究", 8, "以GF财报与日美官方文件核验210亿美元建厂的SPV股权、资本开支与技术运营收费结构,含FDX/UX/BCD特色工艺平台解读,产业视角客观", "fab-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzODM3ODk4Ng==&mid=2247494354&idx=1&sn=02e9cc68c7d45c33af9724612bfe85e8&chksm=fbde9d947608dd477957b11a411f0e7ce9c312ca0b656a3136bf8389c03356f7cb9e8437be87#rd", "2026年下半年晶圆厂产能与定价趋势:从先进制程满载到成熟制程有效产能重估", "硬件起源", 8, "用TrendForce/汇丰数据讲清8英寸利用率近90%、BCD与HV CMOS有效产能稀缺及节点定价转向,有加群导流扣分但主体扎实", "fab-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTI3NDk1OQ==&mid=2247484943&idx=1&sn=1416881ed0bdab761a0bdd5aecd4b526&chksm=f280719e2cd1fb40d57fa8ec77c52f0d56decade691a945e2fcf42e42d62115c4c69520f8308#rd", "8寸和12寸晶圆到底有什么区别?从一片硅片看懂半导体制造", "半导体制造科普", 9, "从200/300mm面积、Gross/Good Die、设备平台到FOUP/OHT/AMHS/CIM与WPM/WPH,晶圆厂运作科普扎实无导流", "fab-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTc4OTU1Nw==&mid=2247484839&idx=1&sn=5e374d9326aea723caa0c647768ad993&chksm=f16557decb7a9ea5d61168272e5e60735a57ae75e87e9a059ce5fc3a9b3fec60f48a13390bb1#rd", "晶圆制造与晶圆厂8讲(五):华虹宏力,BCD、MCU、功率器件、8英寸与12英寸特色工艺", "看懂半导体产业链", 8, "讲清特色工艺与先进节点的区别及BCD/MCU/PMIC/eNVM应用场景,声明不构成投资建议的产业科普", "fab-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTM4NDQ2OQ==&mid=2247483993&idx=1&sn=73cfb3ddb5e405b4d53d972f946e762d&chksm=f286bc479de6d54def5f64b5028df3df3497e3cee10b0c3b6138df7ad114d942c4fe489d52ca#rd", "8英寸、12英寸、3nm、7nm到底啥区别?一文读懂芯片核心常识", "芯片科普", 8, "区分晶圆尺寸(成本产能)与制程节点(性能功耗)两个概念及8/12英寸与节点的搭配规律,零门槛科普", "fab-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTM3MjIyNw==&mid=2247486636&idx=1&sn=2c0f9ea2a38e3ac14c77888f7235dc7c&chksm=f1aa913353d1c9cc8e66958310e364f91861058f6a05da74deaf384a4166f09b9181ba534986#rd", "这步棋,凌哥到底在图什么?", "半导体产业研究", 7, "以英飞凌印度碳化硅衬底厂为例拆解轻资产合资的资本开支、成本函数与车规认证壁垒,产业分析扎实但偏公司案例", "fab-r5-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
