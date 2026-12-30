# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "package"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzk1Nzk5OTMyMQ==&mid=2247483990&idx=1&sn=de45bcc53e0c3ed51e8f44a81f0fd9dd&chksm=c285c2049ca1514daddad1529c91ac449efbef140ad66c7f08ac724f6f6b8af566193ee7272a#rd", "ABF:先进封装材料的“597.9高地”和国产替代冲锋号(上)", "兴南创芯", 9, "ABF增层膜起源、味之素垄断格局与供需缺口科普，封装基板材料新角度", "package-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDQ2MTM3MQ==&mid=2247484334&idx=1&sn=1e051a201f9ef011f94b7beb6dd0a6a6&chksm=f272d6d541c340c665c60c47871cc3f96bac7be2371b90c18ab55a4293cbbb5e8f7815f2b173#rd", "集成电路(坎):封装测试 (四)Chiplet重构后摩尔时代的国产突围逻辑", "瑛华观复", 10, "Chiplet与先进封装的产业分工逻辑及国产突围路径，产业链视角深度分析", "package-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjI4ODg2Nw==&mid=2247483948&idx=1&sn=9a6d7e87ae2741cd3496d55cd7da3e6c&chksm=f2936357fd001c2c62fd2d37ac8781ac707cc930746f68fb3df9de64f5d09c9e8808a4c27ec9#rd", "Chiplet技术:国产芯片“弯道超车”的真正机会?", "砹锡电子", 8, "Chiplet原理科普与国产落地的三大挑战、三个突破口", "package-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTA1NTMzOQ==&mid=2247486560&idx=1&sn=3c3e50527270a1f4be7160532beb4524&chksm=c59e90a8694e9eb2f6e23298253a0cfbe910ad4ea366fc14c7526bd53953de9b34bc7e91fb38#rd", "AI芯片封装新挑战:GPU与HBM如何协同散热?", "要点热管理", 9, "封装级热串扰与GPU/HBM热耦合设计，封装散热新角度", "package-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMTMyMjE5Ng==&mid=2247485346&idx=1&sn=25bdcfc886525e622281ea09bc78a7d4&chksm=fe5beebab3bc707b38f647106a057d7e8162c2c10b2394a1e289e4426d152335251f987b182b#rd", "芯片封装中常见散热技术", "资深半导体人", 8, "封装散热技术全景科普：外露焊盘、TIM、铜盖板、微流道、DBC基板", "package-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQzODI2Nw==&mid=2247484313&idx=1&sn=e598cc55a93f2fdc82714d349b0cd65e&chksm=f59ba7b7551e50dd707b144e30c5619ed69c937fca2b95b9bfc61d6d7620a428bd39d24163ea#rd", "混合键合设备:HBM 冲击 20 层堆叠上限,先进封装设备国产替代的硬核突破口", "硬核数读", 9, "混合键合工艺壁垒与国产设备竞争格局拆解，与已收录HBM堆叠内容角度错开", "package-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTMzOTc2Mw==&mid=2247483867&idx=1&sn=0a7a039ff3b79941cb74bf5c0afc4a8c&chksm=f2351e8f38c65b59dd9bec49380739b4df4caf258f88a3fc15434a7a76999433b3a18a08f749#rd", "深度长文:先进封装关键步骤之一:混合键合(Hybrid Bonding)", "Zoy拆产业", 9, "混合键合工艺流程与W2W/D2W设备架构深度科普，工艺细节新角度", "package-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
