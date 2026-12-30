import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzY5NzMyMTkzNQ==&mid=2247484912&idx=1&sn=6d47bb255a4584c06aabeb00cec7ae58",
     "WorkBuddy保姆级教程从安装到自动化：模型选择/工作模式/三模式实战4案例", "6d47bb255a4584c06aabeb00cec7ae58",
     "WB", "34", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "独特细节：模型倍率与思考强度/Ask-Plan-Craft三模式/PPT-论文-网站4案例；含提示词五要素公式"),
    ("http://mp.weixin.qq.com/s?__biz=MzU1ODY5MzUyMQ==&mid=2247492571&idx=1&sn=3da515ccdeadd593902f028bb773771b",
     "WorkBuddy从入门到精通全流程：8大高频场景+Mac/Windows安装排错+远程遥控与自动化", "3da515ccdeadd593902f028bb773771b",
     "WB", "34", 2, 2, 2, 2, 2, 10, "approved", "2026-11-27", "权威定位+8场景说透；独家安装失败排错（Mac开发者验证/Windows杀软拦截）；远程遥控+定时任务；提示词三要素公式"),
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
