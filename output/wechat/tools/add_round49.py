import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzkzNDYxNTEzMA==&mid=2247505325&idx=1&sn=5b2d762492e836f8949460a23b483944",
     "万亿参数科学多模态大模型Intern-S1-Pro技术解析（上海AI实验室·奇点智能技术大会PPT）", "5b2d762492e836f8949460a23b483944",
     "OTHER", "49", 2, 2, 1, 2, 2, 9, "approved", "2026-12-01", "上海AI实验室陈恺：通专融合SAGE架构面向AGI4S；Intern-S1 241B/128专家，Intern-S1-Pro 1T参数/512专家/激活22B；动态Tokenizer压缩比2.64优于Qwen3/DeepSeek；傅里叶位置编码FoPE；5.5T语料科学占46%；XTuner 256卡H800 3010token/s；混合奖励MoR+CompassVerifier+POLAR。尾部微信号交流但主体技术密度高"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5MzI5NTU3MQ==&mid=2652589293&idx=2&sn=a5e4ed4b9cd894681f26f3784e12052f",
     "国产大模型集体进军AI4S：年内融资突破200亿，从会聊天转向做科研（澎湃新闻）", "a5e4ed4b9cd894681f26f3784e12052f",
     "OTHER", "49", 2, 2, 1, 2, 2, 9, "approved", "2026-12-01", "澎湃新闻范佳来：AI4S赛道前10月融资80笔超200亿；腾讯姚顺雨三次范式迁移判断；混元Hyra2.0开源HyInv/HyPLM-Flash；MiniMax密码分析数百至数万倍加速；上海AI实验室S2.1 Flash推理成本1/10；中科曙光6万卡集群；李国杰院士'预测稳定到可制造可应用鸿沟'；扩散语言模型dLLM路线"),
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
