import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzYyMTM4NDI0Ng==&mid=2247485239&idx=1&sn=46fa4d9576384153ce80d2407936b983",
     "《人工智能安全治理框架3.0》附件2逐项解读：智能体九类风险与七类防范措施", "46fa4d9576384153ce80d2407936b983",
     "OTHER", "45", 2, 2, 1, 2, 2, 9, "approved", "2026-12-01", "九类风险33条+七类措施34条逐项梳理，附网安标委框架性质辨析与网络安全法/草案对应条文，法规考据价值高；与第42轮中伦版角度不同（中伦版重合同条款，本篇重条文逐项+法律对应）"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5NTQ3MjM4MQ==&mid=2649510566&idx=1&sn=46e21b273934726f3b35109abf1ee61a",
     "新奥集团AI转型实践——HRSSC与人力资源智能体落地案例（智享会原创）", "46e21b273934726f3b35109abf1ee61a",
     "CASE", "45", 2, 2, 2, 2, 2, 10, "approved", "2026-12-01", "90%标准化人事事务由AI承接，HR三支柱数字化变革；HR智办落地三基础+人机协同闭环+AI面试助手+能力萃取智能体；合规严控/溯源/幻觉防范细节完整，与HRD背景高度契合"),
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
