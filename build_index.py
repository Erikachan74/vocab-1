#!/usr/bin/env python3
"""Bangun index.html (daftar isi) dari struktur: <jenis>/<YYYY-MM>/<jenis>_<hari>_<tanggal>_<bulan>_<tahun>.html"""
import os, re, html
BULAN = ["","Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
root = os.path.dirname(os.path.abspath(__file__))
data = {}
for jenis in sorted(os.listdir(root)):
    jp = os.path.join(root, jenis)
    if not os.path.isdir(jp) or jenis.startswith("."):
        continue
    for bln in sorted(os.listdir(jp), reverse=True):
        if not re.fullmatch(r"\d{4}-\d{2}", bln):
            continue
        files = sorted(f for f in os.listdir(os.path.join(jp, bln)) if f.endswith(".html"))
        if files:
            data.setdefault(jenis, {})[bln] = files

def label(f):
    m = re.fullmatch(r"(.+)_([a-z']+)_(\d+)_(\d{2})_(\d{4})\.html", f)
    return f"{m.group(2).capitalize()}, {int(m.group(3))}" if m else f

out = []
for jenis, bulans in data.items():
    out.append(f"<h2>{html.escape(jenis)}</h2>")
    for bln, files in bulans.items():
        y, m = bln.split("-")
        out.append(f"<h3>{BULAN[int(m)]} {y}</h3><ul>")
        for f in sorted(files, key=lambda x: int(re.search(r'_(\d+)_\d{2}_\d{4}\.html$', x).group(1)) if re.search(r'_(\d+)_\d{2}_\d{4}\.html$', x) else 0, reverse=True):
            pdf = f[:-5] + ".pdf"
            pl = f' · <a href="{jenis}/{bln}/{pdf}">PDF</a>' if os.path.exists(os.path.join(jp_ := os.path.join(root, jenis, bln), pdf)) else ""
            tul = f[:-5] + "_tulis.pdf"
            if os.path.exists(os.path.join(root, jenis, bln, tul)):
                pl += f' · <a href="{jenis}/{bln}/{tul}">Lembar tulis</a>'
            out.append(f'<li><a href="{jenis}/{bln}/{f}">{html.escape(label(f))}</a>{pl}</li>')
        out.append("</ul>")

page = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kelas Reza</title>
<style>body{{font:16px/1.6 system-ui,sans-serif;max-width:640px;margin:0 auto;padding:24px;background:#E8F0FC;color:#1C3275}}
h1{{margin:0 0 4px}}h2{{margin:28px 0 0;border-bottom:2px solid #F5A623}}h3{{margin:16px 0 4px;font-size:15px}}
a{{color:#1C3275;font-weight:600}}li{{margin:4px 0}}</style></head><body>
<h1>Kelas Reza</h1><p>Daftar latihan, dikelompokkan per jenis dan per bulan.</p>
{chr(10).join(out)}
</body></html>"""
open(os.path.join(root, "index.html"), "w", encoding="utf-8").write(page)
print("index.html dibuat:", {j: {b: len(f) for b, f in v.items()} for j, v in data.items()})
