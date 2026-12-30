# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # AI视频/漫剧：分镜+提示词+微动全链路
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjQ0ODIxNQ==&mid=2247483980&idx=1&sn=6e18e3951191ef42253053c56b545da7",
     "AI漫剧完整生产流程：从剧本、提示词、图片、分镜到成片，每一步工具+实操步骤", "CASE", 9,
     "七步全链路拆解漫剧制作：人设卡锁定角色一致性、提示词固定为锚定词+场景+画风+负面词、静态图微动替代全动态降低翻车率、剪映配音字幕封装；每步给商用与开源两套工具及避坑(画风词不换/微动幅度低/版权授权)，新手轻量与工作室私有化双路线，扎实可复用", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NDI0MjAzNw==&mid=2257488821&idx=6&sn=d3d1abe73cdc4e66ed6b329b4b7beb1a",
     "6步工作流5套提示词模板｜AI视频动漫制作提示", "SKILL", 9,
     "六步流水线(剧本→人设→分镜图→分镜视频→配音配乐→剪辑)配5套可直接复制提示词模板，讲清文生视频vs图生视频提示词差异与按模型选策略(Sora段落式/Runway结构化/Kling时间轴/Veo物理具体性)，含先测3张再批量扩图等实操细节", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDM5OTY4NA==&mid=2247484180&idx=1&sn=389daba6a738952155dee005527bdb78",
     "解放双手！WorkBuddy剪映7步实操教程：脚本、分镜、素材、字幕交给AI（附指令）", "SKILL", 8,
     "把一篇文章变60秒短视频的7步自动化流水线：建标准化目录→口播脚本→拆镜并匹配素材→配音字幕→剪映组装时间线→沉淀可复用模板→质检归档，每步给产出物与规格(9:16/1080P)，换主题即可复用的工作流思路清晰", "ai-r102-d"),
    # AI绘画提示词与风格控制
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQyMzE4NA==&mid=2247484033&idx=1&sn=93934cd15db75de59329c9ba811f4faf",
     "做漫剧必知｜AI生图提示词万能框架！", "SKILL", 9,
     "提出风格+构图+主体+动作+场景+光影+细节+质量词八要素公式，并逐项细分为风格5维定义、构图4维(画幅/景别/视角/构图法则)、主体4维、光影4维，附质量词与负面词速查区，把提示词从想到什么写什么变成结构化拼装", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4ODQ3MDYxMA==&mid=2247484255&idx=1&sn=51f7318460cc9aab9890d0f734663b2e",
     "AI绘画提示词万能公式：新手照着填就能出好图", "SKILL", 8,
     "五段式公式(主体→服装→场景→光线→风格)，用同一条橘猫提示词演示只替换风格段即可切3D/写实/国潮，附逆光/侧光/丁达尔光等光线速查；提示词可直接粘即梦豆包可灵。文末回复关键词领合集轻微导流故扣分", "ai-r102-d"),
    # 数字人口播/直播搭建
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDUwNzMxOQ==&mid=2247483761&idx=1&sn=ce3eb1e383c43a01bac16ed35102b93c",
     "不用真人出镜，一张照片就能做口播视频！HeyGen数字人保姆级教程", "CASE", 9,
     "程序员亲测跑通的完整流程：注册→新建虚拟形象(上传照片要点与AI生成肖像提示词)→选音色/克隆声音→贴文案设手势语气生成视频，逐项对比免费版与Creator/Pro的水印、积分与克隆权限，附Visa卡境外支付与取消续订踩坑", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNzM4ODU4NQ==&mid=2247484576&idx=1&sn=4dbe0c3e941f215b2382fc85312dc4fb",
     "终于有人讲清楚了！WorkBuddy制作数字人口播视频一键生成视频（附完整教程）", "CASE", 8,
     "八步核心+两条路线(Flova/阿里云百炼万相wan2.2-s2v)：讲清WorkBuddy调度与对口型模型的分工、连接器安装≠授权≠会话启用的坑、先定稿再录音与先做5秒样片验长相口型、逐项验收优先局部重做以省额度，可复制指令齐备", "ai-r102-d"),
    # AI配音与声音克隆
    ("https://mp.weixin.qq.com/s?__biz=MzU1MzUxNzA3MA==&mid=2247486983&idx=1&sn=767587689741c4d513cba70c1c13e9a0",
     "12.9万star的配音神器，3秒克隆你的声音，VoiceStudio上手：克隆声音视频配音，一篇讲透", "SKILL", 9,
     "本地开源配音工作台实测：一键安装包与10GB硬盘门槛、3-15秒干声克隆与Voice design文字造声、Dubbing转写→翻译→分配音色→导出四步视频配音；特别强调参考音要干燥、克隆他人需授权、默认引擎权重CC-BY-NC禁商用两条红线", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MjIxNTQ2OQ==&mid=2247501597&idx=1&sn=f43053e0fb5c52e17d0685b7cf2b307b",
     "AI配音的性价比之王来了！MOSS拿下语音克隆榜第2，我用它给真人演员测试配音", "OTHER", 8,
     "AI视频作者实测MOSS三模型流水线：Voice-Design定音色→TTS-Pro演戏→Flash批量旁白，用民国女青年/晚会主持/粤语老板娘/日英韩多角色台词验证情绪张力，附可直接复制的人设提示词与拼音读法、[pause]停顿控制等细节", "ai-r102-d"),
    # AI音乐创作
    ("https://mp.weixin.qq.com/s?__biz=MzI5MzIyMzQ5Mg==&mid=2650616239&idx=1&sn=80cf598848d6e2cec4cce8f4ac5cacc1",
     "零基础学AI音乐必看！9大类SUNO提示词，终于整理全了！", "SKILL", 9,
     "按人声质感/乐器质感/场景氛围/结构控制四维拆解SUNO提示词组合逻辑，每组给英文指令+解说(如Gritty husky避免电音塑料感、Organic去除电子味、[Chorus:HeavyDrop]控制高潮)，并附元标签、音乐类型、唱法、乐器中英对照速查表", "ai-r102-d"),
    # 封面/配图/海报生成
    ("https://mp.weixin.qq.com/s?__biz=MzI2NTEzODQxMg==&mid=2247483789&idx=1&sn=ff3acb9e8d8fb03a13de12b8c4a4c7c0",
     "普通人用AI做头像和海报，看这篇就够了", "SKILL", 8,
     "5个免费工具选择表+6个可填空模板(头像/海报/封面/产品图)，核心句式谁+什么+风格+背景，点出3个新手坑(别让AI写中文字/提示词别太短/先用免费工具)与30分钟一条龙流程，文末关注导流轻微故扣分", "ai-r102-d"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MDgyNjM3OA==&mid=2247483913&idx=1&sn=0221dff90ca587a9206e47f022960e00",
     "没用过AI也能一秒看懂！打字就能做PPT配图和海报，小白4步学会谷歌画图神器", "SKILL", 8,
     "Nano Banana零基础4步法：先看效果→按画谁在干嘛/在哪什么光/放哪要啥画风/引号加字四空填写→打字改画圈挪涂抹换三种局部微调(每轮补『其他保持原样』)→抄2句模板直接用，配图示例直观，适合PPT配图与海报小白", "ai-r102-d"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
