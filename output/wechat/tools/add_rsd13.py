# -*- coding: utf-8 -*-
"""R13轮：宋元明清三教合一思想"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rsd_tools as T

items = [
    ("http://mp.weixin.qq.com/s?__biz=MzA5NTYxMTkxNQ==&mid=211238681&idx=4&sn=d227b7e9d537a4dbd98f2c3ccf20f250",
     "三教合一与全真道（王重阳三教同源同功平等并用四特征+文化渊源）",
     "d227b7e9d537a4dbd98f2c3ccf20f250"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwMjU5NDQ3MA==&mid=2649331827&idx=5&sn=e7d62d1ba31b30e37461d48da2fead94",
     "王重阳全真派始祖儒释道合一性命双修（南北宗对照+立教十五论考据）",
     "e7d62d1ba31b30e37461d48da2fead94"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyMjUzODcyMQ==&mid=2247571139&idx=1&sn=7edb7e50382eacd818b0fc74da36d468",
     "全真道南北宗东华帝君三教合一完整梳理（含关键文献清单）",
     "7edb7e50382eacd818b0fc74da36d468"),
    ("http://mp.weixin.qq.com/s?__biz=MzAwODU4MTMzNA==&mid=2650525873&idx=5&sn=fefc764280d03cc893bb4e751c7509b9",
     "陈俊民：宋明三教合一思潮中的心性旨趣（鹅湖月刊学术论文）",
     "fefc764280d03cc893bb4e751c7509b9"),
    ("http://mp.weixin.qq.com/s?__biz=MzU3OTc1NzM5OQ==&mid=2247601344&idx=3&sn=7a93548a55c418e2736000d6b91c3de7",
     "三教归心：王阳明对三教合一思想的传承与超越（西南民族大学学术论文）",
     "7a93548a55c418e2736000d6b91c3de7"),
    ("http://mp.weixin.qq.com/s?__biz=MzkyNDI1MzI4MQ==&mid=2247485097&idx=4&sn=fd9c9eeec542b964a83774bfbb0e8fe3",
     "宋明理学四派综述（理本/心本/气本/象数+儒表佛里辨析）",
     "fd9c9eeec542b964a83774bfbb0e8fe3"),
]

rows = [(url, title, fp, "", "R13", "宋元明清三教合一思想") for url, title, fp in items]
T.cmd_add(rows)
print("R13 added:", len(rows))
