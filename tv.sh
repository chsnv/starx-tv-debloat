#!/usr/bin/env bash
# Starx / CVTE MT5863 (Android 7) televizorunu ADB ilə təmizləmək üçün.
# İstifadə:  TV=<televizorun IP-si> ./tv.sh <əmr>
set -u
cd "$(dirname "$0")" || exit 1
TV="${TV:-}"; PORT="${PORT:-5555}"
STATE="${STATE:-state/$TV}"
DEBLOAT_LIST="${DEBLOAT_LIST:-lists/debloat.txt}"
GOOGLE_LIST="${GOOGLE_LIST:-lists/google.txt}"
FLAGS=/data/local/tmp/chrome-command-line

die(){ echo "XƏTA: $*" >&2; exit 1; }
sh_tv(){ timeout "${T:-40}" adb -s "$TV:$PORT" shell "$1" </dev/null | tr -d '\r'; }
names(){ sed 's/#.*//' "$1" | awk 'NF{print $1}'; }
has(){ sh_tv "pm path $1" | grep -q '^package:'; }

connect(){
  [ -n "$TV" ] || die "TV-nin IP-sini yaz:  TV=192.168.1.50 ./tv.sh $1"
  command -v adb >/dev/null || die "adb tapılmadı (android-tools / platform-tools quraşdır)"
  timeout 8 adb connect "$TV:$PORT" >/dev/null 2>&1
  local plat; plat=$(sh_tv 'getprop ro.board.platform')
  [ -n "$plat" ] || die "$TV:$PORT cavab vermir. TV açıqdır? Eyni Wi-Fi-dasınız?"
  if [ "$plat" != mt5863 ] && [ "${FORCE:-0}" != 1 ]; then
    die "bu cihaz mt5863 deyil ($plat). Siyahılar başqa TV üçün yoxlanmayıb. Əminsənsə: FORCE=1"
  fi
  mkdir -p "$STATE"
}

cmd_info(){
  sh_tv 'echo "Model:    $(getprop ro.product.model) / $(getprop ro.board.platform)"
echo "Android:  $(getprop ro.build.version.release) (SDK $(getprop ro.build.version.sdk), $(getprop ro.build.type))"
echo "Lövhə:    $(getprop ro.cvte.boardname)"
echo "Panel:    $(getprop ro.cvte.panelname)"
echo "Firmware: $(getprop ro.cvte.upgradeName)"
grep -E "MemTotal|MemAvailable|SwapTotal|SwapFree" /proc/meminfo
echo "Söndürülmüş paket: $(pm list packages -d | wc -l)"'
}

cmd_backup(){
  local d; d="$STATE/backup-$(date +%Y%m%d-%H%M%S)"; mkdir -p "$d"
  sh_tv 'pm list packages -f' > "$d/packages.txt"
  sh_tv 'pm list packages -d' > "$d/disabled.txt"
  for n in system secure global; do sh_tv "settings list $n" > "$d/settings_$n.txt"; done
  sh_tv 'getprop' > "$d/getprop.txt"; sh_tv 'wm density' > "$d/density.txt"
  [ -s "$d/packages.txt" ] || die "siyahı boş gəldi, nüsxə alınmadı"
  echo "Nüsxə: $d ($(wc -l < "$d/packages.txt") paket)"
}

# yalnız bizim dəyişdiyimiz ayarın ilkin dəyəri bir dəfə yazılır
save_setting(){ local f="$STATE/settings.tsv"; touch "$f"
  grep -q "^$1	$2	" "$f" || printf '%s\t%s\t%s\n' "$1" "$2" "$(sh_tv "settings get $1 $2")" >> "$f"; }

cmd_apply(){
  [ -n "$(ls -d "$STATE"/backup-* 2>/dev/null)" ] || cmd_backup
  local p n=0; touch "$STATE/disabled.txt"
  local off; off=$(sh_tv 'pm list packages -d')
  for p in $(names "$DEBLOAT_LIST"); do
    if grep -qx "package:$p" <<<"$off"; then echo "  artıq sönük  $p"; continue; fi
    has "$p" || { echo "  yoxdur       $p"; continue; }
    if sh_tv "pm disable-user --user 0 $p" | grep -q disabled-user; then
      grep -qx "$p" "$STATE/disabled.txt" || echo "$p" >> "$STATE/disabled.txt"
      echo "  söndürüldü   $p"; n=$((n+1))
    else echo "  ALINMADI     $p"; fi
  done
  for s in window_animation_scale transition_animation_scale animator_duration_scale; do
    save_setting global $s; sh_tv "settings put global $s 0.5"
  done
  echo "Söndürüldü: $n paket. Animasiyalar 0.5. TV-ni yenidən başladıb yoxla."
}

cmd_restore(){
  local p ns k v
  if [ -s "$STATE/disabled.txt" ]; then
    while read -r p; do echo "  $(sh_tv "pm enable $p" | tail -1)"; done < "$STATE/disabled.txt"
    mv "$STATE/disabled.txt" "$STATE/disabled.restored-$(date +%s)"
  else echo "Bu skriptin söndürdüyü paket qeydə alınmayıb."; fi
  if [ -s "$STATE/settings.tsv" ]; then
    while IFS=$'\t' read -r ns k v; do
      if [ "$v" = null ]; then sh_tv "settings delete $ns $k" >/dev/null; else sh_tv "settings put $ns $k $v"; fi
      echo "  $k = $v"
    done < "$STATE/settings.tsv"
    mv "$STATE/settings.tsv" "$STATE/settings.restored-$(date +%s)"
  fi
}

cmd_google_remove(){
  [ -n "$(ls -d "$STATE"/backup-* 2>/dev/null)" ] || cmd_backup
  local p path; touch "$STATE/google.tsv"
  for p in $(names "$GOOGLE_LIST"); do
    path=$(sh_tv "pm path $p" | sed -n 's/^package://p' | head -1)
    [ -n "$path" ] || { echo "  yoxdur  $p"; continue; }
    if [[ $path == /data/* ]]; then   # üstündəki yeniləməni götür, /system-dəki orijinal qalsın
      sh_tv "pm uninstall $p" >/dev/null
      path=$(sh_tv "pm path $p" | sed -n 's/^package://p' | head -1)
    fi
    if [[ $path != /system/* ]]; then echo "  saxlandı (orijinalı /system-də deyil)  $p"; continue; fi
    grep -q "^$p	" "$STATE/google.tsv" || printf '%s\t%s\n' "$p" "$path" >> "$STATE/google.tsv"
    echo "  $(sh_tv "pm uninstall --user 0 $p" | tail -1)  $p"
  done
  echo "TV-ni yenidən başlat, sonra YouTube və brauzeri yoxla. Geri: ./tv.sh google-restore"
}

cmd_google_restore(){
  [ -s "$STATE/google.tsv" ] || die "$STATE/google.tsv yoxdur: bu skript heç nə silməyib"
  local p path
  while IFS=$'\t' read -r p path; do
    echo "  $(T=180 sh_tv "pm install -r --user 0 $path" | tail -1)  $p"
  done < "$STATE/google.tsv"
  echo "TV-ni yenidən başlat."
}

cmd_brave_limit(){
  if [ "${1:-on}" = off ]; then sh_tv "rm -f $FLAGS"; echo "Hədd götürüldü."
  else
    sh_tv "echo '$(cat brave/chrome-command-line)' > $FLAGS; chmod 644 $FLAGS; cat $FLAGS"
  fi
  echo "Brave-i bağlayıb yenidən aç."
}

cmd_measure(){
  local pkg="${1:-org.smarttube.stable}" sec="${2:-40}" out
  out="$STATE/measure-$(date +%H%M%S).txt"
  echo "$pkg, $sec saniyə. Video ekranda oynamalıdır..."
  T=$((sec+20)) sh_tv "E=\$(( \$(date +%s) + $sec )); while [ \$(date +%s) -lt \$E ]; do head -1 /proc/stat; grep -E 'MemAvailable|SwapFree' /proc/meminfo; S=\$(dumpsys SurfaceFlinger --list | grep 'SurfaceView.*$pkg' | head -1); [ -n \"\$S\" ] && dumpsys SurfaceFlinger --latency \"\$S\" | awk 'NF==3{print \"F\",\$2}'; sleep 2; done" > "$out"
  python3 measure.py "$out"
}

usage(){ cat <<'U'
TV=<IP> ./tv.sh <əmr>
  info                 model, Android, yaddaş
  backup               paket siyahısı və ayarların nüsxəsi
  apply                lists/debloat.txt-dəkiləri söndür, animasiyaları qısalt
  restore              "apply"-ın etdiyini geri qaytar
  google-remove        Google Play xidmətlərini sil (orijinalı TV-də qalır)
  google-restore       onları geri qaytar
  brave-limit [off]    Brave-ə yaddaş həddi qoy / götür
  measure [paket] [s]  oynayan videonun FPS-i, CPU, boş RAM
U
}

case "${1:-}" in
  info|backup|apply|restore) connect "$1"; "cmd_$1";;
  google-remove)  connect "$1"; cmd_google_remove;;
  google-restore) connect "$1"; cmd_google_restore;;
  brave-limit)    connect "$1"; cmd_brave_limit "${2:-on}";;
  measure)        connect "$1"; cmd_measure "${2:-}" "${3:-}";;
  *) usage; exit 1;;
esac
