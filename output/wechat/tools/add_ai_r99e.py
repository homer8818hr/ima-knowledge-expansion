# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 第1批：AI时代思维/认知/冷思考（主文件夹 THINK）
    ("https://mp.weixin.qq.com/s?__biz=MzY0MDcyNjU4NA==&mid=2247483978&idx=1&sn=e70f0c4fea51399a1f3602a1dc4d06f5",
     "IP周年复盘：「超级个体」是一个浪漫的人才幻觉", "THINK", 8,
     "以一年账号实践复盘反驳超级个体神话，用封面图细节揭示个体边界，引李飞飞高主动性通才，提出T型通才小协作体替代方案，独特冷思考", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MzU2NzcwMg==&mid=2247500857&idx=1&sn=1ecb77f9e5a119ba1f73437befb5fa17",
     "言身寸：符号、敬畏与杠杆——从微信、元宝、豆包、今日头条看互联网产品的底层成败逻辑", "THINK", 8,
     "用言身寸心性底座与肌肉杠杆/智力杠杆框架拆解微信、元宝、豆包成败，指出资本买不到一线体感与敬畏，独特视角的长篇产品认知复盘", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTMxMTUxMA==&mid=2247734679&idx=1&sn=06d5664e30124dd94eac73bf6c77b210",
     "纸质阅读还是数字阅读？超越载体迷思：AI时代，阅读教育该守住什么", "THINK", 8,
     "深读PISA2021/2025两轮报告，指出下滑是认知能力告警而非媒介审判，提评估整合批判三能力，反二元对立，数据与思辨俱扎实", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5Njg1MzMxNQ==&mid=2650050228&idx=6&sn=7938b068da6496fa06f12e0379d0f616",
     "感知·理解·智能——记第82次情报科学读书会", "THINK", 7,
     "北大学者围绕AI谄媚、认知依赖、隐性知识与人机判断展开讨论，强调信源鉴别与独立判断，学术性强的AI时代认知主题纪要", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNDU3OTg1NQ==&mid=2659361256&idx=1&sn=96fb089f6e7bc5bfa77d6bf13e8ca80b",
     "当机器开始思考：AI时代，我们该如何重新定义人与技术", "THINK", 7,
     "辨析人机角色/时间/社会三层边界，提出Humagent人机协同模式与中文数据短板，守住认知主体性，观点完整但略偏综述", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNTUxNDQ4OA==&mid=2247484186&idx=1&sn=68961e3dd2d9293c7bedbbf8324d90ab",
     "《关于AI的一些杂谈：应用、机会、潜力、代价》", "THINK", 7,
     "从本地小模型输入法切入口谈AI平权与个体机遇，提出黑白名单信用穿透、人人皆平台，独特民间视角但行文较散", "ai-r99-e"),
    # 第2批：AI前沿趋势/冷思考（OTHER）
    ("https://mp.weixin.qq.com/s?__biz=MjM5OTMxMzQ0Mg==&mid=2650497202&idx=1&sn=07bbb42f1eb626a2c7a8d4f1101cff5c",
     "人形机器人进厂打工：99.9%成功率背后，泡沫、机会与冷思考", "OTHER", 9,
     "只摆数据不讲故事，拆穿99.9%质检demo的经济性造假、仿真器低头隐忧与IPO估值泡沫，给求职者实在建议，冷思考深度佳", "ai-r99-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk5MDY2MDA0OQ==&mid=2247487330&idx=2&sn=054028c85937ba64b405627f9492545a",
     "具身智能模型路线与各大厂趋势研判", "OTHER", 8,
     "系统拆解物理AI通用大脑-世界模型-VLA三层快慢架构、三阶段演进与数据瓶颈，研判大厂格局与落地节奏，趋势深度研判", "ai-r99-e"),
    # 第3批：多模态前沿（UNC）
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzgxOTY4Ng==&mid=2247489142&idx=1&sn=fc6b932962fc3768e0a0bb5d9afa911f",
     "深度解读 HounsWorld：从“任务映射”走向多模态医学“世界模型”", "UNC", 8,
     "严谨剖析3B参数多模态医学世界模型的隐式状态建模、连续Token流与伪帧构造，含消融实验与批判性局限分析，多模态深度解读", "ai-r99-e"),
    # 第4批：AI原生产品实战复盘（CASE）
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTI3NDY1OQ==&mid=2247543821&idx=3&sn=3ba9a9c17ea13dcd92c9d04d747fcd8c",
     "张江社区AI原生产品从需求洞察、设计决策到开发落地的完整实战复盘", "CASE", 8,
     "完整还原两天做出上线系统的需求拆解、与AI拉扯、被砍点子与技术运营分界，一人+Agent可复用方法样本，主体扎实", "ai-r99-e"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
