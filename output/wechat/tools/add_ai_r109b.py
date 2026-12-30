# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 去AI味 PPT / 可编辑产物 / 六步实操
    ("https://mp.weixin.qq.com/s?__biz=MzcwODMwODQ0MA==&mid=2247485329&idx=1&sn=5af020826cf3d0b2c8d4ea72f32b10b7&chksm=f40b7c5480fe87463c59ea9eb208e3c1f9ec90d8ad3f33d2697aaa3f9f2e1422dd1f6ff6117e#rd",
     "手把手教你用WorkBuddy做去AI味的满分PPT(并沉淀成专属的Skill)", "WB", 10,
     "六步：Ask盘点素材、挑战者追问受众决策、Plan出观点句大纲、调PPT专家与风格技能、禁编造留占位、沉淀Skill", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjAxMzI0NA==&mid=2247484182&idx=1&sn=82a152c40f00028390c255ecab0ab700&chksm=f550c77f3685a09cc167ec77ad5aeba7b14da4434e9db915d9476ab56606ab2749c18224b881#rd",
     "WorkBuddy 生成 PPT 全流程实操教程", "WB", 9,
     "六步：点制作PPT入口、需求写六要素、选工作空间、接受边做边问、先看标题页数再改字、改稿一次一事，附验收五条", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMzAxMDY3OA==&mid=2247484089&idx=1&sn=a9455a834f3e5535a2da432e56896529&chksm=fe856584507d4b65c0e3dd3c1e6c7f652afa22ee3f842b9713e3ea508ebb0ff1032bc0d8b643#rd",
     "10分钟做出高级PPT!WorkBuddy保姆级实操(附完整Skill)", "WB", 9,
     "装归藏杂志风Skill后以真实素材建文件夹，一次说清风格页数主题色出HTML网页PPT，附三处自检与演讲者视图", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTgyOTU2OQ==&mid=2247488834&idx=1&sn=311d9bbea364726e57c6fbfec64d87cb&chksm=cebecde7b3d120bbd0743ffc83f45d61849fb2a72f3dc4a9c7aa86273bd5f0bd1cebe0079ae4#rd",
     "WorkBuddy 真香!轻松做出无 AI 味 PPT", "WB", 8,
     "三步去AI味：定受众卖点搭框架、注入个人表达风格、上传真实素材禁编造；先出一页定风格再封装成Skill", "ai-r109-b"),
    # 公众号排版美化 / 一键复制HTML / 草稿箱
    ("https://mp.weixin.qq.com/s?__biz=MzAwMDk3NzQyNA==&mid=2247486852&idx=1&sn=cd984f87334a0ae5f341c7636c84b3e5&chksm=9b933340a4b588d8ac72997fe0380322e3e0a821bdfb57634e6df58be75b680e1375eedc4660#rd",
     "教你用Workbuddy实现公众号文章精美排版", "WB", 9,
     "拆gzh-design六主题与校验脚本，给npx与SkillHub两安装路径、排版提示词和一键复制，提醒慎用自动推草稿箱", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQ0Nzk0MA==&mid=2247484337&idx=1&sn=03a17b6e4c4d8c15bfe4f9bf3974776c&chksm=f2a7fae1bf1deeb5c368c7c2aa9a164fcc949bc828c65a75643d98e6c307d65193d611ebed71#rd",
     "一个神技能:用 WorkBuddy 美化公众号排版", "WB", 9,
     "对比mdnice与gzh-design语义排版，给Git Clone安装与正文不改的调用Prompt，辨析AI排版不限流", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTQ5ODYwMA==&mid=2247483659&idx=1&sn=7e0d388f5ca10db9529ba15072e3b06f&chksm=f5010c01d4887e79f15fb704860e5e16bad772fc1611ac3212d9c29505a1c78d6f628acb15d2#rd",
     "用 WorkBuddy 公众号 Skill 一键排版并发布到微信公众号草稿箱", "WB", 9,
     "基于wechat-publisher：配凭证与IP白名单、Markdown写title/cover，给图床上传只存草稿指令与排错", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDIyNjc4NQ==&mid=2247484160&idx=1&sn=56cbe9bfc39f51e16c8633a8ee84da56&chksm=f2640b6d7f72a06daed441118c5b187e143108058a26eb333df92442654c11ad44e5de6043ae#rd",
     "太丝滑!给WorkBuddy装上排版技能,2000字的排版2分钟搞定(附带教程)", "WB", 8,
     "按三条硬要求让AI筛选排序排版Skill，喂对标文提炼字号行高加粗风格画像，固化加粗≤8处整段不连续等4规则", "ai-r109-b"),
    # 短视频脚本 / 视频生成 / 短剧自动化工作流
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTUzMDc3MA==&mid=2247483924&idx=1&sn=be30081d94e230e0ac27b4f76e5bdd73&chksm=f2fcea33212e80ab0f45ff5de3e3a5b5573e6f922560248a9f8c854280da85caf87fcf42ab50#rd",
     "终于成功了!我用WorkBuddy搭建了一套短视频自动化工作流【附教程】", "CASE", 9,
     "两Skill串起文章转45-60秒口播稿、口播稿生成剪映draft草稿，拆四步与授权并注明人工复核", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDM5OTY4NA==&mid=2247484288&idx=1&sn=7cf690aa609181ac8d5f94d29f82e805&chksm=f2695f1c70afaf231baee32a2366cf9f6c266bce0bbcc637ab6211e55b9904dbfe43ebaac20d#rd",
     "一个人一个团队!用WorkBuddy搭建AI短剧带货工作台:剧本、分镜、字幕、剪辑全搞定!(全自动化)", "CASE", 9,
     "七步搭短剧带货工作台：建目录、拆爆款结构、卖点融剧情、出分镜表与字幕、AI写脚本由FFmpeg本地出片零Token", "ai-r109-b"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxNDc3MDg1NA==&mid=2247494039&idx=1&sn=a94a03301c1958663cd576ef40dc5969&chksm=c0c9b0b7ed580b8cec1ec1adefe995859b29b7405a5e9e2bc4fa065eb2fa6ee19e2bebee0b68#rd",
     "不写脚本、不做剪辑,教你用WorkBuddy生成学科微课", "CASE", 8,
     "三步做微课：写含用途基调与分镜脚本的视频提示词、确认时间轴旁白、调视频生成专家走Remotion出片并二次打磨", "ai-r109-b"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
