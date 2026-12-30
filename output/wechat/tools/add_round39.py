import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzY5MDUxODgyMQ==&mid=2247483661&idx=1&sn=51e19f1c6e8ca2a14cd5c5ac39e1da94",
     "WorkBuddy从0到1实战用法：8章实战手册（安装/Skill/专家团/MCP/移动端）", "51e19f1c6e8ca2a14cd5c5ac39e1da94",
     "WB", "39", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "全场景工作台实战手册；安装部署全流程+界面四区逻辑+Ask/Plan/Craft三模式+Skill渐进式披露+专家团+MCPN+M标准化+移动端本机/云端双模式"),
    ("http://mp.weixin.qq.com/s?__biz=MzcwODIzNjQ2Ng==&mid=2247492985&idx=1&sn=c5f64a9dd0e40541130a2e77af8bfd01",
     "WorkBuddy 8个职场综合实战案例：人工vs AI耗时对比（问卷/库存/简历/年终总结/合同/评论/邮箱/政策）", "c5f64a9dd0e40541130a2e77af8bfd01",
     "CASE", "39", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "8个高频职场场景含人工vs AI耗时量化（200条问卷2-3h→10-15min等）；每案例含完整指令+脱敏/人工复核边界提醒；HR行政法务适用"),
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
