#!/bin/zsh
# 学员见证 · WhatsApp community 封面（2000×2000，红底、学员当主角）。定稿范本：Lara D 版，2026-12-12
#   cands <原片> <输出夹> <秒> [秒…]   抽几格候选脸，拼成 wa/cand.jpg 来挑
#   cut   <原片> <输出夹> <秒>         把那一格的学员抠出来 → wa/cut.png（只调光和肤色，不改五官）
#   make  <输出夹>                     套字出图 → WhatsApp封面-<NAME>.jpg
# make 用环境变量填字：
#   NAME=Lara  H1=事业卡住了  H2=越想越乱？  Q1=老师就像是  Q2=在黑暗中的  Q3=一盏明灯（金色重点）
#   可选：CTA（预设「1 分钟，听听 NAME 怎么说」） X=300 Y=330 W=2227（人的左、上、宽） TAGX=1034（名字胶囊的左边）
set -e
R=${0:A:h:h:h:h:h:h}
cmd=$1; shift
case $cmd in
cands)
  V=$1; D=$2/wa; shift 2; mkdir -p $D; n=0; a=()
  for t in $@; do n=$((n+1)); ffmpeg -v error -y -ss $t -i "$V" -frames:v 1 -vf scale=640:-2 -threads 2 $D/cand-$n.png; a+=(-i $D/cand-$n.png); done
  if (( n > 1 )); then ffmpeg -v error -y $a -filter_complex "vstack=$n" $D/cand.jpg; else ffmpeg -v error -y $a $D/cand.jpg; fi
  echo $D/cand.jpg ;;
cut)
  V=$1; D=$2/wa; mkdir -p $D
  ffmpeg -v error -y -ss $3 -i "$V" -frames:v 1 -vf scale=1920:-2 $D/frame.png
  ffmpeg -v error -y -loop 1 -i $D/frame.png -t 0.5 -r 30 -c:v libx264 -crf 8 -pix_fmt yuv420p -threads 2 $D/m.mp4
  nice -n 19 $R/tools/subjectmatte $D/m.mp4 $D/matte.mp4
  ffmpeg -v error -y -ss 0.2 -i $D/matte.mp4 -frames:v 1 $D/matte.png
  G="bilateral=sigmaS=5:sigmaR=0.06,curves=all='0/0 0.25/0.31 0.5/0.64 0.75/0.87 1/1',colorbalance=rm=0.0:bm=0.14:rh=-0.02:bh=0.10,hue=s=0.92"
  ffmpeg -v error -y -i $D/frame.png -i $D/matte.png -filter_complex "[0]$G,scale=3840:-1:flags=lanczos,unsharp=7:7:0.6,format=rgba[a];[1]format=gray,erosion,scale=3840:-1:flags=bicubic,gblur=1.5[m];[a][m]alphamerge" -threads 2 $D/cut.png
  echo $D/cut.png ;;
make)
  O=${1:A}; D=$O/wa
  : ${NAME:?} ${H1:?} ${H2:?} ${Q1:?} ${Q2:?} ${Q3:?}
  export NAME H1 H2 Q1 Q2 Q3 X=${X:-300} Y=${Y:-330} W=${W:-2227} TAGX=${TAGX:-1034} CTA=${CTA:-"1 分钟，听听 $NAME 怎么说"}
  cp $R/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf $D/f.ttf
  python3 -I - ${0:A:h}/wa-cover.html $D/cover.html <<'P'
import html, os, re, sys
s = open(sys.argv[1]).read()
open(sys.argv[2], 'w').write(re.sub(r'\{\{(\w+)\}\}', lambda m: html.escape(os.environ[m[1]]), s))
P
  nice -n 19 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu --allow-file-access-from-files --hide-scrollbars --window-size=2000,2000 --virtual-time-budget=3000 --screenshot=$D/cover.png "file://$D/cover.html" 2>/dev/null
  ffmpeg -v error -y -i $D/cover.png -q:v 2 -threads 2 "$O/WhatsApp封面-$NAME.jpg"
  echo "$O/WhatsApp封面-$NAME.jpg" ;;
*) sed -n 2,9p $0; exit 1 ;;
esac
