import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247560866&idx=4&sn=82f91d2cd3c13a4c0db4c71d1c030f6d",
     "明尧《碧岩录》校点·第八则翠岩眉毛（垂示+著语+评唱+雪窦颂逐句，附杨曾文碧岩录简介）", "82f91d2cd3c13a4c0db4c71d1c030f6d",
     "翠岩夏末示众'眉毛在么'+保福'作贼人心虚'+长庆'生也'+云门'关'一字禅三句；雪窦颂'千古无对'逐句评唱；附杨曾文《碧岩录》简介全文（大慧宗杲焚板考/从容录受碧岩录影响/圆悟克勤生平/日本五山版）"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzNDM3Njg3Ng==&mid=2247575043&idx=4&sn=f6b5eadc3baad5741d8c40a68067e915",
     "明尧《碧岩录》校点·第一百则巴陵吹毛剑（含干将莫邪铸剑完整典故+杨曾文简介）", "f6b5eadc3baad5741d8c40a68067e915",
     "巴陵'珊瑚枝枝撑著月'答吹毛剑+云门三句（函盖乾坤/截断众流/随波逐浪）；雪窦颂'要平不平大巧若拙'逐句+《祖庭事苑》引《孝子传》干将莫邪铸剑眉间赤复仇完整典故+禅月怀友诗；附杨曾文简介"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R30", note, "approved", "2026-12-01"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
