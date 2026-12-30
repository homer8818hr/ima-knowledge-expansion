# -*- coding: utf-8 -*-
"""R19轮：三教智慧在现代生活/身心/心理的应用"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzIzNjQ4OTMwOA==&mid=2247512831&idx=1&sn=9b216522c968c0ef658c541e9ae8c73a",
     "第五届茶道哲学高峰论坛：正念茶道在身心调节中的应用前景（中国农科院周智修，儒释道静坐调息+中医治未病+卡巴金正念+心流理论，教育康养应用）",
     "9b216522c968c0ef658c541e9ae8c73a"),
    ("http://mp.weixin.qq.com/s?__biz=Mzk4ODE2NjkyNw==&mid=2247484451&idx=1&sn=8f134b473a80dd44aa2e80c20357b49a",
     "破禅之惑：从滥用迷思到本真回归（禅字梵语语义嬗变+俱舍论止观净虑三重维度+DMN神经科学+禅意消费批判+硅谷/芬兰现代实践）",
     "8f134b473a80dd44aa2e80c20357b49a"),
    ("http://mp.weixin.qq.com/s?__biz=MzI1OTYwMTI4OA==&mid=2247484254&idx=1&sn=907a873dd71a16d53a2fbe97a28ce098",
     "六祖坛经：一部草根经典为何能够流传千年的密码（版本演变+三教合流+丛林制度+居士传承+跨文化翻译+现代科技时代心灵疗愈，三维传承模型）",
     "907a873dd71a16d53a2fbe97a28ce098"),
]

rows = [(url, title, fp, "", "R19", "三教智慧现代应用") for url, title, fp in items]
T.cmd_add(rows)
print("R19 added:", len(rows))
