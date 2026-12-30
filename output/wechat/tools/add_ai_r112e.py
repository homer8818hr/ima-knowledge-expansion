# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # WorkBuddy 通用与多岗位提效实操
    ("https://mp.weixin.qq.com/s?__biz=MzU4MzA1ODgxMQ==&mid=2247484595&idx=1&sn=34d2afa278df071c0cfdbacc21948044",
     "实操干货WorkBuddy 8大办公提效场景,告别无效加班", "WB", 9,
     "拆解多专家协同与自动化编排两大引擎，给出文字/数据/PPT/会议/内容/文件批处理/代码/创意8场景分工表，附多Agent并行交叉核对指令与四步复用体系", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwMjYxNjcwMw==&mid=2456447084&idx=1&sn=04b447166c3f25706b9315eeceb99f9a",
     "WorkBuddy 搭建工作台常用提示词 100 条,附实操流程", "SKILL", 9,
     "J哥提出定人设/喂饲料/下指令三步搭工作台，覆盖财务法务、HR行政、教育培训、电商运营100条提示词，并示范财报清洗→图表→结论→HTML打包五步串联", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzk5MDM3MTg2Nw==&mid=2247488362&idx=1&sn=e863cab19bd5c457362c9e81a41c6cb1",
     "Workbuddy保姆级教程:小白从入门到提效的实操路线图", "WB", 9,
     "分章讲解安装与工作空间配置、三层场景菜单、Ask/Plan与模型选择、定时任务、本地文件读写与数据清洗报表，按行政/运营/人事/财务/销售给适配路径", "ai-r112-e"),
    # 财务/法务/全岗位 SOP 与提示词库
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjU5MjAxNA==&mid=2247488327&idx=1&sn=8171a37acda06bea0c1fe1e35219c0c5",
     "WorkBuddy财务实操!WorkBuddy超详细入门流程!", "CASE", 9,
     "财务四场景SOP：发票拍照转Excel报销表并查重、月度经营数据异常分析、多部门预算统一口径汇总出PPT大纲、合同条款差异表，各附Prompt与沉淀Skill避坑", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg2NDYyMzkxNQ==&mid=2247539653&idx=2&sn=8a174da4f20e7e7e5da6152a97c1d37b",
     "27个岗位AI提示词大全", "SKILL", 10,
     "曾俊编制手册公开节选，按27岗531个高频任务组织，每岗配工作地图与准备清单，主提示词五段式并要求先报缺失材料再生成、按建议追问校准输出", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMzk2NzkxMg==&mid=2247484753&idx=1&sn=73e01ba56715a2cf9d0562925ea677c5",
     "WorkBuddy全行业108个案例合集,一句话速通繁琐工作!", "CASE", 9,
     "小鱼Python实测打磨108个案例，每条附完整提示词与执行效果，覆盖销售日报、会议纪要、Excel合并、定时自动化、简历提取、合同OCR、行业调研与教师版", "ai-r112-e"),
    # 产品经理/行政/内容运营等垂直岗位
    ("https://mp.weixin.qq.com/s?__biz=MzkwMTY0NDIyOA==&mid=2247485872&idx=1&sn=ee716981e4f2cb3805cb53a2c3bdbf15",
     "AI替代焦虑:哪些环节被提效、哪些能力替代不了服务产品经理·第7篇", "CASE", 8,
     "服务产品经理拆出六个可交AI提效环节：需求调研与竞品拆解、模块化方案、阶梯报价反查漏项、商业化物料、交付SOP、合同初稿，并划出商业判断边界", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzkxMjI2NzI2OA==&mid=2247485119&idx=1&sn=69e7adc53080b43d32eef3d7d3a6de00",
     "分享22套职场AI提示词模板,周报、纪要、邮件、PPT全搞定", "SKILL", 8,
     "鸭鸭整理22套模板含周报述职、常规与风险版会议纪要、散资料转表格、零散信息转任务台账，前置只出初稿、事实人工核对、机密不入公共AI三原则", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5NDkxNTI3Mw==&mid=2458069111&idx=1&sn=e99af62b5a12d866c2f97382a05f096d",
     "WorkBuddy 企业应用案例五则(四):6000万行账单5-6人天压到20分钟,17个节点提效80%,逐条标出处", "CASE", 10,
     "鱼叔AI视界按背景/痛点/应用/价值/效果/来源拆晶科17节点、上海家化6000万行账单、蒙牛45数字员工、中科软条款PDF、广东湾擎五案，数字标口径并附可抄指令", "ai-r112-e"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMjAzMDI5NA==&mid=2247490490&idx=1&sn=23fe31f837262e0ea02f1ae2f6701530",
     "WorkBuddy实用案例:一稿多发适配", "SKILL", 8,
     "内容运营多平台改写SOP：以核心素材产出公众号长文/小红书笔记/朋友圈短文三版并统一事实口径，配五步操作与标题矩阵、风险扫描、风格库等进阶用法", "ai-r112-e"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
