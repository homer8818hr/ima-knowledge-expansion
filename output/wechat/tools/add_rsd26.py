# -*- coding: utf-8 -*-
"""R26轮：宋明理学学术专文"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=Mzk0MDI5NjgwOA==&mid=2247484737&idx=1&sn=e1b087893256c25b41daa70348cfdcf6",
     "张立文：儒佛之辩与宋明理学(三)（分系说：主流濂洛关闽与非主流新学蜀学婺学/批判牟宗三五系说/自创程朱陆王张王气学三系/湖湘学派离析考/朱陆鹅湖之会/阳明心学三辨）",
     "e1b087893256c25b41daa70348cfdcf6"),
    ("http://mp.weixin.qq.com/s?__biz=MzI4MzI5NTczMg==&mid=2247494964&idx=1&sn=a61d00335cf3e9a24685a03578763b8d",
     "许家星：宋明理学研究的开拓与正名——以蔡方鹿《宋明理学论稿》为中心（宁波党校学报2025/史论结合/经学向度/道统论/理学与反理学之辨）",
     "a61d00335cf3e9a24685a03578763b8d"),
    ("http://mp.weixin.qq.com/s?__biz=MzA3ODQwMjA0Nw==&mid=2247484107&idx=1&sn=e8f7f17c4121dd028dd2f958ee05bff8",
     "宋明理学的形成与发展（系统综述：唐宋转型背景/韩愈李翱先驱/二程朱熹体系化/陆王心学崛起/理学心学论争三端/明末清初转向）",
     "e8f7f17c4121dd028dd2f958ee05bff8"),
]

rows = [(url, title, fp, "", "R26", "宋明理学学术") for url, title, fp in items]
T.cmd_add(rows)
print("R26 added:", len(rows))
