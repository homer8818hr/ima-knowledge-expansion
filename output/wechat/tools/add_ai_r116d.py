# -*- coding: utf-8 -*-
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # WorkBuddy 数据分析 / Excel / 可视化实战
    ("https://mp.weixin.qq.com/s?__biz=MzYzNzk2MDI3MA==&mid=2247484997&idx=1&sn=e623bbe51206024275b9d6b921ca9ee1",
     "WorkBuddy 数据分析实战来了:7 个真实案例,手把手跑通完整流程(附源文件提示词)", "WB", 10,
     "7个实战案例：先体检字段与口径，再算指标，输出HTML看板+Word报告+Excel清单，附9项验收与独立复核提示词", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNTY0NTQxOQ==&mid=2247484454&idx=1&sn=b90af97768db036bbe61e22e928a955f",
     "WorkBuddy Excel 绝杀,一键搞定Excel数据清洗与可视化(附教程)", "WB", 9,
     "以5万行脏销售表复现四步：诊断行列异常、去重清洗另存、月度汇总出图、SheetAgent透视，含12表合并、定时任务与4个踩坑", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4MjQzODI5NA==&mid=2247485694&idx=1&sn=835c73e05e55cff9a2c8c06de4dd0362",
     "WorkBuddy从入门到精通(十一):实战二,数据分析并可视化", "WB", 8,
     "按喂数据、四要素提问、三样点验收拆解WorkBuddy数据分析实战，强调指标口径以表内字段为准、图表导出图片结论导出CSV", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5ODUxMjIzNg==&mid=2447656488&idx=1&sn=f5e59bd03aef99797ebb794473c4342b",
     "10组AI数据分析提示词:从Excel到经营分析,直接复制就能用", "SKILL", 8,
     "10组办公数据分析提示词覆盖Excel概览、销售、经营、趋势、客户、库存、财务、部门效率、问卷与PPT汇报，附核对与行动建议", "ai-r116-d"),
    # AI 做 PPT 工作流
    ("https://mp.weixin.qq.com/s?__biz=MzA5NzQwNjQ4MA==&mid=2651166768&idx=1&sn=ce060c3f8b10d0b68845c9874e7e0f30",
     "我真的测出来了一个稳定、高质量的AI PPT工作流", "SKILL", 9,
     "双模型PK出大纲、提取设计规范、ImageGen每页3稿、Presentation skill 1:1复刻可编辑PPT、终版双模型校验六步闭环", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjU0NDgxNg==&mid=2247483746&idx=1&sn=fff2c223810949ab87dbce92e3138cce",
     "测完十几款“一键生成 PPT”的 AI 后,我换成了这套两步工作流", "SKILL", 9,
     "先让AI用真材料写逐页剧本（锁字数、结论式标题、标视觉形态），再选pptx/HTML/风格图三条出页路线，附极简视觉风格卡", "ai-r116-d"),
    # 会议纪要 / 邮件 / 汇报写作
    ("https://mp.weixin.qq.com/s?__biz=Mzg4NDE2NzYyMQ==&mid=2247485134&idx=1&sn=8c1abb79edd97e98fda6139e8ff5fbd9",
     "纪要和邮件怎么让 AI 写得像你自己?", "SKILL", 9,
     "纪要锁死已定结论/待拍板分歧/待办三栏并标未明确，邮件限150字去客套并喂2段旧消息仿语气，发送前30秒三查", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzOTQ1ODQxOQ==&mid=2247484857&idx=1&sn=f8a6f9a7ec6bc55fbcdaa4876812f530",
     "年终总结别再熬夜憋字:四步把流水账改成“无 AI 味”汇报稿", "SKILL", 9,
     "先让AI把周报碎料整理成表并反问补数据，再按结果优先出稿、缺数留占位，用禁词黑名单去AI味，最后扮演领导挑刺", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5ODIzNTY3OQ==&mid=2247483894&idx=4&sn=7085eb02be22e3162969fed84fdab33b",
     "别再让 AI “帮我写份周报”了!打工人 2026 必存的 5 套去 AI 味结构化提示词(直接复制)", "SKILL", 8,
     "5套模板覆盖周报复盘、会议纪要四块、拒活催进度双版本、合同红黄绿扫雷、表格异常排查，附禁词/节奏/诚实三把锁", "ai-r116-d"),
    # 公文 / 体制内材料写作
    ("https://mp.weixin.qq.com/s?__biz=MzA3NTAzMjQxNw==&mid=2448032655&idx=1&sn=c4724ff6aa52ef5debd49406e47dd408",
     "官媒批的AI八股文,别再写!体制内9种公文材料提示词直接抄", "SKILL", 9,
     "援引官媒批AI八股文，拆领导讲话、工作汇报、总结、方案、简报、表态发言、对照检查、事迹、通知9类提示词并配实例", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNDI4NzE5OQ==&mid=2247483853&idx=1&sn=742dc5eb888914f37f654bc8c22c4a78",
     "体制内AI公文写作SOP(实操全流程干货)", "SKILL", 9,
     "把AI当资料员/结构师/初稿手/润色编辑/审稿陪练五角色，七步SOP从对焦领导需求到多维复核，附各步提示词与风险清单", "ai-r116-d"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjIwMTkzNQ==&mid=2247484134&idx=1&sn=a2eba369814df63abe3660533e03b023",
     "急稿场景下 AI 辅助公文写作完整实操方法", "SKILL", 9,
     "基层急稿五步法：三定拆解需求、先出2-3套提纲人工定框、分段成稿、站位导向事实文字合规五校准，附标准指令模板", "ai-r116-d"),
]
# 自身防重：URL 指纹唯一且均为有效 sn
_fps = [T.extract_fp(u) for u, *_ in ROWS]
assert all(f and re.fullmatch(r"[0-9a-f]{32}", f) for f in _fps), _fps
assert len(set(_fps)) == len(_fps), "ROWS 内存在重复URL"
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": 2, "depth": 2, "practical": 1, "fresh": 2, "fit": 2, "total": str(score),
                      "status": "approved", "folder": folder, "round": rnd, "note": note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
