# IMA 知识库扩容工作流（ima-knowledge-expansion）

一套把 **微信公众号 / GitHub 高质量文章** 批量采集进 **腾讯 IMA 知识库** 的可复用工作流：
**搜索 → 质量筛选 → 查重 → 入池 → 批量导入 → 平台核验 → 日志留档**。

> 面向：知识库运营者、HR/HRD、行业研究爱好者
> 技术栈：WorkBuddy（AI Agent）+ IMA MCP + WebSearch + Python（仅标准库）
> 数据格式：CSV 候选池 + 指纹库 + 分组导入 JSON，全部可 diff / 可回滚

---

## 1. 核心设计

| 模块 | 说明 |
|---|---|
| **指纹去重** | 微信取 32 位 `sn`（无 sn 则取 `/s/` 短码）；GitHub 取 `GH:owner/repo/path` 规范化指纹，跨轮/跨代理统一比对 |
| **多库隔离** | 每个知识库独立一套指纹库 + 候选池 + 工具脚本，互不串扰（AI / 儒释道 / 半导体 / 校招） |
| **分层协作** | 并行采集代理只负责「搜索 + 筛选 + 查重 + 写脚本」，**不运行脚本、不碰导入**；主代理统一跨轮复核、串行入池、分批导入 |
| **质量红线** | 一票否决 + 五维评分卡（权威/深度/实操/时效/适配），总分 ≥7 且无否决项方可入库 |
| **可回溯** | 每轮独立脚本（`add_*_rNN.py`）+ 分组导入清单（`*_import.json`）+ 工作日志（`.workbuddy/memory/`） |

---

## 2. 标准流程（7 步）

```
① 搜索       WebSearch 限域 mp.weixin.qq.com / github.com，freshness=m3|m6|y1
② 筛选       逐条过质量红线，宁缺毋滥（每轮 6–12 篇，收不满不硬凑）
③ 查重       extract_fp(url) → 比对 指纹库 + 候选池，DUP 丢弃
④ 写脚本     生成 add_ai_rNNx.py（ROWS 6元组），py_compile 校验，不执行
⑤ 跨轮复核   主代理 AST 解析全部脚本，复核指纹冲突/跨轮重复/无效指纹
⑥ 入池导入   cmd_add 入池 → 按文件夹分批 import_urls（每批 ≤10 条，ret_code=0）
⑦ 核验日志   commit 更新状态+写指纹 → get_knowledge_list 核对总量 → 追加当日日志
```

完整复现提示词见 [`output/wechat/知识库扩容提示词模板.md`](output/wechat/知识库扩容提示词模板.md)（改 5 个变量即可在新会话复用）。

---

## 3. 仓库结构

```
.
├── README.md
├── .gitignore
├── output/wechat/
│   ├── 知识库扩容提示词模板.md      # 标准提示词模板（新会话直接粘贴）
│   ├── 待删除清单-*.md              # 误收/过深文章的人工删除清单
│   ├── tools/
│   │   ├── ima_tools.py             # AI 库：指纹/评分/入池/commit
│   │   ├── rsd_tools.py             # 儒释道库专用
│   │   ├── sc_tools.py              # 半导体库专用（14 文件夹映射）
│   │   ├── xz_tools.py              # 校招库专用（微信 + GitHub 双指纹）
│   │   ├── 质量评分卡.md             # 五维评分标准与阈值
│   │   └── add_*.py                 # 每轮采集脚本（ROWS 内联 6 元组）
│   ├── fingerprints*.txt            # 各库已入库指纹（每行一条）
│   ├── candidate_pool*.csv          # 各库候选池（含评分/状态/note）
│   └── *_import.json                # 按文件夹分组的导入清单（每批≤10条）
└── .workbuddy/memory/               # 每日工作日志（轮次/收录/剔除/收官数据）
```

### 数据文件对照

| 知识库 | 知识库 ID | 工具 | 指纹文件 | 候选池 |
|---|---|---|---|---|
| 無事不AI（AI办公Skill与提示词） | `ima_kb_QW7Q4eaE` | `ima_tools.py` | `fingerprints.txt` | `candidate_pool.csv` |
| 儒释道三教合一 | `ima_kb_FYLRJsUV` | `rsd_tools.py` | `fingerprints_rsd.txt` | `candidate_pool_rsd.csv` |
| 半导体IC芯片行业产业链 | `ima_kb_jKdCR08G` | `sc_tools.py` | `fingerprints_sc.txt` | `candidate_pool_sc.csv` |
| 校园招聘HR手册（校招相关） | `ima_kb_kt0O6Jg5` | `xz_tools.py` | `fingerprints_xz.txt` | `candidate_pool_xz.csv` |

### 候选池字段

```
id,url,title,fingerprint,folder,round,auth,depth,practical,fresh,fit,total,status,date,note
```

- `auth/depth/practical/fresh/fit`：五维评分（满分 10）
- `total`：总分；`status`：`approved` / `candidate` / `rejected` / `imported`
- `note`：30–60 字核心内容摘要（点明具体模板/清单/数据点，便于日后检索）

---

## 4. 工具用法

```bash
cd output/wechat/tools

# 提取指纹
python ima_tools.py fp "<url>"

# 比对指纹库 + 候选池
python ima_tools.py check "<url>"

# 候选池概览 / 规则打分
python ima_tools.py pool ../candidate_pool.csv
python ima_tools.py score ../candidate_pool.csv

# 批量加入候选池（url|标题）
python ima_tools.py add ../candidate_pool.csv TEMP "https://mp.weixin.qq.com/s?..."|"文章标题"

# 确认导入：写指纹库 + 状态置 imported
python ima_tools.py commit ../candidate_pool.csv 1 2 3

# 其他库：同样模式，换脚本与文件
python xz_tools.py check "<url>"
```

每轮采集脚本（`add_*_rNN*.py`）是标准执行单元：

```python
ROWS = [
    ("完整URL", "文章标题", "文件夹代码", 9, "30-60字核心摘要", "ai-r103-a"),
]
T.cmd_add(T.POOL_DEFAULT, "TEMP", [f"{u}|{t}" for u, t, _, _, _, _ in ROWS])
rows = T.load_pool(T.POOL_DEFAULT)
for u, t, folder, score, note, rnd in ROWS:
    for r in rows:
        if r["url"] == u:
            r.update({"auth": 2, "depth": 2, "practical": 1, "fresh": 2, "fit": 2,
                      "total": str(score), "status": "approved", "folder": folder,
                      "round": rnd, "note": note})
T.save_pool(T.POOL_DEFAULT, rows)
```

---

## 5. 质量红线 · 一票否决

课程招生 / 训练营 / 报名 / 加群领资料 / 回复关键词领资料 / 网盘资源包 / 厂商纯硬广通稿 / AI 生成声明 / 股市荐股 / 纯日报周报资讯 / 会议展会 / 标题党 / 同文转载 / 营销号洗稿拼凑 / 空泛鸡汤。

- 只收**署名原创、有独立判断、有具体可落地内容**（步骤、模板、条款、评分表、指标口径、真实数据）的文章
- 半导体/技术类另剔除**代码、公式、底层原理过深**内容（只收应用层/科普层）
- GitHub 须有实质内容（README 完整、非 fork 空壳、非低星草稿），剔除纯技术八股、求职者向工具、广告导流
- 同一文章多号转载取最完整版本；同作者同源改写按近似标题扫描剔除

---

## 6. 运行数据快照

| 知识库 | 轮次 | 累计入库（采集） | 备注 |
|---|---|---|---|
| 無事不AI | R1–R117 | 1845 篇 | 8 个文件夹（WB/IMA/CASE/THINK/SKILL/OTHER/UNC/OAI） |
| 儒释道三教合一 | R1–R36 | 369 篇 | 主要入「06-精彩文章」 |
| 半导体IC芯片产业链 | R1–R5 | 689 篇 | 14 个文件夹，半导体人物单独重点 10 轮 |
| 校园招聘HR手册【校招相关】 | R1–R20 | 189 篇（微信 159 + GitHub 30） | 仅此一个文件夹，宁缺毋滥 |

> 数据截止 2026-12-29。每轮明细见 `.workbuddy/memory/` 对应日期日志。

---

## 7. 使用须知

- 本仓库仅存档**采集工作流、指纹与链接索引**，不存储公众号正文（版权归原作者所有）
- 知识库 ID / 文件夹 ID 为个人 IMA 账号标识，公开仅作工作流示例，请替换为你自己的 ID 再使用
- 运行依赖：Python 3.8+（仅标准库）；实际导入需接入 IMA MCP 的 `import_urls` 工具
- 建议在新库上先跑 1 轮小样本验证（每批 ≤10 条），确认 `ret_code=0` 再放量
