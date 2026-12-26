# Starx TV: köhnə Android TV-ni reklamdan və donmadan təmizləmək

![Android 7.0](https://img.shields.io/badge/Android-7.0-257de0) ![MediaTek MT5863](https://img.shields.io/badge/MediaTek-MT5863-257de0) ![RAM 803 MB](https://img.shields.io/badge/RAM-803_MB-f47230) [![MIT](https://img.shields.io/badge/lisenziya-MIT-666)](LICENSE)

**[Tam analiz](ANALIZ.md)** · [English](README.en.md) · [Zavod halı](#televizor-və-zavod-halı) · [Nəticə](#nəticə) · [Necə işlədilir](#necə-işlədilir) · [Nə tapdıq](#nə-tapdıq) · [Təhlükəsizlik](#təhlükəsizlik)

803 MB yaddaşı olan köhnə Starx televizorunu reklamdan təmizlədik və Full HD filmi axıcı göstərən vəziyyətə gətirdik. Bu repoda işlətdiyimiz skript, siyahılar, ana səhifə dizaynı və bütün ölçmələr var.

| Əvvəl | Sonra |
|---|---|
| ![Zavod ana səhifəsi](img/before-home.jpg) | ![Yeni ana səhifə](img/after-home.jpg) |

<sub>Əvvəlki şəkildə reklam kartları və yer adı qəsdən bulanıqlaşdırılıb.</sub>

## Televizor və zavod halı

| | |
|---|---|
| Model | Starx 32LN5150, lövhə TP.MT5510S.PB802 |
| Prosessor (CPU) | MediaTek MT5863, 4 nüvə, ən çoxu 804 MHz |
| Qrafika (GPU) | ARM Mali-450 MP |
| RAM | 803 MB, üstəgəl 290 MB sıxılmış swap |
| Yaddaş (storage) | 8 GB flash: 4.3 GB proqramlar üçün, 1.6 GB sistem |
| Sistem | Android 7.0, Google Play sertifikatı yoxdur |

Heç nəyə toxunmamış və bütün təmizlikdən sonra, TV menyusunda, video getməyəndə:

| | Zavod halı | Sonra |
|---|---:|---:|
| Boş RAM | 273 MB (34%) | **375 MB (47%)** |
| İstifadədə olan RAM | 530 MB | **428 MB** |
| İstifadədə olan swap | 130 MB | **83 MB** |
| Prosessor yükü | təmiz ölçülməyib | **təxminən 1%** |
| Bluetooth xidmətinin çökməsi | hər 8.5 saniyədən bir | **yoxdur** |
| Proqram yaddaşı, dolu | 686 MB | 1.1 GB |
| Proqram yaddaşı, boş | 3.6 GB | 3.1 GB |

Yaddaşda yer azalıb, çünki yeni proqramlar qurulub, söndürülənlər isə silinməyib. Yer onsuz da problem deyildi, çatışmayan RAM idi.

<sub>Rəqəmlər ayrı-ayrı oxunuşlardır. Zavod halındakı oxunuş TV açılandan 10 dəqiqə sonra alınıb. Prosessorun 1%-i Google xidmətləri silinməmişdən əvvəl ölçülüb. Zavod halında prosessor yükünün yeganə oxunuşuna ölçmə əmrlərinin öz yükü qarışıb, ona görə yazılmayıb.</sub>

## Nəticə

Brave brauzerində eyni Full HD film, ilk 8 dəqiqə. Burada "əvvəl" zavod halı deyil: hər iki sınaq reklam təmizliyindən sonra aparılıb, dəyişən tək şey Brave-ə qoyulan yaddaş həddidir.

| | Əvvəl | Sonra |
|---|---:|---:|
| Ortalama FPS (film 24 FPS-dir) | 16.5 | **23.3** |
| 8-ci dəqiqədə FPS | 2.1 | **23.7** |
| 0.2 saniyədən uzun donma | 18 | **1** |
| Boş RAM, orta | 79 MB | **189 MB** |
| Boş RAM, ən az | 44 MB | **117 MB** |
| Prosessor yükü, orta | 90% | **71%** |

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-fps-dark.svg"><img src="img/chart-fps-light.svg" alt="FPS: düzəlişdən əvvəl 8-ci dəqiqədə 2.1, sonra 23.7"></picture>

<details><summary>Dəqiqə-dəqiqə cədvəl</summary>

| Dəqiqə | FPS əvvəl | FPS sonra | İtən kadr əvvəl | İtən kadr sonra | Donma əvvəl | Donma sonra |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 22.4 | 22.1 | 5.0% | 5.0% | 0 | 0 |
| 2 | 23.2 | 22.6 | 2.8% | 5.6% | 1 | 1 |
| 3 | 21.8 | 23.5 | 8.8% | 2.0% | 1 | 0 |
| 4 | 20.9 | 23.7 | 14.0% | 1.2% | 0 | 0 |
| 5 | 20.9 | 23.1 | 12.8% | 3.5% | 0 | 0 |
| 6 | 13.7 | 23.7 | 19.4% | 1.2% | 3 | 0 |
| 7 | 6.9 | 23.8 | 31.6% | 0.7% | 8 | 0 |
| 8 | 2.1 | 23.7 | 57.5% | 0.8% | 5 | 0 |

</details>

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-ram-dark.svg"><img src="img/chart-ram-light.svg" alt="Film gedərkən boş RAM, əvvəl və sonra"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-cpu-dark.svg"><img src="img/chart-cpu-light.svg" alt="Film gedərkən prosessor yükü, əvvəl və sonra"></picture>

Statistika, səbəb zənciri və ölçmə üsulu: **[ANALIZ.md](ANALIZ.md)**

### Hansı video axıcı gedir

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-formats-dark.svg"><img src="img/chart-formats-light.svg" alt="Kadrların neçə faizi ekrana çıxır"></picture>

| Video | Görünən FPS | İtən kadr | CPU, orta | Boş RAM, orta | Müddət |
|---|---:|---:|---:|---:|---:|
| YouTube (SmartTube) 1080p, 25 FPS | 24.98 | 0.2% | 50% | 242 MB | 12.9 dəq |
| Brave 1080p, 24 FPS | 23.5 | 2.1% | 71% | 189 MB | 7.5 dəq |
| Brave 720p, 60 FPS | 30.5 | 49% | 86% | 221 MB | 0.7 dəq |
| YouTube (SmartTube) 1080p, 60 FPS | 29.0 | 52% | 77% | 208 MB | 0.6 dəq |
| Brave 1080p, 60 FPS | 20.3 | 59% | 95% | 170 MB | 1.4 dəq |

Film və serial 24–25 FPS olur, ona görə rahat gedir. 60 FPS video bu televizora ağırdır. YouTube-da "1080p60" yox, "1080p" seç.

### Heç nə açıq olmayanda

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-idle-dark.svg"><img src="img/chart-idle-light.svg" alt="TV menyusunda boş RAM"></picture>

## Necə işlədilir

Kompüterdə `adb` lazımdır. TV ilə kompüter eyni Wi-Fi-da olmalıdır. IP-ni TV-nin şəbəkə ayarlarından götür.

```bash
export TV=192.168.1.50   # öz televizorunun IP-si
./tv.sh info             # model və yaddaş, heç nəyi dəyişmir
./tv.sh backup           # paket siyahısı və ayarların nüsxəsi
./tv.sh apply            # lists/debloat.txt-dəkiləri söndürür
```

TV-ni yenidən başlat və yoxla. Xoşuna gəlməsə:

```bash
./tv.sh restore
```

Digər əmrlər:

| Əmr | Nə edir |
|---|---|
| `brave-limit` | Brave-in yaddaşını məhdudlaşdırır, yuxarıdakı FPS fərqi bundandır |
| `brave-limit off` | həddi götürür |
| `google-remove` | Google Play xidmətlərini silir, orijinalı TV-də qalır |
| `google-restore` | onları geri qaytarır |
| `measure [paket] [saniyə]` | oynayan videonun FPS, CPU və RAM-ını ölçür |

Skript yalnız `mt5863` platformasında işləyir. Başqa modeldə siyahı təhlükəli ola bilər. Nə etdiyini bilirsənsə, `FORCE=1` yaz.

### Quraşdırdığımız proqramlar

| Proqram | Nə üçün |
|---|---|
| [LTvLauncher](https://github.com/leanbitlab-org/LtvLauncher) 2026.12.22 | reklamsız ana səhifə |
| [SmartTube](https://github.com/yuliskov/SmartTube) 32.99 (armeabi-v7a) | reklamsız YouTube |
| [Brave](https://github.com/brave/brave-browser/releases/tag/v1.60.125) 1.60.125 (`BraveMonoarm.apk`) | brauzer, reklam bloku |

APK-lar bu repoda yoxdur, rəsmi səhifələrindən götür. `adb install fayl.apk` ilə qurulur.

### Ana səhifə

`launcher/art` qovluğundakı plitələri və fonu `launcher/make_art.py` çəkir. Quraşdırmaq üçün:

```bash
R=/sdcard/Android/data/com.leanbitlab.ltvL/files
adb -s $TV:5555 shell mkdir -p $R/tiles $R/downloads
adb -s $TV:5555 push launcher/art/*.png $R/tiles/
adb -s $TV:5555 push launcher/art/wall.jpg /sdcard/Pictures/
adb -s $TV:5555 push launcher/layout.json $R/downloads/ltv_backup_20270101_000000.json
adb -s $TV:5555 shell cmd package set-home-activity com.leanbitlab.ltvL/.MainActivity
```

Sonra LTvLauncher-in ayarlarında nüsxəni bərpa et və fon şəklini seç.

## Nə tapdıq

- **Film niyə donurdu.** Brave videonu yaddaşda yığırdı. 4-cü dəqiqədən sonra boş RAM 44–83 MB arasında qalırdı və TV vaxtını yaddaş boşaltmağa sərf edirdi. Buferi 30 MB ilə məhdudlaşdırmaq kifayət etdi.
- **Saytlar niyə açılmırdı.** TV-nin sertifikatları köhnədir, Samsung brauzeri çox saytı "Bağlantınız məxfi deyil" deyə bağlayır. Brave öz sertifikatlarını gətirir.

  ![Eyni TV: yuxarıda Samsung brauzeri, aşağıda Brave](img/cert-before-after.jpg)
- **Bluetooth hər 8 saniyədən bir çökürdü.** Ekrandakı daimi xəta bundan idi. Söndürəndən sonra xəta itdi.
- **Google Play xidmətləri hər açılışda qayıdırdı.** Firmware söndürməni geri qaytarır, yalnız `pm uninstall --user 0` qalır. Boşda RAM qazancı görünmədi, ona görə bu addım məcburi deyil.
- **HDMI-də kompüter bulanıq idi.** TV-də Picture Mode → Graphic, Aspect Ratio → Dot By Dot, Noise Reduction → Off. Kompüterdə miqyas 100%.

  ![TV-nin HDMI menyusu](img/hdmi-menu.jpg)

## Bunları etmə

- `com.talents.huanclientauth` paketini söndürmə. [cleanyourtv](https://github.com/Gathin23/cleanyourtv) layihəsinə görə onsuz TV açılmır. Biz yoxlamadıq.
- `adb root` yazma. ADB bağlanır və TV-ni rozetkadan çıxarmadan qayıtmır.
- `apply`-dan sonra problem olsa, zavod ayarlarına qaytarmazdan əvvəl `restore` yoxla.

## Təhlükəsizlik

Bu firmware-də ADB icazə soruşmur: Wi-Fi-dakı istənilən cihaz TV-ni idarə edə bilər. TV-ni yalnız etibar etdiyin şəbəkəyə qoş, routerdə 5555 portunu internetə açma.

## Necə ölçdük

- **Brave:** 1080p, 24 FPS H.264 film kompüterdən Wi-Fi ilə verildi, səhifə özü göstərilən və itən kadrları saydı.
- **YouTube:** Android-in ekran sistemindən (`SurfaceFlinger`) hər kadrın vaxtı oxundu.
- **CPU və RAM:** `/proc/stat` və `/proc/meminfo`.
- **Boş RAM:** hər mərhələdə bir oxunuş.

Hər sınaq bir dəfə keçirilib, eyni TV-də. 60 FPS sınaqları qısadır. Başqa televizorda rəqəmlər fərqli olacaq. Xam rəqəmlər `data/` qovluğundadır, diaqramları `make_charts.py` çəkir, statistikanı `analyze.py` hesablayır.

**Skriptlər nə qədər sınanıb:** `info`, `backup`, `apply` və Google sil/qaytar yolu (bir kiçik paketlə) bu TV-də, `restore` isə yalnız TV-ni təqlid edən proqramla yoxlanıb. `brave-limit` və `measure` skript kimi TV-də işlədilməyib, amma TV-dəki hədd eyni sətirlə qoyulub.

## Təşəkkür

[cleanyourtv](https://github.com/Gathin23/cleanyourtv) bu işin başlanğıcı oldu. Lisenziya: [MIT](LICENSE). Skript zəmanətsizdir, məsuliyyət istifadə edənindir.
