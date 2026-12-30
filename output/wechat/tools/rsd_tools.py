"""儒释道知识库专用：指纹提取/核验/提交。指纹文件: ../fingerprints_rsd.txt"""
import csv
import re
import sys
from pathlib import Path

TOOL_DIR = Path(__file__).resolve().parent
WECHAT_DIR = TOOL_DIR.parent
FP_FILE = WECHAT_DIR / "fingerprints_rsd.txt"
POOL_FILE = WECHAT_DIR / "candidate_pool_rsd.csv"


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


def load_fp():
    if not FP_FILE.exists():
        return set()
    return {l.strip() for l in FP_FILE.read_text(encoding="utf-8").splitlines() if l.strip()}


def save_fp(fp):
    FP_FILE.write_text("\n".join(sorted(fp)) + "\n", encoding="utf-8")


def cmd_check(urls):
    fp = load_fp()
    for u in urls:
        f = extract_fp(u)
        if not f:
            print("无法提取指纹\t", u)
        elif f in fp:
            print("已入库\t", f, "\t", u)
        else:
            print("全新\t", f, "\t", u)


def load_pool():
    with open(POOL_FILE, encoding="utf-8-sig", newline="") as fh:
        reader = csv.reader(fh)
        header = next(reader)
        return header, list(reader)


def save_pool(header, data):
    with open(POOL_FILE, "w", encoding="utf-8-sig", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(data)


def cmd_add(rows):
    """rows: list of (url,title,fingerprint,folder,round,note)"""
    header, data = load_pool()
    start = max(int(r[0]) for r in data if r and r[0]) + 1 if data else 1
    for i, (url, title, fingerprint, folder, rnd, note) in enumerate(rows):
        data.append([str(start + i), url, title, fingerprint, folder, rnd, note,
                     "approved", "2026-11-27"])
    save_pool(header, data)
    print("added", len(rows), "ids", start, "-", start + len(rows) - 1)


def cmd_commit(indices):
    header, data = load_pool()
    fp = load_fp()
    n = 0
    for idx in indices:
        i = int(idx) - 1
        r = data[i]
        f = r[3] or extract_fp(r[1])
        if f:
            fp.add(f)
        r[3] = f or ""
        n += 1
    save_pool(header, data)
    save_fp(fp)
    print("committed", n, "fps:", len(fp))


def cmd_pool():
    header, data = load_pool()
    from collections import Counter
    print("候选池共", len(data), "条：")
    print(Counter(r[7] for r in data if len(r) > 7))


def cmd_count():
    print(len(load_fp()))


if __name__ == "__main__":
    cmd = sys.argv[1]
    args = sys.argv[2:]
    if cmd == "check":
        cmd_check(args)
    elif cmd == "add":
        cmd_add(eval(args[0]))  # noqa: S307 仅本地脚本使用
    elif cmd == "commit":
        cmd_commit(args)
    elif cmd == "pool":
        cmd_pool()
    elif cmd == "count":
        cmd_count()
    else:
        print("用法: check|add|commit|pool|count")
