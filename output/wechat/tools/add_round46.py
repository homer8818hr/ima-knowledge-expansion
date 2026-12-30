import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzkyNzQzODMwNg==&mid=2247488839&idx=1&sn=997fac41d868226620647e2c46014195",
     "运营商数据安全智能体落地实践：5大智能体如何重塑安全运营（鲸象案例集）", "997fac41d868226620647e2c46014195",
     "CASE", "46", 1, 2, 2, 2, 2, 9, "approved", "2026-12-01", "五大智能体（分类分级/风险研判/风险溯源/智能报表/智能问答）逐一拆解含输入输出判断链路；量化：盘点3-6月→实时、覆盖率60%→95%、人力释放80%、研判2-4h→分钟级、溯源2-5天→10-30分钟。尾部厂商联系方式但主体案例扎实"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5NzAyNDUwOQ==&mid=2649297832&idx=1&sn=004f688e1139ff17f73da04bfba2511f",
     "大模型时代案例启示录：TOP100峰会智能体应用与组织演进（含DRIVE五法则）", "004f688e1139ff17f73da04bfba2511f",
     "CASE", "46", 2, 2, 2, 2, 2, 10, "approved", "2026-12-01", "msup刘付强DRIVE五法则（AI战略委员会/先人机分工再定编制/持续创新机制/创业领导力/效能流动）；腾讯云50%新建数据库由Agent创建日均2万+实例80倍增速；蚂蚁知识主体论+HOP3语言；美的中立云Agent+Infra；千问主动 Agent银泰一汽丰田早会20min→1min"),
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
