#!/bin/zsh
# Suyen 学员见证 → 1:1（1080×1080）上下 banner 版，最长 59.5 秒。
# 用法：
#   zsh render.sh preview <横版见证.mov> "<金色大字>" <输出夹>   ← 出分镜表（6 格）给人看
#   zsh render.sh final   <横版见证.mov> "<金色大字>" <输出夹>   ← 正式渲染
# 可选环境变量：PILL（预设「学员见证」）、MAXLEN（预设 59.5）、NAME（成片名，预设 学员见证-1比1）
set -e
mode=$1; src=$2; main=$3; out=$4
[[ -z "$out" ]] && { echo "用法：zsh render.sh preview|final <影片> \"<大字>\" <输出夹>"; exit 1; }
PILL=${PILL:-学员见证}; MAXLEN=${MAXLEN:-59.5}; NAME=${NAME:-学员见证-1比1}
REPO=${0:A:h:h:h:h:h}   # 这个脚本在 <repo>/project/suyen2027conference/skills/suyen-testimonial/
PUB=$HOME/Downloads/marketing-v2/public; R=$REPO/remotion
mkdir -p "$out"; top="$out/top.png"
(cd $R && nice -n 19 npx remotion still src/index.ts TopBanner "$top" --public-dir=$PUB --log=error \
  --props="$(python3 -c 'import json,sys;print(json.dumps({"pill":sys.argv[1],"main":sys.argv[2],"sub":"","v3":True},ensure_ascii=False))' "$PILL" "$main")") 2>&1 | grep -v -e SourceHanSerif -e QimenTopV2 || true
[[ -f "$top" ]] || { echo "上 banner 没出来"; exit 1; }
# 上 220（两行版，胶囊靠左、大字放大）+ 影片 608（不裁边）+ 下 252（战略大会原图，裁掉上下空红）= 1080
TB="crop=2000:440:0:60,scale=1080:220,setsar=1,format=yuv420p"
BB="crop=2000:500:0:20,scale=1080:252,setsar=1,format=yuv420p"
BOTTOM=$PUB/suyenc/banner_bottom_v3.webp
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src")
if [[ $mode == preview ]]; then
  i=0; for f in 0.05 0.2 0.35 0.55 0.8 0.95; do i=$((i+1)); L=$(python3 -c "print(min($D,$MAXLEN)*$f)")
    ffmpeg -v error -y -ss $L -i "$src" -i "$top" -i $BOTTOM -filter_complex "[1]${TB}[t];[2]${BB}[b];[0:v]scale=1080:608,setsar=1,format=yuv420p[v];[t][v][b]vstack=inputs=3" -frames:v 1 "$out/sb$i.png"; done
  ffmpeg -v error -y -i "$out/sb1.png" -i "$out/sb2.png" -i "$out/sb3.png" -i "$out/sb4.png" -i "$out/sb5.png" -i "$out/sb6.png" \
    -filter_complex "[0][1][2][3][4][5]xstack=inputs=6:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0,scale=1620:-1" "$out/分镜表.png"
  echo "分镜表 $out/分镜表.png（单格 $out/sb3.png）"; exit 0
fi
T=$(python3 -c "print(min($D,$MAXLEN))"); FV=$(python3 -c "print(max(0,$T-0.7))"); FA=$(python3 -c "print(max(0,$T-0.8))")
O="$out/$NAME.mp4"
nice -n 19 ffmpeg -nostdin -v error -y -t $T -i "$src" -loop 1 -i "$top" -loop 1 -i $BOTTOM -filter_complex \
  "[1]${TB}[t];[2]${BB}[b];[0:v]scale=1080:608,setsar=1,format=yuv420p,fade=t=out:st=$FV:d=0.7[v];[t][v][b]vstack=inputs=3[o];[0:a]afade=t=out:st=$FA:d=0.8[a]" \
  -map "[o]" -map "[a]" -c:v libx264 -threads 2 -preset medium -crf 23 -maxrate 6M -bufsize 12M -r 30 -c:a aac -b:a 256k -movflags +faststart -t $T "$O"
echo "成片 $O  长度 $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O") 秒（原片 $D 秒）"
