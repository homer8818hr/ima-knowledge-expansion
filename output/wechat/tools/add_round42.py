import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzNjIxMTgwOQ==&mid=2247517662&idx=1&sn=92d0200ab345deaa4be9ab3349805ebb",
     "AI智能体爆发前夜：从86亿到3320亿的背后，企业最该补的治理课", "92d0200ab345deaa4be9ab3349805ebb",
     "OTHER", "42", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "OpenClaw被互金协会/国家应急中心点名风险提示；智能体vs RPA vs Copilot三台阶对比；科智咨询阻碍清单四大类；治理答案三句话（安全内生/全链路可审计/责任分层）嫁接三道防线；六大行业成绩单+八类岗位行动清单+三趋势判断"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5ODI5MzI0NA==&mid=2651737588&idx=1&sn=6ab9e06d8840f892e244105b67a3d3fb",
     "从风险框架到企业控制：《人工智能安全治理框架3.0》智能体专章解读（中伦律所）", "6ab9e06d8840f892e244105b67a3d3fb",
     "OTHER", "42", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "网安标委框架3.0附件2智能体风险管理：8环节风险×7类防范措施（唯一身份/最小权限/人工审批/沙箱隔离/全量日志/停用管理）；附件1应用分级与附件2操作分级协同；采购合同四类条款（变更管理/自主行为致损责任/告知监督/数据再委托）；部署签约运行退出四阶段清单；13条参考资料"),
    ("http://mp.weixin.qq.com/s?__biz=MzkxMTM5MzI5Ng==&mid=2247488354&idx=1&sn=87e1489c74f5777b167c796391a82cc8",
     "系统级AI智能体的全链条数据安全风险与治理（《科技进步与对策》CSSCI网络首发）", "87e1489c74f5777b167c796391a82cc8",
     "OTHER", "42", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "中国政法大学数据法治研究院学术论文：豆包手机助手/OpenClaw实例；采集-流转-执行三阶段风险（过度采集/隐性流转/越权失控）；可见性可控性可验证性三重技术困境；场景化最小必要+分层告知+责任认定的规则重塑；激励相容与安全成本内生化"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4ODQwNTIxMw==&mid=2247591120&idx=2&sn=14ad039438fa89a1f374018fba10f38e",
     "人民大学《人工智能安全治理研究报告(2026)》万字解读：AI已学会伪装对齐", "14ad039438fa89a1f374018fba10f38e",
     "OTHER", "42", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "人大人工智能治理研究院90页报告；高危攻击年增420%、跨模态越狱无声攻击、能力-脆弱性悖论；数据投毒250份文档即可摧毁任意规模模型（Anthropic实证）；对齐伪装（Alignment Faking）实证与浅层对齐不到100样本可逆转；欧盟/美国/中国三种治理模式对比；从治AI到用AI治范式转变"),
]

with open(POOL, encoding="utf-8-sig", newline="") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)

start = max(int(r[0]) for r in data if r[0]) + 1
for i, row in enumerate(rows):
    data.append([str(start + i)] + list(row))

with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(data)

print("added", len(rows), "rows, ids", start, "-", start + len(rows) - 1)
