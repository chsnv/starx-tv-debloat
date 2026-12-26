#!/usr/bin/env python3
"""tv.sh measure çıxışını oxuyur: göstərilən FPS, donma, CPU, boş RAM."""
import statistics as st
import sys

frames, cpu, ram, swap, prev = set(), [], [], [], None
for line in open(sys.argv[1]):
    f = line.split()
    if not f:
        continue
    if f[0] == "cpu":
        now = [int(x) for x in f[1:9]]
        if prev:
            d = [b - a for a, b in zip(prev, now)]
            cpu.append(100 * (1 - (d[3] + d[4]) / (sum(d) or 1)))  # idle + iowait
        prev = now
    elif f[0] == "MemAvailable:":
        ram.append(int(f[1]) / 1024)
    elif f[0] == "SwapFree:":
        swap.append(int(f[1]) / 1024)
    elif f[0] == "F" and 0 < int(f[1]) < 9 * 10**18:
        frames.add(int(f[1]))


def show(name, v, unit):
    if v:
        print(f"{name:10} orta {st.median(v):.0f}{unit}  (min {min(v):.0f}, maks {max(v):.0f})")


t = sorted(frames)
# iki oxunuş arasında bufer dolub-boşala bilər: 1 saniyədən uzun ara "boşluq" sayılır, donma kimi yox
gaps = [(b - a) / 1e6 for a, b in zip(t, t[1:])]
ok = [g for g in gaps if g < 1000]
if ok:
    print(f"FPS        {1000 * len(ok) / sum(ok):.1f}  ({len(t)} kadr)")
    print(f"İlişmə     {sum(200 < g < 1000 for g in ok)} dəfə 0.2-1 s, {len(gaps) - len(ok)} dəfə 1 s-dən uzun ara")
else:
    print("Kadr görünmür: video tam ekranda oynayır? Paket adı düzdür?")
show("CPU", cpu, "%")
show("Boş RAM", ram, " MB")
show("Boş swap", swap, " MB")
