import sys
sys.path.insert(0, ".")
import rsd_tools as R

rows = [
    # 三教合一总论
    ("http://mp.weixin.qq.com/s?__biz=MzcwNjQ1MTE2MA==&mid=2247483725&idx=1&sn=54da8eb40820563364d631fc72a434db",
     "儒释道三修：佛为心，道为骨，儒为表——以出世之心做入世之事", "54da8eb40820563364d631fc72a434db", "三教合一", "R1", "四部分体系（儒表担当/道骨知进退/佛心修自我+出世入世一体两面）；引南怀瑾九字诀"),
    # 道家·道德经
    ("http://mp.weixin.qq.com/s?__biz=MzI2OTgxMTM1Nw==&mid=2247485029&idx=1&sn=bfb7f3aa3bb6312ef956f34044e85e85",
     "《道德经》全文及注解（收藏研读）", "bfb7f3aa3bb6312ef956f34044e85e85", "道家", "R1", "工具资料型：老子成书背景+道与德关系+全文注解（前20章展示）"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2ODg5Mzk1OA==&mid=2247483817&idx=1&sn=fabc3faffc14e1db959f604467754704",
     "《道德经》洞见人生大智慧——第一章解析", "fabc3faffc14e1db959f604467754704", "道家", "R1", "原文+译文+四节解析；引孔子评老子；有无辩证/道法自然落地"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg5NTUxODEyNQ==&mid=2247483941&idx=1&sn=47eec70e731b146993a47f7e18aa0f64",
     "破执显道：《道德经》第一章的深层智慧", "47eec70e731b146993a47f7e18aa0f64", "道家", "R1", "道不可言/名非实相/有无同源三维度+体道两路径自由切换；引佛陀/康德/毛泽东互证"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0NDMzODEwOA==&mid=2247486316&idx=1&sn=5ebe4f7e824ac8f8e34e41fb680944e7",
     "《道德经》第一章高维注解：真正的道，从不落在语言与名相之中", "5ebe4f7e824ac8f8e34e41fb680944e7", "道家", "R1", "认识论总纲定位+本体/认知之辨（同名之辨问答）+有无双照体用不二"),
    # 儒家·阳明心学
    ("http://mp.weixin.qq.com/s?__biz=MzkzNjk1MzI4Mg==&mid=2247484114&idx=1&sn=10a64cfb6102de611e78fa77ff751804",
     "王阳明知行合一深度解读：知行本一、知行并进、合于天理良知三层", "10a64cfb6102de611e78fa77ff751804", "儒家", "R1", "学术梳理；针对朱子知先行后；徐爱之问；事上磨炼；贯通心即理与致良知"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4MTE3NzgxMw==&mid=2247483693&idx=1&sn=636a3e2e539858817418facb543b4524",
     "王阳明「知行合一」深度解读：知是良知之知，行含念头发动", "636a3e2e539858817418facb543b4524", "儒家", "R1", "破除通俗误读（先知道再去做）；知/行/合一拆解+四内核+现实翻译"),
    ("http://mp.weixin.qq.com/s?__biz=MzUyMjc0OTUwMA==&mid=2247484548&idx=1&sn=a18e1d31252ba4f48f932618bf96f8fb",
     "王阳明心学总章：心即理·知行合一·致良知全景（含生平/佛道关系/修行功夫/金句集）", "a18e1d31252ba4f48f932618bf96f8fb", "儒家", "R1", "超长全景资料：生平五阶段+三大命题+特别辨析+心学修行功夫六条+金句八篇"),
    # 佛家·禅宗
    ("http://mp.weixin.qq.com/s?__biz=MzIzMDY1Mjk1NQ==&mid=2247492797&idx=1&sn=ec0df6b1eff303190cea59d6aa8b5f32",
     "《六祖坛经》全译及深度解析：十品概述+慧能生平+核心思想+23句名言释义", "ec0df6b1eff303190cea59d6aa8b5f32", "佛家", "R1", "资料型长文：毛泽东/钱穆/王德峰评坛经；十品逐一概述+名言逐条释义"),
    ("http://mp.weixin.qq.com/s?__biz=MzI0MzUzMDU0NA==&mid=2247483860&idx=1&sn=0c9c077033443b82c5fe6b9e50720bf9",
     "深度解析《六祖坛经》：本具佛性·禅定著空·空性·用而不住·功德辨析", "0c9c077033443b82c5fe6b9e50720bf9", "佛家", "R1", "繁体学术级：自性即佛性/住心观静是病非禅/顽空无记空/福德与功德之辨/念佛与西方"),
    ("http://mp.weixin.qq.com/s?__biz=MzI3MzU2NTAyOQ==&mid=2247510869&idx=1&sn=31c4fd78c78cc9df050f1a208bf8a4df",
     "大强解读《六祖坛经》开篇：明心见性·无住无念·烦恼即菩提·顿悟四主线", "31c4fd78c78cc9df050f1a208bf8a4df", "佛家", "R1", "通俗深度：风幡之辩/坦山抱女/尽日寻春不见春；修行不是成为别人而是成为真实自己"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4MzM0MzUwNg==&mid=2247484777&idx=1&sn=fd4d5a9dc7b21018d95fc44b2404622c",
     "从《金刚经》《心经》《六祖坛经》看禅宗对般若智慧的诠释：破·显·行体系", "fd4d5a9dc7b21018d95fc44b2404622c", "佛家", "R1", "学术论文（含参考文献14条）：空性思辨到生活实践的范式转化；对理学影响与现代价值"),
    # 儒家·论语
    ("http://mp.weixin.qq.com/s?__biz=MzIwOTM1OTY4Mg==&mid=2247487161&idx=3&sn=4db7db3a222942fed8e1d7f906ffed2a",
     "《论语十二章》深度解读：君子四维人格+修身五重路径+十二章思想脉络图", "4db7db3a222942fed8e1d7f906ffed2a", "儒家", "R1", "教学式结构：好学/仁德/义利/文质四维+见贤思齐/弘毅/坚持/智仁勇/恕道五径+诗教"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwMDU2OTcyMw==&mid=2651107926&idx=2&sn=3208e96378bfcc37efe274a26ee21c55",
     "儒家思想中的修身之道：三省九思·择境·知行合一·义利之辨·中庸时中", "3208e96378bfcc37efe274a26ee21c55", "儒家", "R1", "大道知行：引四书原文扎实；孔子反对三思而后行之辨+无可无不可+荀子君子能不能为"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4NjI1NjUyMg==&mid=2247483697&idx=1&sn=1335e5f60796c6668da2c551797a1a35",
     "《论语·学而第一》逐章深度解读：15章原文+白话+解读+主旨", "1335e5f60796c6668da2c551797a1a35", "儒家", "R1", "逐章体系：学—修—仁—礼—和—信—孝悌层层递进；切磋琢磨/人不知而不愠"),
    # 道家·庄子
    ("http://mp.weixin.qq.com/s?__biz=MzkwMTEwMjY1NQ==&mid=2247484982&idx=1&sn=3ca2d88dd84ea506f93f9ac1dedfe961",
     "别用你的「正确」绑架别人的人生：《齐物论》啮缺问王倪", "3ca2d88dd84ea506f93f9ac1dedfe961", "道家", "R1", "原文+译文+生活应用（伴侣/孩子/得失）；正处正味正色无统一标准"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwMTEwMjY1NQ==&mid=2247485011&idx=1&sn=f19fc81c99802c45cf59e0df9f37648c",
     "《齐物论》6个智慧寓言：朝三暮四·庄周梦蝶·罔两问景·昭文鼓琴等（原文+寓意+现代应用）", "f19fc81c99802c45cf59e0df9f37648c", "道家", "R1", "六寓言逐条+齐物我/齐是非/齐生死/齐贵贱/天籁五归纳"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5OTE2MDk0Mw==&mid=2649109699&idx=1&sn=b4de66fa2db0daf337faa36ffe45b0ab",
     "5000字深度剖析《庄子·齐物论》：吾丧我·三籁·道枢·存而不论·生死与梦觉", "b4de66fa2db0daf337faa36ffe45b0ab", "道家", "R1", "读书会共读后十章梳理；引苏轼赤壁赋互证；个人思考与谦卑态度"),
    # 名家·南怀瑾
    ("http://mp.weixin.qq.com/s?__biz=MjM5OTA5MzA2NA==&mid=2650704006&idx=1&sn=d31e2cb48ad5d2330c8fbd628ce1bb1b",
     "南怀瑾×李慈雄：儒释道三种智慧（粮食店·药店·百货店+三家入手路径）", "d31e2cb48ad5d2330c8fbd628ce1bb1b", "三教合一", "R1", "南师原文节选（论语别裁/我说参同契等）+李慈雄三家大纲梳理比较"),
    ("http://mp.weixin.qq.com/s?__biz=MzUzNzg3MzU0Ng==&mid=2247485000&idx=1&sn=a50a23a06df9c1e2bda4da30c2a0afae",
     "南怀瑾儒释道文化50句（常读常新）", "a50a23a06df9c1e2bda4da30c2a0afae", "三教合一", "R1", "金句汇编：善护念/粮食店药店百货店/拨乱反正皆道家人物/英雄圣贤之别/时与位"),
    ("http://mp.weixin.qq.com/s?__biz=MzA5Njg0ODA2MQ==&mid=2652532393&idx=3&sn=bb26d4e87fb8ffcf10bed7cb39cd8a23",
     "南怀瑾讲述：佛学与中国文化的因缘（三阶段文化史+隋唐佛学勃兴三原因）", "bb26d4e87fb8ffcf10bed7cb39cd8a23", "三教合一", "R1", "摘自《禅宗与道家》：文化三阶段/两汉经学流弊/魏晋三玄/理学脱胎禅宗辨析"),
    # 三教合一历史
    ("http://mp.weixin.qq.com/s?__biz=MzA4NzA2MjY0NQ==&mid=2247529897&idx=1&sn=7352064e93bf69604930069377f43ecd",
     "三教何以合一，三教以何合一：少林寺三教碑实证（道中华）", "7352064e93bf69604930069377f43ecd", "三教合一", "R1", "研究员撰文：《重刊三教圣像碑》/《混元三教九流图赞碑》/不依国主法事难立/释姓统一/一团和气图"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5NzE1NDM0Mw==&mid=2247484489&idx=1&sn=6de9d45793138b49861b7ffea58f0dd0",
     "儒释道三教合一：历史进程·功能互补·文化体现（红楼梦/悬空寺/三教同声）", "6de9d45793138b49861b7ffea58f0dd0", "三教合一", "R1", "三阶段进程+以佛修心以道养身以儒治世+红楼梦人物与建筑实例"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk0NjQxMzc5NQ==&mid=2247494334&idx=1&sn=ba6d96f20cff2e8e8805647618c9d343",
     "备课札记：儒道释「三教合一」最后合成了什么？", "ba6d96f20cff2e8e8805647618c9d343", "三教合一", "R1", "四层辨析（形式独立/内容心性/实践三教庙/儒学主导）+宣化辽墓《三教会棋图》四道习题"),
    ("http://mp.weixin.qq.com/s?__biz=MzE5ODI0MzAwMA==&mid=2247483969&idx=1&sn=f99d8e66e2e91f682940bd84c9ff7d3e",
     "一文理清「三教并行」「三教合一」「三教合归儒」", "f99d8e66e2e91f682940bd84c9ff7d3e", "三教合一", "R1", "政策/思想/策略三概念辨析；韩愈道统/禅宗本土化/宋明理学诞生逻辑"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwMjc0OTE4MA==&mid=2247500569&idx=2&sn=a87f20b13c4672f3cdfa7347d1bf4edc",
     "文化典故：道教与三教合一（中英双语）", "a87f20b13c4672f3cdfa7347d1bf4edc", "三教合一", "R1", "道教始祖道祖教主+三教融合四次高潮；双语对照资料型"),
]

R.cmd_add(rows)
