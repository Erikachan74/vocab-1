#!/usr/bin/env python3
"""Lembar latihan menulis huruf (urutan goresan) untuk hanzi dan kanji/kana. Tata letak orisinal.

Pakai:
  python3 tools/buat_lembar_tulis.py zh 爱 喂 -o out.pdf [--arti 爱="cinta; suka"]
  python3 tools/buat_lembar_tulis.py ja 円 買 あ -o out.pdf

Data (diunduh dari paket/GitHub yang dapat dijangkau sesi cloud, simpan di cache):
  Mandarin: npm paket hanzi-writer-data (goresan + median) dan makemeahanzi dictionary.txt (radikal, pinyin, struktur).
            Sumber: Make Me a Hanzi, Arphic Public License.
  Jepang:   KanjiVG (raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/<kode5hex>.svg), CC BY-SA 3.0.
Satu halaman A4 per huruf: header (radikal, jumlah goresan, bacaan, struktur, arti), baris urutan goresan
(goresan baru merah), baris panah arah, baris goresan tunggal, baris susunan bertahap, baris huruf pudar, baris kosong.
Nama goresan Mandarin dari cnchar (npm, MIT), dicocokkan dengan 248 hanzi HSK 1: jumlah goresan sama semua; bila cnchar memberi dua pilihan (横撇|横钩) dipilih lewat bentuk garis. Cadangan: tebakan dari bentuk garis (cocok ~84%).
Render: Chrome headless (playwright).
"""
import argparse, json, math, os, re, subprocess, sys, tempfile, urllib.request

CACHE = os.environ.get("LEMBAR_CACHE", "/tmp/lembar_cache")
os.makedirs(CACHE, exist_ok=True)

# ---------- data Mandarin ----------
def _fetch(url, dest):
    if not os.path.exists(dest):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(dest, "wb") as f:
            f.write(r.read())
    return dest

def zh_data(ch):
    d = os.path.join(CACHE, "hzw")
    pkg = os.path.join(d, "node_modules", "hanzi-writer-data")
    if not os.path.isdir(pkg):
        os.makedirs(d, exist_ok=True)
        subprocess.run(["npm", "install", "hanzi-writer-data@2.0.1"], cwd=d, check=True, capture_output=True)
    return json.load(open(os.path.join(pkg, ch + ".json"), encoding="utf-8"))

_dict = {}
def zh_dict(ch):
    if not _dict:
        p = _fetch("https://raw.githubusercontent.com/skishore/makemeahanzi/master/dictionary.txt", os.path.join(CACHE, "mmh.txt"))
        for ln in open(p, encoding="utf-8"):
            j = json.loads(ln)
            _dict[j["character"]] = j
    return _dict[ch]

STRUK = {"⿰": "左右", "⿱": "上下", "⿲": "左中右", "⿳": "上中下", "⿴": "全包围", "⿵": "上三包围", "⿶": "下三包围",
         "⿷": "左三包围", "⿸": "左上包围", "⿹": "右上包围", "⿺": "左下包围", "⿻": "镶嵌"}

def struktur(dec):
    if not dec or dec[0] not in STRUK:
        return "独体"
    if len(dec) > 1 and dec[0] == dec[1] == "⿱":
        return "上中下"
    if len(dec) > 1 and dec[0] == dec[1] == "⿰":
        return "左中右"
    return STRUK[dec[0]]

# ---------- nama goresan (perkiraan dari garis tengah; koordinat y ke atas) ----------
def _rdp(pts, eps):
    if len(pts) < 3:
        return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    n = math.hypot(dx, dy) or 1
    best, bi = 0, 0
    for i in range(1, len(pts) - 1):
        d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / n
        if d > best:
            best, bi = d, i
    if best > eps:
        return _rdp(pts[:bi + 1], eps)[:-1] + _rdp(pts[bi:], eps)
    return [pts[0], pts[-1]]

def _cat(a):
    if -22 <= a <= 25: return "H"
    if 25 < a <= 78: return "T"
    if 78 < a <= 105: return "U"
    if 105 < a <= 160: return "K"
    if -118 <= a <= -68: return "S"
    if a > 160 or a < -118: return "P"
    return "N"

NAMA = {"H": "横", "S": "竖", "P": "撇", "N": "捺", "T": "提", "HS": "横折", "HSg": "横折钩", "HP": "横撇",
        "Hg": "横钩", "Sg": "竖钩", "SH": "竖折", "ST": "竖提", "PH": "撇折", "PT": "撇折", "Ng": "斜钩",
        "SHg": "竖弯钩", "HSH": "横折折", "HSHg": "横折折钩", "HSHS": "横折折折", "HPN": "横撇弯钩",
        "PN": "撇点", "HPg": "横撇钩", "SHS": "竖折折", "SHSg": "竖折折钩", "HSP": "横折撇", "SP": "竖撇",
        "HST": "横折提", "SHT": "竖折提", "HPH": "横撇折", "HSHSg": "横折折折钩", "STg": "竖提钩"}

def nama_goresan(med):
    pts = _rdp([tuple(p) for p in med], 28)
    raw = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        if L >= 1:
            raw.append((math.degrees(math.atan2(y2 - y1, x2 - x1)), L))
    total = sum(L for _, L in raw) or 1
    # buang serpihan pendek (awal goresan atau sudut lengkung)
    keep = [r for r in raw if r[1] >= 90] or [max(raw, key=lambda r: r[1])]
    merged = []
    for ang, L in keep:
        c = _cat(ang)
        if merged and merged[-1][0] == c:
            merged[-1][1] += L
        else:
            merged.append([c, L, ang])
    domang = max(keep, key=lambda r: r[1])[0]
    tot2 = sum(m[1] for m in merged)
    if len(merged) == 1 and tot2 < 260 and merged[0][0] in "NSP" and not (merged[0][0] == "P" and domang < -125):
        if merged[0][0] == "N" or (merged[0][0] == "P" and -125 <= domang < -98) or (merged[0][0] == "S"):
            return "点"
    # goresan sering diawali serpihan miring pendek: "N" di depan S atau P dianggap bagian S/P
    if len(merged) > 1 and merged[0][0] == "N" and merged[1][0] in "SP" and merged[0][1] < merged[1][1]:
        merged = merged[1:]
    # lengkung S yang disusul P lebih panjang = satu goresan P (撇 melengkung)
    merged = [m for i, m in enumerate(merged) if not (m[0] == "S" and i + 1 < len(merged) and merged[i + 1][0] == "P" and m[1] < merged[i + 1][1])]
    key = ""
    hook = False
    for i, (c, L, _) in enumerate(merged):
        if i == len(merged) - 1 and i > 0 and merged[i - 1][0] != c:
            lim = 0.35 if c in "KU" else 0.22
            if L < lim * tot2 and c in "KUP":
                hook = True
                continue
        key += c
    if key.endswith("NH") and len(key) == 2:
        key = "N"
    if hook:
        key += "g"
    if key in NAMA:
        return NAMA[key]
    return "".join(NAMA.get(c, "") for c in key.replace("g", "")) + ("钩" if hook else "")

# ---------- huruf sebagai kumpulan goresan ----------
class Huruf:
    """strokes: list of dict(d=path, med=[...] atau None); kind zh atau ja"""
    def __init__(self, kind, strokes, vb):
        self.kind, self.strokes, self.vb = kind, strokes, vb

_cn = {}
def cn_nama(ch):
    """Nama goresan dari paket npm cnchar + cnchar-order (MIT); None bila tidak tersedia."""
    if ch not in _cn:
        d = os.path.join(CACHE, "cn")
        try:
            if not os.path.isdir(os.path.join(d, "node_modules", "cnchar-order")):
                os.makedirs(d, exist_ok=True)
                subprocess.run(["npm", "install", "cnchar@3.2.6", "cnchar-order@3.2.6"], cwd=d, check=True, capture_output=True)
            js = ("const c=require('cnchar');c.use(require('cnchar-order'));"
                  "process.stdout.write(JSON.stringify(process.argv[1].split('').map(x=>x.stroke('order','name')[0])))")
            r = subprocess.run(["node", "-e", js, ch], cwd=d, check=True, capture_output=True, text=True)
            _cn[ch] = json.loads(r.stdout)[0]
        except Exception:
            _cn[ch] = None
    return _cn[ch]

def muat_zh(ch):
    d = zh_data(ch)
    st = [{"d": p, "med": m} for p, m in zip(d["strokes"], d["medians"])]
    h = Huruf("zh", st, 1024)
    h.names = None
    cn = cn_nama(ch)
    if cn and len(cn) == len(st):
        h.names = []
        for i, n in enumerate(cn):
            opts = re.sub(r"\d+$", "", n).split("|")
            mine = nama_goresan(st[i]["med"])
            h.names.append(mine if (len(opts) > 1 and mine in opts) else opts[0])
    return h

def muat_ja(ch):
    code = "%05x" % ord(ch)
    p = _fetch("https://raw.githubusercontent.com/KanjiVG/kanjivg/master/kanji/%s.svg" % code, os.path.join(CACHE, code + ".svg"))
    svg = open(p, encoding="utf-8").read()
    ds = re.findall(r'<path id="kvg:%s-s\d+"[^>]*? d="([^"]+)"' % code, svg)
    if not ds:
        ds = re.findall(r'<path[^>]*? d="([^"]+)"', svg)
    return Huruf("ja", [{"d": d, "med": None} for d in ds], 109)

# ---------- SVG ----------
def glyph_stroke(h, i, color, extra=""):
    s = h.strokes[i]
    if h.kind == "zh":
        return '<path d="%s" fill="%s" %s/>' % (s["d"], color, extra)
    return '<path d="%s" fill="none" stroke="%s" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" %s/>' % (s["d"], color, extra)

def glyph_arrow(h, i, color):
    s = h.strokes[i]
    if h.kind == "zh":
        pts = " ".join("%d,%d" % tuple(p) for p in s["med"])
        return ('<polyline points="%s" fill="none" stroke="%s" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" '
                'marker-start="url(#mk-s)" marker-end="url(#mk-a)"/>' % (pts, color))
    return ('<path d="%s" fill="none" stroke="%s" stroke-width="1.1" stroke-linecap="round" '
            'marker-start="url(#mk-s)" marker-end="url(#mk-a)"/>' % (s["d"], color))

def cell(h, inner, label=None):
    V = h.vb
    c = V / 2
    guide = ('<line x1="0" y1="%s" x2="%s" y2="%s" class="g"/><line x1="%s" y1="0" x2="%s" y2="%s" class="g"/>' % (c, V, c, c, c, V))
    if h.kind == "zh":
        body = '<g transform="scale(1,-1) translate(0,-900)">%s</g>' % inner
        sw = 8
    else:
        body = inner
        sw = 0.8
    svg = ('<svg viewBox="0 0 %d %d" class="c" style="--sw:%s">%s%s</svg>' % (V, V, sw, guide, body))
    return '<div class="cl">%s%s</div>' % (svg, ('<div class="lb">%s</div>' % label) if label is not None else "")

GHOST, LIGHT, INK, RED, MID = "#e3e3e3", "#c9c9c9", "#111", "#e0281e", "#9a9a9a"

BLANK = None
def baris_cells(cells, n=10, label=None):
    pad = [BLANK(label)] * (n - len(cells))
    return '<div class="row">%s</div>' % "".join(cells + pad)

def nama_label(h, i):
    if h.kind == "zh":
        return h.names[i] if getattr(h, "names", None) else nama_goresan(h.strokes[i]["med"])
    return str(i + 1)

def halaman(h, meta):
    global BLANK
    BLANK = lambda lab: cell(h, "", lab)
    n = len(h.strokes)
    rows = []
    for a in range(0, n, 10):
        idx = list(range(a, min(a + 10, n)))
        # A: urutan goresan
        cs = []
        for k in idx:
            inner = "".join(glyph_stroke(h, j, INK if j < k else (RED if j == k else GHOST)) for j in range(n))
            cs.append(cell(h, inner, nama_label(h, k)))
        rows.append(baris_cells(cs, label=""))
        # B: panah arah
        cs = []
        for k in idx:
            inner = "".join(glyph_stroke(h, j, GHOST) for j in range(n)) + glyph_stroke(h, k, MID) + glyph_arrow(h, k, INK)
            cs.append(cell(h, inner, str(k + 1)))
        rows.append(baris_cells(cs, label=""))
        # C: goresan tunggal (tebalkan)
        cs = [cell(h, glyph_stroke(h, k, LIGHT)) for k in idx]
        rows.append(baris_cells(cs))
        # D: susunan bertahap
        cs = [cell(h, "".join(glyph_stroke(h, j, LIGHT) for j in range(k + 1))) for k in idx]
        rows.append(baris_cells(cs))
    full = "".join(glyph_stroke(h, j, LIGHT) for j in range(n))
    rows.append(baris_cells([cell(h, full) for _ in range(10)]))
    chunks = (n + 9) // 10
    kosong = max(1, int((238 - chunks * (49 + 40.4) - 20.2) // 20.2))
    for _ in range(min(kosong, 6)):
        rows.append(baris_cells([cell(h, "") for _ in range(10)]))
    info = "".join('<span><b>%s</b> %s</span>' % (k, v) for k, v in meta["info"])
    extra = "".join("<div class='ex'>%s</div>" % x for x in meta.get("extra", []))
    big = "".join(glyph_stroke(h, j, INK) for j in range(n))
    bigsvg = '<svg viewBox="0 0 %d %d" class="big">%s</svg>' % (h.vb, h.vb, ('<g transform="scale(1,-1) translate(0,-900)">%s</g>' % big) if h.kind == "zh" else big)
    return ('<section class="pg"><div class="hd">%s<div class="tt"><div class="ti">%s</div><div class="info">%s</div>%s</div></div>%s'
            '<div class="ft">%s</div></section>' % (bigsvg, meta["judul"], info, extra, "".join(rows), meta["footer"]))

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:'Noto Sans CJK SC','Noto Sans CJK JP','Noto Sans','DejaVu Sans',sans-serif;color:#111}
.pg{width:210mm;height:297mm;padding:11mm 12mm 8mm;page-break-after:always;position:relative;overflow:hidden}
.hd{display:flex;align-items:center;gap:6mm;margin-bottom:3mm}
.big{width:26mm;height:26mm;flex:none;border:0.4mm solid #2e9b4a}
.tt{flex:1}.ti{font-size:5mm;font-weight:700}
.info{display:flex;flex-wrap:wrap;gap:1mm 6mm;font-size:3.7mm;margin-top:1.5mm}
.info b{color:#555;font-weight:500}.info span{color:#d02a1f}
.info span b{margin-right:1.2mm}
.ex{font-size:3.3mm;color:#333;margin-top:1mm}
.row{display:flex;margin-bottom:1.6mm;border:0.35mm solid #2e9b4a;border-right:0}
.cl{width:18.6mm;border-right:0.35mm solid #2e9b4a}
.c{display:block;width:18.6mm;height:18.6mm}
.g{stroke:#9cc9a8;stroke-width:calc(var(--sw)*0.5);stroke-dasharray:calc(var(--sw)*3) calc(var(--sw)*2)}
.lb{height:4.3mm;font-size:3.1mm;text-align:center;line-height:4.3mm;border-top:0.2mm solid #2e9b4a;color:#222}
.cl:empty{height:18.6mm}
.ft{position:absolute;left:12mm;right:12mm;bottom:6mm;font-size:2.6mm;color:#666;border-top:0.2mm solid #ccc;padding-top:1.2mm}
"""

DEFS = ('<svg width="0" height="0" style="position:absolute"><defs>'
        '<marker id="mk-a" orient="auto" markerUnits="strokeWidth" markerWidth="5" markerHeight="5" refX="3.5" refY="2.5"><path d="M0,0 L5,2.5 L0,5 z" fill="#111"/></marker>'
        '<marker id="mk-s" orient="auto" markerUnits="strokeWidth" markerWidth="4" markerHeight="4" refX="2" refY="2"><circle cx="2" cy="2" r="1.4" fill="#111"/></marker>'
        '</defs></svg>')

ZH_FOOTER = "Data goresan: Make Me a Hanzi (Arphic Public License). Nama goresan: cnchar (MIT); bila tidak tersedia, perkiraan dari bentuk garis. Tata letak: lembar latihan buatan sendiri."
JA_FOOTER = "Data goresan: KanjiVG, © Ulrich Apel dkk., CC BY-SA 3.0 (kanjivg.tagaini.net). Tata letak: lembar latihan buatan sendiri."

# metadata Jepang kecil untuk contoh; pipeline harian mengisi dari kelas Vocab (arti) dan Kanjidic (bacaan, CC BY-SA 4.0)
JA_META = {
    "円": {"kategori": "kanji", "bushu": "冂", "baca": "On: en  /  Kun: maru(i)", "arti": "yen; bulat", "contoh": "千円 sen-en = seribu yen"},
    "買": {"kategori": "kanji", "bushu": "貝", "baca": "On: bai  /  Kun: ka(u)", "arti": "membeli", "contoh": "買います kaimasu = membeli"},
    "あ": {"kategori": "hiragana", "bushu": "—", "baca": "a", "arti": "huruf hiragana", "contoh": "あめ ame = hujan"},
}
ZH_ARTI = {"爱": ("cinta; suka", "爱好 àihào = hobi"), "喂": ("halo (telepon); memberi makan", "喂，你好！ Wèi, nǐ hǎo! = Halo!")}

def meta_zh(ch, h, arti_cli, ov=None):
    ov = ov or {}
    d = zh_dict(ch)
    py = ov.get("pinyin") or ", ".join(d.get("pinyin", []))
    arti, contoh = ZH_ARTI.get(ch, (d.get("definition", ""), ""))
    arti = ov.get("arti") or arti_cli.get(ch, arti)
    contoh = ov.get("contoh", contoh)
    extra = ["Arti: %s" % arti]
    if contoh:
        extra.append("Contoh: %s" % contoh)
    return {"judul": ch, "footer": ZH_FOOTER, "extra": extra,
            "info": [("部首:", d.get("radical", "")), ("笔画:", str(len(h.strokes))), ("拼音:", py), ("结构:", struktur(d.get("decomposition", "")))]}

def ja_bushu(ch):
    code = "%05x" % ord(ch)
    try:
        svg = open(os.path.join(CACHE, code + ".svg"), encoding="utf-8").read()
        m = re.search(r'kvg:element="([^"]+)"[^>]*kvg:radical="general"', svg) or re.search(r'kvg:radical="general"[^>]*kvg:element="([^"]+)"', svg)
        return m.group(1) if m else "—"
    except Exception:
        return "—"

def meta_ja(ch, h, ov=None):
    m = dict(JA_META.get(ch, {"kategori": "kanji", "bushu": "", "baca": "", "arti": "", "contoh": ""}))
    m.update(ov or {})
    if not m.get("bushu"):
        m["bushu"] = ja_bushu(ch)
    return {"judul": ch, "footer": JA_FOOTER,
            "extra": [x for x in ["Arti: %s" % m["arti"] if m["arti"] else "", "Contoh: %s" % m["contoh"] if m["contoh"] else ""] if x],
            "info": [("種類:", m["kategori"]), ("部首:", m["bushu"]), ("画数:", str(len(h.strokes))), ("読み:", m["baca"])]}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bahasa", choices=["zh", "ja"])
    ap.add_argument("huruf", nargs="+")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--arti", action="append", default=[], help='huruf="arti"')
    ap.add_argument("--meta", help="JSON {huruf: {arti, contoh, pinyin (zh), baca/kategori/bushu (ja)}} dari kelas Vocab hari itu")
    a = ap.parse_args()
    arti_cli = dict(x.split("=", 1) for x in a.arti)
    metaov = json.load(open(a.meta, encoding="utf-8")) if a.meta else {}
    pages = []
    for ch in a.huruf:
        if a.bahasa == "zh":
            h = muat_zh(ch)
            pages.append(halaman(h, meta_zh(ch, h, arti_cli, metaov.get(ch))))
        else:
            h = muat_ja(ch)
            pages.append(halaman(h, meta_ja(ch, h, metaov.get(ch))))
    html = '<!doctype html><html><head><meta charset="utf-8"><style>%s</style></head><body>%s%s</body></html>' % (CSS, DEFS, "".join(pages))
    hp = os.path.join(tempfile.mkdtemp(), "lembar.html")
    open(hp, "w", encoding="utf-8").write(html)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto("file://" + os.path.abspath(hp))
        pg.pdf(path=a.out, format="A4", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        b.close()
    print("ok", a.out)

if __name__ == "__main__":
    main()
