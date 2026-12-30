# -*- coding: utf-8 -*-
"""半导体材料 R4（前缀 sc-r4-2）：6 篇科普/应用层候选入池"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T

FOLDER = "material"
# 元组: (url, title, auth, score, note, rnd)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDA0NjQ0Mw==&mid=2247485242&idx=1&sn=a50096d05d9d6904e8962eb130813101&chksm=f4d08878bfa51685bc4bbcdeb304a39df0c9c42c8789593cbca19247fe534ba8e1c367a5e50f#rd", "CMP抛光材料国产化破局:抛光液与抛光垫的技术壁垒、专利突围与下游导入", "半导体材料研究", 9, "CMP耗材品类科普：抛光液粒子占成本70%/抛光垫聚氨酯配方难点；2025全球约35.4亿美元、中国占比39%；前五厂商68%份额，大陆企业市占首破15%；研磨粒子与预聚体仍依赖日美，认证1-2年", "material-r4-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjY1NjQ4NA==&mid=2652804225&idx=1&sn=e991d8ab5e1993090b6df2fc790f382e&chksm=bc1092dbcc3b7d49c00e81be65f26fe297987c4d0e6a03877cbf6f0c9804e0f06d1502da8f5d#rd", "半导体高纯电子气体:晶圆制造的“空气”,国产替代进入攻坚深水区", "半导体材料深度", 9, "按掺杂气/刻蚀气/沉积气/吹扫气分类讲透电子特气作用，纯度5N-7N；单品量小但品类上百种、供气稳定性重于价格；华特/南大光电/金宏/凯美特等分路线突破，先进制程高端品种仍在验证", "material-r4-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzQxMDgzMg==&mid=2247485971&idx=1&sn=a9082d60ec39acc82d95c783ede02c6b&chksm=f2067b717cf1b01715801ef7667565c2f090d9f6de18080e131a2eac9a2ffb5522f703e48644#rd", "碳化硅VS氮化镓:第三代半导体的“绝代双骄”,到底谁更强?", "第三代半导体观察", 8, "从应用边界切入对比SiC高压大功率与GaN高频小体积：400V/800V分界、热导率SiC近GaN四倍；SiC主战场800V新能源车与AI供电，GaN快充渗透近48%并切入英伟达供应链；含价格战与国产衬底8英寸良率突破", "material-r4-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDA0NjQ0Mw==&mid=2247485708&idx=2&sn=30111ef363af889b8a0cc2a5677501e0&chksm=f4c26fad331aa0d789fa4035173e9d25cc737ed79464b5731e1a0b0616f681ca7505fc9c39c5#rd", "超高纯金属溅射靶材行业深度:产业链壁垒与国产替代进程", "材想社", 9, "靶材PVD源材料品类科普：2025全球约277亿元、半导体用105亿元；提纯5N→7N、熔炼致密度>98%、300mm绑定±10μm三道工序三重壁垒；JX/霍尼韦尔/东曹前四约80%，江丰电子全球10.3%，先进封装更易先放量", "material-r4-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyOTYxNDg2NQ==&mid=2247489410&idx=1&sn=121a6f399744e908802b5588ccdc6681&chksm=c3ad6a78d83d0be126adc57b13c2920b4d233c527a4d3db9e2b604df412a2a845c671795a1da#rd", "芯片的“粮食”战争:一文读懂半导体材料产业链", "材料纵横", 9, "全景式材料产业链科普：2025全球732亿美元、中国大陆156亿美元增12.5%全球第二；日本19类中14种第一、综合国产化率约30%；硅片占晶圆材料37%；三梯队分化+国产化率≠可用率的认证良率两座大山", "material-r4-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDA0NjQ0Mw==&mid=2247485313&idx=1&sn=f41d3e4a97e7c6e2aca9cb635d977a43&chksm=f47daae15c900b37e1b76fc7665423ff2475665d4c583c4ed0afa4f3c02db310021236088320#rd", "湿电子化学品:半导体景气上行国产替代加速,行业步入量价齐升快车道", "材想社", 8, "湿化学品通用型/功能型分类与全流程用途科普：2024全球约101亿美元、集成电路占70%；刻蚀次数65nm20次→5nm160次驱动用量；欧美日主导高端、大陆约14%份额，国产G4-G5级从边缘替代走向核心主供", "material-r4-6"),
]

T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
