import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=Mzg3MDAwMDUyOQ==&mid=2247488972&idx=1&sn=206e28a0cb49e1cd37f53f3bdb467e31",
     "蒋海怒《晚明民间宗教研究》书讯（完整目录+前言：宝卷与三教合一观念史研究）", "206e28a0cb49e1cd37f53f3bdb467e31",
     "上海古籍出版社2024，浙江理工大学教授；观念史方法考索儒释道（尤其道教）观念在明清民间宗教宝卷里的投射；六章：晚明宗教意识/基本观念（本觉·宇宙创生·末世·神灵）/内丹黄天道/科仪弘阳教/孝道目连救母/民间宗教与三教合一；无为教五部六册禅宗思想→黄天道移植道教理论→宝卷道教成分为主体；珍稀原始文献+碑刻方志"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTQyNTAyMg==&mid=2247529828&idx=2&sn=b45c33cef8b43e9eb568d90ba41b0f1f",
     "2016年道教研究论文索引（王皓月编，含三教合一/宝卷/内丹专题条目）", "b45c33cef8b43e9eb568d90ba41b0f1f",
     "《中国宗教研究年鉴2016》论文索引：全真道三教合一理论的逻辑基础（刘晓民）/张伯端三教合一思想探微（李玉用）/周易参同契学术问题（章伟文）/湘西保靖宝卷抄本整理/在调和与融通之间唐宋三教互动（虞云国）/白玉蟾金丹派南宗与朱熹理学关系新考（盖建民）/唐代道教对儒佛的融汇等大量相关条目，工具索引价值"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R33", note, "approved", "2026-12-01"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
