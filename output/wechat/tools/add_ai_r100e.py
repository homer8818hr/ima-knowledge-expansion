# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # AI安全合规落地（生成式AI管理办法 / 内容标识 / 算法备案）
    ("https://mp.weixin.qq.com/s?__biz=MzkzNDIxNDA3OA==&mid=2247491225&idx=2&sn=caccc965a806be65f666962efd3632ff",
     "算法备案、安全评估、内容标识：AI企业三大合规义务全清单", "THINK", 9,
     "律所系统梳理生成式AI三大硬义务，逐条引《暂行办法》《算法推荐规定》原文并配奥特曼侵权案与合规落地路线图，文末律所咨询导流轻微扣分", "ai-r100-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3NzcxMDgwMw==&mid=2649827785&idx=1&sn=a45903fa792d8eeda1a6da277c43657f",
     "观韬解读｜人工智能企业合规要点系列（三）——内容标识合规篇", "THINK", 10,
     "深度拆解内容标识合规：显式/隐式双标识、生成端与传播端责任、欧盟美国澳洲要求、三轮执法通报与企业制度建设，专业扎实", "ai-r100-e"),
    # AI伦理争议：版权 / 著作权
    ("https://mp.weixin.qq.com/s?__biz=MzI5Nzc5MTI3MQ==&mid=2247552120&idx=1&sn=788761a90d9e02020dc8a88863eea898",
     "人工智能模型训练与内容生成中的著作权侵权认定与分层归责", "THINK", 10,
     "以技术机制为主线分训练数据/模型记忆/生成内容三阶段，结合美杜莎案、奥特曼案、Bartz、GEMA等中外判例做分层归责，学术级深度", "ai-r100-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNTQxODg2Ng==&mid=2247484724&idx=1&sn=55bcf78f687cfeb9877e0857e6536ce7",
     "湖北首例AI短剧著作权侵权案深度解析", "CASE", 9,
     "法院以连续性+实质性智力投入认定AI短剧作品属性并把Token算力成本计入赔偿，给创作者提示词/废图留痕实操指引，真实案例拆解", "ai-r100-e"),
    # AI伦理争议：就业替代 / 组织变革的法律合规
    ("https://mp.weixin.qq.com/s?__biz=Mzg3MjQzMDMxOA==&mid=2247484520&idx=1&sn=00c3a63eabbb67329d1988fda5ae6ace",
     "AI替岗违法解除？广杭两案判了：技术红利不能成为裁员的挡箭牌", "THINK", 9,
     "广杭两案跨省同判斩断AI替岗=客观情况变化=合法解除链条，拆解三问审查、四重风险与四步缓冲合规机制，用工重构实操性强", "ai-r100-e"),
    # 组织与人才变革 / AI时代的管理
    ("https://mp.weixin.qq.com/s?__biz=MzY4NzQyMDM1NA==&mid=2247483973&idx=1&sn=45171f4fe005ea6cc4ad2bde0bf6fc8b",
     "2026-2027中国HR人力资源管理五大风向：头部企业CEO & CHRO如是说", "THINK", 10,
     "汇总腾讯/百度/字节/阿里等CEO与CHRO观点，五大风向覆盖智能组织、中层分化、判断力人才标准、HR角色跃迁与人本坚守，权威贴组织变革", "ai-r100-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MTE3MzEwMA==&mid=2247485142&idx=1&sn=81ace54f1a70c70887f352e6b96c98ae",
     "我们正处在劳动关系大变革的前夜", "THINK", 9,
     "以印度IT外包塌方与白领替代切入，用高盛/PwC/斯坦福数据论证沙漏型分化与入门阶梯消失，就业替代伦理剖析透彻，文末轻微导流", "ai-r100-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxOTY0NTg3Nw==&mid=2247485131&idx=3&sn=9550ab764cade50f404a1fbd20b53ac0",
     "国办29号文第七条：项目过评审，要交一张就业账", "THINK", 8,
     "解读将就业风险评估嵌入市场准入类AI项目评审，结合杭州北京判例给交付方与企业三样上会准备，组织变革视角独特，条文以官方发布为准", "ai-r100-e"),
    # 数据隐私与脱敏实践
    ("https://mp.weixin.qq.com/s?__biz=MzkwNzYxMTE3Mw==&mid=2247532497&idx=2&sn=e1c6b9d54bc0aff1dd1419863399373c",
     "2026年数据要素大赛湖北获奖案例：心血管多模态数据集与专病智能体集群", "CASE", 8,
     "真实医疗案例用动态掩码脱敏+隐私计算+区块链实现数据不出域、可用不可见、全过程留痕，全生命周期治理与三级标注的隐私脱敏落地实践", "ai-r100-e"),
    # AI伦理治理
    ("https://mp.weixin.qq.com/s?__biz=Mzg5ODUzOTY1MQ==&mid=2247491949&idx=5&sn=3ff0ad8e7f623ddf3ec41a56bfc72c1e",
     "「人工智能四问」之三：当技术挑战伦理，治理如何跟上", "THINK", 8,
     "学习时报理论文章，提出预防式治理、伦理评估前移至设计端、分级分类与多元协同共治，算法偏见与智能体欺骗治理框架清晰", "ai-r100-e"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
