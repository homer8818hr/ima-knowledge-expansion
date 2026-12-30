# -*- coding: utf-8 -*-
"""第64轮：数字员工落地收官（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzNzYyMjUzNg==&mid=2247486398&idx=1&sn=e3b70d5a72fe8c90798716734f1c9461",
     "国有企业数字员工应用管理机制研究:以国网实践为样本",
     "国网930智能体/270核心流程实践：五大机制短板（岗位锚定/准入配置/责任模糊/绩效计量/退出机制）+三种协作形态复杂度分级+宁波岗位图谱定岗定责+深圳供电365数字员工年均877人工作量，制度化管理深度研究", 9),
    ("http://mp.weixin.qq.com/s?__biz=MjM5OTE2MDM3MA==&mid=2448762382&idx=1&sn=edd1a00c5304c5e6e3c27d44e0dcc40b",
     "数字员工融进管理流程,实现人机协同",
     "RPA到IPA到APA三阶段演进+金融医疗电商应用场景+麦肯锡第四种用工模式（全职/外包/兼职/数字员工）+四类人机分工矩阵（复杂度×互动度），体系完整", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "64"
T.save_pool(POOL, rows)
print("round64 added:", len(ROWS))
