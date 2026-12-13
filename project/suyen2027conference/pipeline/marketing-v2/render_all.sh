#!/bin/zsh
# 依序渲染 Marketing V2 02–11 → 母带 + 手机版 + QC（一次只跑一支）
W=~/Downloads/marketing-v2
typeset -A T; T=(01 身弱 02 犯太岁 03 丁未五行 04 身强 05 水命人 06 忙一整年 07 命坐值符 08 财库年 09 事业赛道 10 后悔决定 11 合作)
cd /Users/apple/video-editor/remotion
for k in "$@"; do
  echo "== $k $(date +%H:%M)"
  ENTRY=src/mv2-index.ts PUBLIC_DIR=$W/public CONCURRENCY=${CONC:-2} nice -n 19 node scripts/render.mjs MarketingV2-$k $W/mv$k-raw.mp4 > $W/render$k.log 2>&1 || { echo "render $k 失败"; tail -5 $W/render$k.log; continue; }
  M="$W/Suyen-MarketingV2-$k-${T[$k]}-样片v2.mp4"; P="$W/Suyen-MarketingV2-$k-${T[$k]}-样片v2-手机.mp4"
  nice -n 19 ffmpeg -v error -y -i $W/mv$k-raw.mp4 -threads 2 -c:v copy -af "loudnorm=I=-15:TP=-2:LRA=11,alimiter=limit=0.89" -ar 48000 -c:a aac -b:a 192k -movflags +faststart "$M"
  # loudnorm 单次只到 −14：量一次再补到 −15，再压峰值
  I0=$(ffmpeg -i "$M" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round(-15-($I0),2))")
  nice -n 19 ffmpeg -v error -y -i "$M" -threads 2 -c:v copy -af "volume=${G}dB,aresample=192000,alimiter=limit=0.7:level=false:attack=2:release=60,aresample=48000" -c:a aac -b:a 192k -movflags +faststart $W/tmp_fix.mp4 && mv $W/tmp_fix.mp4 "$M"
  nice -n 19 ffmpeg -v error -y -i "$M" -threads 2 -c:v libx264 -crf 25 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart "$P"
  I=$(ffmpeg -i "$M" -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  S=$(ffmpeg -i "$M" -af silencedetect=n=-40dB:d=0.4 -f null - 2>&1 | grep -c silence_start)
  B=$(ffmpeg -i "$M" -vf blackdetect=d=0.1:pix_th=0.08 -an -f null - 2>&1 | grep -c black_start)
  D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M")
  echo "$k 好了 ${D}s  ${I} LUFS  冷场 $S  黑帧 $B"
done
