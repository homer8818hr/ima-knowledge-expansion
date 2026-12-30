import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzY4NjQyNzc1Mw==&mid=2247484377&idx=1&sn=13f629f5c3851fa09fb2783c103624ab",
     "AI智能质检落地全拆解：运行原理/四步搭建/避坑要点/量化回报", "13f629f5c3851fa09fb2783c103624ab",
     "CASE", "37", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "制造业AI质检完整实操；四步落地/四大避坑/人力缩减50-80%漏检降90%次品降30%；99.5%务实准确率+小步试点"),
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
