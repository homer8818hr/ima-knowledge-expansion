# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTg0ODA1Mg==&mid=2648847901&idx=8&sn=c173befe33d3547a67abe5a750937e15&chksm=8654b6fb7aa99896c7bd48c89705d47fca03d7334b01896bb8e866e55e6ebfdd27c6457fd9eb", "AI 开始“看”简历了: 老板､HR､求职者, 都得重学规则", 2, 9, "梳理AI简历筛选、初面与人才盘点的落地数据及治理要点，给出HR五项检查H1–H5、合规与人工复核机制，方法论完整。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0NjAzOTgxMQ==&mid=2247483671&idx=1&sn=678db897c4991c99b1543292b9998624&chksm=faac40e2c30588da3fbe1bb4a8ac67d5b38ec3dc74a0caee2ac3bf3cf067d66abdd0804ea343", "AI招聘Agent上岗,HR要做好三件事", 2, 9, "界定AI招聘Agent可覆盖环节、HR不可替代的判断职责与能力升级清单，适合校招HR规划人机协同分工与落地节奏。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNDQwNTM0MQ==&mid=2247499677&idx=1&sn=fdb28646e6284539bed9847b66fce1bd&chksm=f178970935080553a7dfbfc5ee51a41c93928b4ca9e9ede81291011c154ad31b245a984c68cd", "人社正式发文:对校招生的 AI 面试加强规范,重点做好这四项工作", 2, 9, "解读41号文对校招AI面试的四项要求，给出评分维度、采集清单、复核记录与留痕清单，可作校招AI面试合规SOP。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMDUwNzQyMw==&mid=2247496186&idx=1&sn=de176fba1d93a3f0fa3a297b117b8efa&chksm=c048ec523412d7939e21be24fb61f4be923a9fafeaf7517fb62dbfa862e17749d02050698a6b", "1270万人被测评刷掉:AI面试该放哪一步", 2, 9, "分析AI面试在招聘流程中的合理站位，给出5类HR提醒、5%–10%低分存疑召回与季度审计机制，兼顾效率与公平。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NzkxNzg3Nw==&mid=2651486101&idx=1&sn=9b2e9452dc7c0349114f1590525f5ef7&chksm=bcc61043142dda2d80a53030e912b20f9c7ab18d2b1f690015181275210d31ec24505e7233d0", "《HR-FDE:AI时代人力资源协同实战指南》——简历筛选效率提升后,HR才发现过去并不会\"看人\"", 2, 9, "给出JD行为化改写、简历解析双阈值灰区机制、AI面试结构化评估、人才库激活与工程落地四步法，实操性强。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzQxOTM2Nw==&mid=2247484218&idx=1&sn=2d283b9e5370c773474630db0f9caed6&chksm=f5bc4999e87e00f04c7728d6dca01370e930c776ec9e62d462d9ab79c4e5db616882f9333611", "第2期·500份简历3天筛完?HR的AI初筛流程直接抄", 2, 8, "提供简历AI初筛可复用流程与提示词、JD倒推提示词、定制面试题生成方法及隐私红线，适合HR快速上手落地。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NTE0MzEwNw==&mid=2247484338&idx=1&sn=4dd500a8a351197a10ae21ced66629e3&chksm=f5632abbc4a6e87e37df9a110bda2218d043d106c9901ea756487801c7d987223d5cfbb9e8ba", "深度洞察当候选人用AI写简历,HR用AI筛简历,招聘究竟在筛选什么?", 2, 9, "剖析AI简历信号失真问题，提出以结构化面试与工作样本测试区分独立能力与人机协作能力，重塑招聘筛选标准。", "xz-r10-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NTMwOTA3Mg==&mid=2247489930&idx=1&sn=7dc05148ab08556ffa6bdbec80914292&chksm=eda3cc7ef1a8f526b12fc17689145a2c35207c5f54bf8f8a762521edd53b913c05bd27c785f8", "业务面试官:每场面试52分钟,真正在评估的只有15分钟", 2, 8, "给出AI面试助手三类落地方案与选型验货标准，强调评分校准优先于上AI工具，适配业务面试官赋能与工具选型。", "xz-r10-e"),
    ("https://github.com/kinrochen/ai-interview", "kinrochen/ai-interview：开源智能招聘管理系统（AI简历解析、匹配评分、面试助手）", 2, 9, "面向招聘团队的开源智能招聘系统，含简历AI解析、候选人匹配评分、AI面试助手、笔试与Offer管理，README完整。", "xz-r10-e"),
    ("https://github.com/EveryInc/every-hiring-automations-kit-public", "EveryInc/every-hiring-automations-kit-public：可复用招聘工作流 Kit（招聘计划模板与候选人评分卡）", 2, 8, "可复用招聘工作流工具包，含招聘计划模板、候选人评分卡、面试准备、分阶段邮件模板与自动化安全边界规范，适配HR落地。", "xz-r10-e"),
    ("https://github.com/opencats/OpenCATS", "opencats/OpenCATS：开源 ATS 与招聘管理系统（候选人追踪与招聘 CRM）", 2, 8, "老牌开源ATS与招聘CRM，支持职位发布、候选人追踪、简历解析、面试安排与招聘报表，可作校招招聘系统选型参考。", "xz-r10-e"),
]
X.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows = X.load_pool()
for u,t,auth,score,note,rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":auth,"depth":2,"practical":1,"fresh":2,"fit":2,
                      "total":str(score),"status":"approved","round":rnd,"note":note})
X.save_pool(rows)
print("done", len(ROWS))
