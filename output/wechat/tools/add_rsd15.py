# -*- coding: utf-8 -*-
"""R15轮：禅宗语录（不昧因果/无门关/公案简析/吴言生禅诗话语/五灯会元讲记/易心八法）"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzA5ODk2MTczNQ==&mid=2648807103&idx=2&sn=48c091e13e2f6c0340ef489a2a830b5f",
     "海鸥|恰受与中论(四)：不昧因果（百丈野狐公案+中论八不中道+永明延寿万善同归集+休谟康德因果律中西比较）",
     "48c091e13e2f6c0340ef489a2a830b5f"),
    ("http://mp.weixin.qq.com/s?__biz=MzIzMzA3MDc1NA==&mid=2650857158&idx=1&sn=9c03639c8b166e2836ba12d11871d8b9",
     "无门关01 夹注序：公案的缘由（四千字：拈/提/颂行文格式+参公案与参话头之别+默照与疑情+念佛是谁）",
     "9c03639c8b166e2836ba12d11871d8b9"),
    ("http://mp.weixin.qq.com/s?__biz=MzIwMDc4NDI3OQ==&mid=2247483702&idx=1&sn=e8957538450bd02f56750b31e0392184",
     "禅宗公案简析（学术长文：词义/性质/地位/意义，引中峰广录、碧岩录三教老人序、传灯录1700则公案）",
     "e8957538450bd02f56750b31e0392184"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxNDAxOTE2Ng==&mid=2461978354&idx=1&sn=afc69d96d62d06204baeb441145d1350",
     "吴言生禅学研究：抛却家宝，迷失衣珠（唐宋禅诗话语体系，引涅槃经贫女宝藏喻/法华经衣珠喻/五灯会元）",
     "afc69d96d62d06204baeb441145d1350"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxNDAxOTE2Ng==&mid=2461979119&idx=1&sn=9a634ac4bf67a21f9ba289be7211e800",
     "吴言生禅学研究：缚脱同源，顿悟菩提（楞严经维摩经不二法门+道信僧璨谁缚汝公案+古尊宿语录）",
     "9a634ac4bf67a21f9ba289be7211e800"),
    ("http://mp.weixin.qq.com/s?__biz=MzI5NDIyNzM1Mg==&mid=2247483665&idx=1&sn=65b406b8bc882aba692b1d3c99bbd1c5",
     "张文江《五灯会元》讲记：岩头全奯（逐句拆解灯录原文，引周易/大学/柏拉图回忆说，德山托钵话考辨）",
     "65b406b8bc882aba692b1d3c99bbd1c5"),
    ("http://mp.weixin.qq.com/s?__biz=MjM5MDIzMDg2Mg==&mid=2650981129&idx=2&sn=d300382bce6fda04d3f9821bf628c807",
     "易心八法之截浑逐初探（下）：以禅宗武术临床为例（跨学科论文，拈花微笑/达摩初化梁武帝/慧可安心/一指禅/船子覆舟六公案赏析）",
     "d300382bce6fda04d3f9821bf628c807"),
]

rows = [(url, title, fp, "", "R15", "禅宗语录与公案学") for url, title, fp in items]
T.cmd_add(rows)
print("R15 added:", len(rows))
