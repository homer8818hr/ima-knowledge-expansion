# -*- coding: utf-8 -*-
"""校园招聘HR手册｜宣讲·筛选·面试·offer —— 【校招相关】文件夹专用工具
命令: check <url...> / add <url|title...>
指纹规则:
  微信: 32位sn 或 /s/短码
  GitHub: GH:owner/repo[/path] 规范化(去query/fragment, 小写)
与AI库/半导体库/儒释道库查重隔离
"""
import sys, os, csv, re
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FP_FILE = os.path.join(BASE, "fingerprints_xz.txt")
POOL = os.path.join(BASE, "candidate_pool_xz.csv")
FIELDS = ["id","url","title","fingerprint","folder","round","auth","depth","practical","fresh","fit","total","status","date","note"]

KB = "ima_kb_kt0O6Jg5"
FOLDER = "folder_7543496185501841"  # 【校招相关】


def load_fp():
    if not os.path.exists(FP_FILE): return set()
    return set(x.strip() for x in open(FP_FILE, encoding="utf-8") if x.strip())


def load_pool():
    if not os.path.exists(POOL) or os.path.getsize(POOL) == 0: return []
    with open(POOL, encoding="utf-8-sig") as f: return list(csv.DictReader(f))


def save_pool(rows):
    with open(POOL, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS); w.writeheader(); w.writerows(rows)


def save_fp(fp):
    with open(FP_FILE, "w", encoding="utf-8") as f:
        for x in sorted(fp): f.write(x + "\n")


def extract_fp(url):
    u = url.strip()
    # 微信
    m = re.search(r"[?&]sn=([0-9a-f]{32})", u)
    if m: return m.group(1)
    m = re.search(r"mp\.weixin\.qq\.com/s/([A-Za-z0-9_-]{10,})", u)
    if m: return m.group(1)
    # GitHub 仓库 / blob / pages
    m = re.search(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)(/[^\s?#]*)?", u, re.I)
    if m:
        path = (m.group(2) or "").rstrip("/").lower()
        return "GH:" + m.group(1).lower() + path
    m = re.search(r"([A-Za-z0-9_.-]+\.github\.io)(/[^\s?#]*)?", u, re.I)
    if m:
        path = (m.group(2) or "").rstrip("/").lower()
        return "GHIO:" + m.group(1).lower() + path
    return ""


def cmd_check(urls):
    fp = load_fp()
    pool_fps = {r.get("fingerprint") for r in load_pool() if r.get("fingerprint")}
    for u in urls:
        f = extract_fp(u)
        flag = "DUP" if f and (f in fp or f in pool_fps) else ("NEW" if f else "NOFP")
        print(flag, f or "-", u[:110])


def cmd_add(items):
    fp = load_fp()
    rows = load_pool()
    n = 0
    for it in items:
        u, _, t = it.partition("|")
        u = u.strip(); t = t.strip()
        f = extract_fp(u)
        if f and (f in fp or any(r.get("fingerprint") == f for r in rows)):
            print("SKIP DUP", f, t[:40]); continue
        rows.append({"id": len(rows)+1, "url": u, "title": t, "fingerprint": f, "folder": "", "round": "",
                     "auth": "", "depth": "", "practical": "", "fresh": "", "fit": "", "total": "",
                     "status": "candidate", "date": str(date.today()), "note": ""})
        if f: fp.add(f)
        n += 1
    save_fp(fp)
    save_pool(rows)
    print(f"新增 {n} 条候选，池内共 {len(rows)} 条")


if __name__ == "__main__":
    cmd, *args = sys.argv[1:]
    if cmd == "check": cmd_check(args)
    elif cmd == "add": cmd_add(args)
    else: print("unknown command")
