#!/usr/bin/env python3
"""IMA 知识库文章采集辅助工具。

统一处理：URL 指纹提取、去重比对、质量评分卡、候选池管理、导入后确认。

用法示例：
  python ima_tools.py fp <url> [<url> ...]            提取一组 URL 的指纹
  python ima_tools.py check <url> [<url> ...]         比对指纹库+候选池，标出重复
  python ima_tools.py score <候选池csv>                对候选池待评估条目规则初判打分
  python ima_tools.py commit <候选池csv> <index...>    确认导入：写指纹库+更新状态
  python ima_tools.py pool <候选池csv>                 候选池统计概览
  python ima_tools.py add <候选池csv> <folder> <url>|<title> ...   批量加入候选池
"""
import csv
import re
import sys
import os
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FP_FILE = os.path.join(BASE, "fingerprints.txt")
POOL_DEFAULT = os.path.join(BASE, "candidate_pool.csv")

FIELDS = [
    "id", "url", "title", "fingerprint", "folder", "round",
    "auth", "depth", "practical", "fresh", "fit", "total",
    "status", "date", "note",
]

FOLDER_CODE = {
    "WB": "AI工具-workbuddy",
    "IMA": "AI工具-IMA",
    "CASE": "AI应用案例",
    "THINK": "AI时代的思维",
    "SKILL": "Skill+提示词+反向提示词+工作流+方法论",
    "OTHER": "其他AI相关内容",
}

# 一票否决关键词（营销软文 / 低质信号）
REJECT_KW = [
    "限时特惠", "扫码下单", "招生", "报名", "训练营", "早鸟价", "原价¥",
    "网盘", "资源包", "加群领", "回复「", "点击阅读原文购买", "499年卡",
    "课程广告", "公开课", "直播预约",
]
# 权威信号
AUTH_HIGH = ["腾讯", "官方", "研究院", "白皮书", "报告", "MIT", "麦肯锡", "德勤", "DeepMind", "Anthropic", "Google", "字节", "阿里云", "腾讯云", "华为"]
AUTH_MID = ["实测", "复盘", "保姆级", "万字", "深度", "拆解", "指南", "教程", "实战"]
# 深度信号
DEPTH_HIGH = ["万字", "深度", "拆解", "复盘", "报告", "白皮书", "体系", "全景", "测绘", " Benchmark", "评测"]
DEPTH_LOW = ["短讯", "资讯", "盘点", "一文看懂", "速览", "快讯"]
# 实操信号
PRACTICAL_HIGH = ["实操", "教程", "步骤", "保姆级", "工作流", "模板", "可抄", "实测", "避坑", "踩坑", "配置", "搭建"]
# 营销信号（适配度折扣）
PROMO_KW = REJECT_KW + ["代理", "下单", "购买", "下单入口", "微信小店", "¥"]


def load_fp():
    if not os.path.exists(FP_FILE):
        return set()
    with open(FP_FILE, encoding="utf-8") as f:
        return {x.strip() for x in f if x.strip()}


def save_fp(fp_set):
    with open(FP_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(sorted(fp_set)) + "\n")


def extract_fp(url):
    m = re.search(r"[?&]sn=([0-9a-f]{32})", url)
    if m:
        return m.group(1)
    m = re.search(r"mp\.weixin\.qq\.com/s/([A-Za-z0-9_-]{10,})", url)
    if m:
        return m.group(1)
    m = re.search(r"/s\?__biz=[^&]+&mid=\d+&idx=\d+", url)
    if m:
        return "NO_SN:" + re.sub(r"[^A-Za-z0-9]", "", m.group(0))[-24:]
    return None


def load_pool(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save_pool(path, rows):
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in FIELDS})


def rule_score(title, url):
    """规则初判打分（0-10），仅作建议，需人工复核。"""
    t = title or ""
    reject = any(k in t for k in REJECT_KW)
    auth = 2 if any(k in t for k in AUTH_HIGH) else (1 if any(k in t for k in AUTH_MID) else 0)
    depth = 2 if any(k in t for k in DEPTH_HIGH) else (0 if any(k in t for k in DEPTH_LOW) else 1)
    practical = 2 if any(k in t for k in PRACTICAL_HIGH) else (0 if "观点" in t or "随笔" in t else 1)
    fresh = 1  # 搜索时已用 freshness 控制，默认给1
    fit = 2
    total = auth + depth + practical + fresh + fit
    if reject:
        total -= 4
    return auth, depth, practical, fresh, fit, max(0, total), reject


def cmd_fp(urls):
    fp = load_fp()
    for u in urls:
        f = extract_fp(u)
        print(f"{'DUP ' if f in fp else 'NEW '} {f or 'NO_FINGERPRINT'}  {u[:80]}")


def cmd_check(urls):
    fp = load_fp()
    pool = load_pool(POOL_DEFAULT)
    pool_fps = {r.get("fingerprint") for r in pool if r.get("fingerprint")}
    for u in urls:
        f = extract_fp(u)
        if not f:
            tag = "NO_FP"
        elif f in fp:
            tag = "已入库"
        elif f in pool_fps:
            tag = "已在候选池"
        else:
            tag = "全新"
        print(f"{tag}\t{f}\t{u[:90]}")


def cmd_score(path):
    rows = load_pool(path)
    for r in rows:
        if r.get("status") not in ("", "candidate", "待评估"):
            continue
        a, d, p, fr, fit, total, reject = rule_score(r.get("title", ""), r.get("url", ""))
        r.update(auth=a, depth=d, practical=p, fresh=fr, fit=fit, total=total)
        r["status"] = "rejected" if reject else ("approved" if total >= 7 else "candidate")
        if reject:
            r["note"] = (r.get("note", "") + " [规则判负:营销/低质关键词]").strip()
    save_pool(path, rows)
    print(f"已对 {len(rows)} 条候选完成规则初判")


def cmd_add(path, folder, pairs):
    rows = load_pool(path)
    fp = load_fp()
    existing = {r.get("url") for r in rows}
    added = 0
    for pair in pairs:
        if "|" not in pair:
            print(f"跳过（格式错误，需 url|标题）: {pair[:60]}")
            continue
        url, title = pair.split("|", 1)
        url = url.strip()
        if url in existing:
            continue
        f = extract_fp(url)
        a, d, p, fr, fit, total, reject = rule_score(title, url)
        rows.append({
            "id": len(rows) + 1, "url": url, "title": title.strip(),
            "fingerprint": f or "", "folder": folder, "round": "",
            "auth": a, "depth": d, "practical": p, "fresh": fr, "fit": fit, "total": total,
            "status": "rejected" if reject else ("approved" if total >= 7 else "candidate"),
            "date": str(date.today()),
            "note": "规则判负" if reject else "",
        })
        existing.add(url)
        added += 1
    save_pool(path, rows)
    print(f"新增 {added} 条候选，池内共 {len(rows)} 条")


def cmd_commit(path, indices):
    rows = load_pool(path)
    fp = load_fp()
    done = 0
    for idx in indices:
        i = int(idx) - 1
        if i < 0 or i >= len(rows):
            print(f"跳过无效序号: {idx}")
            continue
        r = rows[i]
        if r.get("status") == "imported":
            continue
        f = r.get("fingerprint") or extract_fp(r.get("url", ""))
        if f:
            fp.add(f)
        r["fingerprint"] = f or ""
        r["status"] = "imported"
        done += 1
    save_pool(path, rows)
    save_fp(fp)
    print(f"确认导入 {done} 篇，指纹库现有 {len(fp)} 条")


def cmd_pool(path):
    rows = load_pool(path)
    print(f"候选池共 {len(rows)} 条：")
    from collections import Counter
    for st, n in Counter(r.get("status", "") for r in rows).most_common():
        print(f"  {st or '未标注'}: {n}")
    print("按文件夹：")
    for fo, n in Counter(r.get("folder", "") for r in rows).most_common():
        print(f"  {fo}: {n}")
    print("\n待评估/已通过（total>=5）：")
    for r in rows:
        if r.get("status") in ("candidate", "approved") and int(r.get("total") or 0) >= 5:
            print(f"  #{r['id']} [{r['total']}] {r['folder']} {r['title'][:48]}")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return
    cmd = sys.argv[1]
    args = sys.argv[2:]
    if cmd == "fp":
        cmd_fp(args)
    elif cmd == "check":
        cmd_check(args)
    elif cmd == "score":
        cmd_score(args[0] if args else POOL_DEFAULT)
    elif cmd == "add":
        cmd_add(args[0], args[1], args[2:])
    elif cmd == "commit":
        cmd_commit(args[0], args[1:])
    elif cmd == "pool":
        cmd_pool(args[0] if args else POOL_DEFAULT)
    else:
        print(f"未知命令: {cmd}\n{__doc__}")


if __name__ == "__main__":
    main()
