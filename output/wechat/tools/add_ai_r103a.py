# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 办公连接器与多平台打通
    ("https://mp.weixin.qq.com/s?__biz=MzUyOTU0NDU5OA==&mid=2247484381&idx=1&sn=a985235f93d26ce947b29277370a65a5&chksm=fbb96baaec2711870471f21768ca006249f3624ab18754d9262d2ee39b5da2da39aeb121b115#rd",
     "WorkBuddy 打通办公生态：飞书、企微、腾讯文档，一个窗口全搞定", "WB", 10,
     "拆解腾讯文档/飞书/企微/QQ邮箱四大连接器配置与读写推送，附竞品周报、客户信息一体化跨工具链路及权限Webhook避坑", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTUwNDc3Nw==&mid=2247483893&idx=1&sn=e6ca7f6e0fd769ef728a959f51575bb6&chksm=f517e94ee09da63080b37bdf144074999abac911cd01c2dbab087d17debc7e21668f21ab3d2a#rd",
     "WorkBuddy + 腾讯文档：文档变成能对话的知识库", "WB", 9,
     "区分连接器与企业版资料库身份，三步扫码授权，横向对比WPS/飞书/Notion，落地找得到答得上存得回的知识复利闭环", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjcxNDA4OA==&mid=2651904477&idx=2&sn=7225c2443c798d9f2ef4761a2daf5b83&chksm=8094043ad47a51c2ba428ad50423b630baf9f1c5af69bee1624d3c9ee735a40d90c85f0a85e9#rd",
     "从0到1带你速通WorkBuddy + 腾讯文档AI工作台，开启Office办公新范式", "WB", 9,
     "以培训PPT串起腾讯文档AI工作台与WorkBuddy连接器打通、人机双写选中即改、Agent协作及定时任务自动更新月报", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODA1NzY2Mw==&mid=2247484194&idx=1&sn=d9a29ed4088c38088f09bb8642ad2852&chksm=f5419b397befdecfcfddae7fb568fc99f1f43934b44e392188f716614d3b0227ca7d22139d43#rd",
     "保姆级WorkBuddy腾讯文档教程，手把手带你搭建全自动工作流", "CASE", 9,
     "腾讯文档作真相源、WorkBuddy工作台跑流程、云函数做通道三层架构，素材打标与拆萃反哺验证内容飞轮，零代码搭选题库", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk3NTIwMDkwNg==&mid=2247486979&idx=1&sn=ae3237e0b2f945ae67b8254871a4613d&chksm=c55811bd889ae4da7f8850ec47b314b06ea83188ee6aae67a1677d3660f183f291ae6fc97705#rd",
     "WorkBuddy+ima教师实操系列⑭--我用 WorkBuddy 和 ima 知识库，为孩子搭了个错题库", "IMA", 10,
     "启ima连接器按P0-P7跑通拍照识别、22列结构化核对、自动排复习与A4打印，真实试卷机器校验105项人工30项全通过", "ai-r103-a"),
    # MCP 自定义连接器与跨软件协同
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTI0Mzk5OQ==&mid=2247484832&idx=1&sn=625bd31852ef0d623fc3ea9a5671010f&chksm=f1cea7bb6c2d30875fcc7b97e57c1e60d8a2f01424a5e49a32f56b9ae6b51b5bcadcb8f0c649#rd",
     "WorkBuddy 实战：用 WorkBuddy 接入剪映官方 MCP，完成多轨剪辑与画布创作", "WB", 10,
     "官方指令一键配剪映MCP与技能，A2A分工、30项工具六模块、四类剪辑实战与提示词速查，附云环境及防火墙排查", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDc3ODA1OA==&mid=2247484130&idx=1&sn=5008376d46b58ab9b6a9b42f56598629&chksm=c50b877a8514048453d99a901fcbc0ffac101b9972e58beb2cdcf587fb6cb20096d6111b51ca#rd",
     "手把手教你用 WorkBuddy 接管 CAD！海贝 MCP 从加载、配置到实战出图全流程", "CASE", 9,
     "HBMCP一键写配置与Skill、CAD侧启动与信任核验、按需加载153项工具，四类对话出图及重启多开撤销边界避坑", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDMyMDM2MQ==&mid=2247485248&idx=1&sn=292895907c8f7a1e59b41b256419f25a&chksm=f28459d2ac37c3cd52a8daae3c7845953a040db727323dc8987e5acd74cb7345b3d6f732fa5a#rd",
     "在 WorkBuddy 中接入中国财税知识库 MCP，启用一个专家团和一项财税技能", "WB", 9,
     "连接器接通财税知识库、召唤法规查证专家团、启用引文审校技能的三段组合，点明新任务须单独启用连接器这一关键易漏点", "ai-r103-a"),
    # 综合实操中的连接器与生态打通章节
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTgxNDQ5Nw==&mid=2247484680&idx=1&sn=ae0d3e48075ab0a932c2c41fc75437bd&chksm=ce3a2f95d2a88d13f94aea99c2bbaa3d657d3047665f292bf087a41e7423aa27cfb1120509bf#rd",
     "WorkBuddy 完整实操教学：工程从业者如何用好AI Agent办公工具", "WB", 8,
     "面向工程岗串联安装权限、模型选择、飞书企微腾讯文档连接器与定时任务，附项目工作台、出图与Excel/PPT三案例", "ai-r103-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzUwOTQwNTUzNQ==&mid=2247497101&idx=1&sn=ab753f6ec5e854c422c5f21427f1858a&chksm=f810665c30382d6558c820ed9defbb9321092dd1b243171e5f8b58c04e09be3306c55bda9ca6#rd",
     "WorkBuddy 从入门到精通(01)：从下载安装到做出第一份 Excel 报表", "WB", 8,
     "拆解助理绑定微信飞书钉钉、ima连接器直取知识库、每日AI早报定时与资料库，两段提示词实测44行报名表清洗报表", "ai-r103-a"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
