# -*- coding: utf-8 -*-
"""第63轮：HR职场AI落地专项（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MjM5NTQ3MjM4MQ==&mid=2649509884&idx=1&sn=8f76234cbffb8fe005957ac31db55b36",
     "获奖案例:用AI学AI——联想集团AI人才培养与学习应用项目",
     "智享会L&D最佳实践奖：六大模块课程体系+18岗位角色化学习旅程+AI陪练伙伴（上线半年3400次练习）+满意度4.86/10万人次覆盖，企业AI人才培养完整闭环样本", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzIwODExNjUyOA==&mid=2648138762&idx=1&sn=55183f85d87356d72c44e16845d462c2",
     "2026职场AI提效实操手册:10个场景可直接复制的方案",
     "十大场景全覆盖（周报/PPT/Excel/邮件/纪要/竞品/图片/视频/AI编程/工作流搭建）每项含工具+步骤+提示词模板+效率对比+提示词工程五技巧速成", 9),
    ("http://mp.weixin.qq.com/s?__biz=MzIwNzM2NjUxOQ==&mid=2247523624&idx=1&sn=cb7a6c8b26ffe8f6a07cdf9eab44c573",
     "会用AI的人都有自己的AI工作流:10套工作流干货",
     "10个高频SOP全景：Prompt六层能力（角色/背景/任务/输入/输出/验收）+30天ChatGPT与WorkBuddy路线图+Agent四阶梯+AI团队管理+Excel/PPT完整工作流", 8),
    ("http://mp.weixin.qq.com/s?__biz=MzI5NTMzMTI0NA==&mid=2247494997&idx=3&sn=46dedc883182e33607d3f4761743aa60",
     "吴忠生:AI时代财务人员智能办公提效指南",
     "上海国家会计学院副教授：听读写说作五大能力+智能体财务分析工作流五步+使用AI五步法判断框架+数据安全合规（脱敏样例/最小权限）+四重境界进阶", 8),
]
T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, note, score in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = "63"
T.save_pool(POOL, rows)
print("round63 added:", len(ROWS))
