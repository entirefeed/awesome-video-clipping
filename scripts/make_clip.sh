#!/usr/bin/env bash
# Cut one vertical 9:16 clip from a landscape recording, burn in captions and even out the loudness.
#
#   scripts/make_clip.sh INPUT START END CAPTIONS.srt OUTPUT.mp4 [CENTER]
#
# START and END are seconds, for example the numbers clip_plan.py prints.
# CENTER is where the speaker sits across the frame, from 0 (left edge) to 1 (right edge). Default 0.5.
# The crop keeps the full height of the recording, so nothing is enlarged more than it has to be.
# Needs ffmpeg built with libass (most builds are).
set -euo pipefail

if [ "$#" -lt 5 ]; then
  echo "usage: $0 INPUT START END CAPTIONS.srt OUTPUT.mp4 [CENTER]" >&2
  exit 1
fi

input=$1 start=$2 end=$3 captions=$4 output=$5 center=${6:-0.5}
duration=$(awk -v s="$start" -v e="$end" 'BEGIN { d = e - s; if (d <= 0) exit 1; printf "%.3f", d }') || {
  echo "END must be after START" >&2
  exit 1
}

style="FontName=Arial,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=55"
crop="crop=trunc(ih*9/16/2)*2:ih:min(max(iw*${center}-ow/2\,0)\,iw-ow):0"

# -ss before -i seeks fast; because the video is re-encoded, the cut still lands on the exact frame.
# -nostdin stops ffmpeg reading the terminal, so the script also works inside a "while read" loop.
ffmpeg -nostdin -hide_banner -loglevel error -y \
  -ss "$start" -i "$input" -t "$duration" \
  -vf "${crop},scale=1080:1920:flags=lanczos,subtitles=filename='${captions}':force_style='${style}'" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 \
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p \
  -c:a aac -b:a 192k -movflags +faststart \
  "$output"

echo "wrote $output ($duration s)"
