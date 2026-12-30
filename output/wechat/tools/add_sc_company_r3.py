# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "company"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzA3MzkzOTM1Ng==&mid=2247497832&idx=2&sn=dc8fa44312b2cfd507faa470ed231570&chksm=9e4fe31b8df8de9d9de4145baa1e7877d934514acd4eff97d1411b6b3503973e95d79ba393cc#rd", "2nm芯片成本暴涨20%引发普及危机,高通联发科紧急变阵对冲溢价风险", "芯闻社", 9, "从2nm成本切入分析高通混合阵列与联发科3nm下放双雄经营策略,产业视角客观", "company-r3-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzOTY1MDcyMQ==&mid=2247495181&idx=2&sn=d06fb707a53939e92a09745c5201755d&chksm=c33a0d0b7cf23d292c6ecf5b59e27babeb9e7622653b6a84d72465e734d5a43b9cde355a3fa5#rd", "英特尔陈立武:18A外部客户破冰、14A豪赌与2028翻盘,同时豪赌玻璃基板", "芯机计划", 10, "陈立武访谈核验式深析,18A/14A/EMIB/玻璃基板四线梳理且多信源交叉核验,英特尔转型最佳单篇", "company-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MDc1OTgyNA==&mid=2247484073&idx=1&sn=062a9d1577257cd0177511fbee97062e&chksm=ce2f4786aa890275a8533b64aa132541ce0fc6501296faae093cd57c1dfb4573b7ebb8233394#rd", "英特尔的埃米时代:对18A、PowerVia、RibbonFET及半导体王座争夺战的深度解析", "半导体材料与工艺设备", 10, "RibbonFET/PowerVia/EMIB/Foveros技术原理解析深入浅出,科普与技术公司视角兼备", "company-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDQxMjQxMg==&mid=2247483756&idx=1&sn=587f0fbee1ab7cd8837746aaf080c260&chksm=f26d41a3dc814bf9a21e51aaa6294b6ad4d30cf4c4c14c7494a4aea099c9c25fe95434e99c25#rd", "AGI时代英特尔生死局:输掉训练,能否赢下推理、编排与制造?——18A产能攻克全实录", "硅基立场", 9, "以产能攻克为主线全景复盘英特尔18A/14A/封装进展,会计陷阱解读客观有据", "company-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzI0NzQ2MjM5Mw==&mid=2247486002&idx=1&sn=3b139267c0ab4509bdfaee11ed5d3389&chksm=e82624bd201a57cff0f3af5c5a0fe05065e0a35148a9cee03e9c31424304e58c15ae3995a2fd#rd", "韦尔股份(豪威集团):王冠是买来的,周期是自己扛的", "周期拾遗", 9, "以并购史+周期视角拆解韦尔从分销商到CIS龙头的转变,含护城河与治理跟踪,经营分析客观", "company-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMjI5MTk1Mg==&mid=2247490265&idx=1&sn=688ceddb6c7739fd54151f06d4ec2ddc&chksm=f5f5914141d132e4a2dbc78f950e1b2a509122d84688330b87f15d381a2453cccab32df6924e#rd", "国产CIS龙头韦尔股份:从蛇吞象到全球第二,2026年为何业绩双杀?", "上市公司拆解", 9, "基于年报/中报/三季报的中性拆解,业务结构、行业格局、SWOT完整,声明不构成投资建议", "company-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MzU5NzMyMw==&mid=2247552565&idx=1&sn=43d68702da757f38947c83d2aae47400&chksm=fd2694c05119475058123fc38842382cef6987e000c64bb257954e29659e0808424ae7e81eac#rd", "国产AI芯片六小强:摩尔清微寒武纪、沐曦壁仞昆仑芯", "半导体产业纵横", 9, "五维度拆解六家国产AI芯片公司的技术路线/产品/商业化/资本表现,图谱式科普适合公司研究", "company-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5MTQ1NzAyMQ==&mid=2247485852&idx=1&sn=74e85aa2775014364bad1a0cd75fc6ca&chksm=975e7d7ea03feadbc11f17176dfeeb67e34403baca58aa6187f91067b4bc23d8dfe7800f214c#rd", "AI芯片三驾马车:GPU,ASIC,GPGPU到底谁更强?国产寒武纪,摩尔线程,壁仞,昇腾真实对比", "半导体观察", 9, "用类比讲清GPU/ASIC/GPGPU差异并客观对比国产四家路线与生态差距,科普属性强", "company-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzIyNTE0NDY4OQ==&mid=2247495281&idx=1&sn=0fe29a29338f824309d99e10809169dd&chksm=e955cf135dbcd6df98a83b93c686baac4b98407187e68aafa97f534374dc22ab970f062d1059#rd", "北方华创:平台化的利润代价是阶段性的", "好风科技研究", 9, "围绕平台化战略解释北方华创收入高增与利润承压的裂口,订单/现金流/产品线数据翔实", "company-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4OTQxNTg1Mg==&mid=2247484164&idx=1&sn=86005cc3648b1d30c18b1e15f74e4b64&chksm=f2a62de86da8485caab7c7ff8e1b7ac6490846d82def55c6d052f1139c552d0ca27ecae7b96c#rd", "北方华创中微半年报齐出炉,国产半导体设备成色如何?", "溯声观海", 8, "三巨头半年报横向对比,区分净利与扣非、平台化与尖刀并购两种打法,产业视角清晰", "company-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDY5MTkzNQ==&mid=2247485061&idx=1&sn=f1a43c0862d1346cbbf637f54e63e6de&chksm=c32a7dbf62903c1e4a962108b6ae737298ef3911efa507f0dc1534b1b056e9aa84ede97e4338#rd", "北方华创VS中微,谁更能打!", "芯知识", 8, "全能选手vs单项冠军的通俗对比,短小易懂,贴合科普定位", "company-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNjU0NjIzNw==&mid=2247487192&idx=1&sn=6b08300847d39070692cda2b1470ef3e&chksm=c1a82b44e15a1f22911d7fd55f66cfe2bc9f8960a1d0b79dd0600fd779c54474a4ffb3a1da36#rd", "北方华创:手握850亿订单无法交货!8家半导体设备紧缺部件梳理!", "芯链笔记", 8, "以零部件断供事件切入梳理设备产业链卡点环节,声明不含个股推荐,产业链视角独特", "company-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
