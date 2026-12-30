import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=Mzk1Nzc2NTIwNA==&mid=2247535099&idx=1&sn=1fb2ffc28f891a247533e8a0973d08aa",
     "陈明：《中庸》的儒教解读——以经学天人论与理学心性论为参照（世界宗教研究2022）", "1fb2ffc28f891a247533e8a0973d08aa",
     "湘潭大学碧泉书院教授，《世界宗教研究》2022年第6期：从儒教神学神-人互动结构诠释《中庸》；批判朱子从'命'落笔不讲'天'；'天命之谓性'的生生之天；刘蕺山慎独解法（独为宇宙本体柁牙）；致中和=致中于和；引沃格林order of Being；陈淳北溪字义超越朱子道德心性论"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyNjY4NTg3Mw==&mid=2247502866&idx=1&sn=0d3e918c177e57a2bea40c301d77dbb6",
     "微言大义与心理韧性：《中庸》的现代心理学阐释（含实证对话）", "0d3e918c177e57a2bea40c301d77dbb6",
     "学术文含摘要/关键词：中和思想与心理韧性理论契合；情绪调节动态模型；引李启明陈志霞526名大学生中庸思维-心理弹性-社会适应链式中介实证、陈春宇中庸思维调节负性人际情绪研究；未发/已发时间维度+时中空间维度+致中和三层次（情绪调节/关系和谐/意义建构）"),
    ("http://mp.weixin.qq.com/s?__biz=MzI0NjYyNDk1MA==&mid=2247489829&idx=1&sn=78d64b5939fe37e749b70e7b3c06caa7",
     "中国学术名著提要《中庸》（源流梳理+援佛入儒脉络）", "78d64b5939fe37e749b70e7b3c06caa7",
     "《中国学术名著提要》系列：中庸中和/慎独/时中/费而隐/诚五层要义系统提要；源流——汉书中庸说二篇、南朝戴颙萧衍中庸注疏（援佛入儒初步）、李翱复性书、石介中庸辑略、朱熹孔门心法；定位儒家最富哲理的性与天道专论"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R31", note, "approved", "2026-12-01"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
