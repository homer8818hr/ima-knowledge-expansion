# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "analysis"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODQyMzcyNw==&mid=2247484026&idx=1&sn=b5824624fa041c38890ee5908981d28a&chksm=f556f871a3d09ef652365c156efc545913b105ac3a668a78ec9882dd989cf99eb7d4bef83979#rd", "半导体产业·产品:周期之王 存储,跌宕起伏的这一年", "芯事", 10, "用三个开关、2-3年时间常数与看行情四问讲透存储周期,附AI吸走产能与国产三档位置,科普化产业分析", "analysis-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NjkzMjAzOA==&mid=2247484784&idx=1&sn=1bd337c3813f9e957d2815250798ad61&chksm=91cf430ab4d7086f2c232ef90d68fea8e1b6c3e99bfb6d42e50b49e066595be89fa72c4b29c2#rd", "全球AI芯片与半导体格局2026:从算力争霸到能源天花板", "半导体产业观察", 10, "区分算力份额与收入份额两种口径,横评NVIDIA/TPU/AMD/昇腾并拆解HBM三足鼎立与代工封装瓶颈", "analysis-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4NTM5NTYzOA==&mid=2659183547&idx=1&sn=29fd7c798e6f5026629fd20189a16e09&chksm=85260f5858806b98c399fd32da62f3e636edd0312de9e575084fc8ab4563e6618aa2e34b5e1f#rd", "存储芯片,暴跌将至?", "中国战略新兴产业", 9, "以Omdia供需预测串联AI资本开支、三强格局与国产替代窗口,多机构数据交叉的产业周期研判", "analysis-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMTQwMDk0NA==&mid=2247490725&idx=1&sn=0dce435ba7bab189862e96639bdd5b17&chksm=c3805617b2a6257a43b43c31ba1e0a00683b7d8e44e40d6ad14aa458d3a7aff1c763d40e104a#rd", "SEMICON Taiwan 2026深度解读:全球半导体产业趋势、格局与投资机会", "半导体产业研究", 9, "以展会为线索梳理先进封装/HBM/CPO/设备材料与代工格局,数据密集且声明不构成投资建议", "analysis-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzMzk1NTA2MQ==&mid=2247610708&idx=1&sn=739aa9bfb5dcfdda799e59f0f7fcf559&chksm=fb7a521c0c400ccc8ed553cc0dd20ca4b4ba5fc868266655dcff3fd819f5425df3251f020bf4#rd", "半导体设备产业链全景图谱(2026)", "产业图谱", 9, "从零部件、整机到产线分层梳理设备产业链与国产化率,按环节列示验证周期与企业分布,科普化产业链解读", "analysis-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4OTExODQyMQ==&mid=2666203611&idx=1&sn=3f96988df12c0be9f56d73d85fe9a401&chksm=8a9bf399e0102e8a202dcf186415dc165d60163f80de5de3d71ad0955ace816f26a7c45e3c2e#rd", "毕马威发布《2026年全球半导体行业展望》:半导体行业超级周期已经开启?", "毕马威", 9, "基于151位半导体高管调查,分析AI成首要收入引擎、内存与能源瓶颈及供应链重构,数据支撑的产业展望", "analysis-r4-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MTg3MjY3MQ==&mid=2247530388&idx=3&sn=277f50c87a1c078a72c06bcb2f5bd6d7&chksm=fc038cd9d79b35d0eb534481ddadc6797f072def3ee602f6ea7de274d4b6fadc5a42d1958574#rd", "功率半导体2027年行业展望:供给刚性、需求分层,行业高景气运行", "联合资信", 9, "从供给、需求、产业链议价与竞争格局四维展望2027,含产能利用率与区域集群数据,结构性错配判断有据", "analysis-r4-7"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
