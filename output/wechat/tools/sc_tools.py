# -*- coding: utf-8 -*-
"""半导体IC芯片行业产业链研究库专用工具
命令: check <url...> / add <url|title...> / commit <folder> / count <folder>
指纹规则: 微信 sn(32位hex) 或 /s/短码；与AI库隔离
"""
import sys, os, csv, re
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FP_FILE = os.path.join(BASE, "fingerprints_sc.txt")
POOL = os.path.join(BASE, "candidate_pool_sc.csv")
FIELDS = ["id","url","title","fingerprint","folder","round","auth","depth","practical","fresh","fit","total","status","date","note"]

KB = "ima_kb_jKdCR08G"
FOLDERS = {
    "company": "folder_7445343931211607",   # 半导体公司研究
    "material": "folder_7534197426098134",  # 半导体材料
    "equipment": "folder_7534197346403017", # 半导体设备
    "fab": "folder_7534197300265263",       # 晶圆制造
    "test": "folder_7534197220574719",      # 芯片测试
    "package": "folder_7534197178630272",   # 芯片封装
    "design": "folder_7534196511738422",    # 芯片设计
    "eda": "folder_7534196457231694",       # EDA
    "industry": "folder_7445378869787883",  # 半导体行业发展
    "invest": "folder_7427534631213368",    # 半导体投资项目
    "analysis": "folder_7427534576711542",  # 产业分析
    # 新增6个（2026-12-04 用户已建3个）
    "geopolitics": "folder_7534415634782122", # 国产替代与科技博弈
    "history": "folder_7534415722841754",     # 半导体历史与人物
    "primer": "folder_7534415777387520",      # 半导体科普（科普与产业链入门）
    "ai_chip": "", "memory": "", "power": "", # 待用户创建
}

def load_fp():
    if not os.path.exists(FP_FILE): return set()
    return set(x.strip() for x in open(FP_FILE,encoding="utf-8") if x.strip())

def load_pool():
    if not os.path.exists(POOL) or os.path.getsize(POOL)==0: return []
    with open(POOL,encoding="utf-8-sig") as f: return list(csv.DictReader(f))

def save_pool(rows):
    with open(POOL,"w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fieldnames=FIELDS); w.writeheader(); w.writerows(rows)

def extract_fp(url):
    m=re.search(r"[?&]sn=([0-9a-f]{32})",url)
    if m: return m.group(1)
    m=re.search(r"mp\.weixin\.qq\.com/s/([A-Za-z0-9_-]{10,})",url)
    if m: return m.group(1)
    return ""

def cmd_check(urls):
    fp=load_fp(); pool_fps={r.get("fingerprint") for r in load_pool() if r.get("fingerprint")}
    for u in urls:
        f=extract_fp(u)
        flag="DUP" if f and (f in fp or f in pool_fps) else ("NEW" if f else "NOFP")
        print(flag, f or "-", u[:100])

def cmd_add(items):
    fp=load_fp(); rows=load_pool(); n=0
    for it in items:
        u,_,t=it.partition("|")
        f=extract_fp(u)
        if f and (f in fp or any(r.get("fingerprint")==f for r in rows)):
            print("SKIP DUP", t[:40]); continue
        rows.append({"id":len(rows)+1,"url":u,"title":t,"fingerprint":f,"folder":"","round":"",
                     "auth":"","depth":"","practical":"","fresh":"","fit":"","total":"","status":"candidate","date":"2026-12-04","note":""})
        if f: fp.add(f)
        n+=1
    with open(FP_FILE,"w",encoding="utf-8") as f:
        for x in sorted(fp): f.write(x+"\n")
    save_pool(rows)
    print(f"新增 {n} 条候选，池内共 {len(rows)} 条")

if __name__=="__main__":
    cmd, *args = sys.argv[1:]
    if cmd=="check": cmd_check(args)
    elif cmd=="add": cmd_add(args)
    else: print("unknown command")
