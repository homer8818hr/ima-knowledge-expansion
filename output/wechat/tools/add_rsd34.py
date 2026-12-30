import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzUxNDUxMDMzMw==&mid=2247485466&idx=1&sn=7fee643c978dcf42d78e580ade9baf3f",
     "佛学日课Day23·禅宗直指人心（教外别传/不立文字/直指人心/见性成佛+南怀瑾解读+实修方法）", "7fee643c978dcf42d78e580ade9baf3f",
     "达摩四句纲宗逐句释义+坛经行由品原文；南怀瑾《禅海蠡测》《禅宗与道家》要点（禅宗中心是行入非机锋棒喝/工夫见地如鸟两翼/顿悟实自渐修/机锋不可轻谈/禅宗之禅非禅定之禅）；三际托空观心法门+七支坐法+常见偏差（口头禅/枯木禅/光影门头/狂慧）；与中观天台金刚经互参"),
    ("http://mp.weixin.qq.com/s?__biz=MzU3MTk0NTY5Ng==&mid=2247484574&idx=1&sn=df9e476e0e465c2c23a2077b8604199d",
     "佛法正见八要·四依四不依（依法不依人/依义不依语/依智不依识/依了义不依不了义）", "df9e476e0e465c2c23a2077b8604199d",
     "《大般涅槃经》四依四不依准则；依法不依人列11种误区（名气大=修为高/说得漂亮/学问高/能吃苦/持戒好/有神通等混淆）；依义不依语——标月指与活句，赵州狗子佛性有无与吃茶去公案示范祖师不执语；依文解义三世佛冤离经一字即同魔说；辨禅宗公案被执成套路的流弊"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R34", note, "approved", "2026-12-01"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
