# -*- coding: utf-8 -*-
"""第87-90轮：腾讯云社区高质量续扩（4轮15篇，目标：未分类，严格档）"""
import sys, re
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("https://cloud.tencent.com/developer/article/2729607",
     "GraphRAG 实践:用知识图谱增强检索的生成效果", 9, "腾讯云社区：全局查询走社区摘要逐层上卷/局部查询先定位实体再图遍历邻域；建图成本是传统RAG数倍、适合静态库周期重建；与传统RAG按数据性质分层混合；文档少点查场景上图谱是过度工程（别为用而用）", "87"),
    ("https://cloud.tencent.com/developer/article/2703033",
     "从通用对话到领域认知:2026年企业级知识图谱增强RAG架构实战", 9, "腾讯云社区：GraphRAGEngine完整代码（意图分类+多跳推理路径展示）；四个反直觉原则——不追求全量入图/不让图谱成新黑盒（领域专家审核+一致性检查双机制）/重视检索结果可呈现性/非万能解药", "87"),
    ("https://cloud.tencent.com/developer/article/2730627",
     "MCP + GraphRAG + LLM:构建能读懂关系的智能体", 9, "腾讯云社区：向量检索决定在哪里找/图关系决定怎么拓展/MCP决定如何调用三者分工；动态路由按跳数选路径（≤2纯向量/3-5多跳遍历/≥6深度图遍历）+质量门控回溯；CERN AccGPT学术印证", "87"),
    ("https://cloud.tencent.com/developer/article/2701714",
     "GraphRAG工程落地:四标融合驱动的知识治理实践", 9, "腾讯云社区：GB/T 45341场景拆解/GB/T 45988四级信源分级/ISO 42001全链路审计+三级风险熔断/GB/T 23011价值效益模型四标准嵌入；双路并行检索+子图构建+三源融合生成机制（标准化治理视角，与合规背景契合）", "87"),
    ("https://cloud.tencent.com/developer/article/2795028",
     "提示词越写越长,模型却越答越偏——企业AI落地转向上下文工程", 9, "腾讯云社区：六类上下文槽位共用窗口预算此消彼长；与提示词工程五处区别（作用对象/稳定性来源/事实处理/可测试性/协作方式）；六步落地法（盘点槽位/输出契约/精选压缩/结构位置/工具约束/评估迭代）；两个误区（越长越好/有了CE就不用PE）", "88"),
    ("https://cloud.tencent.com/developer/article/2780084",
     "上下文工程:长对话的压缩策略与记忆分层", 9, "腾讯云社区：按保鲜期和复用频率四层分层（系统层永不压缩/长期记忆结构化存储含置信度管理/任务层滑动窗口5-10轮/历史层压缩归档保留任务决策未尽事项）；滚动摘要要求保留TODO与关键决策；先打印完整prompt诊断三症状", "88"),
    ("https://cloud.tencent.com/developer/article/2703004",
     "从提示词工程到上下文编译器:2026年AI应用中间件架构实战", 9, "腾讯云社区：三层解耦架构——数据适配层（屏蔽异构统一契约）/上下文编排层（条件分支循环引用模板继承）/质量保障层（Token预算/敏感词/事实一致性校验+降级策略）；声明式配置+动态编排可运行代码", "88"),
    ("https://cloud.tencent.com/developer/article/2774952",
     "AI大模型:上下文工程比提示词技巧更重要", 10, "腾讯云社区：上下文消融实验方法论（去掉某层看效果变化定位真正起作用的成分）；评估指标五项（完成率/合规率/错误率/人工修改率/token消耗）；四大误区与落地检查清单（10项自检）；好的上下文是预算内最相关最不矛盾的那一份", "88"),
    ("https://cloud.tencent.com/developer/article/2707872",
     "驯服黑盒:AI Agent可观测性、自动化评估与LLMOps工程化实战", 9, "腾讯云社区：2026 LLMOps四层架构（业务层/Evals层含RAGAS+LLM-as-Judge+红蓝对抗/可观测层LangSmith/执行层）；LangSmith全链路追踪最小代码接入；Token按用户/租户/Agent维度归因与预算熔断", "89"),
    ("https://cloud.tencent.com/developer/article/2724388",
     "跨越评估盲区:AI系统可观测性、LLMOps全链路追踪与业务价值归因实战", 9, "腾讯云社区：三层诊断架构（语义追踪含反馈双向关联版本指纹绑定/在线评估含A/B与因果推断/成本归因含单位Token业务价值量化）；成本-体验帕累托优化；故障定位从猜谜到精准手术", "89"),
    ("https://cloud.tencent.com/developer/article/2710115",
     "告别盲盒式上线:AI Agent评测体系、红队测试与持续监控实战", 9, "腾讯云社区：离线-对抗-在线三位一体质量闭环（多维指标/合成数据+黄金标准集/PR级回归门禁阻断；Auto-Red-Team提示注入越狱自动化/Fuzzing；LLM-as-Judge实时采样评分+自动降级）；三大失效现象与根因", "89"),
    ("https://cloud.tencent.com/developer/article/2768858",
     "AI 安全实战:从相信模型到把模型当成不可信组件", 10, "腾讯云社区：威胁模型梳理方法论；红队常态化（攻击用例库/变更后回归/拦截事件转化新用例）；度量六指标（拦截率/误报率/越权尝试/人工审批触发率）；四阶段落地路线；提示词是软约束架构和代码才是硬边界", "90"),
    ("https://cloud.tencent.com/developer/article/2781934",
     "AI安全的六种武器与六面盾牌", 10, "腾讯云社区：数据密集——92%纯文本防御指令在自适应攻击下失守；间接注入82%自主Agent可被攻破且成功率高于直接注入20-30%（46%藏网页隐藏文字/34%藏RAG投毒文件）；越狱手法成功率表（GCG对抗后缀62%）；小语种/Base64绕过是英语直攻3.2倍；43%公开MCP服务器含命令注入缺陷", "90"),
    ("https://cloud.tencent.com/developer/article/2766308",
     "第 15 课:AI Security + Privacy + Governance——红队先攻自家 Agent", 9, "腾讯云社区FDE课程：5000人五角色案例；RAG是注入重灾区；PII双侧防护（输入防回声/输出防复述）；权限绑定调用工具的会话身份而非模型（部门过滤在SQL/API参数层生效非Prompt层）；隔离做成统一装饰器防漏做；Human Approval高风险兜底", "90"),
    ("https://cloud.tencent.com/developer/article/2723108",
     "守住智能底线:Agent原生安全、动态护栏与自动化红蓝对抗实战", 9, "腾讯云社区：三大失效——LLM无法本质区分系统指令与用户数据/记忆层写入缺校验一次投毒永久生效；护栏僵化（关键词黑名单被Unicode混淆绕过/OpenAI Guardrails发布数日即被突破）；零信任沙箱+最小权限动态收敛", "90"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, score, note, rnd in ROWS:
    aid = re.search(r"article/(\d+)", u).group(1)
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
            r["fingerprint"] = "tc-" + aid
T.save_pool(POOL, rows)
print("round87-90 added:", len(ROWS))
