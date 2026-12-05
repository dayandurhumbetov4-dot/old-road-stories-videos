#!/bin/bash
# Yekun sıxma (2026-12-05 qaydası): video uzunluğu 11:30–16:00; fayl 92–96 MiB (Windsor limiti 100 MB).
# Əsas: H.265 (HEVC, libx265 2-pass, hvc1) — sınaqda 790k H.265 = indiki 900k H.264-dən yaxşı (SSIM 0.9773 vs 0.9756), 700k = eyni.
# Ehtiyat: H.264 nüsxə (-preset slow) — Windsor/YouTube H.265-i qəbul etməsə bu yüklənir.
# usage: bash encode.sh video.mp4 mix.wav out_basename   -> out_basename.mp4 (HEVC) və out_basename_h264.mp4
set -e
V=$1; A=$2; O=$3; TARGET_MIB=${TARGET_MIB:-94}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
VB=$(python3 -c "d=$D;print(int(($TARGET_MIB*8388608/d-128000)*0.985/1000))")
echo "duration $D s -> video ${VB}k + audio 128k"
[ "$VB" -lt 650 ] && echo "XƏBƏRDARLIQ: ${VB}k çox aşağıdır (video 16 dəqiqədən uzundur?) — keyfiyyət düşə bilər" >&2
ffmpeg -v error -y -i "$V" -c:v libx265 -preset medium -b:v ${VB}k -tag:v hvc1 -x265-params pass=1:stats=x265.log:log-level=error -an -f mp4 /dev/null
ffmpeg -v error -y -i "$V" -i "$A" -map 0:v -map 1:a -c:v libx265 -preset medium -b:v ${VB}k -tag:v hvc1 -x265-params pass=2:stats=x265.log:log-level=error -c:a aac -b:a 128k -ar 48000 -shortest -movflags +faststart "$O.mp4"
ffmpeg -v error -y -i "$V" -c:v libx264 -preset slow -b:v ${VB}k -pass 1 -passlogfile x264 -an -f mp4 /dev/null
ffmpeg -v error -y -i "$V" -i "$A" -map 0:v -map 1:a -c:v libx264 -preset slow -b:v ${VB}k -pass 2 -passlogfile x264 -c:a aac -b:a 128k -ar 48000 -shortest -movflags +faststart "${O}_h264.mp4"
ls -la "$O.mp4" "${O}_h264.mp4"
python3 -c "import os;s=os.path.getsize('$O.mp4')/1048576;print('HEVC MiB',round(s,1));assert s<99,'100 MB limiti!'"
