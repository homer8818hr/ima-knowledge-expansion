# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "company"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY4MTI4NTM2OQ==&mid=2247485311&idx=1&sn=54f77cb298ba03f9396966a20a281afa&chksm=f237cecba8147affb237d58cba090aed8be8e411df6e5e4f8c6d3bd4b3bf72517de0e6977d2c#rd", "【财报分析】美光FY2027-Q1:营收636亿美元,毛利率87%", "财报分析", 9, "纯财报数据拆解美光单季营收/EPS/毛利率,逐层拆DRAM与NAND量价及SCA长约,明确声明不构成投资建议", "company-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyMTAzNzc2OQ==&mid=2247522802&idx=1&sn=454c389f5d09d5fcd8feb91631a73244&chksm=f8c9c172ecac815cf3272dbdb47fd5906fad988a8c4aa7be465448a1f4b8c399c8b7aeae5f0b#rd", "70亿!国产功率半导体龙头扩产再加码", "半导体器件应用网", 9, "以追加16.84亿投资切入,拆解时代电气IGBT/SiC产能布局、43亿增资扩股与增收不增利的折旧难题", "company-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTA0MDQ5NQ==&mid=2247607970&idx=4&sn=593a54edd6294c37957bec0d1adfc2b0&chksm=f2a7de9be568663e9913515b72382c12ec56f9712f8828a56a0d8a8ab31cb083fa626d21c2e2#rd", "H1利润暴涨400%,进入涨价长周期?15家功率半导体厂商财报分析", "电子发烧友网", 9, "横向对比15家厂商营收净利毛利率,梳理AI数据中心/新能源车/光储三大需求主线与涨价落地节奏", "company-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyMTAzNzc2OQ==&mid=2247522594&idx=1&sn=4d394ff06ecf6957ee25e548bd696cff&chksm=f87646533dbc6c27cfaa3faeec7a14585565285e8cd52b80394ef5e1f85aef2ad6c5d56e1a36#rd", "12家模拟芯片上市企业三季报拆解:三家赚走七成利润!", "半导体器件应用网", 9, "12家模拟芯片企业营收净利毛利率横向对比,揭示利润向头部集中与增长主线切换,明示不构成投资建议", "company-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyODM4NTY1MQ==&mid=2247491500&idx=1&sn=d7f7a9f7a081e6e1d523664412ee60f1&chksm=fb6a7eae966f68faa5e2ebfd96910c1250fc10fd158056d42dff34f8ebb3bd21363d546bc205#rd", "净利暴涨400%!3Peak思瑞浦三季报深度拆解:国产模拟芯片迎来质量型增长拐点", "芯智讯", 9, "五维度拆解思瑞浦经营拐点,信号链业务结构、研发杠杆与毛利修复,并辩证看待增长可持续性", "company-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMTczOTExNA==&mid=2247507382&idx=1&sn=3d415692763557628f2eb5e1b841d09c&chksm=97add098bc017779d39f2adfb77a87ac8798388227d8ecf0e94411f84ab8d1af71c60a9b9dd7#rd", "判断一家模拟芯片公司值不值钱:从生意特征倒推五个指标", "原灵", 9, "从料号多、客户碎、Fabless等生意特征倒推毛利率/迭代率/客户结构/现金流/研发强度,科普化公司研究框架", "company-r4-6"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3Njc2MDIwNg==&mid=2247516531&idx=1&sn=964518ae331368d4678d3ba0f22fccd9&chksm=ce3373a34dcac5f9b4d67a62b13ef8572926ec7ed935ab4f6f44d33ecc4bbacaa2179cb4ca49#rd", "万言解析从模拟芯到物理AI,纳芯微的底层筑基之路", "芯智讯", 8, "以经营数据、汽车/泛能源/智能终端三大赛道与并购整合为主线,拆解纳芯微周期穿越与技术布局", "company-r4-7"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQ0NzYyMQ==&mid=2247484673&idx=1&sn=4f6900da81f90b45ced1f404b0c75a89&chksm=f2d9f2bca7dec5a864e45f06a9ce9a9f58f61d2d6bd806576a618837c6e18b597617ab2d7f1d#rd", "澜起科技:三家瓜分93%市场,拆解优势与反垄断风险", "价值研习社", 8, "以护城河模型拆解澜起三寡头格局、技术壁垒与客户集中短板,声明不构成投资建议", "company-r4-8"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
