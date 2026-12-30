import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzYzMTk2MTg3NQ==&mid=2247485175&idx=2&sn=46d73c092f7b5d9820f80eaa3cf7be59",
     "AI落地案例拆解：断线率降3.3%、年省1148万——晶科能源的AI断线管理", "46d73c092f7b5d9820f80eaa3cf7be59",
     "CASE", "43", 1, 2, 2, 2, 2, 9, "approved", "2026-11-30", "光伏制造断线管理Agent全流程（AI感知→智能分析→辅助决策→执行闭环）；断线率降3.3%部分车间7.3%、年省1148万、预警提前4-8小时、统计年省730小时；五个可复制动作（先打通数据/主动预警/自然语言入口/人审闭环/经验沉淀资产）；设备密集型AI高ROI场景样本"),
    ("http://mp.weixin.qq.com/s?__biz=MzYzNDQ0NDgyOQ==&mid=2247488186&idx=1&sn=e7341af8c4d137d1539cf64de6c24a49",
     "企业智能体到底落地了吗：三大场景真实案例复盘（客服/研发/数据分析+A股分析）", "e7341af8c4d137d1539cf64de6c24a49",
     "CASE", "43", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "按已确认部署/仅演示/信息不足三档严格分级；客服（Klarna年省3900万美元后回撤、京东京小智转人工-28%、平安解决率38%→92%）、研发（高盛Devin 3-4倍、微软×埃森哲RCT任务量+26%、AWS成本-15.9%）、数据分析（Spotify Vedder仅12.5%自动SQL获专家认可、零售NLQ幻觉率45%→5%）；落地四条件五限制；A股标的分层"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5MTA0ODU3OQ==&mid=2247483704&idx=1&sn=e1271d257860431d7855f25a2234c515",
     "HR AI落地实践经验复盘：数字员工+业务流程嵌入双路径", "e1271d257860431d7855f25a2234c515",
     "CASE", "43", 1, 2, 2, 2, 2, 9, "approved", "2026-11-30", "HR领域AI实践系统复盘：定标准（全AI区/AI+人区/低价值区/谨慎使用区四分类）>拆业务>拍优先级；政策问询（知识库+提示词+权限管控+兜底机制）、数据查询（ChatBI+口径管理）、流程办理、绩效评语AI生成与风险监测（褒义词+等级矛盾检测规则）、材料审核；SSC角色转变与运营迭代闭环；HR视角落地全链路"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzODk2NzYwNw==&mid=2247486833&idx=1&sn=eceb377e690860ac64b5709a58f3cdcd",
     "《中国人工智能系列白皮书·大模型技术》核心提炼：技术、产业、风险与未来", "eceb377e690860ac64b5709a58f3cdcd",
     "OTHER", "43", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "121页权威白皮书提炼：Transformer三大架构、预训练/LoRA/ICL/CoT、RLHF三步流程、多模态四技术方向、产业生态全景（闭源/开源/框架/数据集）、训练推理优化五大压缩手段、安全风险与治理、四大痛点、国内开源崛起；体系完整的大模型知识框架"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4ODQwNTIxMw==&mid=2247594011&idx=4&sn=efe80aa009e38a398d703ba72b4d8be7",
     "艺恩《全球大模型数据市场白皮书(2026)》深度解读：算力见顶数据称王", "efe80aa009e38a398d703ba72b4d8be7",
     "OTHER", "43", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "数据墙：公开语料300万亿token、2028年训练数据与存量持平；市场口径狭义28-32亿vs广义100-160亿美元；标注单价差数百倍（偏好标注0.1-0.5美元/专家标注200-500美元每小时）；Scale AI估值290亿、Anthropic 15亿和解、欧盟GPAI义务；中美双核格局（美国专家数据溢价vs中国数据要素战略）；六大趋势"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, row in enumerate(rows):
    data.append([str(start + i)] + list(row))

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
