# -*- coding: utf-8 -*-
"""第70轮：数字生命卡兹克专题（目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647688394&idx=1&sn=a5db5eb7ca3dcd61d0774f97f3c2a5aa",
     "这些AI手搓的几百K的3D世界,正在让HTML再次伟大。", 9, "卡兹克本号原文：1.4M纯HTML 3D游戏拆解（700KB Three.js+700K程序化生成，菜谱不是菜比喻）+97K WebGPU水世界+单文件3D提示词模板五条（组件解耦技巧）+让模型审自己的自审迭代法", "70"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5MTQzNzU2NA==&mid=2651740185&idx=1&sn=4fb56c7a4c521121e79ec5d83579264e",
     "手把手教你把Skill挂上支付宝挣钱,好手艺不该只有免费开源。", 9, "卡兹克（大数据文摘授权转载全文）：Skill明文难卖的行业困境+支付宝SkillPay买断制/订阅制云端沙盒两种交易模式实测+创作者上架三步流程（签约/定价0.01-50元/即刻收1%费率）+开源是浪漫、让打磨经验的人体面赚钱才是生态前提", "70"),
    ("http://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656223118&idx=4&sn=67b3881cf2d699e5d197a41ad9a2c9e5",
     "分享一个我觉得每个人都该试试的Prompt,帮你设计出人生的意义。", 8, "卡兹克（虎嗅转载全文）：把斯坦福《人生意义设计课》做成Prompt+事务世界/心流世界两分法+意义四来源（惊奇/连贯一致/心流/一起变好的关系）+四阶段6-9问完整提示词+作者本人狂奔案例全程演示", "70"),
    ("http://mp.weixin.qq.com/s?__biz=MTQzMjE1NjQwMQ==&mid=2656221995&idx=2&sn=ea76a335426965b23b769ee5cfab12c8",
     "Anthropic的数学家宣布用Claude证明了黎曼猜想,还给出了1737万行人类看不懂的代码。", 9, "卡兹克（虎嗅转载全文）：Alpöge六周与Claude完成GRH证明+无论文只有14压缩包175187个Lean文件1737万行代码（费马大定理1300万行对比）+从OpenAI准黎曼猜想7/8突破中找到Steponov技巧搬运路径+机器确认但无人真正理解的时代隐喻", "70"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647688614&idx=1&sn=00b774ecbc685ea6696de895ddb06500",
     "DeepSeek Harness发布100天了,想跟你分享这13个好用的插件玩法。", 10, "卡兹克本号原文：DSH 28.4万星/3.5万插件生态+dshmarket插件市场与dsh-trust-check安全扫描+会话导入/上下文洞察/费用明细/长任务压缩billion-context（35万token压到1.3万）+记忆dsh-mnemon三层+手机远程dsh-pocket+插件按需精装原则,生态从玩具开始", "70"),
]

T.cmd_add(POOL, "UNC", [f"{u}|{t}" for u, t, _, _, _ in ROWS])
rows = T.load_pool(POOL)
for u, t, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r["note"] = note
            r["total"] = str(score)
            r["status"] = "approved"
            r["round"] = rnd
T.save_pool(POOL, rows)
print("round70 added:", len(ROWS))
