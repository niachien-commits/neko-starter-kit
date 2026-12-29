# -*- coding: utf-8 -*-
r"""上傳表：commit表格記錄\<日期> 裡的總表 csv → 取代最新版 CatCafe 的 Assets\Editor\CSV 同名檔 → 移到 [已傳]
用法：python -I upload_sheet.py [--date MMDD] [--dry-run]
"""
import argparse, datetime, filecmp, os, re, shutil, sys

sys.stdout.reconfigure(encoding="utf-8")
BASE = os.path.join(os.path.expanduser("~"), "Desktop", "commit表格記錄")  # 預設位置；不在這裡就用 --base 指定（見 neko-kit.local.md「上傳表記錄資料夾」）
ap = argparse.ArgumentParser()
ap.add_argument("--date", default=datetime.date.today().strftime("%m%d"))
ap.add_argument("--dry-run", action="store_true")
ap.add_argument("--base", default=BASE)        # 記錄資料夾不在預設位置時指定
ap.add_argument("--csvdir", default=None)      # 測試用：直接指定遊戲 CSV 資料夾
a = ap.parse_args()
dry = a.dry_run
say = print

# 1. 記錄資料夾（桌面預設位置沒有就新增；--base 指定別處卻不存在 → 停下來問）＋今天日期資料夾＋[已傳]
if not os.path.isdir(a.base):
    if os.path.normcase(os.path.abspath(a.base)) != os.path.normcase(BASE):
        say("指定的記錄資料夾不存在：" + a.base + "，沒有動作，請確認位置。"); sys.exit(1)
    say(("（試跑）桌面還沒有記錄資料夾，會新增 " if dry else "桌面還沒有記錄資料夾，已新增 ") + a.base)
    if not dry: os.makedirs(a.base)
day =os.path.join(a.base, a.date); done_dir = os.path.join(day, "已傳")
for d in (day, done_dir):
    if not os.path.isdir(d):
        say(("（試跑）會建立 " if dry else "建立資料夾 ") + d)
        if not dry: os.makedirs(d)

# 2. 最新版遊戲資料夾：C:\CatCafe<數字> 取數字最大、且有 Assets\Editor\CSV 的
cands = sorted(((int(m.group(1)), n) for n in os.listdir("C:\\") for m in [re.fullmatch(r"CatCafe(\d+)", n)] if m), reverse=True)
csvdir = next((os.path.join("C:\\", n, "Assets", "Editor", "CSV") for _, n in cands if os.path.isdir(os.path.join("C:\\", n, "Assets", "Editor", "CSV"))), None)
if a.csvdir: csvdir = a.csvdir
if not csvdir:
    say(r"找不到 C:\CatCafe<版本號>\Assets\Editor\CSV，停止。"); sys.exit(1)
say("遊戲 CSV 資料夾：" + csvdir)

files = sorted(f for f in os.listdir(day) if os.path.isfile(os.path.join(day, f)) and f.lower().endswith(".csv")) if os.path.isdir(day) else []
if not files:
    say("日期資料夾 " + day + " 裡沒有 csv，沒有要上傳的。"); sys.exit(0)

ok, miss, bad = [], [], []
for f in files:
    src = os.path.join(day, f)
    # 3. 檔名：去掉「(1)」「 (2)」這類，必須是「CatCafe - 表名.csv」
    name = re.sub(r"\s*\(\d+\)(?=\.csv$)", "", f, flags=re.I)
    if not re.fullmatch(r"CatCafe - .+\.csv", name):
        bad.append(f + "（檔名不是「CatCafe - 表名.csv」）"); continue
    if name != f:
        if os.path.exists(os.path.join(day, name)):
            bad.append(f + "（要改回 " + name + "，但資料夾裡已經有同名檔，請你決定留哪個）"); continue
        say(("（試跑）會改名 " if dry else "改名 ") + f + " → " + name)
        if not dry: os.rename(src, os.path.join(day, name)); src = os.path.join(day, name)
    dst = os.path.join(csvdir, name)
    # 4. 沒有相同檔案 → 不放進去、不做其他動作
    if not os.path.isfile(dst):
        miss.append(name); continue
    if dry:
        ok.append(name + ("（內容跟遊戲裡一樣）" if filecmp.cmp(src, dst, shallow=False) else "（會取代）")); continue
    shutil.copyfile(src, dst)
    if not filecmp.cmp(src, dst, shallow=False):
        bad.append(name + "（複製後內容對不上，沒有移到已傳）"); continue
    shutil.move(src, os.path.join(done_dir, name))  # [已傳] 有同名舊檔會被覆蓋
    ok.append(name)

say("")
say(("【試跑，沒有真的動】" if dry else "【完成】") + " 共 " + str(len(files)) + " 個檔")
if ok: say("已取代並移到[已傳]：" if not dry else "可以取代：", "、".join(ok))
for m in miss: say("⚠ " + m + "：這邊沒有相同的檔案，沒有放進去，也沒做其他動作")
for b in bad: say("⚠ " + b)
