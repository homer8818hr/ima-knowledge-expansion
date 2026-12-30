# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "design"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkyNDY0Mjc3Mg==&mid=2247510228&idx=1&sn=377b9599d283d09d8a4393624c07f68b&chksm=c035e801304ded30f7f7007fed43cfff802ab184e2dfd5513f1c645b2085f0e5c034020fa750#rd",
     "芯知识科普:把连续世界翻译成0和1,模拟芯片与ADC到底难在哪?", "南京信息工程大学集成电路学院", 9,
     "模拟设计角度科普:数字/模拟两种世界观、采样率与分辨率的张力、ADC/DAC采样量化编码原理,噪声/寄生/制造三大难点,及国产模拟自给率约16%与成都华微超高速ADC进展。高校署名,无代码无导流", "design-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2ODU5NzMzNw==&mid=2247588947&idx=2&sn=14686e4fa2e032e293478bcbbcdc6a87&chksm=fd774f54150bc2ea200ddd30eec3173d22885cb6a9c21c18770f3b1527fde9e7db5f37c588b4#rd",
     "芯人必读 | 芯片设计的“积木”:一文读懂半导体IP", "芯师爷", 9,
     "IP核产业科普:盖房标准件类比讲软核/固核/硬核分类、处理器/接口/物理/其他数字四类占比、License+Royalty商业模式、Arm与Synopsys/Cadence三强70%格局、芯原股份、RISC-V开放路径与UCIe Chiplet趋势。文末广告投放导流,主体扎实扣分保留", "design-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTc4OTU1Nw==&mid=2247484744&idx=1&sn=b19a7f1c2d55ed515f6fc0d5e549c2a6&chksm=f19ce574c94c57efd30d208574f606e16c7709c68830fb40c416445b125c1c8938ab97d3b010#rd",
     "半导体科普一 10讲(三):IP授权是什么?Arm、芯原股份,以及芯片从模块开始的生意", "半导体科普系列", 8,
     "IP授权科普:从模块复用讲处理器/接口/多媒体/SerDes分类、Arm授权+版税模式与2026财年约49亿美元、芯原股份SiPaaS、授权收入与版税收入的节奏差、IP与Chiplet协同关系。系列科普,无代码无导流", "design-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDIyMjEzMw==&mid=2460954665&idx=1&sn=1e60a7a4c0979df4f30b7c755bbcd119&chksm=b07c3356b7e0537d096f63e8c75b84e9577622c1bc5ef6acdb461a4629d1be5ea981b8c6e0d7#rd",
     "[科普]想换手机电脑?定要看懂芯片——CPU、GPU、NPU是怎么分工的?", "个人科普号", 8,
     "架构设计科普:SoC异构计算视角讲CPU性能核/能效核分工、GPU图形合成与通用并行、NPU常开低精度AI、统一内存UMA及媒体引擎/ISP等专用模块协同,生活化类比通俗易读。文末加企微建群导流,主体扎实扣分保留", "design-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTUwMDMwMw==&mid=2247483726&idx=1&sn=70d0b6f05958581df7a5bf487bb83f7d&chksm=f26736116a5f7e3f75c1a2e97e32d8dd5d8f291df47aec08da12de3ba5d21df653970d4ca6a6#rd",
     "半导体产业链科普系列·第五期:芯片设计公司如何赚钱?", "半导体产业链科普", 8,
     "设计公司商业模式科普:Fabless/IP公司/设计服务/SiPaaS四类区分、五种收入模式(自研销售/IP授权版税/定制设计/软件方案/量产服务)、Design Win与量产之别、Arm与芯原案例。产业链科普,声明不构成投资建议", "design-r5-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
