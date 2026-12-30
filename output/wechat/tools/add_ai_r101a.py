# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 企业微信联动 / 跨工具团队协作（本轮核心角度）
    ("https://mp.weixin.qq.com/s?__biz=MzU4Mjg3MDAyMQ==&mid=2247636701&idx=1&sn=1369f0c2ac7bb7522b2a3352003c5855&chksm=fc264b28829b7d21a0c0fde700e372f05006e810b0e9a5d9fd1ee0e992ba929f2316a38bedfe",
     "当 WorkBuddy 打通企业微信：协作到底能省心多少？", "CASE", 10,
     "编辑部真实实测企微双向打通：群聊记录按选题梳理成结构化决策、桌面端接续检索核实、结果回发群，并拆解统一身份权限边界、可观测中心与沙箱/删除保护，团队协作落地扎实", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4MDQwMzk3OQ==&mid=2247599577&idx=7&sn=5850330b388da6be5beaca95c5f5f895&chksm=ea9890ac54dc5390b18c658f3c1947bdba38cd2b12071ce022cb1241c715d1914201ead918ed",
     "腾讯“王炸组合”合体！WorkBuddy正式入驻企业微信，一手实测来了", "CASE", 9,
     "一手实测企微机器人同事入驻通讯录：@派活带上下文执行、权限边界与资料读取范围、删除保护与自动备份、可观测中心审计，并讲开放平台上把行业Know-how封装成技能供同事复用", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NDMwNDY1Mg==&mid=2247484756&idx=1&sn=0e96d2e465d7215b84e31236547e914c&chksm=f5e96c94f7a89fa72a7d67f7212013111876b9f22f136fb45387284ec12fccf7c462c2f59f78",
     "已经在用企业微信，WorkBuddy 联合版多带来了什么？", "CASE", 9,
     "围绕团队日常给出六类可复用协同场景：群消息落表、团队日报、异常带依据交负责人、微盘方案复用、故障经验沉淀手册、会议录制转知识资料，完整串起信息来源与成果去处", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5MTcyNjMwNg==&mid=2471404241&idx=3&sn=0cd866797d13c1ad42cc3d001e5b7da1&chksm=875fa889130b23a055b515f392a9aee878715cf585b6c802e8e677fbbc392ef13357e1123f3d",
     "WorkBuddy 接入企业微信教程：企业微信机器人三步配置，手机端下发任务", "WB", 9,
     "按官方文档拆解移动端App/微信助理/企微机器人三条路差异，企微机器人可为团队群@机器人并全员共享结果，含Bot ID与Secret配置、可见范围、长连接排查与远程任务边界", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4MjE2MTE0NA==&mid=2247483854&idx=1&sn=552a0509c6d859f5cc56459ab1ddadf1&chksm=f2ed49a4f2242f330c87e3d2405b58e3f5343440fd68e2848161ba1de7b78fb74113c79582dc",
     "企业微信 × WorkBuddy 正式合体：AI 从个人工具升级——教程版来了", "WB", 8,
     "官方联合发布教程版：企业管理员统一分配名额与AI用量权限、离职收回，团队经验沉淀为销冠/汇报/项目Skill供多人复用，项目看板与商机跟进场景具体", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NDMwNDY1Mg==&mid=2247484866&idx=1&sn=4646cdf05a2853601a1eaf1889aa007b&chksm=f561478217dfa06a2a1ebf891cd287dda839890a701afed80f9f478a06b841265ed355246de7",
     "连锁门店每天发生那么多事，企业微信 × WorkBuddy能帮餐饮总部接住什么？", "CASE", 8,
     "以连锁餐饮为例拆解总部-区域-门店三级协作：例会事项时间线接续、顾客反馈跨店归集、采购对账差异核对，成果回写微盘与智能表格供团队复用", "ai-r101-a"),
    # 团队知识库协同 / 共享与权限
    ("https://mp.weixin.qq.com/s?__biz=MzA4NjIwMjYwMg==&mid=2648450231&idx=1&sn=09ec5d67ce5c85062bfe0954521a202a&chksm=86c2fb4a83f28f58c4dd12af5f182dec01bd97fec4ed59eda4963d415c5d25e9acb8a7cefeca",
     "WorkBuddy -资料库【企业版】", "IMA", 8,
     "企业版资料库官方能力说明：团队空间与权限档位、人与Agent同权限不越权、MD审阅与AI修订可回退、多人协同编辑HTML与CSV唯一数据源，讲清共享边界与积分计费", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5MTcyNjMwNg==&mid=2471404070&idx=2&sn=3ecee95ce70779d4bdd4783a3147bb5a&chksm=87f33f760366faf583511d4cf5ec30f147fc6d99dc97a55c518e74fc096cb1b794f76964eb8f",
     "WorkBuddy 搭建个人知识库教程：资料库入库到技能复用三步走（附官方步骤）", "IMA", 9,
     "按官方文档讲清多人多Agent协作的团队空间与权限、AI修订审阅、多人协同编辑，并给出入库-提问-技能固化复用闭环及谁发指令谁扣积分规则，团队共享视角明确", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTUwODQ0NA==&mid=2247484334&idx=1&sn=ab2df1ee46d46232818f7338f8d59bb2&chksm=f5f25df75dd74a0c41a3e1fd82edcf3654caccb2864ffd93d72cc87e851c031af5d6dc300cb8",
     "WorkBuddy 从零搭建 AI 办公工作台：知识库 + Skill + 连接器完整实操教程", "WB", 8,
     "把业务规则/模板/台账纳入项目资产并封装部门周报Skill，特别提示企业版公共授权适合团队共享服务、个人授权不作共享凭据，多人协作按版本权限配置", "ai-r101-a"),
    # 多端协作 / 项目制多人复用
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTM5NTQzMw==&mid=2247484485&idx=1&sn=4c45198b13f95ce55aaaa5997f225f57&chksm=f58147be0f02f38c20cbd0a47d70dd92fdbee75aef6b26f1c25dfa920c1d02bb19bd01b5f172",
     "WorkBuddy 多端同步多人协作：可能是 AI 工具今年最实用的一次进化", "WB", 9,
     "拆解云端/本地任务跨端接力、项目+任务两层结构、多人协作需先进项目再单独进任务加协作者、共享前核查敏感内容，直击团队协作最易踩的权限坑", "ai-r101-a"),
    # 腾讯文档 / 微信生态联动
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTkwODA3MA==&mid=2247486046&idx=1&sn=2b7f891dbbebbe4833aa3a641d7b965b&chksm=f121a430e3e94289fb33afb5a793c21764938e3a4979e17e528e7acd835acf2bf61faf661526",
     "腾讯文档 x WorkBuddy，玩转在线文档！！", "WB", 8,
     "授权后语义搜索定位云端报告、添加至任务提炼摘要、表格筛选输出Excel、产物一键回存腾讯文档，并用小程序移动派活串起找资料-AI协作-存回沉淀闭环", "ai-r101-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxODE5NTcyNA==&mid=2247487206&idx=1&sn=af88914244773a6fb0e628df85fdb3b5&chksm=c0e9b4963189ae738d968d373677c9fb3914a3f0273f466af62098dda65a1b425b2c52fe1d07",
     "微信加个 WorkBuddy助手，聊天记录一键分析归档，附全流程使用教程", "WB", 8,
     "微信助理扫码绑定后转发群聊/客户材料由WorkBuddy总结归档，附单位背景资料上传资料库供下次写材料复用的团队场景，微信联动步骤截图完整", "ai-r101-a"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
