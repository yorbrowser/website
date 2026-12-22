#!/bin/bash
# images.sh <folder of 2560x1600 pictures of the app>: cuts the window's edge and writes static/img. Needs ffmpeg.
set -euo pipefail; cd "$(dirname "$0")"
for f in "$1"/*.png; do n=$(basename "$f" .png); for w in 800 1400 2400; do
  ffmpeg -v error -y -i "$f" -vf "crop=2544:1590:8:5,scale=$w:$((w*1500/2400)):flags=lanczos" -c:v libwebp -quality 86 -compression_level 6 -frames:v 1 -update 1 "static/img/$n-$w.webp"
done; done
