# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "design"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI1OTExNzkzNw==&mid=2650471752&idx=2&sn=14107667001d16287d28c88168b99eab",
     "必看!IC设计初学入门指南!", "中科院半导体所", 8,
     "系统讲清数字/模拟芯片设计流程、开发语言与岗位分工，适合作为设计岗入门科普", "design-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzI5NzM5MjMxNw==&mid=2247513862&idx=1&sn=2c432136904a6b48fcd8debcac3896b5",
     "如何提升研发效率?数字IC设计要点解析", "速石科技", 9,
     "从算力资源、并行度与数据敏感度视角拆解数字IC前中后端，属项目管理与工程效率深度分析", "design-r2-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg4MTU0NDU5OA==&mid=2247653627&idx=2&sn=b3c5cb60ca2b01e8f2b6eff26c255f61",
     "芯片IP核技术详解:SoC设计的核心模块､分类与系统集成", "汽车电子与软件", 8,
     "讲透软核/固核/硬核分类、IP授权商业模式与系统集成方法，兼具技术科普与产业视角", "design-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzIwMzgzNTQ1Nw==&mid=2247649481&idx=2&sn=b15aba874d70075c6c8e671bc34ff964",
     "SoC芯片知识点整理", "芯片技术", 9,
     "从车载SoC切入梳理概念、模块功能与上下游产业链，产业与公司格局覆盖完整", "design-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzY5MzQxMjcxOA==&mid=2247484695&idx=1&sn=2abd627b9498195d7b033517c54799c2",
     "芯片界的‘公司组织架构图’:一张图看懂CPU､GPU､VPU､NPU､MCU与SoC", "芯片科普号", 9,
     "用通俗比喻厘清CPU/GPU/NPU/VPU与MCU/SoC的关系和选型逻辑，科普表达优秀", "design-r2-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjIyNzU0MA==&mid=2247815801&idx=1&sn=da6fd4ca41b1dd647ee4bbeb70bea09f",
     "国产FPGA,机会来了", "半导体产业纵横", 9,
     "结合2026年FPGA缺货与海外52周交期，分析国产厂商技术路线与替代窗口，产业判断清晰", "design-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk2NDU4NjgyOQ==&mid=2247484945&idx=1&sn=0aad0747263cbb3d437d6c817302bd22",
     "复旦微､紫光､安路､高云:国产FPGA四大厂商怎么选?", "FPGA技术号", 9,
     "从产品矩阵、工具链、生态、场景四维对比四大国产FPGA厂商，选型与应用视角实用", "design-r2-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI3NDYyODc4MQ==&mid=2247631194&idx=1&sn=1ddf12081e065f2d857e3d6a75bfcf41",
     "AI芯片开发者必读:“一次流片成功”十大指南", "新思科技", 9,
     "从架构探索、硅验证IP到硅前验证系统总结一次流片成功方法论，项目管理视角可复用", "design-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzUyNzA2MDA0OQ==&mid=2247580817&idx=1&sn=e9a891131b28a45c6a86a3b1eb9ffc06",
     "芯片首次流片成功率大降,如何调整", "半导体设计观察", 10,
     "以首次流片成功率从32%跌至14%切入，给出左移验证、统一所有权与流片关卡等结构化方法", "design-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg5Njg2ODQ1NQ==&mid=2247484003&idx=1&sn=7cf596c2eb7dbcf20fba86ad4637d797",
     "半导体猎头,十问十答", "川普人力", 8,
     "从人才视角区分设计/制造/封测岗位并讲清如何核实真实流片经历，产业观察角度独特", "design-r2-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MzYxMDQ3NQ==&mid=2247493953&idx=1&sn=b7e0ad4f4f3b906bd103dca5148f98b9",
     "平头哥,靠市场闯出来", "星船知造", 10,
     "以平头哥八年产品定义、流片到市场检验的完整案例呈现芯片公司商业化路径，案例深度突出", "design-r2-5"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
