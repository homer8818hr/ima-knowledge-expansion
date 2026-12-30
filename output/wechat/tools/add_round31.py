import csv

POOL = "../candidate_pool.csv"

rows = [
    # url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("http://mp.weixin.qq.com/s?__biz=Mzk1NzU4Njg4OQ==&mid=2247484527&idx=1&sn=a2a73c87c528f4cf8dd02821bc7e9e56",
     "中小企业如何借助AI智能体实现数字化转型与降本增效：6大场景深度拆解", "a2a73c87c528f4cf8dd02821bc7e9e56",
     "CASE", "31", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "中小企业AI智能体落地7章深度长文；客户流失/经验资产/精力管理/成本/小步试点"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0Mzc4NDkxMQ==&mid=2247484565&idx=1&sn=97b1b81e59be7afa1d4a2677a879cd66",
     "HRAI为人力资源招聘提效：四阶段全环节AI成熟度对照+WorkBuddy简历自动筛选落地", "97b1b81e59be7afa1d4a2677a879cd66",
     "CASE", "31", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "HR视角深度；招聘四阶段每环节AI提效/成熟度/上手难度表+脱敏合规提示+邮箱简历自动筛选实操"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3NjI2NjEzMg==&mid=2652969549&idx=2&sn=2666af79ecf54b9ef9870cbd88df3e3d",
     "制造企业用AI重构招聘：人效提升3倍、匹配准确率90%的落地实录", "2666af79ecf54b9ef9870cbd88df3e3d",
     "CASE", "31", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "华南3000人智能家电制造真实案例；人才画像/AI寻访机器人2000份/日/数据驱动决策；事务时间70%→20%"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg4OTEyODU5Mw==&mid=2247518679&idx=1&sn=e800d0756180c868c58ba35609815a16",
     "中兴通讯AI+HR标杆实践：简历评估/调配/面试三智能体重构人才供给", "e800d0756180c868c58ba35609815a16",
     "CASE", "31", 2, 2, 1, 2, 2, 9, "approved", "2026-11-27", "DHR大会获奖案例独家授权；从优秀到合适；简历分配数小时→分钟级；人机职责分工清晰"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwMzI3NTM4Mw==&mid=2247491310&idx=1&sn=99a56960adb7f9d6c996b071abeae920",
     "大型互联网公司AI寻聘实践：简历获取40倍、筛选通过率提升20个百分点", "99a56960adb7f9d6c996b071abeae920",
     "CASE", "31", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "36天量化测试；人机协作漏斗；名校简历四成/大厂两成；通过率57% vs 36%；节省35人天"),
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
