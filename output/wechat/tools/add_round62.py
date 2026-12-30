# -*- coding: utf-8 -*-
"""第62轮：具身智能数据闭环与世界模型应用（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzI1ODEyOTAzMw==&mid=2247567330&idx=1&sn=c8ccd9292b3729588a2effd4c2bdc841",
     "破解具身数据瓶颈:造、治、用、通怎么做?《中国具身智能数据产业分析报告2026》解读",
     "量质异构三重卡点+造数据三线互补（真机锚定/仿真扩边/无本体铺量，光轮仿真边际成本1%）+四级标注粒度+训练场飞轮+数据交易标准，产业全景", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzcwMjUwNzU3Nw==&mid=2247483667&idx=1&sn=def3d221ba231e76fcf86490123a273c",
     "浅谈具身智能数据采集:内涵、四大方式与优化策略",
     "大脑数据与小脑数据划分+四大采集路线（遥操作/穿戴式/视频蒸馏/仿真合成）优劣对比+数据不可能三角（高质量大规模低成本）+混合数据体系策略", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzAxNTc4MTc1Ng==&mid=2649483341&idx=1&sn=baf30d8f446cfcc4b3de5e42b5413503",
     "具身智能(Embodied Intelligence)详解:学科知识体系全景",
     "百科级教学文：运动学动力学控制+SLAM/NeRF/3DGS+RL算法谱系（SAC/PPO/TD3）+Sim2Real域随机化+模仿学习（Diffusion Policy/ACT/Pi0）+VLA模型对照表，体系极完整", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzkzOTc1NDQxNg==&mid=2247484885&idx=1&sn=84ce2e03499621e32b516e38d7f424ab",
     "《2026中国具身智能数据采集与数据产业发展展望》深度解析",
     "亿欧智库：Sim2Real鸿沟89.4%→12%+数据缺口20倍+四层产业链（基础设施KPI带宽3GB/s）+四路线量化评级表+六标杆企业案例+八大趋势，数据即卡脖子工程", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzUyODY1NDE1NA==&mid=2247578017&idx=1&sn=086231f06df70520f39e3508c589b261",
     "从物理引擎到世界模型,自动驾驶仿真如何越来越真实",
     "智驾三阶段演进+英伟达OmniDreams闭环仿真+Waymo定制Genie3（文本生成龙卷风/大象场景）+传感器仿真物理建模+理想Unposed-to-3D+文远GENESIS+ASAM OpenX标准体系", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzI3OTM0NDMxMQ==&mid=2247507865&idx=2&sn=58ab28b193e90baffcf115e1411d5365",
     "世界模型(World Models)深度研究报告",
     "四阶段历史沿革（2018概念验证到2026产业化）+关键参数演进表（生成时长100x/参数55000x）+五大瓶颈成因分析+三路线对比+中国33家企业融资260亿格局", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "62"
T.save_pool(POOL, rows)
print("round62 added:", len(ROWS))
