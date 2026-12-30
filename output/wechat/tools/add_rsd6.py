import sys
sys.path.insert(0, ".")
import rsd_tools as R

rows = [
    ("http://mp.weixin.qq.com/s?__biz=MzcwNDQwNDY2Mw==&mid=2247483699&idx=1&sn=72ff72cc1c9eb9eb2ad170adaeb67059",
     "四书解读感悟：论语践日常·孟子铸风骨·中庸达境界·大学立框架", "72ff72cc1c9eb9eb2ad170adaeb67059", "儒家", "R6", "四书分篇感悟+金句（不义而富贵如浮云/慎独/知止而后有定）"),
    ("http://mp.weixin.qq.com/s?__biz=MzAxNjUxMzEzMw==&mid=2650175918&idx=1&sn=0d7a3425e3796cbf0e6a630d376fcc03",
     "清和君讲四书：《论语》《孟子》《大学》《中庸》总导读与阅读书单", "0d7a3425e3796cbf0e6a630d376fcc03", "儒家", "R6", "33万字四书导读索引：朱熹四书次第（大学定规模论语定根本孟子观发越中庸求微妙）+百余种书单"),
    ("http://mp.weixin.qq.com/s?__biz=MzYzMTU3MDA1OQ==&mid=2247484277&idx=1&sn=fc97ab0c6962579e5637085e59c92b91",
     "《中庸》天性之学系统研习：天性-四善端-中和-五伦-知行三层完整闭环", "fc97ab0c6962579e5637085e59c92b91", "儒家", "R6", "课程整理：四善端随年龄显化（0-3恻隐/3-7羞恶/7-14恭敬/14+是非）/中和定义/好学力行知耻三妙法"),
    ("http://mp.weixin.qq.com/s?__biz=MzY5MDE0OTQyMQ==&mid=2247483696&idx=1&sn=ea1ca7aab021c541b36e26ac7d802add",
     "《中庸》解读：从高明处读四书（曾子敦厚·子思高明·重建道统·性与天道）", "ea1ca7aab021c541b36e26ac7d802add", "儒家", "R6", "学术讲授：小受大走典故/四书作者与次第/中庸叩问存在本质/极高明而道中庸/朱子重建道统"),
]

R.cmd_add(rows)
