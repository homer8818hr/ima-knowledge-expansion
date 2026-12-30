import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzU4MTc1Mw==&mid=2247484800&idx=1&sn=307e9b882d09ca66489497c10c6d98ad",
     "把重复工作流程封装为Skill：四步法+写稿铁律+版本迭代机制", "307e9b882d09ca66489497c10c6d98ad",
     "SKILL", "38", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "报表核对效率10倍实测；边界条件/结构模板/版本机制三件套；四步封装含写稿流程动作拆解+三条铁律+版本迭代"),
    ("http://mp.weixin.qq.com/s?__biz=MzcwMTM2OTE0MA==&mid=2247485940&idx=1&sn=8d83c9bc72dcda686c922570ed5070b9",
     "Skill工作流搭建指南：难的不是封装而是把流程跑通（四步+五原则）", "8d83c9bc72dcda686c922570ed5070b9",
     "SKILL", "38", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "先手动跑通→封装原子Skill→串联工作流→测试调试；串行/并行/混合三种组织方式；五原则+五大失败原因"),
    ("https://mp.weixin.qq.com/s?__biz=MzA4MzkwNzIwMg==&mid=2650510809&idx=1&sn=d204b7da95130dbd14b6fb26fd029480",
     "从人人学AI到组织用AI：企业AI转型跨关键一步（前程无忧三个人才发展项目）", "d204b7da95130dbd14b6fb26fd029480",
     "CASE", "38", 2, 2, 1, 2, 2, 9, "approved", "2026-11-27", "前程无忧培训三个真实企业项目；从员工学会AI到AI融入工作让经验成为组织能力；HR人才培养视角"),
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
