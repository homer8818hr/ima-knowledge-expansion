# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjUyODc5MA==&mid=2247483965&idx=1&sn=75dc19ddcc3595926cee006ba01bc024&chksm=f5258cc6fe5938706147bc36f9b36da017cecf2d0b5332e0328ced9063f37ffaa2ceea73d688#rd", "DeepSeek 发布 V4.1-Flash-1214:英伟达与昇腾首次联合训练主力模型", "OTHER", 9, "12月最新旗舰迭代深度技术解读：英伟达+昇腾联合训练、五项基准大幅提升、CUA电脑操作、并行工具调用，来源标注完整，无营销尾巴", "ai-r97-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTQwNjc5OA==&mid=2247486056&idx=1&sn=4eaf15f0aad571120cc35a2a8e7b3384&chksm=97982caee8e6934fbeaa203de88aafc6d2d21334343e22acb0f54909cb3d95faf272a8ca00df#rd", "ERNIE 5.0 技术解读:万亿参数超稀疏 MoE 框架下的原生全模态统一建模", "OTHER", 9, "文心5.0技术报告系统解读：超稀疏MoE+统一token空间+弹性训练+多模态RL，含技术局限中立评估，深度高、无导流", "ai-r97-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NzAxNTA0MQ==&mid=2247576377&idx=1&sn=14b45416d208b5ed92ba6c4a35b9f90b&chksm=911a030714d9fb08eded85ed67ace8fb0e00f5cd9e4e1bcd96fdfd5fe0a96ef950683e6d55b6#rd", "2026年5月中文大模型基准测评结果发布!DeepSeek、Qwen3.7、豆包竞争激烈!", "OTHER", 8, "SuperCLUE官方权威第三方基准测评：21款国内外模型六大任务实测数据+参数效率/性价比/推理效能分析，数据详实", "ai-r97-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk4ODA4NTI2MQ==&mid=2247486178&idx=1&sn=6a643fff47a2c5acf09105996d9d3c27&chksm=c4636d1b4aed021d00d35432009bff0dd0acdf6e63e0b28c53afb328a429179f6fc35c0adb87#rd", "国产大模型三巨头深度横评:Kimi vs 豆包 vs 通义,2026 年 4 月最新选型指南", "OTHER", 8, "8维度实测+5个真实任务+选型决策矩阵的深度横评，应用层选型落地价值高，主体扎实、无资源包导流", "ai-r97-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4MzkzOTIxNA==&mid=2247485913&idx=1&sn=80d4b3802e9e351f7522adc1111d9616&chksm=fc923f7ca78eb4cde21e7165965046d89f1ae7885ca334b7383795f6837e3074a9d9c554d430#rd", "2026中国主流AI大模型玩家深度分析", "OTHER", 8, "八大主流玩家全维度行业深度分析（团队基因/技术路线/商业化/优劣势），四大阵营格局梳理清晰，内容型无营销尾巴", "ai-r97-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3MDgyMjMwMA==&mid=2649985009&idx=1&sn=9bd51f8c851b0893490995aed29ef0e5&chksm=86ab2e0655e9d95b4245734349311c187b21e62bc98ea97a8a721192adf6d99740d8d6dd4d88#rd", "刚刚,智谱发布了 GLM-5。2026年智能体编程 Agentic Coding 的8大趋势", "THINK", 8, "基于Anthropic报告的Agentic Coding 8大趋势深度解读，含Rakuten/Fountain/TELUS等多企业落地案例，偏AI编程范式思维转变", "ai-r97-3"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
