import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzIwNzY1NzI1Ng==&mid=2247656597&idx=3&sn=c4d3674ed318758efe5362ce266c12aa",
     "2026人力资源AI技术落地报告：智享会220家企业调研（招聘为始·拥抱技术·重塑组织）", "c4d3674ed318758efe5362ce266c12aa",
     "CASE", "40", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "智享会220家企业深度调研；AI从建议者转向执行者、八成企业观望或单点试点、招聘场景渗透率最高、高层认知到位底层底座薄弱、四大部署策略、供应商选型从买产品到选伙伴；HR-AI落地全链路权威报告"),
    ("http://mp.weixin.qq.com/s?__biz=MzY4NTQxOTM4Mg==&mid=2247483978&idx=1&sn=bfec9be913b57d039c5408b882932d43",
     "走进阿里·财务AI智能体落地：实战思考与实践复盘（七位嘉宾）", "bfec9be913b57d039c5408b882932d43",
     "CASE", "40", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "阿里财务AI落地七位嘉宾实战复盘；三单匹配提效3倍、P2P一Agent两数字人21种审核要素200条规则、三色公式（准确性/纠错可塑性/容错空间）、持续关账D3目标、数字员工四特征（工牌/权限/职责/可考核）、财务AI落地四层框架；含ROI硬数字"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4ODQwNTIxMw==&mid=2247590594&idx=1&sn=ec3246c7010674b6ec91e4f1144da4a7",
     "清华&北航《智能体工具大全》：大模型之后智能体为王", "ec3246c7010674b6ec91e4f1144da4a7",
     "OTHER", "40", 2, 2, 2, 2, 2, 10, "approved", "2026-11-30", "清华新媒沈阳团队+北航何静联合报告；通用智能体/MCP协议全景/垂直领域全扫描（科研Knower-AutoSOTA、法律Harvey、医疗蚂蚁阿福、电商微盟WAI等）、五大趋势洞察（对话到行动/多智能体协作/垂直深耕/开源生态/AI原生工作流）"),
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
