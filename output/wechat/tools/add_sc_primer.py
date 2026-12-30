# -*- coding: utf-8 -*-
"""半导体科普文件夹R1-R5：13篇候选入池"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T
# 元组: (url, title, auth, score, note, round)
ROWS = [
 ("https://mp.weixin.qq.com/s?__biz=MzYzODYwMjk4Mw==&mid=2247483722&idx=1&sn=dc0fe44f170fc42f8e64f3d9700460be","半导体工艺工程师揭秘从一粒沙子到芯片全程超详细拆解","半导体工艺工程师",10,"超详细科普标杆：石英砂提纯98%粗硅→氯化精馏氢还原得99.9999999%电子级高纯硅；单晶硅拉制籽晶旋转提拉；晶圆切段滚磨切片CMP镜面；核心制程六大步骤氧化薄膜沉积/涂胶光刻显影/刻蚀/离子注入/金属化铜互连大马士革/清洗循环20-50次；晶圆检测切割封装终测；配全流程工艺示意图；50+大工序上千步骤耗时1-2个月","primer-1"),
 ("https://mp.weixin.qq.com/s?__biz=Mzk3NTY2NTc3OA==&mid=2247484221&idx=1&sn=a72cb83e21d3e97b1d4ebd02d7e90094","一文读懂半导体产业链：从一粒沙子，到一枚芯片","产业科普",9,"产业链三段拆解：上游材料(硅片光刻胶特气靶材陶瓷基板)+设备(光刻刻蚀沉积研磨检测)；中游设计(EDA画版图)制造(光刻刻蚀沉积)封测(切割封装测试)；下游消费电子汽车工业通信医疗航空航天；图解半导体产业链支撑行业全景；结尾有氮化铝陶瓷基板厂商软文尾巴已折价","primer-1"),
 ("https://mp.weixin.qq.com/s?__biz=Mzg5ODgwODY2NA==&mid=2247487804&idx=1&sn=ce37ef9e6e46ed2fe3f7e5c4fb56eace","半导体 一堆沙子到芯片","产业科普",9,"五步讲清从沙子到芯片：材料准备(石英砂提纯多晶硅)/晶体生长与晶圆制备(定向掺杂拉单晶切割研磨)/晶圆制造与分拣(前道形成器件后道金属连线)/封装/终测；每晶圆200-300个器件；参考文献含芯片制造实用教程与芯片战争","primer-1"),
 ("https://mp.weixin.qq.com/s?__biz=MzE5MTM0ODMzMg==&mid=2247483843&idx=1&sn=03a48ee0a12fca39f272fd760957c203","一文了解芯片的制造流程","芯片科普",9,"三核心阶段清晰拆解：芯片设计(系统架构定义/逻辑设计/电路设计/布局布线/仿真)举例高通博通海思兆易；晶圆制造(二氧化硅提炼多晶硅→单晶硅锭→切抛晶圆；沉积光刻涂胶曝光显影/刻蚀/离子注入/互联)；封装测试(探针测试划片装片键合塑封电性测试)；配流程图","primer-2"),
 ("https://mp.weixin.qq.com/s?__biz=MzkxMjY3NDY1MQ==&mid=2247485962&idx=2&sn=d47718859f208bbba96d3847882c8a74","芯片是怎样炼成的？详解制造全流程——文字版","chip 制造科普",10,"万字级科普长文：半导体基础(带隙2-3eV/元素硅锗/化合物GaAs GaN SiC InP/二维材料；N型P型掺杂)；晶体生长直拉法与Kyropoulos/FloatZone等；晶圆制备切割工艺(金刚石线锯/内圆锯/固定清洗切割后处理/CMP/边缘刻蚀)；光刻图形化(EUV 13.5nm镜子30cm起伏不超0.3nm/180吨10万零件40集装箱安装一年)；刻蚀(干法占95%/14nm需64次7nm需140次/RIE DRIE ALE)；沉积(PVD蒸镀溅射/CVD LPCVD PECVD APCVD/MBE)","primer-2"),
 ("https://mp.weixin.qq.com/s?__biz=MzAwNTA5NTYxOA==&mid=2651367134&idx=2&sn=7cd3587fefd493a98cb972253aeaedd2","写给小白的芯片半导体科普（中科院物理所转载）","鲜枣课堂/小枣君",10,"权威科普：芯片=集成电路的概念辨析/半导体=集成电路+分立器件+光电子+传感器(后三类合计仅10%市场)；WSTS四分类模拟Micro逻辑存储；按功能/设计理念通用ASIC/工艺制程/材料(硅锗GaAs GaN)/光芯片硅光多维度分类；数字/模拟/混合信号集成电路(ADC DAC)；双极型TTL ECL与单极型CMOS NMOS PMOS；芯片内部构造引脚引线晶体管数量(英伟达H100 800亿)与SoC概念","primer-3"),
 ("https://mp.weixin.qq.com/s?__biz=Mzg2MTU4NTI3NA==&mid=2247494348&idx=1&sn=56185b56801f63d3aa9c840e3cb08dfd","数字IC、模拟IC、射频IC到底有什么区别？一次讲透","EDA星球",9,"工程实战视角三类IC对比：信号本质(数字离散0/1只看逻辑；模拟连续电压电流声音温度光照；射频高频无线电磁波)；设计思路(数字Verilog/VHDL+EDA自动化追PPA；模拟原理图为主手工版图重对称匹配靠经验；射频额外关注阻抗匹配噪声系数隔离度用RF-SOI GaAs工艺)；EDA工具对比表(数字DC Innovus Calibre；模拟Virtuoso Spectre；射频+电磁仿真)；SoC中三类协同；岗位区分；正文优质尾部有入群调研尾巴已折价","primer-3"),
 ("https://mp.weixin.qq.com/s?__biz=MzY4NjI4ODg2Nw==&mid=2247483873&idx=1&sn=696156b9641993db3b3bee28bd918eb7","数字芯片与模拟芯片的区别","芯片科普",9,"简洁对照：处理信号(离散二进制vs连续)/设计核心(逻辑海量晶体管vs物理设计放大滤波转换)/工艺(先进CMOS 5nm 3nm vs BiCMOS BCD微米级)/产品(CPU GPU MCU存储vs放大ADC DAC电源管理射频)/生命周期(数字更新快vs模拟10-15年)/价格(数字量大价优vs模拟单价高)；模拟芯片是真实世界与数字世界的桥梁","primer-3"),
 ("https://mp.weixin.qq.com/s?__biz=MzIwMjkzNDQwMw==&mid=2247507420&idx=1&sn=dbd78b5132b5b13321ece6d210f76b41","详解模拟芯片与数字芯片区别","半导体产业研究",9,"深度科普：模拟信号是信息源头(温度位置光强声波颜色)/数字信号二值化;模拟IC晶体管放大或偏置可BJT或MOSFET数字IC只用MOSFET;模拟IC是数字系统与现实世界桥梁;生命周期长迭代慢;工艺多样(Bipolar/BiCMOS/CD/BCD/SiGe/GaAs);设计门槛高经验10年以上EDA工具少;信号链与电源链分类(比较器OPA AD DA接口/PMIC ADC DAC PWM LDO驱动);SLIC与ASSP;产业格局TI一超多强市占19%并购史与ADI英飞凌瑞萨","primer-4"),
 ("https://mp.weixin.qq.com/s?__biz=Mzg5NDMwNDYyOQ==&mid=2247484295&idx=1&sn=cd3d18be49a5ce1abb94a6bc33c8796f","芯片产业科普：从CPU到HBM，看懂这个行业的现状与走向","产业科普",10,"体系化科普长文：半导体材料/集成电路/芯片概念辨析集成电路占88%；设计制造封测设备材料终端五段与IDM；四家族占比(逻辑42.73%存储32.81%模拟12.34%微处理器12.11%)；逻辑芯片CPU GPU ASIC FPGA科普与GPU被AI挑中原因；云厂商自研TPU；国产AI芯片份额40%口径辨析；存储DRAM NAND NOR HBM分类/HBM原理与存储涨价周期/HBM三家垄断格局/长鑫长江存储；模拟芯片料号与生命周期；MCU功率射频传感器","primer-4"),
 ("https://mp.weixin.qq.com/s?__biz=MzIzMjQ1Mzk4Ng==&mid=2247484004&idx=1&sn=0136ff43336fddf07d3cf6e3c3272540","半导体产品(01)——HBM高带宽存储(一)","半导体产品科普",9,"HBM入门科普：用单片机→手机→电脑→服务器的内存类比讲清RAM ROM概念；HBM需求三大原因(CPU/GPU与DDR发展速度不平衡/AI数据量TB/s级vs DRAM GB/s级瓶颈/物理空间节约GDDR 12-16颗占用大)/功耗(HBM2比DDR5单引脚I/O带宽功耗比降42%)；3D堆叠TSV凸块结构；第五代迭代HBM3E(8-12层36GB 1TB/s)HBM4(16层2TB/s 2026量产)；三家垄断格局与价格15美元/GB H100的HBM价值1200美元","primer-4"),
 ("https://mp.weixin.qq.com/s?__biz=MzI2MzU2OTUwNw==&mid=2247488040&idx=2&sn=559562d899a09630ad32d801c06d4135","功率半导体——IGBT及MOSFET","未来芯研究",9,"功率器件分类科普：MOSFET分类(平面/Trench/SGT/SJ/碳化硅；N沟道P沟道；耗尽增强型)与车规应用(30-250V SGT用于A00级主驱OBC DCDC；650-900V SJ用于400V平台)；IGBT俗称电力电子装置的CPU由BJT和MOSFET组合/non全控电压驱动/导通压降低/用于600V以上变流；车规IGBT英飞凌HybridPACK第七代国内第四五代；Yole预测2026 MOSFET市场94.8亿美元","primer-5"),
 ("https://mp.weixin.qq.com/s?__biz=MzUyMjEyNDcxMA==&mid=2247500838&idx=1&sn=c914424ec2423f7dac46fc1035434727","功率半导体MOS晶体管、功率型MOSFET、IGBT的基本原理","功率半导体入门",10,"从零讲透功率半导体原理：MOS命名由来(Metal Oxide Silicon)/MOSFET全称金属氧化物半导体场效应晶体管/电压控制开关vs双极型电流控制；水闸类比源极蓄水池漏极排水口栅极闸门；反型层沟道导电机理；NMOS PMOS CMOS；功率半导体发展史(肖克莱1947锗点接触晶体管/水银整流器→1956 GE SCR晶闸管→1964功率MOSFET概念)；功率因数与整流逆变；双极型vs MOSFET对比；IGBT登场结合双方优点(每秒高速开关+大电流耐压)用于逆变器新干线N700丰田混动；CMOS反相器信号转换","primer-5"),
]
T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool()
for u,t,auth,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"primer"})
T.save_pool(rows)
print("primer added:",len(ROWS))
