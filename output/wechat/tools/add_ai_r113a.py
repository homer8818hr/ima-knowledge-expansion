# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 真实使用日记 / 踩坑复盘
    ("https://mp.weixin.qq.com/s?__biz=MzY4NTI4NDQ4OA==&mid=2247484775&idx=1&sn=c6aa46e25ffc33c7d15453394b88dc31&chksm=f2e053fd464e0d1343686edd084e001d51d35e2ddfb7e9e3beb7cb6f877362492b1d036d30a2#rd",
     "从装上到出活：我用WorkBuddy跑完一整套流程，把踩过的坑和心得一次说透（附保姆级教程）", "WB", 10,
     "按上手跑通调教进阶远程验收六阶段复盘：左下单中聊天右收货，三模式心法、自定义指令与专家技能连接器三层进阶", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MTE4MDE5OA==&mid=2247485586&idx=1&sn=8b5f95944c43936724b2ff5ed5cb15be&chksm=f521af56f8e32d803c705fef0ab326dcf3ebfeffa0f0f4bd748cf3f98917d726aa7a6b0cab43#rd",
     "跟 WorkBuddy 磨合的这五天：五篇实操，一次复盘", "WB", 9,
     "五天五篇实操复盘：手搓到跑通、出图偏糊踩坑、AI罢工重开对话、AppID两把钥匙打通草稿箱、一句话搭家庭日记账", "ai-r113-a"),
    # 零基础入门 / 安装配置
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTQ1NTU3NQ==&mid=2247484114&idx=1&sn=0a7c10ab17d6096ee16301dbd660f9c8&chksm=f55710facb3a939b4c880db5d6a8c7c7ab58a3b24b1b4bc3e3fabdb4c2a4b8727817da88564f#rd",
     "WorkBuddy 从安装到上手：新手一篇入门，看完就会用", "WB", 9,
     "零基础7天上手计划：三版本选择、界面扫盲、三模式区别、第一份周报实操、专属技能与6个新手坑，附真实踩坑心得", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU3MDAwNjAwNQ==&mid=2247484109&idx=1&sn=75663f3a85e4cfb64c636f9737e02bbb&chksm=fdf7e18798a7e9b6fd01eb4aaef4363f9dbb19f5963245324ffde5b0aa7916414df3562418a2#rd",
     "WorkBuddy保姆级使用攻略：从下载安装到避坑进阶，一篇全搞懂！", "WB", 9,
     "安装前环境检查、下载安装、登录配置、工作区设定、5个实用技巧（先规划再执行、多轮打磨）与6条避坑要点及自查清单", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNDQ2NTM2Mg==&mid=2247488495&idx=1&sn=e70004173add5f2227b9d970a49b3fde&chksm=968e9d2303906f34f2f0cae78fbba5a8a733ceacbe8ba3b14f17c19b318b78448cbdc179c920#rd",
     "WorkBuddy 保姆级教程：从安装配置到独立完成工作任务", "WB", 9,
     "十分钟安装与首次四件事，主界面五区、八段式任务模板、起步8个技能、专家技能连接器协作与指令三层写法", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MzE2MTE4NQ==&mid=2650058670&idx=1&sn=8c11122ddee235e8f8b5a5f49e5b5058&chksm=bf44c2b1c6ab8c6435f8dfbbfb457866b34ff8a35465c3a71914b2441b35703670596dff7f9b#rd",
     "WorkBuddy 实操教程从零开始，新手一看就会的上手指南（一）", "WB", 8,
     "讲清界面三区与专家技能连接器资料库含义，并实操Word转PPT的新建分组、上传文档、输入指令、预览、确认定稿全流程", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDM4NzY1Mw==&mid=2247484864&idx=1&sn=9fc1da8aae56e195fe570978347191cb&chksm=f2d3a25901dc5675b5ae930ba2266e5d9bb95d282d74d31f1260786866675872675272dd8ab6#rd",
     "腾讯WorkBuddy保姆级教程来了！第1期：从下载安装到登录，手把手教会你", "WB", 8,
     "从官网下载到扫码登录手把手教学，讲清执行验收返工闭环、高危指令拦截与权限边界，建议先给专门文件夹再逐步放开授权", "ai-r113-a"),
    # 一周实战 / 效率提升案例
    ("https://mp.weixin.qq.com/s?__biz=MzcwMzQ4MDg5Nw==&mid=2247483658&idx=1&sn=c806c80ff921c4246c4762ec8f836850&chksm=f5126d60c71fb6f644eaf7b66edfdad7711760a970cec2be07c2c86b4a3ea3f0460dc962288b#rd",
     "WorkBuddy 装好后，第一周该拿它练什么？5个立刻见效的用法", "WB", 9,
     "第一周5个立刻见效用法：周报、会议纪要、表格整理、先大纲后PPT、整理杂乱文件夹，附可复制指令与积分节省4招", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjM1OTU1MA==&mid=2247485220&idx=1&sn=7b5b40644b0741ec1baf710f369ecc07&chksm=f252efedd3286fd187fca91f210653c7633e3a214684e7a447f907a8cb0714e1c10552457b00#rd",
     "WorkBuddy这20个超实用玩法，效率直接翻倍", "WB", 9,
     "20个可复制场景分五类：工作台与自动化、内容与数据处理、文件报告生产、协同提效，每场景给输入步骤输出与验收标准", "ai-r113-a"),
    # 跨工具对比体验
    ("https://mp.weixin.qq.com/s?__biz=MzY4NjQ3NTM1OQ==&mid=2247483672&idx=1&sn=3b3fa706a4bc95730bec0a3e0dd35eb5&chksm=f20e44d809385823aa71ea0c663fc4d8bb298437774f7d74ab5a5043333e9493345d49a8a790#rd",
     "都叫 AI Agent，差距比想象中大：WorkBuddy、扣子、Kimi、豆包、元宝、Manus 六家横评", "WB", 9,
     "2026年10月六家AI Agent横评：价目、优缺点、短板与按场景选型，点明WorkBuddy强在本地执行与微信远程派活", "ai-r113-a"),
    # 提示词 / 指令模板
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjg0MTk5MA==&mid=2247485729&idx=1&sn=c5852bd0c1949862fc231f6e9926b7da&chksm=f1abf33641fe846e64b9d1067dfe7cd246d4d17287be8f032bb41d824ed1b5efdcea967d6fb8#rd",
     "WorkBuddy提示词编写指南：5个步骤，附6套可套用模板", "SKILL", 9,
     "提示词五项信息与五步写法，三版对照注册接口、六套模板、五种跑偏写法与五种改进办法，再以日志脚本三轮迭代示范", "ai-r113-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwODQ1MTA3Mw==&mid=2247483724&idx=1&sn=f9c79cfe234d0ec3732d450a98215d6f&chksm=f48067fce3bd921f887cba5a7ffd17df3cdb78a287a408c297068c36d6fe31fa7fc3143746a0#rd",
     "WorkBuddy日常怎么用？17个高频案例场景一次看全", "SKILL", 8,
     "17个高频案例分办公学习创作数据五类，每条配可直接抄的提示词，另给五条编写原则、4条最佳实践与4个常见报错解法", "ai-r113-a"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
