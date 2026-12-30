import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzOTQ5MDYxMQ==&mid=2247485004&idx=1&sn=322c7b246e4744c88c21f1747e044e67",
     "宋明理学'标识性概念'专题·见在良知（5篇核心期刊论文推介）", "322c7b246e4744c88c21f1747e044e67",
     "郑泽绵《文史哲》2022良知见在化用禅宗'前后际断'以工夫论之断求本体论之续/陈群志体证时间观/龚开喻《中国哲学史》2025熊十力唐君毅牟宗三/邓国元《孔子研究》2025整体性考察/胡志明江右王门+林月惠特别推荐，五篇儒释道互动视角"),
    ("http://mp.weixin.qq.com/s?__biz=MzU3ODcwMTU2Mg==&mid=2247510516&idx=1&sn=8ba4efe34021f64c36f859ff45cd79e1",
     "宋明理学何以是'新儒学'（吸收改造佛道思想详论）", "8ba4efe34021f64c36f859ff45cd79e1",
     "冯友兰命名新儒学考；周敦颐太极图说源自陈抟无极图+彭晓水火匡廓图、邵雍象数；程颢仁者浑然与物同体含佛教众生平等缘起性空影子；朱熹格物穷理融入佛教渐修；理气论/太极/气本论体系化；22条学术引注"),
    ("http://mp.weixin.qq.com/s?__biz=MzU2MTU3Mjg4Mg==&mid=2247484324&idx=1&sn=edbbce2aed2592c33518df9849a74daf",
     "赵建永：从汤用彤论玄学'反本'问题看三教会通——以理学发生史为中心（《中国哲学史》2012）", "edbbce2aed2592c33518df9849a74daf",
     "汤一介《中国哲学史》2012儒道释研究专栏；本末之辨彰显反本问题为三教会通契合点；道生反本顿悟下接宋明理学（宇宙本体论到心性本体转化）；南北朝三教本末之争与一本同源论；任继愈三分类（本末内外/均善均圣/殊途同归）；明宪宗一团和气图"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R32", note, "approved", "2026-12-01"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
