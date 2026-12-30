# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3ODc4MjkzNQ==&mid=2447816439&idx=1&sn=1291e6b2b4e147db7b255b9109287b0c", "三方就业协议签约风险及与实习协议区别", 2, 10, "列企业端6大风险与HR风控6要点，含备注栏落地条款、解约情形约定、三方与实习协议对照表及广东裁审红线。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NTYxNzAyMw==&mid=2448513992&idx=1&sn=c1624aa64d7772ae7a950d32847d3825", "开学季企业用工避坑指南实习生、兼职、校招的五大法律红线", 2, 10, "梳理实习生、兼职、校招5大法律红线，含110万赔偿判例、江苏实习生工伤新规、10项合规自查清单与5条FAQ。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2ODI1NjExMg==&mid=2247488414&idx=1&sn=78a88c3d3d2154dcb00e8e545bdda7f4", "\"实习生\"名义下的百人解约:一起校招劝退事件的劳动法评析", 2, 10, "以440人校招劝退案拆解实习与用工定性、三条法定解除通道及调岗降薪边界，附7条企业合规建议与法条索引。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTYzODcyOA==&mid=2247497651&idx=1&sn=72241a2b875581041cd4402226df503f", "用人单位招用应届毕业生的合规指引", 2, 9, "中智出具，明确试用期不符合录用条件四要件、协商解除与调岗书面协商一致边界，附用工合规与ESG自查建议。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDY4NzA0NA==&mid=2247568248&idx=1&sn=7249776464646be152a77d3e8514a8a3", "【背景调查】校招背调完整指南:核查维度时间节点避坑技巧,HR直接套用", 1, 9, "给出校招背调三大核查维度、四大落地技巧，强调书面授权与最小必要原则，附背调时机与异常区分处理机制。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk5MDUyNzcyOQ==&mid=2247493747&idx=1&sn=5d65d126d098374ce63d2043fe32f6dd", "国颂观点  面试的\"禁区问题\"与简历的合规管理:从反歧视到个人信息保护", 2, 10, "给出面试五类禁问清单、简历处理三条合法性路径与四项义务，附背调体检边界及面试环节六步合规SOP。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4NzYxOTA2Nw==&mid=2247486449&idx=1&sn=dd162237821b7eb46308ffac9be62799", "招聘信息发布与就业歧视防范    劳动人事合规实务全流程指引", 2, 10, "以指导案例185号拆三层歧视认定框架、五类高发风险点，附招聘文案三级审核与6项中立性审查清单。", "xz-r11-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNTI5MjI0NQ==&mid=2247483891&idx=1&sn=2c1580fdf2e207985280732d1aecc10c", "入职欺诈致劳动合同无效:认定要件、裁判边界与企业风控实务", 2, 9, "上海劳达律所梳理学历、履历、竞业四类欺诈样态、合同无效后果与报酬处理，给出招聘背调与入职审查风控要点。", "xz-r11-a"),
    ("https://github.com/lttxzmj/chinese-law-skills/blob/master/skills/review-china-contract/reference/labor.md", "GitHub｜劳动合同专项清单(10项)：试用期、竞业与违约金核查", 2, 9, "依据《劳动合同法》列10项合同审查清单，含试用期80%工资线、竞业2年上限、违约金法定限制等核查要点。", "xz-r11-a"),
    ("https://github.com/cat-xierluo/legal-skills/blob/274243264538802ddc96d858a6ab24f434807af2/skills/contract-copilot/references/contract-types/09-employment/employment-contract.md", "GitHub｜劳动合同审查要点：P0/P1风险分级与推荐措辞表", 2, 9, "按P0/P1风险等级给出劳动合同宏观与中观审查表，含判别标准、推荐措辞、风险示例、法条依据与整改建议。", "xz-r11-a"),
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
