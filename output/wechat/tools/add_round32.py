import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=MzU4MTA2OTk0OQ==&mid=2247516671&idx=1&sn=b6459194d3787cc217119b5fde54556b",
     "基于WorkBuddy+IMA知识库的备考方法论复盘：OCR选型/RAG出题/HTML试卷工具接力，89分通过", "b6459194d3787cc217119b5fde54556b",
     "IMA", "32", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "独特实战复盘；混元OCR失败vs Auto 5分钟；IMA生成40题+WB做HTML交互试卷；分层出题布鲁姆分类；高考证89分"),
    ("http://mp.weixin.qq.com/s?__biz=MzU2MTg0NTkyMA==&mid=2247484188&idx=1&sn=8f73fff94cc0e1ab867eac9c933dd7a4",
     "用WorkBuddy+ima搭个人知识库系统全景架构：人工在环三角色分工+Weekly Review闭环", "8f73fff94cc0e1ab867eac9c933dd7a4",
     "IMA", "32", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "Ringi版全景架构图；ima存/WB预处理/人确认三角色；三库结构+3最小Agent任务+Weekly Review+Skill进阶路线"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwMDEwNTE3MQ==&mid=2247485778&idx=1&sn=e1c1da7f7d73870a3d7859c482d62935",
     "WorkBuddy+IMA个人知识库搭建实战：授权连接小圆点灰色坑+变现路径+5条可照抄指令", "e1c1da7f7d73870a3d7859c482d62935",
     "IMA", "32", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "独特细节：确认授权后需再到连接器点连接、小圆点变绿才真连通；含5类入库法/定时周报远程克制/知识号变现4路径"),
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
