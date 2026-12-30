# -*- coding: utf-8 -*-
"""第72-76轮：数字生命卡兹克扩容R3（5轮6篇，目标：未分类）"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import ima_tools as T

POOL = r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\candidate_pool.csv"
ROWS = [
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647687203&idx=1&sn=a58bc4411e8226b629f1b5c61509a198",
     "刚刚,可灵4.0深夜上线,支持30秒一镜到底,熟悉的可灵回来了。", 9, "卡兹克本号原文（烧数万积分实测）：30秒直出城市追逐/电梯打斗/花样滑冰+纸箱形变物理细节+多帧参考与全能参考（15项素材组合）+1080P30秒450积分约16元/Flash打样打法+10-bit 4K HDR预告", "72"),
    ("http://mp.weixin.qq.com/s?__biz=MzU5ODU1Mjg5Nw==&mid=2247840209&idx=1&sn=c6777bd70131e4fd3ffe620335c71480",
     "我去了中国AI公司最密集的街头,看到了一个被折叠的真实世界", 9, "卡兹克ChatGPT四周年特辑（转载全文）：海淀原点大厦街采四个样本（商科女生黑客松落地智能药盒/亏15万中年创业者转儿童AI课还债/IT老炮产业生态难题/工地母亲问AI要不要报班），AI红利与折叠世界的双面记录", "73"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647687560&idx=1&sn=21bc3012999d047ae825f08631252562",
     "我好像陷入了某种,AI时代的虚无主义。", 9, "卡兹克本号原文：风灵月影开挂10分钟删博德之门3的隐喻+塞尔达150小时旅程+技能树被AI瞬间点亮的虚无+1905年科举废除刘大鹏《退想斋日记》故事+人生不是为了通关、支线才构成一生", "74"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647687805&idx=1&sn=0f08cbd84fec963afc0236cb390483fd",
     "手把手教你用AI逆向现实世界,把一切改成自己喜欢的样子。", 9, "卡兹克本号原文：Codex+ADB逆向4台小米电视去广告重做桌面/粒子屏保Skill/Claude逆向补光灯统一控制台+音游彩蛋/多机位相机控制台部署飞书+REA逆向智能马桶+设计心理学视角：从使用者到参与设计者", "75"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5MzQxMjUwMA==&mid=2652004262&idx=1&sn=7faa97602bbe9748a1be85d5f4690206",
     "史上最大IPO:藏在Anthropic招股书里的11个有趣细节", 10, "卡兹克招股书拆解（转载全文）：ANT代码/五个季度收入涨30倍与每1美元算力换2.08收入/807亿亏损是可转债公允价值/15亿美元Bartz版权和解与Project Panama切书扫描/5-7%违规客户收入/7美元F类股控股权/股价每涨50%捐2%公益/8954亿照付不议算力合同", "76"),
    ("http://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647688142&idx=1&sn=d03031981487ee1edda93692ef6b941e",
     "DeepSeek Harness养鱼教程来了,一文送你的肥鱼当上主播。", 9, "卡兹克本号原文：QQ官方机器人@tencent-connect/dsh-qqbot与非官方NapCat两条路+大肥鱼人设卡完整模板（防身份伪造/信息出口/执行克制底线）+B站放鱼三禁令+抖音直播两版迭代（问支付密码不漏）+三通道共享记忆", "76"),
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
print("round72-76 added:", len(ROWS))
