# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "history"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NzMyMDg5MQ==&mid=2247484748&idx=1&sn=5d20c2935f25977dca20752620b41897", "芯史：仙童半导体和“八叛逆”所缔造的“硅谷模式”", "长沙新一代半导体研究院", 9, "详述八叛逆创业、1美元签约与风险投资机制，梳理仙童裂变出英特尔AMD的硅谷模式源流，史料完整且图文并茂。", "history-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1NDA1ODQzMQ==&mid=2247498087&idx=1&sn=522e1e3e26072a270134c02b989a9247", "由“叛逆”造就的风险投资：“八叛徒”、仙童半导体与硅谷传奇｜科创六千年", "科创六千年", 9, "从风险投资诞生视角讲八叛徒与仙童裂变，1325股架构、35次闭门羹与英特尔创立脉络清晰，属人物与产业史深度叙事。", "history-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzNzUxNDg0Nw==&mid=2247483998&idx=1&sn=3e7de30180085cc5104080d3a4386f3b", "芯片是怎么来的——第三篇 摩尔定律是什么，为什么说它快不行了", "毫厘的宏观笔记", 9, "通俗梳理摩尔定律1965年提出、1975年修正及物理与成本双重天花板，兼述黄仁勋与英特尔高管之争，科普与产业史兼具。", "history-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4ODg2ODA2Ng==&mid=2247485072&idx=1&sn=398be081e86bc2c4437fdd32aab91501", "两个天才，一场专利战，和改变世界的那块小芯片", "未署名", 10, "以基尔比与诺伊斯双线叙事讲清集成电路发明、平面工艺与十年专利战，人物与产业史结合完整，科普性强。", "history-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NTgwNzY5Nw==&mid=2648627611&idx=3&sn=43c8f520c7f89b45962de3af8b6cea4d", "集成电路发展史上的绝代双骄——诺伊斯和基尔比", "未署名", 9, "详述基尔比锗片验证、诺伊斯平面工艺互连及1966年专利和解，附参考文献，人物细节与技术史脉络丰富。", "history-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyODk5ODI0MA==&mid=2247488594&idx=1&sn=5d287144a65da399d3372f63b42f1e02", "【今日诞辰】11月8日：发明集成电路的基尔比", "拔尖创新人才培养中心", 10, "基尔比深度人物传记，含冰暴启蒙、“我是工程师”自我定位、42年诺奖迟到与多份学术参考文献，史料扎实。", "history-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650475634&idx=2&sn=542f724783b16ea01a200019fbd3fe94", "“从0到1”：中国集成电路的破晓时刻丨科技自立自强之路", "中科院之声（作者赵广立，原载中国科学报）", 10, "中科院之声转载中国科学报记者文章，详述王守武王守觉兄弟、109厂、芝麻管与我国首块集成电路，官方史料权威。", "history-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3OTkwNTk4NA==&mid=2247485233&idx=1&sn=896cdcc7edb1d541e5421256b77b7ff3", "国产芯片发展系列：中国芯片从无到有（1949-1977年）", "未署名", 9, "按年份梳理1949至1977年中国半导体从黄昆谢希德建专业到1K DRAM的关键节点，早期人物与工业体系脉络清晰。", "history-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODAxODQ0MA==&mid=2651309337&idx=2&sn=f425484b8b61913d38a3f0cd58144208", "重读张忠谋：一位半导体教父的摇摆人生", "硅基研究室（作者无锈钵）", 9, "深度人物长文，从身份认同、德州仪器失意到台积电代工模式与治理文化，引据公开传记且中国台湾表述规范。", "history-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
