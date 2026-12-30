# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTA5NzI3OQ==&mid=2247484236&idx=1&sn=bd65c0b5b48c940ef28a06d88acb8c75",
     "OpenAI Skydive 深度分析报告：安全、隐私与落地边界", "THINK", 10,
     "逐行拆解系统卡附录：双层监控召回率90.3%、红队修复后仍25%可复现、提示注入与整屏上云张力，附场景适配矩阵与上线前检查清单，安全隐私深度稀缺", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI2OTk2MjM1Mg==&mid=2247491339&idx=1&sn=9ae47e4c4bc391c7c51edfa0ac0cc0de",
     "Skydive解析报告：市场在争议的四件事", "THINK", 10,
     "以十观点速览+三主线两派分裂全景梳理发布争议：额度、隐私、可靠性三道门槛与桌面入口之争，广引中外媒体实测，判断克制", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjQwMDU4OA==&mid=2447966071&idx=1&sn=d9fd8aefd085953a6233372eb44ff5a9",
     "OpenAI推出Skydive快17倍，但额度不够用", "THINK", 10,
     "辨析10x/17x/26x/5x四种口径，提出快的是手不是脑、瓶颈从模型挪到软件与人的独立判断，附分人群迁移清单与反面局限", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mjc1NjM3MjY2MA==&mid=2691574913&idx=1&sn=ff0cc9d8e93f07b09571dba8a6afbff0",
     "很快的Skydive，和昂贵的AI速度", "THINK", 10,
     "深挖速度价值本质：手翻书变连续视频、快53%价格涨10倍、消费级AI的S曲线，并联机器人实时动作分块研究，视角独特", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNjgxNDQ4OA==&mid=2247484467&idx=1&sn=d6e2dd00e5e16a5c06e06c3900607a04",
     "一文吃透Skydive与DSH电脑操控：底层原理、区别与8种实用玩法", "SKILL", 9,
     "对比Skydive实时流与DeepSeek Harness控件树两条路线，给出cua-mcp接入Cursor/Claude Code配置、三条启动路线命令、安全闸与防翻车模板", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMjA5MDAwMA==&mid=2455733237&idx=1&sn=4645216725c0cdda4442daf3bd9f93b2",
     "SkyDive的10个神仙用法：微信回消息、群聊日报、发票录入实战", "CASE", 9,
     "第一人称实测10个微信与办公落地场景，含自动爬楼写日报、发票归档报销、自媒体分发与防封号建议，应用层案例具体可复用", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTQ2NTY3MA==&mid=2247483910&idx=1&sn=5a70e40cdbba50f586c02058ffc76177",
     "Skydive自己看屏动嘴开打，清原神日常周常没问题但钱包先扛不住", "CASE", 8,
     "切入游戏代练这一新场景：按键精灵对比、玩家社区实测、费用与反作弊三道关，另记罗技股价反应，实测视角有新意", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMjQ0NzI0OQ==&mid=2247507545&idx=1&sn=cef5f32bebd916803be4cc7253a35fdc",
     "有人用Skydive逆向自己，30分钟干出一个开源版Freefall", "OTHER", 9,
     "追踪发布当天开源复刻Freefall：逆向过程、连续截屏与决策模型分流原理、四种模式、MCP Server接入Claude Code/Cursor，开源生态追踪新角度", "ai-r97-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzNDcxNTc4Mw==&mid=2247484814&idx=1&sn=946c9df468ffcfff4c44494e750dbf3c",
     "OpenAI发布Skydive：用最贵的大模型去点鼠标，记得去看账单", "THINK", 8,
     "从工程落地视角给出GUI拟人操作只是过渡、API/CLI/Harness才是终局的独立判断，兼论舆论两极撕裂与算力成本，观点鲜明", "ai-r97-1"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
