# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "geopolitics"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA4NDMzNjMyNQ==&mid=2653280846&idx=1&sn=51622920e9c84160c9b508001b6588e2&chksm=8439b1e4b34e38f289e5a2fe57c8f26db4a0e6675071208a10022f4ea17223a661ef924b1472#rd", "美国芯片法案“中国护栏”条款对中国半导体行业及投资机构的影响及应对", "金杜研究院", 9, "逐项剖析护栏条款四大模糊点及其对产业链企业与投资机构的传导影响，法务视角深度解读", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxNjk2MTMwOA==&mid=2247506263&idx=7&sn=50098b8097129e08552e031c649fe279&chksm=f8e0030973eff3f8cb691bc7ea9b5ecbb336395d7e6d4a0bbba21549a4754396fdbc1d8f4c76#rd", "美国《2022年芯片与科学法案》对我国相关产业的影响与对策", "赣州科技", 9, "中科院院刊论文精编版，系统梳理法案四大条款、对产业与经济的量化影响及应对策略", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNjc4ODU4MA==&mid=2247486712&idx=1&sn=03f2d07c0aa7a055cd9cf7e6132ed79a&chksm=c32e68efd7ab566daa80c9dee5440e41da750962e3d65d09b314b272d0a641cd355d43d67324#rd", "正面硬刚！荷兰抵制美国对华光刻机禁令！", "半导体封测", 8, "MATCH法案核心管制内容与荷兰高层抵制动态，含维保管制风险与ASML经营数据分析", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxNzUxOTAwMA==&mid=2247486429&idx=5&sn=9a796fdb8e274432ea578957d72ac6df&chksm=96b94bc2921a3bb1c7ef48daad8a4a5393c1a59011dc8613634f34c1c00987ecce206118b822#rd", "最新政策 《荷兰时报》相关报道解读：美国限制ASML对华光刻机出口", "仙人论数", 8, "厘清EUV/DUV管制事实边界与常见误区，科普政策博弈逻辑及国产替代倒逼方向", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5MTY4NDkzOA==&mid=2247499806&idx=1&sn=fc2545039e055b7c44629f48af6e5e34&chksm=cef7bdcfd72fdd9b4c6c120c844fad60f94cb4d1d4fe2bde6e815411c7e0c2a9fc853cd28123#rd", "突发！韩国收紧对华AI芯片出口：涉及光刻/刻蚀/沉积设备（附原文）", "合规视点", 9, "韩国TPP≥6000新规逐项拆解并与美国3A090红线对照，梳理美日韩管制合流时间线", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5OTU0NTA0NA==&mid=2247483783&idx=3&sn=36ba5c624a3c846dd856509a8c8ab62d&chksm=c130d65bca688db46b15699cbc9af8b2e2b775e05946d238b4a780743789c3535b3737d5024b#rd", "9月1日韩国将AI芯片与半导体设备纳入出口管制，美荷日韩的协同管制对全球产业格局分析", "出口管制合规官", 9, "解析美荷日韩四国协同管制框架的形成逻辑，及其对AI芯片供应链与全球产业格局的影响", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNjY5Njg1MQ==&mid=2247484200&idx=2&sn=17602bf36b2054be2370ddc734860923&chksm=c397094160538752bd71951dd007c7842dfa578a8bd424d8be68dbf90ca1a09e10a8d04a64e5#rd", "如果两岸冲突，芯片行业怎么办", "芯调查", 9, "《芯片战争》作者米勒访谈，从能源、材料、航运剖析台积电与全球芯片供应链的脆弱性", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDQyOTk4Nw==&mid=2247485880&idx=1&sn=a8496d34abad3b8c674a889a797d21e1&chksm=f5deca01501e83d4ca5db67cb75b6aae5448235987fc9c2617dc1dac8ffca9916b8b62541691#rd", "麒麟篇：从台积电5nm绝唱到逻辑折叠，麒麟芯片的性能、功耗与能效突围之路", "科技浅观", 10, "六代麒麟制程、架构与能效全景技术长文，EUV/DUV差距、N+2/N+3与逻辑折叠数据翔实", "geopolitics-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzI1Njc1Mw==&mid=2649707494&idx=2&sn=201284f419833a7d66749e610b65634f&chksm=bfd1b883739fea4365fc27b4e5e529aa159698796ac24c20b406011b10d49a60e80f5dd10459#rd", "解密“何式定律”背后，徐直军首次披露华为芯片突围始末", "CCID赛迪", 9, "徐直军深度访谈披露莫邪项目始末与韬定律方法论缘起，六年突围路径一手叙述", "geopolitics-r3-1"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
