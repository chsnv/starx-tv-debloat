#!/usr/bin/env python3
"""data/*.csv -> ANALIZ.md-dəki statistik cədvəllər. Kitabxana lazım deyil."""
import csv
import statistics as st


def rows(name):
    return list(csv.DictReader(open(f"data/{name}.csv", encoding="utf-8")))


def pct(v, p):
    v = sorted(v)
    k = (len(v) - 1) * p
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)


def table(title, key, unit):
    print(f"\n{title}\n| | Əvvəl | Sonra |\n|---|---:|---:|")
    a, b = ([float(r[key]) for r in rows(f)] for f in ("film_evvel", "film_sonra"))
    for name, fn in (("Oxunuş sayı", len), ("Ən az", min), ("10-cu faizlik", lambda v: pct(v, .1)), ("Median", st.median),
                     ("Orta qiymət", st.mean), ("90-cı faizlik", lambda v: pct(v, .9)), ("Ən çox", max), ("Standart kənarlaşma", st.stdev)):
        u = "" if name == "Oxunuş sayı" else unit
        print(f"| {name} | {fn(a):.0f}{u} | {fn(b):.0f}{u} |")
    return a, b


ra, rb = table("Boş RAM", "bos_ram_mb", " MB")
ca, cb = table("Prosessor yükü", "cpu_faiz", "%")
print("\nRAM < 100 MB olan oxunuşlar:", f"{sum(x < 100 for x in ra)}/{len(ra)}", f"{sum(x < 100 for x in rb)}/{len(rb)}")
print("CPU >= 90% olan oxunuşlar:", f"{sum(x >= 90 for x in ca)}/{len(ca)}", f"{sum(x >= 90 for x in cb)}/{len(cb)}")

F = rows("fps_deqiqe")
for k in ("evvel", "sonra"):
    v = [float(r[k + "_fps"]) for r in F]
    print(f"\n{k}: FPS orta {st.mean(v):.1f}, min {min(v)}, max {max(v)}, std {st.stdev(v):.1f}; "
          f"1-5-ci dəq {st.mean(v[:5]):.1f}, 6-8-ci dəq {st.mean(v[5:]):.1f}; "
          f"24 FPS-in {100 * st.mean(v) / 24:.0f}%-i; donma {sum(int(r[k + '_donma']) for r in F)}")

print("\nDəqiqə üzrə RAM və CPU ortalaması, FPS ilə yanaşı")
for k in ("evvel", "sonra"):
    R = rows("film_" + k)
    ram_m, fps_m = [], []
    for m in range(8):
        q = [r for r in R if m * 60 <= float(r["saniye"]) < (m + 1) * 60]
        ram, cpu = st.mean(float(r["bos_ram_mb"]) for r in q), st.mean(float(r["cpu_faiz"]) for r in q)
        ram_m.append(ram); fps_m.append(float(F[m][k + "_fps"]))
        print(f"{k} | {m + 1} | {fps_m[-1]} | {ram:.0f} | {cpu:.0f}")

print("\nDüzəlişdən əvvəl disk gözləməsi (iowait), dəqiqə üzrə")
for m in range(8):
    q = [float(r["disk_gozleme_faiz"]) for r in rows("film_evvel") if m * 60 <= float(r["saniye"]) < (m + 1) * 60]
    print(m + 1, f"{st.mean(q):.0f}%")
