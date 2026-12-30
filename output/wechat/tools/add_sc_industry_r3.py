# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "industry"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzAwOTE1NzQxNA==&mid=2650586772&idx=1&sn=1d9db970d754939d79488fff2b09f6f7", "首台刷屏的2026:国产半导体设备的狂欢与真相", "半导体产业纵横", 9, "按环节拆解国产设备本土化率全景，能打环节与硬骨头并陈，产业视角客观平衡", "industry-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNDkzOTA5Nw==&mid=2247486222&idx=1&sn=b06f4a7c9a9ac6ca7a29a6574d92381c", "2026中国半导体设备国产化新趋势:先进刻蚀、薄膜沉积、CMP与量检测进入关键阶段", "芯联汇", 8, "覆盖刻蚀/薄膜/光刻/量检测/封测全流程设备体系综述，科普与应用层定位契合", "industry-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjA5NTMyOTMwMQ==&mid=2652311488&idx=3&sn=b2e249c211bcf22f60b146bcbe574834", "存储芯片涨价潮或将贯穿2026年", "中国经营报", 9, "从封测、终端到国产厂商多环节拆解存储涨价传导链，产业报道视角扎实", "industry-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjA5NTMyOTMwMQ==&mid=2652312774&idx=3&sn=e79c79f55f9befc143ba532a7f09c491", "AI需求增长挤压产能,2026年汽车内存芯片面临涨价", "中国经营报", 9, "AI挤占产能导致车规存储供需失衡，车企供应链视角是差异化新角度", "industry-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMjQ5OTUwNw==&mid=2247604343&idx=1&sn=b89ecce10e4f410be7135dc04a339f81", "中国领跑氮化镓专利竞争 或将重塑功率半导体产业格局", "EEPW", 9, "基于KnowMade季度专利监测的GaN射频/功率双线格局分析，专利视角稀缺", "industry-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MDc5NzQ0MQ==&mid=2247702797&idx=2&sn=2824a49f55effe0ca6037867315f4aab", "全球半导体专利竞争格局与中国芯片企业出海战略", "知产前沿", 8, "从产能结构、出海路径到事实标准与IP风险的系统分析，公司/案例视角突出", "industry-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDU3MTM1NQ==&mid=2247557463&idx=1&sn=34c2f248d7cb8fab2086f76b80cefac4", "SEMICON China 2026逛展手记:第三代半导体观察之浪潮与暗涌", "第三代半导体产业", 9, "展会观察综述，AI三大趋势+12英寸SiC产业化+内卷暗涌，一线逛展视角", "industry-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NDgzNTQ4MA==&mid=2247839711&idx=1&sn=b23d2ec2587cf843e3c5b1db3b742cb2", "将晶圆厂,塞进卡车里?", "半导体行业观察", 9, "Minimal Fab移动微型晶圆厂与小型化制造新形态科普，制造模式新角度", "industry-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
