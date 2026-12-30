# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 新功能实测 / 踩坑（近3个月，契合"最新/踩坑"）
    ("https://mp.weixin.qq.com/s?__biz=MzcwODUxMjczNQ==&mid=2247505033&idx=1&sn=5a0d10fb02e695a09440807417cacccd",
     "WorkBuddy 更新真香！4个刚需玩法实测教程，一次讲透", "WB", 10,
     "亲测5.11.3四项新功能：跨电脑数据迁移(需同账号在线+同步坑)、浏览器控制抓取小红书、电脑控制虚拟桌面、会话分组与辅助任务模型，每项附入口截图与踩坑解法，新功能实测稀缺", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMjQ2MDMzNw==&mid=2247487801&idx=1&sn=5daa5744cd54f780fcc38c8cc80b24c3",
     "WorkBuddy电脑操控实测：这5个坑，我替你踩完了", "WB", 10,
     "汇总第三方实测能干的三类活与5个真实坑(虚拟桌面重启/微信挤下线/验证码认不准/陌生软件迷路/打退堂鼓话术)，给出带截图SOP三要素与官方4条安全线，踩坑视角独特可复制", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNDUyODk3OA==&mid=2247483833&idx=1&sn=46b6e702e05def817d51077f8bdce015",
     "WorkBuddy打通微信的4种玩法·照着挑不踩坑", "WB", 9,
     "对比手动转发/Computer Use/微信助理/wechat-cli四条路的门槛、速度与实测耗时，逐条给开启步骤与隐私红线(wechat-cli首次适配38分钟)，附三句话选择清单，方法论+避坑扎实", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMTc1NTU1OA==&mid=2247487306&idx=1&sn=67114ab6dbc33a12a23eda2b6277024d",
     "WorkBuddy实操：智能体接管浏览器手把手实战教程（附提示词案例）", "WB", 9,
     "浏览器控制三场景实测：批量抓B站文章、每15分钟自动比价、热门选题挖掘，含插件安装开关坑、Edge直连与完整提示词，并强调AI执行人审核的边界，实测具体可复用", "ai-r99-a"),
    # Skill 搭建 / 深度可复制玩法
    ("https://mp.weixin.qq.com/s?__biz=MzUxNzkwMjc1MA==&mid=2247488347&idx=1&sn=451a573456595dfd09a675e05026c089",
     "WorkBuddy微信读书Skill：搭建自己的AI伴读助手（附教程）", "SKILL", 10,
     "微信读书Skill从API Key授权到3条验证指令全流程，强调npx取代旧zip安装与Key保密坑，给出跨书观点整合/知识盲区/知识框架/8类创作提示词与月度自动任务，深度可复制", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMzA2NDUyNQ==&mid=2247491960&idx=1&sn=b66f51233313d863c688a0f7a7c54498",
     "教师全场景AI智能体搭建——WorkBuddy技能（skill）使用与自定义", "SKILL", 8,
     "讲清Skill四要素与找/看/装/用四步，并以教师备课助手为例拆解自定义Skill的角色/输入/输出/约束四块写法，附完整创建指令与测试迭代流程，Skill搭建保姆级", "ai-r99-a"),
    # 保姆级教程（基础+高级互补）
    ("https://mp.weixin.qq.com/s?__biz=MzU4ODkzNDk2Nw==&mid=2247620087&idx=1&sn=07c40d0d0fd795466fde5420ca3d437f",
     "更新啦！WorkBuddy新手保姆级教程！来了！", "WB", 9,
     "老猫为纯新手写的保姆教程：下载安装、认识界面、工作空间/模式/权限设置，到第一个Word清单、自动计算Excel、PPT、技能与定时任务，每步配截图和可直接复制的提示词", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjU0NDc2OA==&mid=2247484087&idx=1&sn=d5b0e5b4c7311e193922def2f488292d",
     "零基础上手WorkBuddy高级篇：定时任务、人机双写、微信远程与长期记忆", "WB", 9,
     "高级篇四功能实测：定时任务说清三件事并划操作边界、Word/Excel/PPT人机双写、微信远程四步绑定、长期记忆与指令两栏区别，每项附界面截图与提示词，进阶保姆级", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3MjU1MjE2NQ==&mid=2247491937&idx=1&sn=3caf3387be3f813936d3d930a5baddf8",
     "别瞎找教程！WorkBuddy完整学习路线，入门到实战！一篇吃透", "WB", 8,
     "按起步/强化/实战三阶段梳理学习路线，覆盖主界面、Skill、专家团、连接器MCP、飞书实战、小程序接入、外部API与自动化，讲清普通任务/Skill/专家/专家团差异，体系化方法论", "ai-r99-a"),
    # 真实落地案例
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTQxMDY4OA==&mid=2247485321&idx=1&sn=b22f9d76cccd62f4509e9ec6307903c3",
     "不会写一行代码，我用WorkBuddy做微信小程序并上线通过（附实操全过程）", "CASE", 10,
     "零代码做去水印小程序并真实上线：识破AI摆烂、envid与CloudBase后端、体验版调试、换GLM/DeepSeek模型救效果、ICP备案与短信核验全流程，逐坑实录的落地案例", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzQ0ODE0Nw==&mid=2247484127&idx=1&sn=a1c2db68fe5c3d5de4a97269e198410b",
     "企业AI落地到底怎么做？3个WorkBuddy实战案例，拆解FDE完整交付流程", "CASE", 9,
     "拆解FDE从业务诊断到交付SOP的完整流程，含1药网药品对码、制造业售前智能体、工程造价智能复核三案例，讲清Prompt/Skill/MCP分工与人工审核边界，企业落地方法论", "ai-r99-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDUyMDg2Mw==&mid=2247483726&idx=1&sn=a25d2f054dedf5888b5ec8604fdc2d05",
     "WorkBuddy修炼手册：15个AI办公实战案例，从入门到智能体进阶", "WB", 8,
     "以「把重复工作沉淀成可复用工作流」为主线，覆盖个人工作台、ima/Obsidian知识库、Excel三件套、Agent助手、Figma原型、多人协作、邮件与记忆系统，附每案例操作图与要点", "ai-r99-a"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
