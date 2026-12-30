# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ima_tools as T
ROWS = [
    # 定时任务：本地/云端、模板与无人值守边界
    ("https://mp.weixin.qq.com/s?__biz=MzY5NjU0NjM5Mw==&mid=2247483765&idx=1&sn=8a1795d7dab9872b1b522d6ecd27ee9b&chksm=f5e62b55eb00a6e51dc291a7a3072bea6037b515c88c6a1289c23fdca457eefc0e5a62a3016f#rd",
     "WorkBuddy 定时任务详解", "SKILL", 10,
     "本地与云端定时任务对照及云端四条硬限制，固定七段模板配资料库样板与试跑核验，项目内企微机器人推送并附三条可复制指令", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MjM5MDgyNjYzNQ==&mid=2657097482&idx=1&sn=d266dcc06cf7ca179e298227f3c22e67&chksm=bc02c97cc25558567e5b4a454a8d8686d5bf767a5e171ce4814c069916cb044e92c343c30ace#rd",
     "技术应用 | WorkBuddy定时任务：功能机理、应用场景与使用边界", "SKILL", 9,
     "厘清提醒与代理执行差别，模板、自然语言、手动三种建法，提示词四要素与每日5题实例，本地云端选择与核验分工边界", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcxMDMxODQxOA==&mid=2247484315&idx=1&sn=2afdf057c4ce8fe83c3cf1017eca3479&chksm=f46dfa4a9f35c3ab9b38d9225a8e83146f86d69882d16f7830751d35321e1687e5eac20e4555#rd",
     "WorkBuddy完整基础教程(下)：技能、连接器、定时任务", "WB", 8,
     "串讲技能、腾讯文档/ima/乐享连接器与定时任务配置，列举每日新闻周报模板及企微bot同步、QQ飞书钉钉助理远程指挥通道", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzIxODY1NTgzMw==&mid=2247499379&idx=1&sn=58186b82416adf752a56e7012dc0331f&chksm=96069dc444eb7b274ed9ff9b0bc8925c3a6d6df389fc90c4e75e06df9c9a8ab5aeefd563f2c9#rd",
     "workbuddy设置定时任务的3种方法", "WB", 8,
     "手动新建、从任务创建、从模板新建三种路径逐项演示，含增强提示词、工作空间权限、企微消息推送、锁屏运行防休眠与产物通知", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzkwNzQyMzI2MA==&mid=2247488279&idx=4&sn=12409c8e9e285ace07df48709db5fba9&chksm=c10d11df9f6926fa94632f06df449261308d6d71e7cd7428b8af1fcd115fc1a216ae86747b20#rd",
     "第八关 · 自己干活 · 毕业大考让WorkBuddy自己加班—— 定时任务与三个实战剧本", "SKILL", 9,
     "校园八关终篇：自包含文献早报定时任务指令、三种建法与微信转发查看，附备课周报、期末复习流水线等三个完整剧本及防凑数要点", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzNTQzMzI4MA==&mid=2247483940&idx=1&sn=66c3c9b3ada753917e10af94bc00415c&chksm=fb8537c8c72dcf3d21979b0751e0a5810d2dc1e49a8b20d2e6e93ba5a0466e446de2cca89140#rd",
     "第九篇WorkBuddy实战教程：到点了，它自己干，把重复的活交给定时任务", "SKILL", 9,
     "本地云端任务边界、从对话与模板新建、写清时间干什么交到哪及立即运行验收，含memory.md防推送漂移与权限提醒", "ai-r108-a"),
    # 无人值守、批量处理与复盘
    ("https://mp.weixin.qq.com/s?__biz=MzIzNzQ1NjY3OA==&mid=2247483998&idx=1&sn=6d939e37a6eb147e2a0d1d8b999b9fa1&chksm=e95077d5df8a2317eb066e1de6e4fd8c5a7ba615dbd40eff137806701fcadc84cab7786fea4e#rd",
     "WorkBuddy无人值守：定时、远程、协作、交付", "SKILL", 10,
     "系统拆解定时规则与企微推送、助理远程、项目协作中公共授权与个人授权差异、三档对外发布及本地留副本定期导出的数据归属策略", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzYyMzE2MzIxOA==&mid=2247487254&idx=1&sn=fc8bd5c085d61be4e0843d6d766eff43&chksm=fe3669b2e218f5bb9c66e1dc0cce72f6173b1bdce80ad4941faae0b497e1ab718678605e2e1c#rd",
     "别再手动整理了，WorkBuddy一句话搞定批量文件处理！", "SKILL", 7,
     "汇总批量分类、Excel合并清洗、PDF重命名与缩略图、发票字段提取、按30天归档五个场景及可直接复制的提示语", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzcwMTQ5NTY4OQ==&mid=2247484100&idx=1&sn=0a66435c760dd2344e92e7a15479ead1&chksm=f5fc2d4ddf4226853067cd4cc381ae78bc2002b02afbde7de9fd8d13c837291b69629485fbae#rd",
     "太狠了！WorkBuddy + ChatCut 教你批量处理100条视频！（附保姆级教程）", "CASE", 8,
     "调用ChatCut视频剪辑师分实拍口播、AI视频后期、50条模板批量三场景，给出三类可抄剪辑指令与逐轮迭代优化节奏", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzUzNjI3MjM2MA==&mid=2247488957&idx=2&sn=755382587818b8bc64156366e9c8f569&chksm=fb941cf9b9b6620f308d590531746daffe74e1282ddbd91cc83afd39b354611785249620c961#rd",
     "WorkBuddy批量处理数据", "CASE", 9,
     "50个Excel按条件筛选并原名另存的复盘，给出含数据结构、日期异常与空结果处理的提示词、增强提示词及逐行验证合并", "ai-r108-a"),
    ("https://mp.weixin.qq.com/s?__biz=MzU2MTA2MzQyNw==&mid=2247493176&idx=1&sn=fb7a48a6035834bdb748169865c63086&chksm=fd93e77c32555b4d4e97f77f4e28b4c2753d99af790a99b7c2caa4784a93f55946aa76eb32b4#rd",
     "Workbuddy无人值守Linux虚拟机部署信创数据库导致虚拟机失联的填坑记", "CASE", 9,
     "手机语音遥控WorkBuddy无人值守部署人大金仓后sshd失联复盘，定位ld.so.cache根因并警示生产须验证", "ai-r108-a"),
]
T.cmd_add(T.POOL_DEFAULT,"TEMP",[f"{u}|{t}" for u,t,_,_,_,_ in ROWS])
rows=T.load_pool(T.POOL_DEFAULT)
for u,t,folder,score,note,rnd in ROWS:
    for r in rows:
        if r["url"]==u: r.update({"auth":2,"depth":2,"practical":1,"fresh":2,"fit":2,"total":str(score),"status":"approved","folder":folder,"round":rnd,"note":note})
T.save_pool(T.POOL_DEFAULT,rows)
print("done",len(ROWS))
