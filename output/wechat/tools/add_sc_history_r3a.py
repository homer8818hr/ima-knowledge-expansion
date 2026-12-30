# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "history"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzIwMDYzOTk3Ng==&mid=2247497876&idx=2&sn=942482c101d1c349e66b67eda497423d&chksm=97ec0d275ab54a6b6baab6735c41f8859736df210adaebae12dc962508afff67760680e8f516", "梁孟松离职背后的师徒恩怨", "大佬动向", 9, "梁孟松从台积电出走三星到中芯辞职风暴的人物故事,与蒋尚义师徒恩怨叙事完整", "history-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzAxOTIxNTg0Mg==&mid=2651012476&idx=1&sn=767c289354dcb6a3affc72d5fd18bdfd&chksm=811aa748a9f5dbba05475674b7b7d696396a675dc5044b63cc77069598f47a46bb583c4516bd", "“行业地震”!中芯内斗再起!蒋尚义回归引梁孟松不满愤提辞呈,理由:不被尊重与信任!", "EETOP", 8, "含梁孟松致董事会信函全文与蒋尚义任命公告,史料价值高", "history-r3-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyNDkyMTQ1Ng==&mid=2247535973&idx=1&sn=ed13dd8ae36873d1e6bdf90f44d24e35&chksm=fb70d9a13cfb2fa0540ec44b0a82daed7da6b808b63a5797a60392765503036ac81c32a6ea15", "英特尔:“芯片之王”的漫长冬天  科技沉浮录", "进击波财经", 9, "从摩尔格鲁夫到基辛格的英特尔兴衰公司史,人物与历史视角突出", "history-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NjE1MDcwMA==&mid=2651904849&idx=1&sn=3a39333cfbe0dbdfd30126219655da86&chksm=bc23069fccfc90044a05023fa7d6c2bfb9bed9b2978f957efa3afd790e04c08d5484bd9b1552", "变革已悄然开始 Intel换帅后能否拾起昔日荣光", "比特网", 8, "基辛格回归与英特尔换帅史,回顾格鲁夫存储器转型往事", "history-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyMjQxMzk3NA==&mid=2247549242&idx=2&sn=c663375621eddf8f1a321b3ff4b02694&chksm=c0b73b06917a18b8058a197e82c6aa151d9c07dcc3218ed43f26272ca5084690f0f8e66d2d69", "英特尔换帅重塑工程师文化:当务之急找回技术自信", "新浪科技", 9, "梳理英特尔八任CEO更替与诺伊斯摩尔格鲁夫铁三角传统,人物史脉络清晰", "history-r3-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3ODI5NDg0Mw==&mid=2654257220&idx=1&sn=1fa2f23a979c855503a2fc186220a575&chksm=85bac5d9e010181e3ebc57dddc5738b5c1a6e709f0b259203b01ebf6589077e77cd6b33d02ec", "台积电交棒内幕:为什么十几年后是魏哲家赢了?", "秦朔朋友圈", 10, "张忠谋传贤不传子的台积电接班制度史,魏哲家刘德音双首长制叙述深入", "history-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk1NzkwNjI0NA==&mid=2247486117&idx=1&sn=bea99a525cdb02078b58e9c2e729ce34&chksm=c2d9b7708e494ca591f322cd9782c3c3e1020f3c385fa2e7d6a769a0c44fe36c1f9876641257", "芯事堂人物志:台积电董事长魏哲家,我想涨价!多张合影,你认识几个?", "芯事堂", 8, "魏哲家从TI量测到接掌台积电的完整人物志,兼及后张忠谋时代公司战略", "history-r3-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzY4NDQ5NTA1NQ==&mid=2247483770&idx=1&sn=fd3ee27bf16e0f96008e3e27f7a2f4df&chksm=f2bc9235d384e749c506be0afdfa3cee89294a218d07d96c5c5a283bf2fb6686f66aa0728672", "华为何庭波:那一夜,备胎转正", "月生智能", 10, "海思总裁何庭波人物志,从光通信芯片到备胎一夜转正,注释来源翔实", "history-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NTA5MjkyNQ==&mid=2247568502&idx=1&sn=0e979970ba0de02e7b7c5536ddc64c12&chksm=cfa0b8ceee8fb0af3d41e065b9449522ae7c0ee3d6fb7d0cc228b4063c79bac114f95dff4d95", "转正了!华为海思,原来你是这样的“备胎”!", "每日经济新闻", 8, "海思从K3V1到麒麟980的备胎发展史与何庭波带队历程,事实记述扎实", "history-r3-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk0MDY0NTI3Mg==&mid=2247527399&idx=1&sn=8ef59fd716fa08245b5036ff7919715b&chksm=c3be316dcc5eeca993004f14fb9a513cf3480247d67eb859261433fb7c5ebb7df5a5286bad49", "何庭波-华为“芯片女皇”-海思掌舵人之30年卧薪尝胆的半导体生涯", "ICT的时游", 9, "何庭波1969-2026逐年编年史,含大量一手语录与同事回忆,人物史料丰富", "history-r3-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
