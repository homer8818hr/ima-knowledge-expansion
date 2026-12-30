# -*- coding: utf-8 -*-
"""芯片设计文件夹5轮：6篇候选入池"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T

ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzYzODk5ODYxOA==&mid=2247484834&idx=2&sn=85067b8d34941ad3a254e36ea7d31dfc",
     "RISC-V走向中心:国产CPU架构的进击与生态门槛", "SICA半导体产业链图谱", 10,
     "2026国产RISC-V三线并进：玄铁C950单核70分原生支持千亿大模型/香山昆明湖16.5分/GHz全球最强开源核/蓝芯LX500+联想问天全球首台RISC-V量产服务器；真需求vs伪概念辨析（信创+AI推理），软件生态才是真门槛，四个观测点", "design-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2MTU4NTI3NA==&mid=2247494206&idx=1&sn=6ab02e9e8820971237d3d57cd24b5549",
     "模拟IC后端设计全流程详解:和数字版图完全不一样!", "EDA星球", 9,
     "模拟后端量产级七步流程（电路定型→floorplan→器件布局→布线→DRC/LVS→寄生后仿真→流片签核）；为何无法全自动（连续信号容错率低/失配温漂/RC寄生）；共质心叉指布局；数模后端对比表；模拟工程师替代性低的原因", "design-2"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3NjcyMDI5Mg==&mid=2247585195&idx=6&sn=8d45ea3b88735b65c4ac96a45299545f",
     "2026年中国芯片设计行业发展现状及前景分析报告", "锋行链盟", 10,
     "2025销售规模8357.3亿元+29.4%/3901家企业/831家亿元俱乐部/人才缺口26万；设计五阶段完整流程（系统级→RTL验证→综合DFT→物理设计→签核）；三大模式Fabless/IDM/Chipless；寒武纪营收+453%首次盈利；大基金三期3440亿", "design-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTk5MjIzOQ==&mid=2247483693&idx=1&sn=c20d342cbd5397c173e60f86177cc4a0",
     "2026年国产FPGA市场观察(一):七大品牌技术路线与产品实力分析", "行业观察号", 9,
     "紫光同创/安路/高云/复旦微/京微齐力/成都华微/智多晶七家技术路线与产品系列全梳理；2026三大变化（低端到中高端/技术差异化/客户关注整体方案）；横向对比表；国产FPGA竞争关键五要素", "design-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyNTk5MjIzOQ==&mid=2247483702&idx=1&sn=c0dee848a679d9dd630c19791bf580cf",
     "2026年国产FPGA市场观察(二):芯片价格、交期与性能,国产替代到底有多大优势?", "行业观察号", 9,
     "海外FPGA交期52周（常规8-12周）下的替代机会；不能只比芯片单价（BOM总成本视角）；选型核心参数（LUT/DSP/SRAM/高速接口）；国产与海外四大差距；分应用场景选型速查表", "design-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMDYxMzU2NA==&mid=2247484182&idx=7&sn=5e97fb751255e12b97216518c37ca681",
     "国产MCU厂家深度分析", "产业研究号", 10,
     "八大板块：市场625亿/三套榜单互证第一梯队兆易乐鑫中颖/头部厂商画像（兆易19%市占15亿颗、乐鑫IoT全球30%、中颖白电TOP1）/车规MCU突围（芯旺微2亿颗/芯驰90%车企）/RISC-V阵营/13家A股财务全景/三大梯队策略/选型速查", "design-5"),
]
T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool()
for u,t,auth,note,rnd,score in ROWS:
    for r in rows:
        if r["url"]==u:
            r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"design"})
T.save_pool(rows)
print("design added:",len(ROWS))
