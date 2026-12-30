# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 结构化提示词框架（本轮主线）
    ("https://mp.weixin.qq.com/s?__biz=MzA3OTAyOTQ0MQ==&mid=2648905246&idx=1&sn=c17813a7d23c9ff11de03f5bb85c9fbc",
     "掌握提示工程：STAR、5W2H法则、CO-STAR、CRISPE和BROKE等框架与实操方法", "SKILL", 10,
     "系统讲透STAR/5W2H/CO-STAR/CRISPE/BROKE五种结构化框架，逐个给通用模板、实例与适用场景，再附正反例、分隔符和变量化模板等10条技巧，框架拆解全面可直接套用", "ai-r100-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzE4MTMxOA==&mid=2247483866&idx=1&sn=8d97c485510a711244cfee25695f45f3",
     "全网高手都在用的提示词！5个框架6个技巧", "SKILL", 9,
     "精选CRISPE/CO-STAR/BROKE/CHAT/SCOPE五大框架并逐一配完整示例，6技巧覆盖CoT一步步思考、few-shot样例、先列计划、让AI写提示词、自我检查与边聊边改，兼具框架与推理引导", "ai-r100-c"),
    # 提示词评测与 A/B 迭代
    ("https://mp.weixin.qq.com/s/ZkMsdeTK6wmgkaER0iPT8w",
     "分享8个Claude Fable 5下线前必跑的超实用Prompt", "SKILL", 9,
     "8条实测prompt含/goal目标结构(背景-要求-交付格式-红线)、shadow prompt真实流量A/B对比评测并用50个分歧case决定是否切换、反向面试澄清需求、记忆更新与subagent行为规范，评测迭代干货密集，文末轻微导流扣一分", "ai-r100-c"),
    # 提示词安全与注入防范
    ("https://mp.weixin.qq.com/s?__biz=MzUzMzcyMDYzMw==&mid=2247496345&idx=1&sn=b8ee32c02f3741e7d77cf306489477e9",
     "字节实践 | Agent 提示词注入攻击：一场需要长期应对的安全挑战", "OTHER", 9,
     "火山引擎基于内部治理实践拆解注入与越狱的边界、DPI/IPI成因，给出Pre/In/Post/Architecture四层防护视角与L1归一化到L4输出兜底的纵深链路，安全实战稀缺，文末入群轻微扣分", "ai-r100-c"),
    # 反向提示词 / 负面约束
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzQ2MDQ0Mw==&mid=2247484190&idx=1&sn=426790df4d22e52c572e29eb4cff39d3",
     "AI 测试提效-需求文档分析提示词：先判界面类型，没证据的不许写", "SKILL", 9,
     "以Axure原型生成需求文档为例拆解反向约束写法：三级优先级识别、没DOM证据不许写的铁律、封闭固定词表和内部参考区禁止输出，并用69784字文档实测词表命名问题，负面约束实操极强", "ai-r100-c"),
    # 真实案例中的提示词方法论拆解
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjM0ODQ4OA==&mid=2247483679&idx=1&sn=fbf17545386f2759756d4c63995ead7f",
     "26 位深度使用者的 AI 工作方式 02/05", "CASE", 8,
     "拆解宝玉/Simon Willison/Karpathy/向阳乔木等8位实践者的真实提示词，含先写设计文档再验收、把示例塞进提示词、双模型互审与让AI读历史提炼偏好文档，方法论与真实提示词兼具", "ai-r100-c"),
    # 角色与风格控制 / 开放式提示词
    ("https://mp.weixin.qq.com/s/VRLaHm8xH28Ti77C2o-SaA",
     "看完爆火的《最后一页无聊的PPT》，我也用Claude做了一套博士答辩PPT", "SKILL", 8,
     "开放式提示词实测：只讲透场景目标并守住学术严谨、元素可编辑、标注占位等底线约束，把创意权交还模型，产出31页答辩模板并逐页拆解叙事线与专属图表，角色风格控制思路可复制", "ai-r100-c"),
    # 思维链与推理引导
    ("https://mp.weixin.qq.com/s/Nx7IISUTHEsAx7jnxzGiTg",
     "第 05 篇 · 推理时代：从「续写」到「思考」", "THINK", 8,
     "梳理CoT到o1再到R1的推理演进，讲清思维链靠分步外化降低幻觉的机制、能力上限与假推理局限，以及内置推理模型需简化外部提示词，思维链与推理引导原理透彻", "ai-r100-c"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
