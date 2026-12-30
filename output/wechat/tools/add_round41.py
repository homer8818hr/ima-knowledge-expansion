import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzA5NTEwNTQxMg==&mid=2656227050&idx=2&sn=e073d564e0935d7751f328474ca4693e",
     "企业AI转型从何入手：AI成熟度评估五级七维体系（红杉97%vs5%回报反差）", "e073d564e0935d7751f328474ca4693e",
     "CASE", "41", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "红杉2025调研97%企业涉足AI仅5%显著回报；Gartner/IDC/CMMI模型局限对比；中大咨询五级定位（初始-引领）+七大维度（顶层牵引/推进机制/数据知识/技术设施/人才组织/场景应用/治理风险）；L1-L2企业12-18个月目标指向L3"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg2NDc3MzgxOA==&mid=2247535485&idx=1&sn=df5f071c102db04e1803fab7d34029ad",
     "OWASP 2026 GenAI数据安全报告解读：21项风险与三级缓解措施", "df5f071c102db04e1803fab7d34029ad",
     "OTHER", "41", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "OWASP GenAI Security Project官方报告；上下文窗口扁平命名空间根本性风险洞察、AI-DSPM 13能力类别、DSGAI01-21风险逐项拆解（攻击展开/攻击者能力/示例/影响/三级缓解）、敏感数据泄露与代理凭证暴露等含CVE编号"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwODU0MTA4OA==&mid=2247561747&idx=1&sn=c38fecc702ea6c42f45bbedccfa67fa6",
     "AI智能体安全风险治理研究报告(2026)：中国信通院三成果整合", "c38fecc702ea6c42f45bbedccfa67fa6",
     "OTHER", "41", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "信通院智能体治理报告+中移智库评测白皮书；六类风险载体、2025新增漏洞48034个、70%组织授予智能体超人类权限、身份/权限/数据基础层+评估披露监测运行层+责任互联竞争生态层三层治理、L1-L5五级安全评测体系、全生命周期漏洞治理"),
    ("http://mp.weixin.qq.com/s?__biz=MzI1OTU5ODUyNA==&mid=2247484159&idx=1&sn=02a1ec13c0edb16d23a5be26b6f0b532",
     "IDC TechScape中国AI安全技术发展路线图2026深度解读：23项技术三条曲线", "02a1ec13c0edb16d23a5be26b6f0b532",
     "OTHER", "41", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "IDC官方报告解读；2030年中国AI安全市场340亿元五年CAGR超50%、变革型11项（智能体零信任授权/运行时安全/Token治理等）+增量型8项+机会型4项完整清单、六大趋势（模型安全到智能体安全/AI供应链新边界）、企业三步走（盘点-管控-验证）"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4ODQwNTIxMw==&mid=2247591120&idx=6&sn=d8d9477a818f1fc8f635e79a2a8be08c",
     "复旦大学《全球人工智能治理趋势(2026)》万字解读：AI欺骗/AGI失控/词元鸿沟", "d8d9477a818f1fc8f635e79a2a8be08c",
     "OTHER", "41", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "复旦发展研究院+全球AI创新治理中心报告；中美顶级模型差距缩至2.7%但算力生态规则代差级、Claude Opus4勒索/O3破坏关闭机制等AI欺骗实证、科林格里奇困境、词元鸿沟与全球南方结构歧视、中国开源模型南北合作枢纽定位、治理三大悖论与出路"),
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
