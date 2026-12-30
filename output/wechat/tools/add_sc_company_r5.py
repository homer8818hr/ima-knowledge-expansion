# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "company"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzk0ODE5ODE1Nw==&mid=2247486261&idx=1&sn=154fa99c9815a66a61932ff3c054d646&chksm=c2544ae8adc08f1d2679a67874c4562daf72348ddce7bf0c9cdbacb9c89093da7c1b8b50a594#rd", "国产存储五家Fabless企业深度解析:兆易创新、德明利、江波龙、佰维存储、宏芯宇", "半导体产业观察", 9, "把五家存储公司放进产业链坐标系定位,区分颗粒设计/主控固件/模组封测差异,声明确不构成投资建议", "company-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTM1NDM0MA==&mid=2247484267&idx=1&sn=f81a1ea0248bd209e88d58d513a1808f&chksm=f5ba5cfa0bd7b7171e3d2f42778982a03104c5e9cfdb0f358ccb8286ad5fefc53e7d0a220d8d#rd", "深度拆解江波龙:从华强北柜台到全球第二大,这家中国存储公司凭什么吃下AI红利?", "价值投资研析", 9, "以营收利润毛利率数据拆解江波龙商业模式、护城河与SWOT竞争格局,末尾轻微导流但主体为经营分析", "company-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MjkwNzM3OA==&mid=2247493295&idx=3&sn=a0d8ef39b246ac90ed5f681fde6b4ec2&chksm=fc089356e02d1fbe598fe6ed4c05b0b9980b7860fd64ea0a8650e865750d608cedf9cf7067c9#rd", "2026年上半年中国分立器件行业上市公司企业排名分析 士兰微规模居前、扬杰科技净利登顶", "半导体器件应用网", 9, "18家分立器件A股公司营收净利净利率横向对比,揭示IDM/Fabless/光电梯队分化,纯经营数据榜", "company-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDU5OTI1NA==&mid=2247489750&idx=1&sn=02ae1ce24261e172030e3f45369de221&chksm=c59e8840dde40df3332e584ae77bb4a00fab738ab7a3fb26172d1e181de4c9d0ebf3f8530c2a#rd", "林科闯彻底退出三安光电:家族式治理的化合物半导体龙头何去何从", "价值研习社", 9, "从公司治理与经营双维拆解三安光电化合物半导体布局、LED基本盘与转型阵痛,声明不构成投资建议", "company-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NjM2OTI0NA==&mid=2247493803&idx=3&sn=b669794db110edfde22699ae29ab9a3f&chksm=c2d21b3c60726c633fd1a7b82dab72148169a49b6df092ce55afa2c5683da2f0109a1d1a6f45#rd", "长电科技三季报业绩向好,先进封装扩产加码", "另镜", 8, "拆解长电科技三季报营收结构、毛利率提升与先进封装定增扩产,客观提示资本开支与转化周期变量", "company-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODQzMDk0OA==&mid=2247484013&idx=1&sn=c6cc8a4f1704010e4435928f5b669985&chksm=f5f8889567f7a94938687d3ed3cba55e638b5cd3ad5cb05ba3f655d6274a8d4070bf3ff22502#rd", "存储芯片,10大核心公司拆解", "芯科技观察", 8, "兆易、江波龙、澜起、佰维等10家存储公司核心亮点速览与产业链科普,声明不构成建议", "company-r5-6"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyMTAwNTQyNQ==&mid=2247484165&idx=1&sn=6dc21741d854db979f7b6e2a934b6ba4&chksm=f8faeba365070ce130ca16937367e1f4caaddee2066eaabe3d063644b814c34439eab4ec5931#rd", "时代电气、扬杰科技、士兰微、华润微 功率半导体深度对比", "功率半导体研究", 8, "四家功率IDM从出身基因、产品、产能、客户与财务横向对比,经营技术科普为主,轻微配置提示扣分", "company-r5-7"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
