import sys
sys.path.insert(0, ".")
import rsd_tools as R

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzY4MjE3MTkwOA==&mid=2247483667&idx=1&sn=551608eb838f513b7da75d899c2917c6",
     "《庄子》深度解读：逍遥游·齐物论·养生主·人间世·德充符五篇串讲（司凝）", "551608eb838f513b7da75d899c2917c6", "道家", "R4", "叙事生动：吾丧我/庖丁解牛「怵然为戒」/无用之用支离疏/哀骀它德充；朝菌大椿小大之辩"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg4NDA3MTAyNQ==&mid=2247493995&idx=1&sn=2f023225fcbb2704be5990624eb04bf7",
     "《庄子》系列全篇深度解读（2.26万字·33篇全·附原文译文链接）", "2f023225fcbb2704be5990624eb04bf7", "道家", "R4", "资料级整合：内七篇+骈拇马蹄胠箧在宥等外篇；拆掉小大之辩/是非之争/有用崇拜/道德权力/名声幻觉"),
    ("http://mp.weixin.qq.com/s?__biz=MzI2MzUzODEyNg==&mid=2247485325&idx=1&sn=6ac890bd135e90797ec328ade2cc1a79",
     "《庄子》全文阅读深度解说：内七篇逐篇+外杂篇分类+四大智慧闭环", "6ac890bd135e90797ec328ade2cc1a79", "道家", "R4", "资料级：内篇七篇精解/外篇十五落地/杂篇拾遗/认知心境处世生命四大智慧/当代价值"),
    ("http://mp.weixin.qq.com/s?__biz=Mzg2Mzk3NDIwNg==&mid=2247485626&idx=1&sn=35e127c97f6ef931e5d154f738d1c13d",
     "庖丁解牛新解：让我们累的不是生活，而是和生活对抗（泳贤·心理学视角）", "35e127c97f6ef931e5d154f738d1c13d", "道家", "R4", "心理咨询师视角：高耗能应对模式/心流通道/三步找缝隙（停对抗-找缝隙-顺势而动）"),
    ("http://mp.weixin.qq.com/s?__biz=MzY0MDkwMTA5MA==&mid=2247483710&idx=1&sn=cbd9d39cce152c4931617aa132983010",
     "道德经第八章上善若水：六维度解读（处世/生活/职场/科学/哲学/修行）", "cbd9d39cce152c4931617aa132983010", "道家", "R4", "水之德六维度应用；自然科学印证（地球71%水/人体70%水）；修行效法水德辨析"),
    ("http://mp.weixin.qq.com/s?__biz=MzkwODc5NjA1Ng==&mid=2247484936&idx=1&sn=8dad770e817ae4fc16eb2b61d399c9df",
     "道德经第八章道理直白：上善若水七善逐条注释（歸山见地）", "8dad770e817ae4fc16eb2b61d399c9df", "道家", "R4", "字义注释型：居善地心善渊等七善逐条+不争非躺平辨析+柔弱胜刚强"),
    ("http://mp.weixin.qq.com/s?__biz=MzYyMjEwMDI5NQ==&mid=2247486023&idx=1&sn=929ad532ee101a2024fdcb346c20eef8",
     "道德经每章一解读008：上善若水（总纲-七善-落脚三层+历代注家）", "929ad532ee101a2024fdcb346c20eef8", "道家", "R4", "王弼吴澄王安石王夫之注家引证；不争是「不争之争」；全书桥梁章定位"),
    ("http://mp.weixin.qq.com/s?__biz=MzYyMTI2MTA1NA==&mid=2247485766&idx=1&sn=a5ecdc03098f421749fb22cddcfe553b",
     "《道德经》智慧全景解读：道之本质·无为·柔弱胜刚强·知足·功成身退", "a5ecdc03098f421749fb22cddcfe553b", "道家", "R4", "全景型：有生于无/文景之治/石崇王恺反例/范蠡张良韩信功成身退/哈佛幸福感研究"),
]

R.cmd_add(rows)
