#!/usr/bin/env python3
"""data/*.csv -> img/chart-*.svg (açıq və tünd). Kitabxana lazım deyil."""
import csv
import html

THEMES = {
    "light": dict(bg="#ffffff", ink="#191919", mute="#666666", grid="#e4e4e4", a="#257de0", b="#f47230"),
    "dark": dict(bg="#191919", ink="#efefef", mute="#9c9c9c", grid="#333333", a="#338ced", b="#e76624"),
    "css": dict(bg="var(--surface)", ink="var(--ink)", mute="var(--mute)", grid="var(--grid)", a="var(--s1)", b="var(--s2)"),
}
FONT = "system-ui, 'Segoe UI', Roboto, sans-serif"
W = 760


def rows(name):
    return list(csv.DictReader(open(f"data/{name}.csv", encoding="utf-8")))


def text(x, y, s, fill, size=13, anchor="start", weight=400):
    return (f'<text x="{x:.1f}" y="{y:.1f}" fill="{fill}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}">{html.escape(s)}</text>')


def frame(h, title, sub, body, c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{html.escape(title)}" font-family="{html.escape(FONT)}">'
            f'<rect width="{W}" height="{h}" fill="{c["bg"]}"/>'
            + text(20, 28, title, c["ink"], 16, weight=600) + text(20, 48, sub, c["mute"], 13) + body + "</svg>")


def lines(title, sub, series, unit, xmax, xticks, xfmt, xname, ymax, yticks, c, ref=None):
    h, L, R, T, B = 370, 58, 134, 92, 46
    X = lambda v: L + (W - L - R) * v / xmax
    Y = lambda v: h - B - (h - T - B) * v / ymax
    o = []
    x0 = 20
    for name, col, _ in series:                       # legend
        o.append(f'<line x1="{x0}" y1="68" x2="{x0+18}" y2="68" stroke="{c[col]}" stroke-width="2"/>')
        o.append(text(x0 + 24, 72, name, c["ink"]))
        x0 += 44 + 7.4 * len(name)
    for v in yticks:
        o.append(f'<line x1="{L}" y1="{Y(v):.1f}" x2="{W-R}" y2="{Y(v):.1f}" stroke="{c["grid"]}"/>')
        o.append(text(L - 8, Y(v) + 4, f"{v}", c["mute"], 12, "end"))
    for v in xticks:
        o.append(text(X(v), h - B + 20, xfmt(v), c["mute"], 12, "middle"))
    o.append(text((L + W - R) / 2, h - 8, xname, c["mute"], 12, "middle"))
    if ref:
        o.append(f'<line x1="{L}" y1="{Y(ref[0]):.1f}" x2="{W-R}" y2="{Y(ref[0]):.1f}" stroke="{c["mute"]}" '
                 f'stroke-width="1.5" stroke-dasharray="6 4"/>' + text(L + 4, Y(ref[0]) - 7, ref[1], c["mute"], 12))
    for name, col, pts in series:
        d = "M" + " L".join(f"{X(x):.1f} {Y(y):.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="{c[col]}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
        x, y = pts[-1]
        o.append(f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="5" fill="{c[col]}" stroke="{c["bg"]}" stroke-width="2"/>')
        o.append(text(X(x) + 10, Y(y) + 4, f"{name.split()[-1].capitalize()} {y:g}{unit}", c["ink"], 13, weight=600))
    if c is THEMES["css"]:                            # üzərinə gələndə dəyər göstərən zolaqlar
        n = len(series[0][2])
        for i in range(n):
            x = sum(X(s[2][i][0]) for s in series) / len(series)
            w = (W - L - R) / n
            tip = xfmt(series[0][2][i][0]) + " " + xname.split(",")[0].lower() + "|" + "|".join(
                f"{s[0]}: {s[2][i][1]:g}{unit}" for s in series)
            o.append(f'<rect class="hit" x="{x-w/2:.1f}" y="{T}" width="{w:.1f}" height="{h-T-B}" fill="transparent" '
                     f'data-x="{x:.1f}" data-y0="{T}" data-y1="{h-B}" data-tip="{html.escape(tip)}"/>')
    return frame(h, title, sub, "".join(o), c)


def bars(title, sub, data, unit, vmax, c, label_w):
    bh, gap, T = 22, 20, 72
    h = T + len(data) * (bh + gap) + 6
    o = [f'<line x1="{label_w}" y1="{T-8}" x2="{label_w}" y2="{h-14}" stroke="{c["grid"]}"/>']
    for i, (name, v, note) in enumerate(data):
        y = T + i * (bh + gap)
        w = (W - label_w - 90) * v / vmax
        o.append(text(label_w - 12, y + bh / 2 + 5, name, c["ink"], 13, "end"))
        o.append(f'<path class="hit" data-tip="{html.escape(name + "|" + note)}" fill="{c["a"]}" d="M{label_w} {y} H{label_w+w-4:.1f} '
                 f'q4 0 4 4 V{y+bh-4} q0 4 -4 4 H{label_w} Z"/>')
        o.append(text(label_w + w + 8, y + bh / 2 + 5, f"{v:g}{unit}", c["ink"], 13, weight=600))
    return frame(h, title, sub, "".join(o), c)


def charts(c):
    f = rows("fps_deqiqe")
    e, s = rows("film_evvel"), rows("film_sonra")
    mm = lambda v: f"{int(v)//60}:{int(v)%60:02d}"
    pick = lambda R, k: [(float(r["saniye"]), float(r[k])) for r in R]
    one = lambda v: f"{int(v)}"
    n1, n2 = "Düzəlişdən əvvəl", "Düzəlişdən sonra"
    t = [60, 120, 180, 240, 300, 360, 420, 480]
    fm = rows("formatlar")
    return {
        "fps": lines("Brave, Full HD film: ekranda görünən FPS", "Sınağın hər dəqiqəsinin ortalaması, 8 dəqiqə",
                     [(n1, "a", [(float(r["deqiqe"]), float(r["evvel_fps"])) for r in f]),
                      (n2, "b", [(float(r["deqiqe"]), float(r["sonra_fps"])) for r in f])],
                     " FPS", 8, range(1, 9), one, "dəqiqə, sınağın əvvəlindən", 30, [0, 10, 20, 30], c, (24, "Filmin öz sürəti: 24 FPS")),
        "ram": lines("Film gedərkən boş RAM", "TV-nin cəmi 803 MB yaddaşı var",
                     [(n1, "a", pick(e, "bos_ram_mb")), (n2, "b", pick(s, "bos_ram_mb"))],
                     " MB", 480, t, mm, "dəqiqə, sınağın əvvəlindən", 300, [0, 100, 200, 300], c),
        "cpu": lines("Film gedərkən prosessor yükü", "4 nüvənin ümumi yükü, disk gözləməsi sayılmır",
                     [(n1, "a", pick(e, "cpu_faiz")), (n2, "b", pick(s, "cpu_faiz"))],
                     "%", 480, t, mm, "dəqiqə, sınağın əvvəlindən", 100, [0, 25, 50, 75, 100], c),
        "formats": bars("Hansı video axıcı gedir?", "Videodakı kadrların neçə faizi ekrana çıxır (çox yaxşıdır)",
                        [(r["yoxlama"].replace(" (hədd ilə)", "").replace(" (SmartTube)", ""),
                          round(100 - float(r["itki_faiz"]), 0),
                          f'{float(r["gorunen_fps"]):.0f} / {r["menbe_fps"]} FPS, CPU {r["cpu_orta_faiz"]}%') for r in fm],
                        "%", 100, c, 230),
        "idle": bars("Boşda qalan RAM", "TV menyusunda, video getməyəndə",
                     [(r["merhele"], float(r["bos_ram_mb"]), f'{r["bos_ram_mb"]} MB boş') for r in rows("bosda_ram")], " MB", 400, c, 230),
    }


if __name__ == "__main__":
    for theme in ("light", "dark"):
        for name, svg in charts(THEMES[theme]).items():
            open(f"img/chart-{name}-{theme}.svg", "w", encoding="utf-8").write(svg)
