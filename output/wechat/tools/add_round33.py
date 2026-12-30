import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzcwMDQ2MDk3OQ==&mid=2247483818&idx=1&sn=5f900813cc4a004c169fa68a9351d9d9",
     "AI时代产品经理竞争力迭代：从方法论执行到经营判断力升维（半人马模型+Cynefin+三层判断）", "5f900813cc4a004c169fa68a9351d9d9",
     "THINK", "33", 2, 2, 2, 2, 2, 10, "approved", "2026-11-27", "深度长文；瓶颈理论/卡斯帕罗夫半人马/Cynefin框架/执行-协同-元-经营四层判断；适用于职场判断力升维"),
    ("http://mp.weixin.qq.com/s?__biz=MzkzMjczODcxNQ==&mid=2247489497&idx=1&sn=f29b3e4d72e7b7b17d5b7812f79c63dd",
     "问题在先工具在后：AI时代人类判断力的复归与跃升（辨别/选择/校准三层体系）", "f29b3e4d72e7b7b17d5b7812f79c63dd",
     "THINK", "33", 2, 2, 1, 2, 2, 9, "approved", "2026-11-27", "学术论文式深度文；引Nature MI/Science等前沿研究；辨别层识错-选择层择优-校准层迭代三层嵌套认知体系"),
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
