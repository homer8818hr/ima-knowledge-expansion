import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODA2Nzc0NA==&mid=2247488040&idx=1&sn=9c8af2892cea7ffdddf494c3eef311ef",
     "道德经通解·第一章（申阳子）", "9c8af2892cea7ffdddf494c3eef311ef",
     "全书立宗定旨第一章逐章细读：道名之辨（语言有限大道无穷）、有无相生道体二元本源归一、无欲观妙有欲观徼双向认知法门、玄通众妙；校勘小记比对帛书甲乙本三处异文（恒/常避汉文帝讳、也字虚词、观其所徼）；经义四段附《易》理补阙合系辞言意、太极两仪、观卦；义理深彻可践行无导流"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODA2Nzc0NA==&mid=2247488683&idx=1&sn=48d76c05c4a48ed46d2824d68b236572",
     "道德经通解·第六十四章（申阳子）", "48d76c05c4a48ed46d2824d68b236572",
     "第六十四章逐章细读：防微治未/积微成著/无为无执/慎终辅自然；校勘小记比对帛书乙本四处异文（也字虚词、泮判、起于/作于、几成/其成）；经义析解五层递进，附《易》理补阙合坤卦履霜、复卦归根、谦卦虚己、艮卦知止、乾卦夕惕；可践行工夫详实"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODA2Nzc0NA==&mid=2247488394&idx=1&sn=98303fe677b8330365de3654af624559",
     "道德经通解·第三十八章（申阳子）", "98303fe677b8330365de3654af624559",
     "《德经》开篇上德不德逐章疏解：德真伪之判、道德仁义礼五层递降、破斥前识、大丈夫处厚去彼取此；校勘参校帛书乙本三处异文（下德句、也字、愚之首/始）；经义五段层层递进并合谦卦、复卦、履卦、节卦、贲卦《易》理；义理深彻无导流"),
    ("http://mp.weixin.qq.com/s?__biz=MzU0Nzg1NDMxMA==&mid=2247513990&idx=2&sn=bc28359082dd2d59e5c3e253a07551d1",
     "《庄子·大宗师》全文及译文（武当山道教学院）", "bc28359082dd2d59e5c3e253a07551d1",
     "庄子内篇大宗师逐段原文+译文+导读：以知天之所为/知人之所为为枢机，阐真人体道三重境界（破生死执念、解形骸束缚、达天人合一）；坐忘（堕肢体黜聪明离形去知同于大通）、朝彻见独、撄宁悬解、安时处顺、相忘江湖等工夫逐句释义，无营销"),
    ("http://mp.weixin.qq.com/s?__biz=MzIxMTAzMDc4MA==&mid=2652817533&idx=1&sn=12468c69301ab4b91b3c5b7b05809953",
     "浴神不死，道易同源——《道德经》与《易经》的血脉密码", "12468c69301ab4b91b3c5b7b05809953",
     "约1.2万字，以马王堆帛书本逐字对勘通行本：谷/浴、中气/冲气、恒/常、刚柔/强弱、居/处等异文考辨；五层论证道易同源（共同世界观、生成论道与太极、术语密码、变与恒、三才结构），结合甲骨文释形与泰否卦气；帛书甲乙本深度校读，义理辨析犀利"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk2NDMwNTI2OA==&mid=2247486969&idx=1&sn=3b756532d0eea6dd90096c4e226f6bc4",
     "高旭：“与道为一”——《淮南子》道论哲学阐微", "3b756532d0eea6dd90096c4e226f6bc4",
     "学术专文（原刊淮河早报，作者授权）：以《原道训》为道家哲学纲要，从本源性与生成性、规律性与实践性、世俗性与超越性、终极性与解脱性四维阐发“与道为一”；揭示道论由哲学升华至宗教信仰、架起道家通向道教的理论桥梁；引梁启超评语，援《老子》三十四章互证"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk2NDMwNTI2OA==&mid=2247489158&idx=1&sn=cd3501ba9eeef183b7cf74b6a7fd2235",
     "高旭：淮南王刘安、淮南学派与《淮南子》", "cd3501ba9eeef183b7cf74b6a7fd2235",
     "学术专文：《淮南子》成书学派化四论——成书众手、著述宗旨纪纲道德经纬人事、兼用思维统合百家、思想内容百家并蓄；立足汉代黄老道家立场，引《主术训》乘众人之智、《览冥训》持以道德辅以仁义；考班固《汉书·艺文志》署名，探黄老经世与帝王之道。文末附报纸版面银行小额贷广告，主体学术扎实，轻微导流扣分保留"),
    ("http://mp.weixin.qq.com/s?__biz=MzA4NzQ3NzY3MA==&mid=2652953628&idx=1&sn=775fa326ca8dc6f821f26e5cdc58effd",
     "李锐：三种黄老——《韩非子·忠孝》与秦的黄老之学研究", "775fa326ca8dc6f821f26e5cdc58effd",
     "学者李锐黄老帛书前沿研究：辨析三种黄老——立足马王堆黄老帛书之学、立足传世文献之黄老学、作为经生修辞对立者；质疑黄老类别先于司马迁而存在，《乐毅列传》黄老弟子谱系系回溯性追述；以《韩非子·忠孝》切入秦朝黄老学，传世文献与出土帛书互证，纯学术义理辨析，与R35秦汉无为主题角度不同"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "", "R36-b", note, "approved", "2026-12-21"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
