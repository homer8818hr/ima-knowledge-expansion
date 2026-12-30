# -*- coding: utf-8 -*-
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import sc_tools as T
FOLDER = "analysis"
# 元组: (url, title, auth, score, note, round)
ROWS = [
    ("https://mp.weixin.qq.com/s?__biz=MzAwMTk1NjAzMw==&mid=2247721374&idx=3&sn=dfac91559c60050dba74773a3a73d679&chksm=9b8ace7848b7b289dccbefa54445b3474796b5c234c99de14198fca2fe873e6ce1a0d76176d2#rd", "设备卡脖子的真正内核!半导体五大零部件赛道国产替代迎来黄金突破期", "芯智观察", 8, "机械结构件、真空、流体、射频电源、晶圆传输五大零部件赛道国产化格局科普,轻微导流扣分保留", "analysis-r5-1"),
    ("https://mp.weixin.qq.com/s?__biz=Mzg3Nzg5NDg2OA==&mid=2247484948&idx=1&sn=a9a4ce2edda971e990042a4ea5d3b8cb&chksm=ce691b6b7869ed91aac292f4a7f9e2ee6c7de700c69b44327b53eb7a5f2fc32d0019909e41a1#rd", "国产AI芯片产业链深度剖析:谁能突围?!", "产业与投资观察", 9, "从出货格局、技术路线、卡脖子到破局路径全景拆解国产AI芯片产业链,声明不构成投资建议", "analysis-r5-2"),
    ("https://mp.weixin.qq.com/s?__biz=MzU0MjU1MjgyMQ==&mid=2247627873&idx=2&sn=76c93ac5457ef4074c2f3e03a8b31650&chksm=fa2c7c83918313f1dc6182b91c3b262faee947c8a67d39d9b6164bdc994b5dd95fb5323474e3#rd", "2026中国半导体产业深度复盘:从规模扩张到体系韧性,四大维度读懂行业全新周期", "光电集成", 9, "基于德勤白皮书从升级、资本、供应链韧性、政策四维拆解,供应链重塑与产业转移角度新颖", "analysis-r5-3"),
    ("https://mp.weixin.qq.com/s?__biz=MzA5NTQzOTgzOA==&mid=2651646424&idx=1&sn=08f9d8702b6818fa9b7ba118e3e682db&chksm=8aff10fb24a56af4f5cc3ac3be7a46e533e47de556938953f4506ac940023769c520aa399a88#rd", "海外AI硬件出现变数,国产半导体必将崛起!国产算力产业链大梳理", "长奇看产业", 8, "按设备材料、晶圆制造、先进封装逐环节梳理国产算力链三季报,客观提示利润含投资收益", "analysis-r5-4"),
    ("https://mp.weixin.qq.com/s?__biz=MzAwNDg3NjkzMA==&mid=2247574585&idx=5&sn=42040032a0c629a700ccad5bb84999d8&chksm=9af0363df966298b0ff7f83458a9f7a6bc067830fe37935915093fe0f581e01b255f918c8cda#rd", "车用驱动MCU行业价格反弹 国产多元突围冲击全球寡头 AI MCU成核心变量促RISC-V商业提速", "观研天下", 8, "从价格反转、全球寡头松动、车规国产化率18%与AI MCU/RISC-V拆解汽车半导体格局", "analysis-r5-5"),
    ("https://mp.weixin.qq.com/s?__biz=MzYzNjkyMzgxNA==&mid=2247484058&idx=1&sn=9472d7bf7aecce4683a693ed08bfc8fa&chksm=f1d00e6e73c6097db2a5194c6282a2c0283c79808742ae122ab3dcd165858caf40c3d281ecee#rd", "算力突围:拆解国产AI芯片的结构性机遇与短板", "芯产业观察", 8, "上中下游分层拆解国产AI芯片链,四条技术路线与中外差距客观对标,纯产业链科普", "analysis-r5-6"),
]
T.cmd_add([f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool()
for u, t, auth, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": auth, "note": note, "round": rnd, "total": str(score), "status": "approved", "folder": FOLDER})
T.save_pool(rows)
print("done", FOLDER, len(ROWS))
