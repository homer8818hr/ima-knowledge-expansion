# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 五要素结构化指令 + WorkBuddy 高频办公
    ("https://mp.weixin.qq.com/s?__biz=MzY5MjM0NTk3OQ==&mid=2247484885&idx=1&sn=4b4bbf80d2ca3d27fda30c9d252ec12d",
     "WorkBuddy高阶办公实战:15种实用玩法,一次讲透个人工作台、AI知识库与自动化工作流(附案例)", "SKILL", 9,
     "提出身份+任务+材料+格式+边界五要素指令法，含周报改前改后对照、六类办公场景与WorkBuddy+ima闭环", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3MzI4OTA1NQ==&mid=2247561487&idx=1&sn=69f70de5a03c3f0d6c562bd66b8cb031",
     "【角色 任务 上下文 约束 输出格式】WorkBuddy 高级提示词实战案例!", "SKILL", 9,
     "五要素公式拆8类实战场景，含图片否定约束、验收标准与二次修改纪律及五条避坑原则：一任务一对话、先Ask后Craft", "ai-r105-c"),
    # 反向提示词 / 对抗角色 / 避坑
    ("https://mp.weixin.qq.com/s?__biz=MzI3MzE3MzYxNw==&mid=2682139218&idx=1&sn=4a0de6c210e6543b04a9f5131f37b932",
     "8个反骨提示词模版,值得收藏", "SKILL", 9,
     "反向约束与对抗角色8模板：竞争对手审计、事前验尸、盲区探测等，逐条标实测星级与失效边界，强调输入质量与少即是多", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5ODA0NDE0OQ==&mid=2247487541&idx=1&sn=f6359e4dd6055c69a081b8e200dcf803",
     "为什么你的AI输出总是翻车?这套2026新版提示词框架很少人知道,五要素提示词模板,看完直接套用", "SKILL", 8,
     "目标/背景/限制/格式/验收五要素，指出2026变化：推理模式免逐步思考、减无效角色扮演、资料前置与定向迭代", "ai-r105-c"),
    # 结构化五要素的跨场景迁移（教研、产品、Codex）
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjExNzMyMA==&mid=2247487380&idx=1&sn=40d5ad81181efc3e7eee5154ff262074",
     "【连载 07】高阶提示词万能五要素、多轮迭代打磨、角色切换、长文本处理、表格与文字提取", "SKILL", 8,
     "一线教研连载：五要素框架叠加多轮迭代、学生/评委角色切换、Markdown表格强制与提示词模板库复用", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzUxMjk5NjY4MQ==&mid=2247484250&idx=1&sn=1291e7c2ce4173facb9e9c66f99af11f",
     "Codex提示词模板:PM通用5要素框架:目标-上下文-约束-输出-验收", "SKILL", 9,
     "面向产品经理的目标/上下文/约束/输出/验收五要素闭环，附可复制通用模板、PRD与反馈整理示例及目标贪心等四项禁忌", "ai-r105-c"),
    # 思维链 CoT
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODMwOTE1Ng==&mid=2247484150&idx=1&sn=71b7d689fea6afc80df781c255475608",
     "加一句提示词,AI 答题准确率翻了近 4 倍:思维链(CoT)到底是什么", "SKILL", 9,
     "梳理CoT从少样本示范到推理模型内化的演进与预算机制，披露忠实性窗口局限，给出值得/不必让模型想出声的场景判断尺", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjU0MjE3Mw==&mid=2648548286&idx=1&sn=1f81a5815d163a53ed1a6ebb1119a809",
     "AI提示词高阶玩法:掌握“思维链”让AI智商瞬间翻倍", "SKILL", 8,
     "零样本/少样本/拆解式思维链与自一致性验证四技巧，叠加专家角色、结构化思考格式与自我纠错三进阶玩法", "ai-r105-c"),
    # 提示词模板复用 → Skill 固化
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzk3NzM0OA==&mid=2247483957&idx=1&sn=4c902c884e99122cb9153fb710f66bbc",
     "还在反复贴提示词?零基础 3 步做个 Skill,附可复制模板", "SKILL", 10,
     "三步把重复提示词固化为SKILL.md：厘清提示词/Skill/知识库/MCP边界，写触发描述与步骤并做三种请求测试", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzU4ODYwNjQwNQ==&mid=2247485733&idx=1&sn=b419be4b6879f3aa12285d7cb6afdd62",
     "WorkBuddy 50个实用skill提示词合集", "SKILL", 9,
     "以角色/目标/约束工单法拆解50个WorkBuddy技能，按7类场景归档，每个配实测可复用提示词", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzIzMTUyOTY3NA==&mid=2247717164&idx=1&sn=e7a43d9d4d6ea75b240a52a80191a241",
     "如何把读过的书变成解决问题的Skill(附10个可复制的书籍Skill提示词)", "SKILL", 9,
     "秋叶大叔五步法把书蒸馏成可调用Skill：定场景、提核心概念与流程模板，并加别只顺着我说的反附和约束", "ai-r105-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3NjI3MzQyOA==&mid=2247499930&idx=1&sn=f5a5308704b2f3906a941275df8f4be7",
     "写论文不要再瞎凑提示词:百篇顶刊蒸馏,做成一套可复用写作 Skill", "SKILL", 8,
     "蒸馏100篇顶刊写作规律封装可复用Skill，含30条提示词、结论与证据等级绑定、待核实标记；文末服务导流扣分", "ai-r105-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
