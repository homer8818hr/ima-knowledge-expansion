import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzIxNjIwNzQ5Mw==&mid=2649774976&idx=1&sn=b4b7d0770c2ad7d696e5947687a993f1",
     "WorkBuddy封面生成器Skill实测：22平台尺寸预设+无水印处理+免费积分攻略", "b4b7d0770c2ad7d696e5947687a993f1",
     "SKILL", "36", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "简洁封面生成Skill从零搭建到上架开放平台；文字Logo/图标封面双模式；22平台尺寸预设；含4种免费积分法（投稿有邀请码引流，正文实操为主）"),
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
