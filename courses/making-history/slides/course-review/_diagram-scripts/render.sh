#!/bin/sh
# Screenshot each page in pages/ with headless Chrome at its recorded size,
# then save it to ../images as a JPEG (portrait sheet) or PNG (timeline).
set -e
cd "$(dirname "$0")"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
prof="$(mktemp -d)"
for name in readings-timeline portrait-sheet; do
  size="$(cat pages/$name.size)"
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --allow-file-access-from-files \
    --user-data-dir="$prof" --virtual-time-budget=4000 \
    --window-size="$size" --screenshot="$PWD/pages/$name.png" "file://$PWD/pages/$name.html" >/dev/null 2>&1
done
cp pages/readings-timeline.png ../images/readings-timeline.png
sips -s format jpeg -s formatOptions 84 pages/portrait-sheet.png --out ../images/portrait-sheet.jpg >/dev/null
rm -rf "$prof"
ls -la ../images/readings-timeline.png ../images/portrait-sheet.jpg
