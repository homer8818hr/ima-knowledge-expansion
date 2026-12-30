# -*- coding: utf-8 -*-
"""第57轮：算力成本与端侧蒸馏深挖（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzYyNTkzOTIwOQ==&mid=2247492102&idx=5&sn=cf3f04876510a8eb9278071f2c10edbd",
     "国产AI算力芯片全产业解析:生态突围、超节点演进、产业链拆解",
     "双轨路线（通用生态vs专用加速）+超节点集群突围（64卡到千卡）+三阶段演进+上中下游价值重构+CSP云厂商买单拐点，产业图谱完整", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650768650&idx=1&sn=65db380197ba2179b79350095bae9961",
     "拆解英伟达B300 Blackwell GPU:从成本结构看AI算力产业链",
     "九大模块BOM拆解（HBM占35%超过GPU芯片22%）+CoWoS/液冷/高速互联三大增量赛道+四梯队产业链映射，成本结构视角独特", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzI5MDE4ODYwOA==&mid=2247483860&idx=1&sn=39ebc5db5b0b7d1bed732ab7a67cb603",
     "国产GPU算力国产化深度解读:机遇、卡点与突围路径",
     "渗透率41.25%数据验证+三大堵点（制程/生态代差/设备受限）+三条差异化突围（MoE算法/集群化/先进封装）+可用好用出海三步走", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzA3MDcwNDY1Mg==&mid=2247484415&idx=1&sn=9fbc3594d311c0553aa83622e720cca0",
     "491M本地大模型端侧部署实战:纯CPU跑出36 token/s",
     "旧安卓手机llama.cpp实战：选型Qwen2.5-0.5B/NDK编译优化0.8到36token/s/OpenAI协议微服务/KV Cache泄漏修复，含源码实操性极强", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzI5MTYzMzA5Nw==&mid=2247490101&idx=2&sn=d623a4827a05456cbd106d15f6014d85",
     "端侧AI模型深度解读:AI如何住进你的手机汽车与手表",
     "北师大ACM综述(arXiv:2503.06027)解读：五大应用场景/五大技术挑战/数据-模型-系统三部曲/模型优化八大金刚/同模型不同手机速度差3倍实测", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzY5MTMwMjQ2Mg==&mid=2247483952&idx=1&sn=d0ab4f3591d4b65d00464ce01155db46",
     "AI深度解析(25)端侧大模型:让AI跑进你的手机",
     "延迟隐私成本可靠性四重推力+蒸馏量化剪枝三大技术拐点+混合架构动态卸载范式+端云芯协同产业重构，体系完整", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "57"
T.save_pool(POOL, rows)
print("round57 added:", len(ROWS))
