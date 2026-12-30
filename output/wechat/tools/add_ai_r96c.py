# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzI3NjU2NjkxMA==&mid=2247494071&idx=4&sn=8a8d381f0d9f1cb98a102462d6571651",
     "刚刚,MiniMax闫俊杰披露:M4成本还要降,Harness很快开源,将发最大安全模型", "OTHER", 9,
     "智东西深度报道:伙伴日闫俊杰首次系统回应M4——MSA2+MFlashKV长Agent仅算千分之二数据/效率提升500倍/吞吐提升5倍;DiT是语言模型可视化实现器,H3下载破2亿;预告网络安全大模型;28领域专家+强化学习占预训练20%;国产芯片异构Scale路径,产业趋势判断到位", "ai-r96-3"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3ODY2MTY3MQ==&mid=2247491892&idx=1&sn=8a1593357521b020a5fbe526b953511e",
     "MiniMax M4 来了!从长程编程到 3D 世界生成,国产大模型再进一步", "THINK", 9,
     "独立深度技术拆解:逐层讲透MSA v2索引器+主注意力双分支/Lookahead提前两层预测KV索引/多模态Token Choice与Expert Choice差异路由/MOPD多教师蒸馏;Coding to Everything范式思考——代码从目的变手段;从追赶者到技术路线引领者的产业反思,含多个实测Demo(黑洞网页/视频生成)", "ai-r96-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNjM4MTUxNw==&mid=2247649337&idx=1&sn=fb65dc1275e20659d248da17e34a1863",
     "从「无人区」到八项第一,这支团队让多模态大模型走进真实世界", "CASE", 9,
     "中科紫东太初科普+落地标杆:北京日报深度报道,讲透原生多模态/全栈国产化/算子适配(精度5‰误差5%)等专业概念;从三模态千亿参数到具身智能的迭代脉络;落地案例扎实——骨科嫦娥耗材识别准确率99.9%、清点从三四十分钟压缩到几分钟、道路巡检滤噪,ZDTaichu5.0-9B拿下八项国际基准第一", "ai-r96-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwNjQ0MDkzNg==&mid=2247487356&idx=1&sn=c164fb53b6409797526d409b33a131b2",
     "给公司画一张AI读得懂的地图:酷开让智能体动手,把拍板留给人", "CASE", 9,
     "酷开企业AIOS深度案例(企业世界模型四层框架活样本):四差诊断(认知/信息/执行/竞争);四类智能体把战略翻译成指标、经验写成规则;不换ERP/CRM只铺数据湖+指标溯源;AI动手拍板留人的权限边界设计;人效+20%~30%、每月Token费700万的坦诚成本账,内外落地阶段清醒判断", "ai-r96-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzMTk2MTg3NQ==&mid=2247485529&idx=2&sn=4f1df906f7a663b3a53cdb680726db2f",
     "100个智能体只上线53个:鞍钢年降本1700万", "CASE", 9,
     "国资委点名的深度拆解案例:100智能体仅53上线=有上线闸门(业务认/数据通/责任清);六维穿透把成本颗粒度从月压到工序批次、工序成本分析单项年降本超千万;34.6%智能化普及率比全面AI化更可信;近300名数智领航员一线自研;三种组织方式(项目制/中心制/领航员制)对比,可复制打法清晰", "ai-r96-3"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT, rows)
print("done", len(ROWS))
