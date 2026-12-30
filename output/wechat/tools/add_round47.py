import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzcwMDQyNzUzNA==&mid=2247485878&idx=1&sn=5f8656122efcb8df259cc80d197c9333",
     "实测腾讯Buddy One办公体验太丝滑（附实操教程·老洛版含巧克力礼盒视觉案例）", "5f8656122efcb8df259cc80d197c9333",
     "WB", "47", 1, 2, 2, 2, 2, 9, "approved", "2026-12-01", "Buddy One关联三步骤+积分池互通；独家案例：DeepSeek-V4.1两轮提示词设计'禾屿'巧克力礼盒品牌视觉（含统一品牌系统梳理→多轮修改→商业广告级成品），与其他Buddy One实测文角度不同"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5NDM2Mjc5Nw==&mid=2247501280&idx=1&sn=f4a66b9c923830eb50889769acc25da3",
     "我用WorkBuddy连上IMA，让公众号干货自动归仓（完整实操复盘）", "f4a66b9c923830eb50889769acc25da3",
     "IMA", "47", 1, 2, 2, 2, 2, 9, "approved", "2026-12-01", "四步闭环：连接ima授权→wechat-article-search多关键词并行检索→结构化Markdown+创建media上传COS+add_knowledge（链接直接导入失效的坑）→定时任务自动归档；独家讲透微信签名链接时效性与应对（库内正文检索为准）"),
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
