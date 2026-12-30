# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "analysis"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODQyODkzMg==&mid=2247483933&idx=1&sn=bcf97fbc4baa7e3e3c22b6f631a74dba&chksm=c424bcae2db83e4c6e3c65d2ce574aa95dba69dc6c3fb0fb3e88dd7dc05f9296cb545b20e48a#rd", "原创：2000-2026年全球半导体市场分析：销售规模、区域、增长、细分产品情况", "枫下之约WYJ", 9, "基于WSTS权威数据手工整理25年全球半导体销售规模、区域分布与细分产品占比结构，数据视角独特", "analysis-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NTI3NjU1NA==&mid=2650563900&idx=3&sn=3dfbffcab68211476c227b29ad1f8f09&chksm=f06f8175f7900150fb3105eaf1dc8f748559b22c48dc4fccbc9e02494136cc272bcd731f2fdd#rd", "2026年中国半导体材料行业发展现状及趋势(附产业链、下游分析、市场规模及区域分布)｢图｣", "华经情报网", 8, "半导体材料细分赛道全景：硅片/特气/掩膜价值量分布、全球区域占比与国产化进展", "analysis-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MzU3ODM3Ng==&mid=2247517320&idx=1&sn=15eac3de995cf4c4f7e7bd330b676151&chksm=fdae15ba44fe1a570271f261cb6ee7055963f5fba35c7e541240aae0078aa328f92de0e6dab5#rd", "2026-2032年半导体存储器产业细分市场前景调研及趋势洞察报告", "普华有策", 8, "存储器细分市场全景：DRAM/NAND规模与周期、国产替代与AI/车载下游需求结构", "analysis-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NTI3NjU1NA==&mid=2650564618&idx=1&sn=df0ec829e1688413074076eb752478f8&chksm=f0e98f501483f1bfaf18a8fcc16543295d9c7b09e4ae052ec9af93fccd89e647f2f3b5939078#rd", "2026年中国模拟芯片行业发展现状及趋势分析,新兴应用驱动市场持续扩容,产能结构优化与国产替代加速｢图｣", "华经情报网", 8, "模拟芯片产业链与竞争格局梳理，8英寸产能收缩背景下的供给紧张与国产替代加速分析", "analysis-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2NDgwNzg4MQ==&mid=2247489960&idx=1&sn=76ebba0f63cee809b45517db71646017&chksm=ebe46077d3ff39c0711cc16b087c3691ccaa485d09a275e30093e184478dc3b590ee51c45c45#rd", "模拟芯片行业分析——国产替代的黄金赛道", "花学仁", 8, "模拟芯片国产替代阶梯式渗透格局（消费/通信/工控/车规）+美国芯片反倾销调查政策影响，产业视角为主", "analysis-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NDE5MzU2Ng==&mid=2247499463&idx=2&sn=7cc21b2c08df7b7551bab9f148ea8ab5&chksm=cf58bc5fe4db2f0dbfdeddca21f7d3c1bb81bcf2c4c294554ee7d66bb7445af8040b163c0d44#rd", "HBM三巨头联手入股Anthropic：AI供应链权力的根本性重组", "星舰META", 9, "以三巨头联合入股Anthropic事件解析HBM供需格局、三强份额与供应链权力重组，视角新颖", "analysis-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5Mzk0NzE5NA==&mid=2455952262&idx=1&sn=06ddb582780508afba79c1896a53d9e2&chksm=869fa127ec3bac511dc2e483b08cd07f5738c8de263edf2c6c0528490fe2856447a709141aae#rd", "盖世汽车顾晓颖:车规级芯片产业协同发展-从多元供给迈向全链条规模应用", "盖世汽车", 8, "车规芯片产业演讲实录：MCU/智驾SoC/座舱SoC/存储细分格局与国产化难度排序，装机数据独家", "analysis-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxMTIyNTQ4MQ==&mid=2650273079&idx=3&sn=55840dc8061b4211dc0d1f50d5b5aaee&chksm=8e5c47c3667bd7e41c396b2010a3f01fca924f4688b2c42670a0a47f2330ba8233b912a1d02a#rd", "2026年中国车规级芯片测试行业发展现状、竞争格局及趋势研判:下游车规芯片需求带动芯片测试业务扩容,市场规模将达93.1亿元[图]", "智研咨询", 8, "车规芯片测试细分赛道全景：AEC-Q/ISO26262认证体系、市场规模与第三方测试竞争格局", "analysis-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4NTA5ODgzMA==&mid=2651383778&idx=1&sn=c640d2253f0a12623c8d442c271174e9&chksm=f1dc3b05f83c0e1ebf320b113b1cf123c9e057d27e3b0eebade8784f48980a6440cf39258b0d#rd", "2025年中国汽车芯片行业市场前景预测研究报告", "中商产业研究院", 8, "汽车芯片五大品类（MCU/SoC/功率/传感器/模拟）市场规模与国产替代进展，附重点企业与政策梳理", "analysis-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MTMzMDgwNQ==&mid=2649077107&idx=6&sn=581ab3df2f8cd0678fc4445df430c58d&chksm=86c028c1772b5b821743be8879059689f98874ac01e331b5e1f08379cb42f0bfc80b9e045926#rd", "全球半导体设备行业排名分析:从\"跟跑\"到\"并跑\",5家中国企业跻身全球Top30,国产半导体设备迎历史性拐点", "中研普华产业研究院", 8, "全球设备商Top10格局与北方华创/中微等国产企业梯队排名，技术/客户/生态三重壁垒解析清晰", "analysis-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzE4Njg3NQ==&mid=2247484503&idx=1&sn=27cc87138bc89f1d4463574b71b5368a&chksm=f53a99772b0e930eaed7f8679f724de4346a364ad82663301f7201794d6d30690d2494fe714d#rd", "半导体量检测设备市场分析", "光聚芯港", 8, "量检测细分赛道：KLA垄断格局+国产前20梯队全景，前道国产化率仅4.2%的数据独家", "analysis-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
