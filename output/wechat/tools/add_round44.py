import csv

POOL = "../candidate_pool.csv"

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzcwNDQxNTA2OQ==&mid=2247484271&idx=1&sn=e51def0cbfd9c2084acd35484953226d",
     "WorkBuddy×ima打造一体化个人知识库：粗存/检索/使用/精存四环节闭环", "e51def0cbfd9c2084acd35484953226d",
     "WB", "44", 1, 2, 2, 2, 2, 9, "approved", "2026-11-30", "知识资产持续生长四环节（粗存-检索-使用-精存）与费曼学习法内核相通；溯源精读/误区自查/自测检验三动作；创作者/微信读书联动/职场周报三场景；定时任务自动迭代工作流；授权微信账号一致性提醒"),
    ("http://mp.weixin.qq.com/s?__biz=MzI0NDA3MTc3Ng==&mid=2648198673&idx=1&sn=a653720471d44dcb82cdccff0f947030",
     "WorkBuddy×ima教师实操指南：五步打通+五教学场景提示词（备课/分层作业/学情分析/家校沟通/教研成长）", "a653720471d44dcb82cdccff0f947030",
     "IMA", "44", 1, 2, 2, 2, 2, 9, "approved", "2026-11-30", "五步完成授权含读写双向验证；五场景提示词可直接复制（旧教案重组/三层次分层作业/学情分析报告/期末评语+家长会讲稿/课题框架）；'ima记得住WorkBuddy干得成'分工；每场景附教师把关点；文件命名公式与知识库分类结构；权限边界与脱敏提醒"),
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
