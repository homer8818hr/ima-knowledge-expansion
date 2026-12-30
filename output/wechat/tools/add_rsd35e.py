import csv

POOL = "../candidate_pool_rsd.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzY4NjUzOTgwOQ==&mid=2247483658&idx=1&sn=ed6a9ed97e951dd57e24818a72fe6bbb",
     "情绪觉察与内在安顿：基于心身医学、认知情绪调节、佛学及禅观心理学的整合思考", "ed6a9ed97e951dd57e24818a72fe6bbb",
     "心身医学+Gross情绪调节过程模型+正念去中心化+禅宗公案（慧可安心/风动幡动）跨学科整合；拆解我执/公平妄想/早期依恋印记诱发情绪机制；提出觉察—去认同—重评估—行为校准四阶安顿法，兼用于情绪自救与家庭教育陪伴"),
    ("http://mp.weixin.qq.com/s?__biz=MzUzNTUzOTg0NQ==&mid=2247650239&idx=3&sn=cfdef0a3d26692e8614ca48cf48f391b",
     "佛学与心理治疗：当灵性遇上科学（正念内观与脑科学交叉）", "cfdef0a3d26692e8614ca48cf48f391b",
     "澳门心理辅导员撰；缘起性空与贪嗔痴三毒对应演化生物学、多巴胺酬赏回路与情感预测偏差；卡巴金正念减压、DMN默认模式网络与抑郁反刍机制；三相观照（苦/无常/无我）内观功夫，佛学与心理学实证互证"),
    ("http://mp.weixin.qq.com/s?__biz=MzIxNjcxMjYyMw==&mid=2247485041&idx=1&sn=ad377490d0d017c0ffdd1b09e7c7c48b",
     "人不是为了标准而活着——写在正念、佛学与心理健康系列之后", "ad377490d0d017c0ffdd1b09e7c7c48b",
     "教师心理健康研究者反思正念/佛学系列八篇；区分生活本身与心理健康构念，警惕把积极、韧性、成长变成新标准；引57535名中小学教师调查，主张回到生活处境理解人；含儒释道与阳明心学对修养的启发"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5OTM5NDc1OQ==&mid=2247483798&idx=1&sn=57adadd80b4bd8ee011cbc25cdc85a48",
     "事上磨炼，方成格局：九年践行阳明心学，重塑我的管理成事思维", "57adadd80b4bd8ee011cbc25cdc85a48",
     "管理者九年践行阳明心学心得；心即理/致良知/知行合一浓缩为管理成长闭环；外圆内方、遇事不动心、逆境向内归因；曾国藩、稻盛和夫践心学互证；经典依据结合真实管理场景，主体扎实（末尾轻微扫码导流）"),
    ("http://mp.weixin.qq.com/s?__biz=MzUzNzExNTYzOA==&mid=2247484436&idx=1&sn=a221798934ac31e67ef7b27ab9e9eb5a",
     "王阳明心学：从认知学习到企业管理与社会治理的思想影响", "a221798934ac31e67ef7b27ab9e9eb5a",
     "学术长文：先辨心学本义（心即理/知行合一/致良知/四句教/心外无物/事上磨练）再论对学习认知、职场、企业管理、社会治理四领域启发；明确边界：不替代制度与专业知识，反对教条化神秘化；交叉论证严谨"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3MDg1NDQ5Nw==&mid=2649416994&idx=1&sn=4dadb8806d07c0f486fd0f5566c1d672",
     "道本术末、义先利后：成年人贯通政治、历史与人心的八维清醒（兼论灰度思维与中庸之道）", "4dadb8806d07c0f486fd0f5566c1d672",
     "以《尚书》允执厥中、儒家时中、佛家八不中道、道家反者道之动会通任正非灰度管理哲学；辨灰度非乡愿非骑墙；《素书》《资治通鉴》治世双璧与义利之辨；儒释道中道与现代领导力动态平衡相结合"),
    ("http://mp.weixin.qq.com/s?__biz=MzU3MzU1NTY3Mw==&mid=2247503996&idx=1&sn=9b99715298c58bf2b732311d9439fd6e",
     "《庄子》熬的生命哲学：低级的欲望靠放纵满足，顶级欲望需在煎熬中达成", "9b99715298c58bf2b732311d9439fd6e",
     "以《庄子·列御寇》内外之刑解读现代人精神内耗；鲲鹏蛰伏/不材之木/虚静守心寓言结合蘑菇效应、心流、飞轮效应心理学；苏轼逆境修心案例；辨析正向沉淀之熬与消极躺平，落脚长期主义与欲望调伏"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwNzgwMTc0Ng==&mid=2247523767&idx=2&sn=a4dd14977ef5b87f4de013b0900c3084",
     "《顺缘玄通说》：以“道即规律”会通儒释道、构建现代东方心性哲学", "a4dd14977ef5b87f4de013b0900c3084",
     "会通儒释道心性内核并去玄学化、去宗教化；以道即规律本体论与心境互构机制解析“越努力越焦虑”；我执/分别心/离道致苦困局；破执、无我、中道、事上炼心四工夫与三阶境界、内圣外王现代转化（轻微体系导流，论述扎实）"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg3MzIxMTI5MA==&mid=2247484008&idx=1&sn=47d9be4826921fc20797c175fa3bee52",
     "读再多儒释道，为什么还是难以消解现代人的精神内耗？", "47d9be4826921fc20797c175fa3bee52",
     "入耳居士批判性长文；引韦伯《儒教与道教》辨析儒释道作为农耕专制社会产物的局限；区分传统心性安顿与现代法治/权利/契约理性；主张双向融合创造性重构——以现代框架承载传统底蕴，反面视角补足现代应用认知"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, (url, title, fp, note) in enumerate(rows):
    data.append([str(start + i), url, title, fp, "folder_7531890051407148", "R35-e", note, "approved", "2026-12-21"])

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
