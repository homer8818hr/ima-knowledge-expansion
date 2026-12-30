import csv

POOL = "../candidate_pool.csv"

rows = [
    # id,url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
    ("", "http://mp.weixin.qq.com/s?__biz=MzU1MTk2NDE4Mg==&mid=2247506932&idx=1&sn=0a39782bde19825f77699f962295802c",
     "腾讯WorkBuddy新功能实测：右键一下，独立文件浏览器打通8种格式人机双写", "0a39782bde19825f77699f962295802c",
     "WB", "30", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "新功能独立文件浏览器实测；8格式/人机双改/划区编辑/多文件处理"),
    ("", "http://mp.weixin.qq.com/s?__biz=MzcwMTQwMzIzMg==&mid=2247484275&idx=1&sn=3442e905955d28229da7f2ec7a8fc0f6",
     "WorkBuddy保姆级教程附3小时实测：PPT/深度报告/BrowserSkill操作小红书", "3442e905955d28229da7f2ec7a8fc0f6",
     "WB", "30", 1, 2, 2, 2, 2, 9, "approved", "2026-11-27", "含BrowserSkill安装与小红书实测；与#122/#165角度不同（浏览器自动化+报告）"),
    ("", "http://mp.weixin.qq.com/s?__biz=MzAxMDMxOTI2NA==&mid=2649112174&idx=1&sn=16f80c9c463c7972ad8000ae6c29963f",
     "实测WorkBuddy新功能：一键生成并发布微信小程序，打通云服务与数据库", "16f80c9c463c7972ad8000ae6c29963f",
     "WB", "30", 2, 2, 2, 2, 2, 10, "approved", "2026-11-27", "十字路口团队2个完整小程序案例；代码生成/预览/调试/发布/云服务全流程"),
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
