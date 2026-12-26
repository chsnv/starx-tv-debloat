# Analiz: film niyə donurdu və nə dəyişdi

[← README](README.md)

**Qısa cavab:** problem internet və ya prosessor deyildi, RAM idi. Brave video buferini böyütdükcə boş RAM 4-cü dəqiqədə 100 MB-dan aşağı düşdü, FPS isə 6-cı dəqiqədə çökdü. Bufer 30 MB ilə məhdudlaşdırılandan sonra eyni film 8 dəqiqə boyu 22–24 FPS ilə getdi.

| Göstərici | Əvvəl | Sonra | Fərq |
|---|---:|---:|---:|
| Orta FPS (film 24 FPS) | 16.5 | 23.3 | +41% |
| Filmin sürətinə nisbət | 69% | 97% | +28 bənd |
| 6–8-ci dəqiqələrdə orta FPS | 7.6 | 23.7 | 3.1 dəfə |
| 0.2 saniyədən uzun donma | 18 | 1 | −94% |
| Boş RAM, median | 79 MB | 189 MB | 2.4 dəfə |
| Prosessor yükü, median | 90% | 71% | −19 bənd |

"Əvvəl" zavod halı deyil. Hər iki sınaq reklam təmizliyindən sonra aparılıb, dəyişən tək şey [Brave-in yaddaş həddidir](brave/chrome-command-line). Zavod halı [README-də](README.md#televizor-və-zavod-halı) ayrıca verilib.

## 1. FPS

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-fps-dark.svg"><img src="img/chart-fps-light.svg" alt="FPS dəqiqə üzrə, əvvəl və sonra"></picture>

| | Əvvəl | Sonra |
|---|---:|---:|
| Orta | 16.5 | 23.3 |
| Ən az (bir dəqiqənin ortalaması) | 2.1 | 22.1 |
| Ən çox | 23.2 | 23.8 |
| Standart kənarlaşma | 8.1 | 0.6 |

Orta qiymətdən də vacib olan sabitlikdir: dəqiqələr arasında dalğalanma 8.1-dən 0.6-ya düşüb.

## 2. Səbəb: əvvəl RAM bitir, sonra FPS çökür

Düzəlişdən əvvəlki sınaq, dəqiqə üzrə ortalama:

| Dəqiqə | Boş RAM | Prosessor | Disk gözləməsi | FPS | İtən kadr | Donma |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 143 MB | 82% | 0% | 22.4 | 5.0% | 0 |
| 2 | 150 MB | 81% | 0% | 23.2 | 2.8% | 1 |
| 3 | 113 MB | 94% | 0% | 21.8 | 8.8% | 1 |
| **4** | **82 MB** | **96%** | 0% | 20.9 | 14.0% | 0 |
| 5 | 63 MB | 97% | 0% | 20.9 | 12.8% | 0 |
| **6** | 61 MB | 89% | **7%** | **13.7** | 19.4% | 3 |
| 7 | 66 MB | 82% | 14% | 6.9 | 31.6% | 8 |
| 8 | 58 MB | 78% | 18% | 2.1 | 57.5% | 5 |

```mermaid
flowchart LR
  A[Video buferi böyüyür] --> B[4-cü dəqiqə:<br>boş RAM 100 MB-dan az]
  B --> C[Prosessor 96–97%:<br>sistem yaddaş boşaldır]
  C --> D[6-cı dəqiqə:<br>disk gözləməsi başlayır]
  D --> E[FPS 21-dən 2-yə düşür]
```

6-cı dəqiqədən sonra prosessor yükü **azalır**, amma film daha pis gedir. Yəni TV hesablama ilə yox, yaddaş gözləməklə məşğul idi. Buna görə daha güclü prosessor yox, daha kiçik bufer kömək etdi.

Düzəlişdən sonra, eyni cədvəl:

| Dəqiqə | Boş RAM | Prosessor | FPS | İtən kadr | Donma |
|---:|---:|---:|---:|---:|---:|
| 1 | 189 MB | 89% | 22.1 | 5.0% | 0 |
| 2 | 158 MB | 88% | 22.6 | 5.6% | 1 |
| 3 | 204 MB | 60% | 23.5 | 2.0% | 0 |
| 4 | 183 MB | 75% | 23.7 | 1.2% | 0 |
| 5 | 197 MB | 65% | 23.1 | 3.5% | 0 |
| 6 | 190 MB | 75% | 23.7 | 1.2% | 0 |
| 7 | 203 MB | 67% | 23.8 | 0.7% | 0 |
| 8 | 198 MB | 57% | 23.7 | 0.8% | 0 |

## 3. RAM

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-ram-dark.svg"><img src="img/chart-ram-light.svg" alt="Film gedərkən boş RAM"></picture>

| Boş RAM, 23 oxunuş | Əvvəl | Sonra |
|---|---:|---:|
| Ən az | 44 MB | 117 MB |
| 10-cu faizlik | 57 MB | 142 MB |
| Median | 79 MB | 189 MB |
| Orta qiymət | 97 MB | 190 MB |
| 90-cı faizlik | 153 MB | 237 MB |
| Ən çox | 162 MB | 238 MB |
| 100 MB-dan az olan oxunuşlar | 13 / 23 | **0 / 23** |

## 4. Prosessor

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-cpu-dark.svg"><img src="img/chart-cpu-light.svg" alt="Film gedərkən prosessor yükü"></picture>

| Yük, 23 oxunuş | Əvvəl | Sonra |
|---|---:|---:|
| Ən az | 63% | 44% |
| Median | 90% | 71% |
| Orta qiymət | 87% | 73% |
| 90-cı faizlik | 97% | 97% |
| 90%-dən yuxarı olan oxunuşlar | 12 / 23 | **4 / 23** |

Düzəlişdən sonra ən yüklü oxunuşlar ilk 2 dəqiqədədir, bufer dolanda.

## 5. TV-nin həddi: 60 FPS

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-formats-dark.svg"><img src="img/chart-formats-light.svg" alt="Kadrların neçə faizi ekrana çıxır"></picture>

| Video | Mənbə FPS | Görünən FPS | İtən kadr | CPU, median | Boş RAM, median | Müddət |
|---|---:|---:|---:|---:|---:|---:|
| YouTube (SmartTube) 1080p | 25 | 24.98 | 0.23% | 50% | 242 MB | 12.9 dəq |
| Brave 1080p | 24 | 23.5 | 2.1% | 71% | 189 MB | 7.5 dəq |
| Brave 720p | 60 | 30.5 | 49.2% | 86% | 221 MB | 0.7 dəq |
| YouTube (SmartTube) 1080p | 60 | 28.99 | 51.7% | 77% | 208 MB | 0.6 dəq |
| Brave 1080p | 60 | 20.3 | 59.2% | 95% | 170 MB | 1.4 dəq |

60 FPS-də RAM çatır (170–221 MB boş), amma kadrların təxminən yarısı itir. Bu, bufer həddi ilə düzəlmir, cihazın öz həddidir. YouTube-un 12.9 dəqiqəlik sınağında isə 19 523 kadrdan cəmi 45-i itib.

## 6. Ölçmə üsulu

| Göstərici | Mənbə |
|---|---|
| FPS, itən kadr, donma (Brave) | videonu göstərən səhifənin öz kadr sayğacı |
| FPS (YouTube) | `dumpsys SurfaceFlinger --latency`, hər kadrın vaxtı |
| Prosessor yükü | `/proc/stat` və `top`, disk gözləməsi çıxılıb |
| Boş RAM | `/proc/meminfo`, `MemAvailable` |

- **Film:** 1920×1038, 24 FPS, H.264, kompüterdən ev Wi-Fi-ı ilə verilib. İnternet sürəti nəticəyə qarışmır.
- **Vaxt:** dəqiqələr sınağın əvvəlindən sayılır. Donan sınaqda film özü geri qalırdı.
- **Brave 24 FPS sətri:** ilk 30 saniyə (bufer dolana qədər) çıxılıb. Yuxarıdakı 8 dəqiqəlik cədvəllərdə çıxılmayıb.

## 7. Nəyi iddia etmirik

- Hər sınaq **bir dəfə**, **bir televizorda** aparılıb. Rəqəmlər bu cihazı təsvir edir, bütün modelləri yox.
- 60 FPS sınaqları qısadır (0.6–1.4 dəqiqə).
- Zavod halında film sınağı aparılmayıb, təmiz prosessor ölçməsi də yoxdur.
- İnternet saytları öz pleyeri və reklamı ilə daha ağır ola bilər.

## Özün hesabla

```bash
python3 analyze.py       # bu səhifədəki statistika
python3 make_charts.py   # diaqramlar
```

Xam rəqəmlər: [`data/`](data). Öz televizorunda ölçmək üçün: `./tv.sh measure`.
