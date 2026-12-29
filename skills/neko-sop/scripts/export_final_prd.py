# -*- coding: utf-8 -*-
r"""上線後封存最終版企劃：Notion 版本頁＋各系統頁的該版段落 → PDF（只讀 Notion，不會改任何頁面）

第 1 步 抓：python -I export_final_prd.py fetch --db <Notion 調整資料庫網址> --version 1.xx --work <暫存資料夾>
        → 列出版本頁的項目卡、找到的規格段落（有編號）
第 2 步 產：python -I export_final_prd.py build --work <暫存資料夾> --split "XX系統=1" --split "小遊戲01&02=3,4"
        → 沒被 --split 點名的段落全部併進「統整企劃」；自動核對文字與圖片有沒有漏；PDF 在 <暫存資料夾>\out
第 3 步 放：python -I export_final_prd.py place --work <暫存資料夾> --dest <改版企劃資料夾> --topic "XX系統、小遊戲"
        → 建「貓咪造咖_v1.xx.0_主題」並放入；同版本資料夾已存在就停下來，不覆蓋

需要：pip install requests pymupdf；Edge 或 Chrome；公司網路或 VPN
憑證：catcafe\.notion\notion_proxy.local.json（不會印出來；不在預設位置用 --config）
"""
import argparse, collections, glob, html, json, mimetypes, os, pathlib, re, shutil, socket, subprocess, sys, time, unicodedata
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8")
HOME = os.path.expanduser("~")


def stop(msg):
    print("停止：" + msg); sys.exit(1)


def norm_id(s):
    """網址或 ID → 帶連字號的頁面／資料庫 ID（取路徑最後一段，不吃 ?v= 的檢視 ID）"""
    m = re.findall(r"[0-9a-f]{32}", s.split("?")[0].split("#")[0].replace("-", "").lower())
    if not m: stop("看不出 Notion ID：" + s)
    x = m[-1]; return f"{x[:8]}-{x[8:12]}-{x[12:16]}-{x[16:20]}-{x[20:]}"


def plain(a): return "".join(r["plain_text"] for r in a or [])


def walk(b):
    yield b
    for k in b.get("_k", []): yield from walk(k)


def vtext(b):
    v = b.get(b["type"]); return plain(v.get("rich_text")) if isinstance(v, dict) else ""


# ---------- 第 1 步 ----------
def fetch(a):
    import requests
    if not os.path.isfile(a.config): stop("找不到 Notion 憑證檔 " + a.config)
    c = json.load(open(a.config, encoding="utf-8")); base = c["base_url"].rstrip("/")
    s = requests.Session(); s.trust_env = not socket.gethostname().startswith("dev-")
    hd = {"Auth": c["auth"].strip(), "Notion-Version": "2022-06-28"}

    def call(method, u, soft=False, **kw):
        last = ""
        for i in range(5):
            try:
                r = s.request(method, base + u, headers=hd, timeout=75, allow_redirects=False, **kw)
                if r.status_code == 200: return r.json()
                last = f"HTTP {r.status_code} {r.text[:150]}"
                if soft and r.status_code in (400, 403, 404): return None
                if r.status_code in (400, 401, 403, 404): break
            except requests.RequestException as e: last = type(e).__name__
            time.sleep(2 * (i + 1))
        stop(f"讀 Notion 失敗（{last}）。確認公司網路／VPN 與憑證有沒有過期。")

    def children(i):
        out, cur = [], None
        while True:
            j = call("GET", f"/v1/blocks/{i}/children", params={"page_size": 100, **({"start_cursor": cur} if cur else {})})
            out += j["results"]; cur = j.get("next_cursor")
            if not cur: return out

    def deep(b):
        if b.get("has_children") and b["type"] not in ("child_page", "child_database"):
            b["_k"] = [deep(k) for k in children(b["id"])]
        return b

    ver = a.version.lstrip("vV"); pat = re.compile(r"(?<![\d.])" + re.escape(ver) + r"(?![\d])")
    pages, cur = [], None
    while True:
        j = call("POST", f"/v1/databases/{norm_id(a.db)}/query", json={"page_size": 100, **({"start_cursor": cur} if cur else {})})
        pages += j["results"]; cur = j.get("next_cursor")
        if not cur: break
    title = lambda p: next((plain(v["title"]) for v in p["properties"].values() if v["type"] == "title"), "")
    hit = [p for p in pages if title(p).strip().lstrip("vV") == ver]
    if len(hit) != 1: stop(f"調整資料庫裡標題是 v{ver} 的頁面有 {len(hit)} 個，應該剛好 1 個")
    page = hit[0]; page["_k"] = [deep(b) for b in children(page["id"])]

    # 要找的系統頁＝「關聯企劃」＋版本頁內文連到的頁面（有人會忘記設關聯）
    rel = [r["id"] for v in page["properties"].values() if v["type"] == "relation" for r in v["relation"]]
    raw = json.dumps(page["_k"], ensure_ascii=False)
    linked = [norm_id(x) for x in re.findall(r'"href": "(?:https://(?:app\.|www\.)?notion\.(?:com|so))?/[^"]*?([0-9a-f]{32})(?:[?#][^"]*)?"', raw)]
    nodes = [n for n in dict.fromkeys(rel + linked) if n != page["id"]]

    def scan(n):
        info = call("GET", f"/v1/pages/{n}", soft=True)
        if info is None: return n, None, [], []      # 連到的是資料庫、區塊或沒權限的頁面
        kids = children(n); found, other, i = [], [], 0
        while i < len(kids):
            b = kids[i]; t = b["type"]
            if t in ("heading_1", "heading_2") and pat.search(vtext(b)):
                if not b["has_children"]:       # 不是收合標題：內容是後面的同層區塊，到下一個同級標題為止
                    j = i + 1
                    while j < len(kids) and not (kids[j]["type"].startswith("heading_") and kids[j]["type"] <= t): j += 1
                    b["_k"] = [deep(k) for k in kids[i + 1:j]]; i = j - 1
                else: deep(b)
                found.append(b)
            elif (t.startswith("heading_") or t == "toggle") and pat.search(vtext(b)): other.append(vtext(b))
            i += 1
        return n, title(info) or "（無標題）", found, other
    with ThreadPoolExecutor(4) as e: res = list(e.map(scan, nodes))
    names = {n: t or "（讀不到）" for n, t, _, _ in res}
    secs = [{"node": t, "b": b} for _, t, f, _ in res for b in f]

    W = pathlib.Path(a.work); (W / "img").mkdir(parents=True, exist_ok=True)
    for b in [page] + [x["b"] for x in secs]:
        for x in (walk(b) if b is not page else (y for k in page["_k"] for y in walk(k))):
            v = x.get(x["type"])
            if x["type"] == "image":
                r = requests.get(v[v["type"]]["url"], timeout=75)     # 圖片網址另外抓，不帶憑證
                if r.status_code != 200: stop(f"圖片抓不到（HTTP {r.status_code}），重跑一次")
                x["_f"] = f"img/{x['id']}" + (mimetypes.guess_extension(r.headers.get("content-type", "").split(";")[0]) or ".png")
                (W / x["_f"]).write_bytes(r.content)
    json.dump({"ver": ver, "page": page, "secs": secs, "names": names}, open(W / "data.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(f"v{ver} 版本頁的項目卡：")
    for b in page["_k"]:
        if b["type"].startswith("heading_"): print("  -", vtext(b))
    print("\n找到的規格段落（編號給 build --split 用）：")
    for i, x in enumerate(secs, 1):
        L = list(walk(x["b"])); print(f"  {i}. [{x['node']}] {vtext(x['b'])}｜{len(L)} 個區塊、{sum(y['type'] == 'image' for y in L)} 張圖")
    none = [names[n] for n, t, f, _ in res if t and not f]
    small = [f"[{t}] {o}" for _, t, _, os_ in res for o in os_]
    if small: print("\n有寫到這一版、但沒抓進來的小標題（打開 Notion 看是不是規格）：\n  - " + "\n  - ".join(small))
    lost = [n for n, t, _, _ in res if not t]
    if lost: print(f"\n有 {len(lost)} 個連結讀不到（可能是資料庫或沒權限），請從版本頁確認是什麼：" + "、".join(lost))
    if none: print("\n有連到、但沒有這一版段落的頁面：" + "、".join(none))
    print("\n請逐張項目卡核對：每張卡都要對得到一個段落；對不到的先問使用者。")


# ---------- 第 2 步 ----------
TX = dict(gray="#787774", brown="#9f6b53", orange="#d9730d", yellow="#cb912f", green="#448361", blue="#337ea9", purple="#9065b0", pink="#c14c8a", red="#d44c47")
BG = dict(gray="#f1f1ef", brown="#f4eeee", orange="#fbecdd", yellow="#fbf3db", green="#edf3ec", blue="#e7f3f8", purple="#f6f3f9", pink="#faf1f5", red="#fdebec")
FONT = '"Microsoft JhengHei","PingFang TC","Noto Sans CJK TC","Segoe UI Emoji",sans-serif'
CSS = """@page{size:A4;margin:18mm 16mm;@bottom-left{content:"%NAME%";font:8pt %FONT%;color:#999}@bottom-right{content:counter(page);font:8pt %FONT%;color:#999}}
*{box-sizing:border-box}body{font:10.5pt/1.55 %FONT%;color:#222;margin:0;-webkit-print-color-adjust:exact}
h1{font-size:20pt;margin:0 0 10pt}h2{font-size:15pt;margin:16pt 0 5pt}h3{font-size:12pt;margin:12pt 0 4pt}h1,h2,h3{break-after:avoid;line-height:1.35}
p{margin:3pt 0}ul,ol{margin:2pt 0;padding-left:18pt}li{margin:1.5pt 0}.in{padding-left:16pt}
table{border-collapse:collapse;width:100%;margin:6pt 0;font-size:9pt}td,th{border:1px solid #ddd;padding:4pt 6pt;text-align:left;vertical-align:middle;overflow-wrap:break-word}th{background:#f6f5f3}tr{break-inside:avoid}
.cl{display:flex;gap:12pt;margin:5pt 0}figure{margin:5pt 0;break-inside:avoid}img{max-width:100%;max-height:150mm;display:block}figcaption{font-size:8.5pt;color:#777}
.co{display:flex;gap:6pt;background:#f1f1ef;border-radius:4px;padding:8pt;margin:6pt 0}code{background:#eee;color:#c33;padding:0 3px}a{color:inherit;text-decoration-color:#999}.pb{break-before:page}hr{border:0;border-top:1px solid #ddd}"""


def sty(c):
    if not c or c == "default": return ""
    return f"background:{BG.get(c[:-11], '#eee')};" if c.endswith("_background") else f"color:{TX.get(c, '#333')};"


def rt(a):
    o = ""
    for r in a or []:
        t = html.escape(r["plain_text"]).replace("\n", "<br>"); n = r["annotations"]
        for k, g in (("code", "code"), ("bold", "b"), ("italic", "i"), ("underline", "u"), ("strikethrough", "s")):
            if n[k]: t = f"<{g}>{t}</{g}>"
        if sty(n["color"]): t = f'<span style="{sty(n["color"])}">{t}</span>'
        h = r.get("href")
        if h: t = f'<a href="{html.escape("https://app.notion.com" + h if h.startswith("/") else h)}">{t}</a>'
        o += t
    return o


UNKNOWN = collections.Counter()


def blocks(L):
    o, i = "", 0
    while i < len(L):
        t = L[i]["type"]
        if t in ("bulleted_list_item", "numbered_list_item"):
            g = "ul" if t[0] == "b" else "ol"; o += f"<{g}>"
            while i < len(L) and L[i]["type"] == t:
                v = L[i][t]; o += f'<li style="{sty(v.get("color"))}">{rt(v["rich_text"])}{blocks(L[i].get("_k", []))}</li>'; i += 1
            o += f"</{g}>"
        else: o += block(L[i]); i += 1
    return o


def block(b):
    t = b["type"]; v = b.get(t) or {}; k = b.get("_k", []); st = sty(v.get("color"))
    if t.startswith("heading_"): return f'<h{min(int(t[-1]), 3)} style="{st}">{rt(v["rich_text"])}</h{min(int(t[-1]), 3)}>{blocks(k)}'
    if t == "callout": return f'<div class=co style="{st}"><span>{(v.get("icon") or {}).get("emoji", "")}</span><div>{rt(v["rich_text"])}{blocks(k)}</div></div>'
    if t == "table":
        o = "<table>"
        for i, r in enumerate(k):
            o += "<tr>" + "".join((lambda g: f"<{g}>{rt(c)}</{g}>")("th" if (i == 0 and v["has_column_header"]) or (j == 0 and v["has_row_header"]) else "td") for j, c in enumerate(r["table_row"]["cells"])) + "</tr>"
        return o + "</table>"
    if t == "column_list": return "<div class=cl>" + "".join(f'<div style="flex:{c["column"].get("width_ratio") or 1} 1 0;min-width:0">{blocks(c.get("_k", []))}</div>' for c in k) + "</div>"
    if t == "image": return f'<figure><img src="../{b["_f"]}"><figcaption>{rt(v.get("caption"))}</figcaption></figure>'
    if t == "divider": return "<hr>"
    if t == "code": return f'<pre style="white-space:pre-wrap;background:#f6f5f3;padding:6pt">{rt(v["rich_text"])}</pre>'
    if t == "synced_block": return blocks(k)
    if t in ("paragraph", "quote", "toggle", "to_do"): return f'<p style="{st}">{rt(v["rich_text"]) or "&nbsp;"}</p>' + (f"<div class=in>{blocks(k)}</div>" if k else "")
    UNKNOWN[t] += 1; return f"<p>［{t}：請看 Notion 原頁］</p>" + blocks(k)


def props(D):
    o = f'<h1>v{D["ver"]}</h1><table style="width:auto">'
    for n, v in D["page"]["properties"].items():
        t = v["type"]
        x = (v["date"] or {}).get("start") if t == "date" else "、".join(p.get("name") or "" for p in v["people"]) if t == "people" else \
            "、".join(D["names"].get(r["id"], "（讀不到）") for r in v["relation"]) if t == "relation" else (v[t] or {}).get("name") if t in ("select", "status") else ""
        if x: o += f"<tr><th>{html.escape(n)}</th><td>{html.escape(x)}</td></tr>"
    return o + "</table>"


def browser():
    c = [os.path.join(os.environ.get(e, ""), p) for e in ("ProgramFiles(x86)", "ProgramFiles", "LOCALAPPDATA") for p in (r"Microsoft\Edge\Application\msedge.exe", r"Google\Chrome\Application\chrome.exe")]
    c += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    return next((x for x in c if os.path.isfile(x)), None) or stop("找不到 Edge 或 Chrome")


squash = lambda t: re.sub(r"\s+", "", unicodedata.normalize("NFKC", t))


def build(a):
    import pymupdf
    W = pathlib.Path(a.work).resolve(); D = json.load(open(W / "data.json", encoding="utf-8")); S = D["secs"]; used, docs = set(), {}
    pre = f'v{D["ver"]}.0_'
    for sp in a.split:
        n, _, ids = sp.rpartition("=")
        try: ids = [int(x) for x in ids.split(",")]
        except ValueError: stop("--split 寫法是 名稱=編號,編號：" + sp)
        if not n or re.search(r'[\\/:*?"<>|]', n) or any(not 1 <= i <= len(S) or i in used for i in ids): stop("--split 名稱不合法，或編號不存在／重複：" + sp)
        used |= set(ids); docs[pre + n + "_final"] = [S[i - 1]["b"] for i in ids]
    page = D["page"]["_k"]; rest = [x["b"] for i, x in enumerate(S, 1) if i not in used]; main = pre + "統整企劃_final"
    out = W / "out"; shutil.rmtree(out, ignore_errors=True); out.mkdir(); exe = browser(); bad = 0
    for name, L in {main: rest, **docs}.items():
        body = (props(D) + blocks(page)) if name == main else ""
        body += "".join(f'<section class="{"pb" if body or i else ""}">{block(b)}</section>' for i, b in enumerate(L))
        h = out / (re.sub(r"[^\w.]", "_", name) + ".html"); pdf = out / (name + ".pdf")
        h.write_text(f"<!doctype html><meta charset=utf-8><title>{html.escape(name)}</title><style>{CSS.replace('%NAME%', name).replace('%FONT%', FONT)}</style>{body}", encoding="utf-8")
        try: subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--user-data-dir={W / 'browser'}", "--virtual-time-budget=15000", f"--print-to-pdf={pdf}", h.as_uri()], capture_output=True, timeout=180)
        except subprocess.TimeoutExpired: stop("瀏覽器產 PDF 超過 3 分鐘：" + name)
        if not pdf.exists(): stop("PDF 沒產出來：" + name)
        h.unlink()
        # 自動核對：Notion 每一段文字都要在 PDF 裡、圖片張數要一樣
        doc = pymupdf.open(pdf); T = squash("".join(p.get_text() for p in doc)); src = [y for b in ((page if name == main else []) + L) for y in walk(b)]
        img, want = sum(len(p.get_images()) for p in doc), sum(y["type"] == "image" for y in src); miss = []
        for y in src:
            v = y.get(y["type"]) or {}
            for c in v.get("cells") or [v.get("rich_text") or []]:
                miss += [l for l in plain(c).split("\n") if squash(l) and squash(l) not in T]
        print(f"{name}.pdf｜{len(doc)} 頁｜圖 {img}/{want}｜漏字 {len(miss)} 段"); [print("   漏：" + m[:80]) for m in miss]
        bad += len(miss) + (img < want); doc.close()
    if UNKNOWN: print("有不支援的區塊，PDF 只留提示字，請人工看：" + str(dict(UNKNOWN)))
    print("PDF 在：" + str(out)); print("核對通過（版面仍要打開看）" if not bad and not UNKNOWN else "核對沒過，先處理再放"); sys.exit(1 if bad or UNKNOWN else 0)


# ---------- 第 3 步 ----------
def place(a):
    W = pathlib.Path(a.work); ver = json.load(open(W / "data.json", encoding="utf-8"))["ver"]; pdfs = sorted((W / "out").glob("*.pdf"))
    if not pdfs: stop("還沒有 PDF，先跑 build")
    if not os.path.isdir(a.dest): stop("找不到改版企劃資料夾：" + a.dest)
    old = [d for d in os.listdir(a.dest) if re.search(r"v" + re.escape(ver) + r"(?!\d)", d)]
    if old: stop("這一版的資料夾已經存在，先看裡面有什麼再問使用者：" + "、".join(old))
    d = pathlib.Path(a.dest, f"貓咪造咖_v{ver}.0_{a.topic}"); d.mkdir()
    for p in pdfs:
        shutil.copyfile(p, d / p.name)
        if (d / p.name).read_bytes() != p.read_bytes(): stop("複製後內容不一樣：" + p.name)
        print("已放入：" + p.name)
    print("資料夾：" + str(d))


ap = argparse.ArgumentParser(); sub = ap.add_subparsers(dest="cmd", required=True)
p = sub.add_parser("fetch"); p.add_argument("--db", required=True); p.add_argument("--version", required=True); p.add_argument("--work", required=True)
p.add_argument("--config", default=os.path.join(HOME, "Desktop", "catcafe", ".notion", "notion_proxy.local.json"))
p = sub.add_parser("build"); p.add_argument("--work", required=True); p.add_argument("--split", action="append", default=[])
p = sub.add_parser("place"); p.add_argument("--work", required=True); p.add_argument("--dest", required=True); p.add_argument("--topic", required=True)
a = ap.parse_args(); {"fetch": fetch, "build": build, "place": place}[a.cmd](a)
