# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import xz_tools as X
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzkzOTI5Mzk2OQ==&mid=2247493865&idx=1&sn=a6025b10d43b041688858d932619e96f&chksm=c32e9697b3375dbce85d20bfc8e261f5dd90e0adc1b97a2c983364e870af65b61b116f0e1744", "别再念PPT了：学生来宣讲会到底想听什么？", 2, 10, "拆解学生最想听的8件事及对应宣讲话术示例，含薪资/加班/培养/反馈承诺写法与4问检验标准，可直接改宣讲稿。", "xz-r13-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwNTM3NzI5Nw==&mid=2247493270&idx=1&sn=8d6fd55439644249f311801e4a334916&chksm=96bd32e3846017e4c6253ec8aa725534c46b1cd6485235cd55522079b16fe2190bff1b615abd", "雇主品牌｜8月招聘日历：抢抓秋招黄金期，奔赴盛夏新未来！", 2, 9, "给出5大节点的借势切入点与标题文案、3套推文选题模板、发稿灵感及提前批1/5-1/3、补录占10%-20%等数据。", "xz-r13-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMTczOTExNA==&mid=2247507848&idx=1&sn=a4fc949735d83441492e677a0245ddf1&chksm=970988daa6a0abacb17e024ba95425bfe49c575568269b722bc740366287acb0e3940e18a009", "芯片公司：用八个步骤把雇主品牌“玩”起来", 2, 9, "附八步落地SOP表（动作/责任人/交付物），含技术宝典H5、why work for us板块、B站+GitHub月更≥2篇等具体物料与节奏。", "xz-r13-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNTM0MDIzMg==&mid=2247491887&idx=1&sn=ae32753bedf6d4a7b6ad75f0eec3c5ee&chksm=c3dd24cf1c9697f0b488c3b8365a7539832b20aa8138d5afd263142ea6a4b96c1ff9af8c1a84", "校园投放没效果？5个品牌真实案例，给你可复制的解法", 2, 8, "拆解5个校园体验式种草案例，含到访1000人/企微500人/UGC200篇、7城20场及招聘快闪2000人等数据与选型矩阵。", "xz-r13-c"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTYyNTMzOA==&mid=2247483766&idx=1&sn=2d46d18fa5d815f7da404864dbc58bd9&chksm=f1c51245ab439be86605f6aed6ac189a1b7112576c9f891851f1dd6aea09616076e1988916b9", "20万拍短剧带火楼盘，给招聘的启示：差异化才是破局关键", 2, 9, "以剧本杀招聘、48小时实战、员工成长纪录片3案例给播放量/转化率数据，附诊断—小范围试点—复制3步落地路径。", "xz-r13-c"),
    ("https://github.com/tuanductran/hr-skills", "tuanductran/hr-skills：HR内容与招聘营销技能库（雇主品牌/招聘营销提示词模板）", 2, 8, "104星非fork的HR Agent Skills库，含hr-employer-branding、hr-recruitment-marketing模块与可复用内容提示词、示例库。", "xz-r13-c"),
]
X.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows = X.load_pool()
for u,t,auth,score,note,rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":auth,"depth":2,"practical":1,"fresh":2,"fit":2,
                      "total":str(score),"status":"approved","round":rnd,"note":note})
X.save_pool(rows)
print("done", len(ROWS))
