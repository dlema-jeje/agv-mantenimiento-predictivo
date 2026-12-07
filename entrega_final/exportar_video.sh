#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C

if [[ $# != 2 ]]; then
    echo "Uso: $0 grabacion.mkv video_1080p.mp4" >&2
    exit 2
fi

duracion=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
if ! awk -v d="$duracion" 'BEGIN { exit !(d > 0 && d <= 480) }'; then
    echo "La captura debe durar como máximo ocho minutos." >&2
    exit 1
fi

ffmpeg -n -i "$1" -map 0:v:0 -map '0:a:0?' \
    -vf 'scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1920:1080:(ow-iw)/2:(oh-ih)/2' \
    -c:v libx264 -crf 22 -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart "$2"
