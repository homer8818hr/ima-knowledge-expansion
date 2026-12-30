# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 知识管理工作流 / 第二大脑搭建
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MDY5NjY1Mg==&mid=2247484761&idx=1&sn=eb1694590757ee2061a2f60bb528a1b2",
     "从0到1 构建AI 知识工作流,Obsidian笔记入门", "SKILL", 10,
     "拆解Obsidian+AI知识工作流:frontmatter五字段、目录与入口笔记、raw/wiki/output三层架构,附日记周报、读书笔记、调研、写作四条可落地AI工作流与九个坑", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NDUxMTUxOQ==&mid=2455291485&idx=1&sn=691fa0dcfe2cc8a55875f33de03fdb8d",
     "如何通过AI辅助高效构建个人知识体系-并持续进化-构建学习实践复盘的完整闭环", "THINK", 10,
     "人月聊IT用AI建目标驱动的个人知识体系:先修依赖与多视图建模、规范驱动人机协作、学习路线按掌握度重排、演进提案由人审核回写", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MjUxNzczNA==&mid=2247487611&idx=1&sn=d08f05441c1c09c0cc18422f8775d50b",
     "手把手教你用 WorkBuddy,3 分钟搭建会自生长、越用越懂你的个人知识库(附提示词)", "WB", 10,
     "阿西实测WorkBuddy四步建自生长Markdown知识库:sources/wiki/index/log目录+AGENTS.md规则,导入自动建双链、问答反哺、每周定时体检", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzODY1MDgwNQ==&mid=2247489270&idx=1&sn=ca06e11c7af0d963bb9097110307cae5",
     "微信读书 Skill + ima 知识库:搭建属于自己的 AI 第二大脑", "IMA", 9,
     "陈子页用微信读书Skill+ima Copilot建读写库:两分钟装Skill绑API Key,自动拉取划线生成结构化卡片、Mermaid阅读看板与讲书播客", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjQ0OTk0OQ==&mid=2247483976&idx=1&sn=d9374260d46b21f71a30ddaff3925e72",
     "读书不再读完就忘,我的ima知识库阅读方法论全公开", "IMA", 9,
     "扶摇打通微信读书Skill与ima,按《如何阅读一本书》四层框架做基础/检视/分析/主题阅读,自动输出思维导图、PDF与个人阅读档案", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2OTk1NzQ3Mw==&mid=2247486064&idx=1&sn=256c4050ccc7fd202d70e0eda9589768",
     "AI时代,强烈建议你尽早搭建知识库!(附实操教程)", "THINK", 9,
     "zhutian用flomo记碎片、ima收集检索、Obsidian存读书笔记三分法,读完书把理解复述给AI生成复盘笔记,强调知识要能随时被调用", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTAxMDQzNQ==&mid=2650721647&idx=4&sn=b361370d97e20de417bc79ff57fc3a16",
     "【干货】从0搭建AI个人知识库,普通人也能做!零代码,coze办公软件就能搞定(附完整教程和提示词)", "CASE", 8,
     "刘阳玉零代码Coze+智能体+飞书方案:建知识库、设只答库内内容的私人管家智能体、发布飞书机器人,附五条入库、迭代、复盘提示词", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMjQ0Mjc4MQ==&mid=2247486170&idx=1&sn=ebc17b98b757c3a7a4e7d5ffca0a4bd7",
     "WorkBuddy接上ima知识库太好用了,个人知识体系自己干活了!", "WB", 8,
     "实测WorkBuddy连接ima知识库:授权后两种引用方式、产物回存闭环,附资料综述、写作素材、学习笔记复盘等高频场景与四条使用建议", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzE2MTE4NQ==&mid=2650058516&idx=1&sn=c608d4d84f21e7947644b3c16de10644",
     "别让AI“猜”你的心思:一篇给初学者的提示词写作指南(附30条即用模板)", "SKILL", 8,
     "提示词公式=角色+任务+受众+约束+格式,四个技巧(给例子、先想再答、版本迭代、让AI先问你),附公众号、纪要、周报等30条模板", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4NDU5NTUxMA==&mid=2247484404&idx=1&sn=aa170b8d412aee3385b1ca386c1544c7",
     "微信读书 WorkBuddy ima,手把手教你把微信读书笔记搬进个人知识库(超详细保姆教程)", "IMA", 8,
     "宇飞保姆教程:微信读书设置里复制安装指令与API Key发给WorkBuddy,测书架、拉取《朴素之道》划线与想法,再导入ima知识库指定文件夹", "ai-r115-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTc4NTQ0MA==&mid=2247483973&idx=1&sn=46badd26c46e4502a1cefae15d112b88",
     "AI 写作方法论 03别让 AI 自由发挥:把作者的取舍变成 AI 能执行的指令", "SKILL", 8,
     "小竹写作专栏:用单章意图卡(目标/冲突/视角/信息增量/伏笔/钩子+禁写清单)约束AI续写,先出节拍骨架由人确认再扩正文", "ai-r115-c"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
