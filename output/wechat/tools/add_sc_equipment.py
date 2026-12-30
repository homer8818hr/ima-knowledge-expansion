# -*- coding: utf-8 -*-
"""半导体设备文件夹5轮：12篇候选入池"""
import sys
sys.path.insert(0, r"C:\Users\ZTPC618267\WorkBuddy\2026-11-25-16-27-33\output\wechat\tools")
import sc_tools as T
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzY5MDQ2MTM3MQ==&mid=2247484260&idx=1&sn=edf3379016a9cde2dc6e7480384b96c7", "集成电路(离):半导体设备(三)刻蚀与薄膜工艺,国产替代最坚实的产业基本盘", "产业研究号", 10, "刻蚀+沉积占晶圆制造工序65%以上；全球刻蚀220亿美元泛林+应材72%/薄膜185亿美元应材45%；中微Primo Domingo对标泛林/北方华创28nm市占55%；成熟制程国产化62%/14-7nm约28%；零部件30%依赖进口是短板", "equipment-1"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzMTE3ODA5NQ==&mid=2247486878&idx=1&sn=09f214093ffee183b1e4eca24e7214e3", "半导体产业链深度调研(设备篇):光刻机的构成和原理,为什么难造,国产替代走到哪了?", "模仿就是妥协", 10, "出版书籍比喻科普：光源（EUV锡滴等离子体5万次/秒）+物镜（蔡司镜面放大德国面积凸起<0.1mm）+双工件台三大件；十万零件5100供应商；ASML 2025营收327亿欧元EUV 48台；上海微电600系列90nm/28nm浸没式待定", "equipment-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3Nzg5NDg2OA==&mid=2247484973&idx=1&sn=288e484b782c73ae7ecf1626571043bf", "北方华创---国内平台型半导体龙头(2026三季报)", "财报研究号", 9, "设备百货平台：刻蚀+薄膜+热处理+清洗+离子注入+Track+键合全工艺；营收314.67亿+15.26%/经营现金流-25.66亿转+55.91亿；应收下降应付+55%话语权改善；华为海思等客户；平台跨品类技术复用是真壁垒", "equipment-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkzNzYwNjQyNA==&mid=2247496383&idx=1&sn=5dc4b8ab35bbecdcff107f6bdc103686", "深度洞察北方华创:乘势而上的半导体设备平台龙头", "国信家办", 9, "存储扩产+国产替代+大基金三期三重红利；在手订单排至2027上半年；六大品类覆盖；平台化一站式+技术协同+整线服务三优势；专利11300件授权6500；增收不增利（毛利降2.1pct新品爬坡）", "equipment-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5ODk4NDYxMw==&mid=2247490221&idx=1&sn=d6bba28612df7c177757cdd8f0bb4835", "北方华创、中微、华海清科……中国半导体设备龙头改写竞争格局", "产业观察号", 9, "2025设备国产化率23%/CMP本土首超应材登顶中国；北方华创营收54.9亿美元收购芯源微；中微14.8亿美元刻蚀覆盖90%工艺；拓荆薄膜+键合双赛道；华海清科CMP中国第一；量测检测国产化率仅5.1%；三梯队格局", "equipment-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzkyNjY3MzI0NQ==&mid=2247483967&idx=1&sn=5e7018fc0d61958198b92e5c6ba0f3d0", "北方华创国内唯一平台型半导体设备龙头", "产业分析号", 9, "全球TOP7唯一中国大陆设备企业；对标中国版应材；PVD国内60%+/炉管40%/刻蚀与中微二分；营收393.53亿净利55.22亿；护城河=平台一站式+1-3年验证周期+国资02专项；短板=核心零部件进口/5nm代差/海外拓展慢", "equipment-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzE5ODI1NDg0Mg==&mid=2247485403&idx=1&sn=b0ec860485b77c030efd92900cd19ccf", "半导体设备去日化深度解析:供应链重构大浪潮,设备零部件国产替代全面加速", "产业研究号", 9, "日系设备份额2024年29%→2026Q1的24%；进口142亿美元峰值降至124亿；TEL涂胶显影91%/DISCO减薄划片70%/爱德万SOC测试50%+垄断；等离子刻蚀进口-49.6%；零部件缺口2026-2028达89/306/499亿美元", "equipment-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA3Njc4MDczMw==&mid=2470403391&idx=1&sn=aabba52de48f830445beb4a25526b6e9", "半导体设备零部件:国产替代进入深水区", "捷哥的行业宇宙", 10, "整机上半场造出来/下半场关键部件稳定供应；零部件六分类（机械/真空/气路/电气/传输/温控）；整机制造溯及材料纯度表面粗糙度颗粒控制；三道护城河（真空气体精控/射频电源匹配/腔体表面工程）；关键件验证一年以上", "equipment-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzU1MDcwMTkwMQ==&mid=2247514560&idx=1&sn=cc01e7509b685853bafc37c1401e37e2", "半导体设备六大核心零部件梳理", "产业研究号", 9, "零部件整体国产化率7.1%/静电卡盘MFC不足5%；机械类占20-40%；金属件富创精密/硅件神工股份9N纯度/陶瓷件珂玛科技静电卡盘/石英件菲利华；真空阀VAT 70%/MFC三家75%/射频电源国产不足12%恒运昌龙头", "equipment-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwMzY0OTQ5Mw==&mid=2247489079&idx=1&sn=40e9e6863879f17df2b3f6d837a9b78c", "拆解芯片从0到1完整制造流程(含各环节代表企业)", "半导体地图", 10, "七步全链流程图解：EDA+IP→设计→硅片→晶圆制造→CP测试→封装→FT终测；前道七大工艺循环对应设备企业全景（光刻ASML/上海微电、刻蚀泛林/中微、薄膜应材/拓荆、量测KLA/中科飞测）；Foundry/Fabless/IDM区分", "equipment-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzI1MTMzMTE2NQ==&mid=2247495856&idx=1&sn=8e663f3be0f188d80957c651a2a544cc", "半导体设备国产替代全梳理", "智造内参", 9, "前道设备→后道→零部件/EDA名录；已兑现订单（刻蚀沉积清洗CMP测试）/弹性最大（量测离子注入光刻）/长期底座（零部件+EDA）三档价值判断；各环节代表企业与国产化阶段对照表", "equipment-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxMzA2MjM4OQ==&mid=2648435875&idx=1&sn=2f3b65d1163c6aaf943ddeb93c3ad083", "半导体设备2026:全球设备投资冲上1659亿美元,国产替代卖铲人谁真正受益", "硅谷产业研究", 9, "SEMI预测2026全球1659亿美元+23.2%连续五年增至2028年2295亿；前道1439亿/DRAM设备388亿+39%/测试153亿+31%；中国大陆300mm产线2026-2028支出940亿美元全球第一；设备五虎财报对比", "equipment-5"),
]
T.cmd_add([f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool()
for u,t,auth,note,rnd,score in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":auth,"note":note,"round":rnd,"total":str(score),"status":"approved","folder":"equipment"})
T.save_pool(rows)
print("equipment added:",len(ROWS))
