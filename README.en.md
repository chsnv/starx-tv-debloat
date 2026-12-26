# Starx TV: clearing ads and stutter from an old Android TV

[Azərbaycanca](README.md) · [Full analysis (Azerbaijani)](ANALIZ.md)

We cleaned a Starx 32LN5150 (MediaTek MT5863, 803 MB RAM, Android 7) of ads and got Full HD films to play smoothly. This repo holds the script, the package lists, the home screen design and every measurement.

| Before | After |
|---|---|
| ![Stock home screen](img/before-home.jpg) | ![New home screen](img/after-home.jpg) |

<sub>Ad cards and the place name are blurred on purpose.</sub>

## Hardware and stock state

MediaTek MT5863 (4 cores, up to 804 MHz), Mali-450 GPU, 803 MB RAM plus 290 MB compressed swap, 8 GB flash (4.3 GB for apps, 1.6 GB system).

In the TV menu, no video playing:

| | Stock | After cleanup |
|---|---:|---:|
| Free RAM | 273 MB (34%) | **375 MB (47%)** |
| Used RAM | 530 MB | **428 MB** |
| Used swap | 130 MB | **83 MB** |
| CPU load | no clean reading | **about 1%** |
| Bluetooth service crash | every 8.5 s | **none** |
| App storage used | 686 MB | 1.1 GB |
| App storage free | 3.6 GB | 3.1 GB |

Storage use went up because we installed new apps and only disabled the old ones.

<sub>These are separate single readings, the stock one 10 minutes after boot. The 1% CPU reading predates removing Google services. The only stock CPU reading was distorted by our own measuring commands, so it is left out.</sub>

## Result

The same Full HD film in Brave, first 8 minutes. "Before" is not the stock state here: both runs came after the ad cleanup, and the only change between them is a memory limit for Brave.

| | Before | After |
|---|---:|---:|
| Average FPS (film is 24 FPS) | 16.5 | **23.3** |
| FPS in minute 8 | 2.1 | **23.7** |
| Freezes longer than 0.2 s | 18 | **1** |
| Free RAM, median | 79 MB | **189 MB** |
| Free RAM, lowest | 44 MB | **117 MB** |
| CPU load, median | 90% | **71%** |

<picture><source media="(prefers-color-scheme: dark)" srcset="img/chart-fps-dark.svg"><img src="img/chart-fps-light.svg" alt="Visible FPS per minute, before (blue) and after (orange)"></picture>

<sub>Blue: before. Orange: after. Dashed line: the film's own 24 FPS.</sub>

| Minute | FPS before | FPS after | Lost frames before | Lost frames after | Freezes before | Freezes after |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 22.4 | 22.1 | 5.0% | 5.0% | 0 | 0 |
| 2 | 23.2 | 22.6 | 2.8% | 5.6% | 1 | 1 |
| 3 | 21.8 | 23.5 | 8.8% | 2.0% | 1 | 0 |
| 4 | 20.9 | 23.7 | 14.0% | 1.2% | 0 | 0 |
| 5 | 20.9 | 23.1 | 12.8% | 3.5% | 0 | 0 |
| 6 | 13.7 | 23.7 | 19.4% | 1.2% | 3 | 0 |
| 7 | 6.9 | 23.8 | 31.6% | 0.7% | 8 | 0 |
| 8 | 2.1 | 23.7 | 57.5% | 0.8% | 5 | 0 |

Free RAM dropped below 100 MB in minute 4. FPS collapsed in minute 6, when the TV also began waiting on its flash storage.

| Video | Visible FPS | Lost frames | CPU, median | Free RAM, median |
|---|---:|---:|---:|---:|
| YouTube (SmartTube) 1080p, 25 FPS | 24.98 | 0.2% | 50% | 242 MB |
| Brave 1080p, 24 FPS | 23.5 | 2.1% | 71% | 189 MB |
| Brave 720p, 60 FPS | 30.5 | 49% | 86% | 221 MB |
| YouTube (SmartTube) 1080p, 60 FPS | 29.0 | 52% | 77% | 208 MB |
| Brave 1080p, 60 FPS | 20.3 | 59% | 95% | 170 MB |

60 FPS video is too heavy for this TV. Pick plain 1080p.

## Usage

You need `adb` on a computer on the same Wi-Fi as the TV.

```bash
export TV=192.168.1.50   # your TV's IP
./tv.sh info             # changes nothing
./tv.sh backup
./tv.sh apply            # disables the packages in lists/debloat.txt
./tv.sh restore          # undoes apply
./tv.sh brave-limit      # the fix behind the FPS numbers above
```

`google-remove` / `google-restore` remove and bring back Google Play services. `measure` reports FPS, CPU and RAM of the playing video. The script's messages are in Azerbaijani. It refuses to run on anything other than `mt5863` unless you set `FORCE=1`.

Apps we installed: [LTvLauncher](https://github.com/leanbitlab-org/LtvLauncher), [SmartTube](https://github.com/yuliskov/SmartTube), [Brave 1.60.125](https://github.com/brave/brave-browser/releases/tag/v1.60.125). No APKs or firmware are included here.

## What we learned

- **Freezing films:** Brave kept buffering until free RAM sat at 44–83 MB and the TV spent its time reclaiming memory. Capping the buffer at 30 MB fixed it. Chromium reads flags from `/data/local/tmp/chrome-command-line` on this `userdebug` firmware. On normal `user` builds that file is probably ignored.
- **Sites not opening:** the TV's certificate store is outdated. Brave ships its own.
- **Bluetooth crashed every 8 seconds** and caused the recurring error dialog.
- **Google Play services come back at every boot** if you only disable them. `pm uninstall --user 0` sticks. We saw no idle RAM gain, so this step is optional.
- **Never disable `com.talents.huanclientauth`:** according to cleanyourtv the TV won't boot without it. We did not test that.
- **Don't run `adb root`:** ADB dies until you unplug the TV.
- **Security:** ADB on this firmware asks for no permission, so any device on the Wi-Fi can control the TV. Use a network you trust and never expose port 5555.

## Limits

Each test was run once, on one TV. The film was streamed from a laptop. The 60 FPS tests are about a minute long. `restore` was tested only against a simulated TV, and `brave-limit` and `measure` have not been run on the TV as script commands, although the same limit was set there by hand. Raw numbers are in `data/`.

Thanks to [cleanyourtv](https://github.com/Gathin23/cleanyourtv), where this started. [MIT](LICENSE), no warranty.
