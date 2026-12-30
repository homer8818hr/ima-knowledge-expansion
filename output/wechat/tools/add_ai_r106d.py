# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # IMA 知识库搭建四步法与全流程闭环
    ("https://mp.weixin.qq.com/s?__biz=MzI1MjUxNzczNA==&mid=2247487644&idx=1&sn=da7f29775797e194d812ce73d065b776",
     "无痛整理收藏夹！用 ima + WorkBuddy 搭建会自己干活的知识库，3分钟上手教程（附全套提示词）", "IMA", 10,
     "7步搭自生长云端库：连接器授权→01原始/02经验/03成果三文件夹→先放5-10份资料→建关于我与知识地图→真实选题任务→带客观数据与证据等级的复盘→每日简报与月度体检两个定时任务，全套提示词可复制", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjQ5MjgyOA==&mid=2247484586&idx=1&sn=b2293242fddd5a595ca20eab26c26094",
     "WorkBuddy 接入 ima 知识库实测", "IMA", 10,
     "建3库86份资料跑5个Case深度实测：扫码授权看到权限边界、建库改名须回ima客户端、连接器默认关闭需拨绿、提示词四要素(点名库/说清任务/只用库内/规定格式)、用43条资料写带来源简报2分58秒回传37秒，并披露3个真实坑", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzM3OTI0Mw==&mid=2247484493&idx=1&sn=9dbdc855261fb553ad7533415ac66087",
     "「WorkBuddy+ima」个人知识库进阶版（附完整提示词）", "IMA", 10,
     "在资料库/项目库/输出库三库基础上给7组完整提示词：批量导入链接、按类型与时间限定检索、不覆盖式速查笔记、每周素材简报、双库联检生成选题、只出报告的健康检查、QQ邮箱订阅邮件先筛后存，最后接入自动化", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3OTg3NTEzNA==&mid=2247488671&idx=1&sn=ad840c00f74fe2d7d18eaf675165952c",
     "手把手教你用 ima 搭一套真正用得上的个人AI知识库！（附提示词具体流程）", "IMA", 10,
     "以多年笔记方法论讲6要点：从『北极星问题』出发而非按知识分类、只收官方公告与实测一手来源、收藏后补写自己的理解笔记、记录做事过程、用问问ima查关联与Copilot处理复杂任务，强调个人判断不可外包", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjQzOTc4Nw==&mid=2247484637&idx=1&sn=db50b9100ed0ec6ea92bf2eba1e041f1",
     "WorkBuddy + ima 保姆级教程：从零搭建个人专属知识库，资料整理、检索、复用一次讲清", "IMA", 9,
     "先定单一主题首批10-20条高质量资料，入库前去重命名分类，授权连接后做能看到列表/能添加任务两步检查；给快速检索、方法提炼、成果生成3组提示词及『引用来源、资料没有就直说』提问要求，成果人工复核后回存", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDUyMDg2Mw==&mid=2247483832&idx=1&sn=39bf8a9bbb21126e08fa7a26cffe80f5",
     "WorkBuddy+ima保姆级实战教程：从零搭建自生长知识库，自动搜索、智能筛选、分类归档、定时更新", "IMA", 9,
     "强调先定主题目录收录标准与标题/链接/摘要/来源/日期/标签字段再收集；分开安装公众号搜索能力与ima连接并做读写验证，先跑通检索、整理、保存3个最小任务，再上智能收录提示词与每周定时任务及健康检查清单", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwOTIwNDc5OA==&mid=2247483696&idx=1&sn=4f60c5d50c113e6b70f221e9314adc4e",
     "实测 WorkBuddy + ima：让知识库每天自己更新，只要四步（附提示词）", "IMA", 9,
     "装wechat-article-search技能→扫码连ima→挂技能手动跑通一次→设定时任务四步；点出派活前须先在ima建好目标文件夹，给出按日期归档+每日简报主任务提示词与每周摘要、竞品动态、下班归档3条自动化提示词", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwODM2MzAzMA==&mid=2247484571&idx=1&sn=2a3b5ed2af13305f341aa6e89a9ff1c3",
     "AI知识库为什么能答得准？RAG原理一文讲清，附6款代表工具", "IMA", 9,
     "把知识库答得准拆成切块、检索、重排、溯源四步链路，逐环对照MaxKB混合检索、腾讯云知识引擎重排托管、FastGPT工作流、Dify编排与腾讯ima个人上手，附选型表与『哪一环塌答案就在哪漏』的判断框架", "ai-r106-d"),
    # IMA 独有功能实战与场景落地
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NjEyMzU0MQ==&mid=2247491667&idx=1&sn=73365edbe53694156bf3c4caa96cd71b",
     "AI赋能教师专项培训·ima基础培训6 · 使用copilot打包下载知识库资源", "IMA", 8,
     "ima独有批量导出玩法3步：指令说全库名+文件夹名+动作→copilot递归列清单、逐份导出并校验Word/PPT文件结构完整→打zip给下载链接；实测12份资源12/12成功，提醒收包先核份数与失败项", "ai-r106-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjMwNjY1OQ==&mid=2247484537&idx=1&sn=9e7e36a553c717596404d11401d52776",
     "期末考试复习新思路！用 WorkBuddy + ima 打造专属知识库、AI题库和错题本（附实用提示词）", "CASE", 8,
     "教育场景落地：按科目章节把教材课件笔记试卷导入ima建可提问学科库，连接后提炼带出处的概念公式与易错点，再生成7天冲刺计划、分章节附解析练习与错因分类二次训练，并强调AI考点与答案须回教材核对", "ai-r106-d"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
