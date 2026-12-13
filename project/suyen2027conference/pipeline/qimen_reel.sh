#!/bin/zsh
# 奇门充电 每日 Reel：封面（第 1 帧）+ 上 banner + 原片 + 下 banner → 1080×1920
# 用法：qimen_reel.sh <原片档名，如 D3.MP4> <封面 jpg> <上 banner 图> <输出档名>
#   路径相对 ~/Downloads/奇门充电-IG。下 banner 固定 v2/bottom.png（Reagan 2026-12-10：永远不变）。
# 上 banner 怎么做见 docs/奇门充电-Reels-SOP.md
# 原片已经是做好的竖版（例如 D4.mp4，上下 banner 已烧进去）：先设 SRC_CROP=crop=1080:604:0:658 只取中间影片。
set -e
SRC_NAME=$1; THUMB=$2; TOP=$3; OUT=$4
WORK=~/Downloads/奇门充电-IG
SRC=~/Library/Mobile\ Documents/com~apple~CloudDocs/Master\ Suyen/奇门充电/$SRC_NAME
[[ $SRC_NAME == /* ]] && SRC=$SRC_NAME   # 也可以直接给完整路径
cd $WORK
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$SRC")
TOTAL=$(python3 -c "print(round($DUR + 1/30, 3))")
nice -n 19 ffmpeg -v error -y -i "$SRC" -loop 1 -i "$TOP" -loop 1 -i v2/bottom.png \
  -loop 1 -framerate 30 -t 0.0334 -i "$THUMB" \
  -filter_complex "color=c=0x24164f:s=1080x1920:r=30[bg];[1:v]scale=1080:358:flags=lanczos[t];[0:v]fps=30,${SRC_CROP:+$SRC_CROP,}scale=1080:604:flags=lanczos,setsar=1[v];[2:v]scale=1080:358:flags=lanczos[b];[bg][t]overlay=0:300:shortest=0[a];[a][v]overlay=0:658:shortest=1[c];[c][b]overlay=0:1262,format=yuv420p,setsar=1[main];[3:v]fps=30,scale=1080:1920,format=yuv420p,setsar=1,trim=end_frame=1[th];[th][main]concat=n=2:v=1:a=0[out];[0:a]adelay=33|33[aud]" \
  -map "[out]" -map "[aud]" -c:v libx264 -preset medium -crf 18 -profile:v high -c:a aac -b:a 192k -ar 48000 \
  -movflags +faststart -threads 2 -t $TOTAL "$OUT"
ffprobe -v error -show_entries stream=codec_type,width,height:format=duration,size -of compact "$OUT"
