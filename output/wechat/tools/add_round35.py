import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=Mzg3ODA2MTIyMw==&mid=2247916407&idx=8&sn=549452e322577c434d9a92e033946b7f",
     "2026全球人力资源部AI应用最佳实践与精选案例TOP100（HRflag×易薪路发布）", "549452e322577c434d9a92e033946b7f",
     "CASE", "35", 2, 2, 1, 2, 2, 9, "approved", "2026-11-27", "权威机构报告；100案例覆盖HR全模块10维度；含施耐德释放55万工时节约1500万美元等量化成果；HRD战略参考"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0Mzc4NDkxMQ==&mid=2247484582&idx=1&sn=64985233e004fd42650a71bf4dab0c80",
     "HRAI为人力资源工作提效【培训板块】：四阶段全环节AI成熟度表+HRBP能力提升实操", "64985233e004fd42650a71bf4dab0c80",
     "CASE", "35", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "与#173招聘板块同系列不同模块；培训8环节AI成熟度/上手难度表+HRBP能力模型六大项+90天路线图，脱敏数据实操"),
    ("http://mp.weixin.qq.com/s?__biz=MzUxMjg3MDU1NA==&mid=2247490521&idx=1&sn=836cdbbb69939f9ab91322d643d06fa5",
     "AI在人力资源领域的落地全景：8大模块国内外企业案例+厂商能力对比+六大趋势", "836cdbbb69939f9ab91322d643d06fa5",
     "CASE", "35", 2, 2, 2, 2, 2, 10, "approved", "2026-11-27", "全景深度长文；阿里腾讯字节华为+Workday/SAP；量化数据密集（200份简历10分钟/离职率降/九宫格盘点周期缩短60%）；六大趋势与战略建议"),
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
