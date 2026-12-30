import sys
sys.path.insert(0, ".")
import rsd_tools as R

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzkyNzc1MTE4Nw==&mid=2247484247&idx=1&sn=c25ff000ab35267d0becebe8cb841d13",
     "《心经》五蕴皆空与《金刚经》应无所住：禅理同归的两部般若经典", "c25ff000ab35267d0becebe8cb841d13", "佛家", "R2", "两经比较阐释：应无所住/五蕴皆空/无相布施/平常心是道/生活运用四条"),
    ("http://mp.weixin.qq.com/s?__biz=MzU4Mzg5ODAwMA==&mid=2247494518&idx=1&sn=614fc0bd1ae8f0d92e301f83f3f467cb",
     "透过文字贯通法理悟达实相：水波与水喻解《心经》《金刚经》（得闲山人）", "614fc0bd1ae8f0d92e301f83f3f467cb", "佛家", "R2", "法师问答体：五蕴如波自性如水/诸法空相/本觉空性/大开圆解与明心见性之辨"),
    ("http://mp.weixin.qq.com/s?__biz=MzI1MTg3MzE2MQ==&mid=2247485601&idx=1&sn=c3218a53095bf450f6b5fa70e37fe705",
     "心经与金刚经核心智慧阐释（三）：应无所住而生其心逐字拆解+筏喻", "c3218a53095bf450f6b5fa70e37fe705", "佛家", "R2", "住=执着拆解/无所住而生其心非灭其心/法尚应舍何况非法/凡所有相皆是虚妄"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3NDQyMDY1OQ==&mid=2648354416&idx=1&sn=1d890fb1003ef3b02c357165a522c43f",
     "深度解读《金刚经》：般若智慧的精髓（慧超讲堂·七节学术版）", "1d890fb1003ef3b02c357165a522c43f", "佛家", "R2", "梵文原名/鸠摩罗什真谛玄奘三译本比较/金刚喻/扫相破执/缘起性空/空宗有宗"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3ODk1NzgxNg==&mid=2650522321&idx=2&sn=0fb527dc0e75b830d0749004d532d59d",
     "禅门公案：拈花一笑（万寿寺）", "0fb527dc0e75b830d0749004d532d59d", "佛家", "R2", "正法眼藏涅槃妙心释义/拈花拈珠皆可/本心在当下/六祖无文化而成千古祖师"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODQ5MDUwMA==&mid=2247485335&idx=1&sn=c4cdb4e2761641ed132c9fbf76dcab34",
     "世尊拈花迦叶微笑：禅宗心法传承解析（迦叶舍利弗阿难三问三答）", "c4cdb4e2761641ed132c9fbf76dcab34", "佛家", "R2", "叙事+四节解析：以心印心/指月之手/西天二十八祖到六祖传承谱/当下觉知"),
    ("http://mp.weixin.qq.com/s?__biz=MzI4NTYyNjExNQ==&mid=2247493607&idx=2&sn=1815b4a135dcf5cf5081c83c54971d78",
     "5个禅宗公案及释义：拈花微笑·达摩梁武帝·吃茶去·德山棒·临济喝", "1815b4a135dcf5cf5081c83c54971d78", "佛家", "R2", "五公案故事+意义双栏：功德之辨/当下体悟/截断思维分别/四种喝"),
    ("http://mp.weixin.qq.com/s?__biz=MzA5OTkyMDI4Ng==&mid=2460444849&idx=2&sn=ec280f544ce38d3158e494e2871d517c",
     "禅宗公案：不立文字的证道之境与生命智慧的现代转译（学修笔记·学术综述）", "ec280f544ce38d3158e494e2871d517c", "佛家", "R2", "五维度学术综述：历史脉络/反常合道三策略/哲学意涵/参话头/荣格马斯洛乔布斯现代诠释"),
]

R.cmd_add(rows)
