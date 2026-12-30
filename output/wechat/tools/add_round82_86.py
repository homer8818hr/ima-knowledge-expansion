# -*- coding: utf-8 -*-
"""第82-86轮：腾讯云开发者社区AI文章专题（5轮19篇，目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("https://cloud.tencent.com/developer/article/2746402",
     "AI 大模型:从专业角度的系统实践与代码实现", 9, "腾讯云社区：LLM=Model+Context+Retrieval+Tools+Evaluation+Guardrails公式；Transformer/注意力/MoE原理带PyTorch实现；训练对齐/推理优化/LoRA微调/RAG/Agent/生成流水线/评估安全护栏全维度工程方法，代码可直接运行", "82"),
    ("https://cloud.tencent.com/developer/article/2732689",
     "深度解析大模型优化核心原理:详解模型微调、LoRA、量化底层逻辑与应用实践", 9, "腾讯云社区：三大技术诞生逻辑（微调补垂直短板/LoRA解算力痛点/量化剔精度冗余）；全量微调五步流程（数据8:1:1划分/学习率1e-5~5e-5）；LoRA秩与Alpha超参详解（参数量仅千分之一）；FP16/INT8/INT4量化对比（7B模型13GB→1.6GB）", "82"),
    ("https://cloud.tencent.com/developer/article/2731605",
     "大模型微调完全指南:从原理到实践,解锁领域专属AI", 9, "腾讯云社区：SFT vs RLHF定位；全量微调/LoRA/QLoRA技术谱系对比表；7B模型LoRA微调完整代码示例；数据构建/训练优化/评估部署工程细节；微调与RAG选型判断（改风格选微调、引知识选RAG、可结合）", "82"),
    ("https://cloud.tencent.com/developer/article/2762760",
     "大模型工程化:从 Transformer 推理到 QLoRA 微调与量化部署", 8, "腾讯云社区：KV Cache原理与显存占用；bfloat16/device_map/do_sample推理要点；LoRA与QLoRA微调实操；量化部署三件事（推理/微调/部署）代码实践", "82"),
    ("https://cloud.tencent.com/developer/article/2796780",
     "AI 训练:从数据到能力的完整链路", 9, "腾讯云社区：预训练（95%算力产基座）/SFT（几万到几百万条定可用性）/对齐（RLHF/DPO解决说得好）三范式分工；数据四层工作（采集/清洗/配比）；业内共识清洗比架构更重要；不认真去重→复读与过拟合", "82"),
    ("https://cloud.tencent.com/developer/article/2710484",
     "DeepAgents+MCP+A2A+Skills:基于腾讯云构建超级多智能体协同实战全流程", 8, "腾讯云社区：调研报告自动生成系统三智能体架构（规划/数据采集/报告撰写）；技术栈映射（TKE运行时/SCF跑MCP Server/CMQ+A2A任务总线/TSE注册Skills/混元推理）；MCP Server开发与部署全步骤", "83"),
    ("https://cloud.tencent.com/developer/article/2719456",
     "基于腾讯云构建AI Agent全栈实践:从模型部署到应用集成", 8, "腾讯云社区：感知-规划-行动闭环架构；混元大模型+向量DB长期记忆+工具集+编排器+SCF无服务器部署全栈实现；联网搜索/计算器/记忆存储Agent完整代码", "83"),
    ("https://cloud.tencent.com/developer/article/2718624",
     "从能聊到能干:AI 智能体实战落地的核心四板斧", 9, "腾讯云社区：低代码平台（扣子/Dify/腾讯云ADP找钢网Claw模式/金智维金融数字员工180万个）vs原生框架（Strands/LangGraph/AutoGen）双路径选型；MCP成行业标准；Agentic Workflow草稿-评审-修正循环成功率提升30-50%", "83"),
    ("https://cloud.tencent.com/developer/article/2711624",
     "从0到1上线你的专属Agent:EdgeOne Makers实战指南", 8, "腾讯云社区官方教程：选模板搭骨架/拆工具沉淀能力（能用工具解决的不写进Prompt）/接记忆优化对话/部署观测迭代四步；Metrics+Traces观测面板；版本回滚；工具调用准确率提升技巧", "83"),
    ("https://cloud.tencent.com/developer/article/2753211",
     "RAG 企业知识库怎么搭建?基于腾讯云向量数据库的完整教程", 9, "腾讯云社区：RAG四环节（解析/向量化/检索/生成）；从建实例到相似性检索接入大模型完整可执行代码；四类线上失败原因与排查方法（实用运维价值）", "84"),
    ("https://cloud.tencent.com/developer/article/2731322",
     "大模型落地实战:基于腾讯云向量数据库与LangChain构建企业级RAG系统", 9, "腾讯云社区：离线索引+在线检索双链路架构；bge-small-zh嵌入+混元Pro选型；Rerank重排序/元数据过滤/混合检索生产级优化策略；幻觉与数据安全风险规避", "84"),
    ("https://cloud.tencent.com/developer/article/2747806",
     "RAG 私域知识库实战:切分-向量化-生成全流程", 9, "腾讯云社区：行级权限过滤（where按部门隔离——不同角色只检索被授权片段）；chunk_size 256-512 token安全区间+10-20%重叠；本地sentence-transformers vs云端embedding选型；混合检索叠加BM25；增量更新排程", "84"),
    ("https://cloud.tencent.com/developer/article/2761881",
     "DeepSeek 大模型工程实践:从 API 调用到本地部署与推理优化", 9, "腾讯云社区：API调用/缓存（Redis持久+TTL）/批处理降本；vLLM本地部署完整参数（tensor-parallel-size/gpu-memory-utilization）；OpenAI兼容接口无缝切换", "85"),
    ("https://cloud.tencent.com/developer/article/2750416",
     "Ollama + DeepSeek 部署教程:在腾讯云Lighthouse上运行本地大模型", 8, "腾讯云社区官方教程：Docker镜像一键部署Ollama；1.5B/7B/14B/32B模型与硬件配置对照表（2核4G~GPU）；Open WebUI可视化；国内镜像源加速技巧", "85"),
    ("https://cloud.tencent.com/developer/article/2740943",
     "DeepSeek V4.1 Flash 部署完整指南:显存需求、vLLM/SGLang 启动命令与四条部署路线", 10, "腾讯云社区：511GB权重NVMe部署；TP4/TP8启动命令逐参数解析（tokenizer-mode deepseek_v41专用格式/DSML标签块工具调用/language-model-only省显存给KV Cache）；单卡开发者先用API的务实建议", "85"),
    ("https://cloud.tencent.com/developer/article/2713954",
     "DeepSeek AI 大模型开发全流程:从裸机部署到业务融合的工程实践指南", 9, "腾讯云社区：私有化vs API的ROI测算（重度用户A100自建8-12个月回本）；vLLM PagedAttention/llama.cpp CPU混合推理/TensorRT-LLM三引擎抉择；INT8优先AWQ/GPTQ次之的量化实战经验；能用RAG别微调、必须微调只动LoRA", "85"),
    ("https://cloud.tencent.com/developer/article/2775919",
     "AI 大模型:从能力边界到工程落地的系统视角", 10, "腾讯云社区：四种评测方式组合（人工金标准/规则校验/LLM-as-judge/隐式反馈）+先建100-300条核心场景样本的务实建议；成本优化按收益排序（分级路由/缓存/上下文压缩）；提示词注入防御三招；八大反模式（当数据库用/没评测就上线/Agent无边界/把安全当补丁）", "86"),
    ("https://cloud.tencent.com/developer/article/2800120",
     "AI 大模型:从调接口到建系统", 9, "腾讯云社区：五大坑（上下文塞太满/提示词当代码写/忽略成本延迟/没有评测/不回链原文）；窄场景→提示词→RAG→结构化校验→评测集→Agent的稳妥演进路径；模型是概率的，工程要做的是把不确定性关进笼子里", "86"),
    ("https://cloud.tencent.com/developer/article/2712860",
     "如何构建可信赖的AI系统?", 9, "腾讯云社区：幻觉率<3%/拒识率2-8%/注入拦截>95%等监控指标阈值表；OpenTelemetry+审计日志90天；低中高风险三级人机协同（HITL）分级机制；审核反馈回流形成闭环；安全是基线不是功能的五条工程教训", "86"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
import re as _re
for u, t, score, note, rnd in ROWS:
    aid = _re.search(r"article/(\d+)", u).group(1)
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
            r["fingerprint"] = "tc-" + aid
T.save_pool(POOL, rows)
print("round82-86 added:", len(ROWS))
