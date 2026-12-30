# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 知识号深度案例 / 数据与变现判断（本轮核心新角度）
    ("https://mp.weixin.qq.com/s?__biz=MzIyNDc3NTY1Ng==&mid=2247483808&idx=1&sn=f9fadf2d63d7a8b1c65a3367384d2518&chksm=e9f5d8cd67d1ac674c018735f9a6df24b45ad4bd08aae3ebd5e07ee0e3ec215825d3c5eebdcf#rd",
     "我把腾讯ima知识号研究透了：普通人靠存量知识收订阅，这条路到底能不能走", "CASE", 10,
     "翻5个真实案例(老教授/精品律所/省统计局/法律博主)给出结论与依据，附公众号vs知识号六维对比表、订阅定价区间与5步最小路径，知识号变现方法论最完整", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDg0MTkzOA==&mid=2247507547&idx=1&sn=1cd46a9ed4b2c34ef751014ef5f1f66e&chksm=c3928187e9cad95d7bdd02c786440e4e6cfabef5cdc061af3f9f17b19a87cb48140deb17495b#rd",
     "他用ima知识号收入好几万，首次公开建库经验！", "CASE", 10,
     "播客《屠龙之术》庄明浩付费知识库大几万收入首度公开，拆解付费库vs单篇付费差异、律所129元Skill库与数学老师39元库，附155订阅/2716浏览真实数据", "ai-r101-b"),
    # 付费订阅 / 内容付费变现机制与门槛
    ("https://mp.weixin.qq.com/s?__biz=MzI2MjM0NDg4Mg==&mid=2247487514&idx=1&sn=05c6d3a6b7d48253b4db2e5464a635d2&chksm=ebc2b2ca5f99bb8f4bd619334a39df4a7f99c2214ba5107c82bfcfdb351b2b1720486f2d7ab0#rd",
     "ima 新出了「单篇内容付费」，门槛降低啦", "IMA", 9,
     "讲透知识号变现新增的单篇付费：本质(卖确定vs卖预期)、2个开通入口、5条实测限制、1%+0.6%费率与60天账期、三档定价法及冷静预期，机制梳理最系统", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjk0MDY1NQ==&mid=2247484111&idx=1&sn=db5264257088f277d52307d5ad02238c&chksm=f14f8964d7edb9f304dee5aab651040d87a299073ff1ff413fd38fb2b206d55f5684decd0876#rd",
     "从入门到变现！WorkBuddy+ima保姆级攻略：把一次性内容做成AI知识服务", "IMA", 9,
     "以认知升级(被调用次数×知识质量)立论，拆解知识号变现3档路径、公众号菜单接入知识号做答疑私域承接、原子化知识单元与5技巧5避坑，变现体系完整", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4NDU5NTUxMA==&mid=2247484229&idx=1&sn=78d254b7954d990eb90e1c3304a7134d&chksm=ea40ec53dd2d1126ad58954642b70aed1e05ff675b2d6dd218bde608c958c580707db86ef458#rd",
     "把你的ima知识库变成收入：ima付费订阅怎么玩，门槛全梳理", "IMA", 9,
     "亲建「宇飞用AI知识库」走通创作者中心两条变现路径，梳理500订阅门槛、365天年费与1%服务费，逛广场看1.8万订阅小学全科库的付费可能性，判断扎实", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MDc3NTgyNg==&mid=2247501576&idx=1&sn=4ea05d83aa73c8524106e37797b61dce&chksm=cff39190784e2e8751be3a177f8bde108756825e4edee4928e836356f061b1a07d9e7fe101dc#rd",
     "ima 新出了「内容付费」，单篇就能卖，我替你试了一遍", "IMA", 8,
     "实测内容付费全流程：与订阅的差异、开通两条件、隐藏入口与「付费库内容不能拆卖」坑、只认文件限制、1%费率60天账期，实操细节丰富；文末有工具导流扣分", "ai-r101-b"),
    # 竞品/模式分析中的知识号变现数据
    ("https://mp.weixin.qq.com/s?__biz=MzY0MDg3MDQwOQ==&mid=2247483804&idx=1&sn=803c1d1eec3eb651716427b293946fec&chksm=f0e8f5e2f6f522a981b5a40598089f91548efbcfa4b6e89fb6faf69fa922b4878efd41a30ade#rd",
     "腾讯ima.copilot竞品分析报告：以知识库为底座的AI工作台", "THINK", 8,
     "深度竞品报告含商业化专章：知识号付费订阅1%抽成、律所129元/老师39元/庄明浩数万元变现案例与10万元号主数据，口径标注清晰，可作知识号变现数据参考", "ai-r101-b"),
    # 公众号 + 知识库联动运营 / 创作者用知识库做内容
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzgzMjQ1Mw==&mid=2247485852&idx=1&sn=84a3a411ac8b30c23f4cd99f18bcef86&chksm=f1e1e666ae12badc2eaaab4b82bfc0850a0775c0d8cdcea60960ab1e4f286e373e8fa15fd167#rd",
     "把162篇公众号文章搬进ima知识库，复盘只需一句话", "SKILL", 8,
     "把自家号160余篇文章批量搬进ima并按七类分文件夹，用后台导出链接清单避8对长文/贴图撞链坑，AI逐篇提炼标题+摘要+可复用写法反哺选题，公众号与知识库联动实操", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDYzNDQwMA==&mid=2247487879&idx=1&sn=66d854050b82e401df736fceeee32c0f&chksm=c3e9404cc62673d0da14d01c893d2fb2439252c677e64e36ae1bef042e477b36985811c3fdf6#rd",
     "我用WorkBuddy+ima知识库，把微信群聊变成一个选题库，太香了！", "SKILL", 8,
     "自媒体创作者用微信群收集选题→ima沉淀→WorkBuddy按主题归类、提炼核心观点、结合账号定位延伸新角度，把收藏变可调用内容资产，创作者用知识库做内容范例", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNjU3NDc3OQ==&mid=2247528708&idx=1&sn=08059458b04682854fddf209d464fad9&chksm=e9c732eaa576a218f1a9609235e8f6c828f9c186d57008b867efe5c2c64479823d6b076b28f3#rd",
     "微信读书Skill+ima知识库：搭建属于自己的AI第二大脑", "SKILL", 8,
     "全职自媒体人把微信读书划线批注结构化存入ima，读书笔记自动转知识卡片再变文章/课程/音频素材，附API Key绑定与去重标签指令，创作者内容资产化可复制", "ai-r101-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxMTc4Njk1OA==&mid=2247484380&idx=1&sn=0feb1167e58240478567a9c2e4ed86a6&chksm=f86b5ea52a519cab6994c0f3358e0fbc01438fb96d0355e096db17fb2e8ab8164aa6f1dcdc98#rd",
     "手把手教你用 IMA 订阅知识库：白嫖别人整理好的公开知识库，还不占自己空间", "SKILL", 8,
     "覆盖订阅知识库与创建知识号全流程：创作者中心认证、公众号/小程序嵌入知识库链接、付费订阅需500人开通、发布知识库与Skill到广场拿曝光，知识号运营入口讲全", "ai-r101-b"),
    # 真实知识号订阅案例与数据
    ("https://mp.weixin.qq.com/s?__biz=MzA4NDIwMTc0Ng==&mid=2247490642&idx=1&sn=8d376958bb23fcabf7483d91b0bc0908&chksm=9e13e162c5cec8c022307395613434f1a4d34f5034c50071cb256dc680870c8d677d300000d3#rd",
     "IMA知识库：税案通告收集 · 订阅指南（带图版）", "CASE", 7,
     "6年1119篇税案通告知识号的订阅运营实例：PC/小程序/App三端订阅、@知识库提问与Copilot多库叠加、库内分类与权益设计、发现广场曝光，真实知识号数据；服务导流扣分", "ai-r101-b"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
