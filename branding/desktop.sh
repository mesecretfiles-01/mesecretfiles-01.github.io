#!/usr/bin/env bash
# [CW-03] Lexora Notes desktop/web icons for a Notesnook checkout ($1 = source dir). Needs ImageMagick.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; S="$1"
FG="$HERE/assets/lexora_foreground.png"; ICON=/tmp/lexora_desk.png
# full-bleed rounded icon (mark scaled up a bit for small sizes)
convert -size 1024x1024 xc:none -fill '#0C58D0' -draw "roundrectangle 40,40 983,983 200,200" \( "$FG" -resize 125% -background none -gravity center -extent 1024x1024 \) -gravity center -composite "$ICON"
D="$S/apps/desktop/assets/icons"
for n in 16 24 32 48 64 128 256 512 1024; do convert "$ICON" -resize ${n}x${n} "PNG32:$D/${n}x${n}.png"; done
convert "$ICON" -define icon:auto-resize=256,128,64,48,32,24,16 "$D/app.ico"
cp "$D/app.ico" "$D/tray-icon.ico"; cp "$D/app.ico" "$D/tray-icon.dark.ico"
W="$S/apps/web/public"
for f in android-chrome-192x192 android-chrome-512x512 android-chrome-maskable-192x192 android-chrome-maskable-512x512 apple-touch-icon favicon; do
  [ -f "$W/$f.png" ] || continue
  n=$(identify -format %w "$W/$f.png"); convert "$ICON" -resize ${n}x${n} "PNG32:$W/$f.png"
done
echo "desktop icons ok"
