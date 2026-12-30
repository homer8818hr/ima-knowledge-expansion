# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "material"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzUxNTM2MQ==&mid=2247483894&idx=1&sn=dcc6d72d4bfe542c2e33dd040ebd3ea4", "【行业格局】半导体硅片:12英寸国产化率两成,五强占七成二", "行业研究报告", 10, "八类片型与制程分层讲透，含市场规模、五强格局、良率认证瓶颈及A股公司经营数据，产业与项目管理视角完整", "material-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTE5NTAzMA==&mid=2247483975&idx=1&sn=21d1b00e2e9e54c9f028b1e1fb71b94d", "【Day 029】硅片制造:从石英砂到12英寸抛光片,国产化率多少?", "硅知识日历", 8, "一句话讲清西门子法提纯到拉棒切抛外延的完整流程，附国产化率与三大瓶颈，纯科普无导流", "material-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzM1MDIwNA==&mid=2247483786&idx=1&sn=9f9b3b44e6784f43f92827fbb4e17908", "12英寸中高端硅片,卡在哪了", "产业研究号", 10, "系统拆解外延片SOI退火片高阻片等高端路线、国际差距追赶时间表及上游材料设备国产替代链条，最完整的硅片深度分析", "material-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI4OTY3MjY0OA==&mid=2247533894&idx=1&sn=ef1983d9d72e24734aef706822f4d612", "12英寸硅片:半导体制造核心材料,产业链、竞争格局、工艺流程全解析", "战略产业新研究", 9, "以产业链上下游图、技术演进史、拉晶切磨抛流程及SOI工艺图系统科普12英寸硅片，图解丰富", "material-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzkzNzE5MQ==&mid=2247484473&idx=1&sn=d375434b69e7be812c358137d922794e", "光刻胶:KrF已站稳,ArF刚起步,EUV为零, 中国半导体材料最难啃的骨头", "产业研究号", 10, "以KrF站稳ArF起步EUV为零的三级阶梯为主线，含日美格局、验证壁垒与三大变量判断，产业洞察透彻", "material-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MjA4MjA4MA==&mid=2655347741&idx=5&sn=511f8b3b085017cba3e7b1e4f8125f18", "日本,不敢断供光刻胶", "科工力量", 9, "以断供传闻辟谣切入，用投影仪底片和三角难题通俗科普光刻胶，并梳理国内外产线国产化进展", "material-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5Nzc0ODE5OA==&mid=2247489846&idx=1&sn=ea90bb2f738f840d559ed78d5f6eb479", "【A025】配方能逆向,树脂不能——半导体光刻胶:从g/i线到High-NA EUV的国产化阶梯", "涵煦琪华", 10, "六代光刻胶加四口径市场辨析加国产化阶梯表，再拆树脂光酸MOR工艺与六家企业样本，深度产业研究", "material-r2-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU5MTYwNjQ0Mg==&mid=2247484974&idx=1&sn=c91e48a77134189a65c0b1c0f2820c12", "硅基溯源·vol.031·CMP/靶材/湿化学·三段被低估的耗材", "硅基溯源", 10, "耗材视角串起CMP抛光液靶材湿化学品三段，含全球寡头格局、国产化档位表与代表公司案例，科普与产业兼备", "material-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0NzYzNDYzMA==&mid=2247484667&idx=1&sn=135f70f1f66ea7e1e1678fc730d1e680", "半导体材料深度科普(下)抛光液·抛光垫·湿电子化学品·气体全梳理", "产业科普号", 10, "用擦桌子比喻讲CMP，并厘清大宗气体特气前驱体三者区别，附三体全景图，典型科普应用层好文", "material-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NTMzNzExNg==&mid=2247499844&idx=1&sn=29a35893c87ecac96a6cddd3ada4f5f7", "详解第三代半导体材料:碳化硅和氮化镓", "芯片技术与工艺", 8, "按三代演进科普SiC与GaN的禁带击穿场强热导等特性与应用分野，无广告纯科普", "material-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1ODc4MjAzNQ==&mid=2247488903&idx=2&sn=f16419783fe30ded4437e9dd2008fcec", "一文梳理:半导体材料产业链(光刻胶/靶材/特种气体/湿电子化学品等)", "先元资本", 9, "四层塔图解覆盖衬底光刻工艺封装材料，四张分图给出口径规模与国产化率，产业链入门科普佳作", "material-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
