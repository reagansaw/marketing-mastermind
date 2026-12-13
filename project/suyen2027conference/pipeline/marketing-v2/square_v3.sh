#!/bin/zsh
# 横版成片 → 1:1 上下 banner（v3：上 banner 去云，下 banner 原图）。用法：zsh square_v3.sh NN "金色胶囊" "金色大字" ["红色胶囊"]
# 12-12 Reagan：一律两行（不给红色胶囊 → TwoLine 版，字更大，crop 2000:363:0:104）
W=~/Downloads/marketing-v2; k=$1
cd /Users/apple/video-editor/remotion && nice -n 19 npx remotion still src/index.ts TopBanner $W/stills/top$k.png --public-dir=$W/public --log=error \
  --props="$(python3 -c 'import json,sys;print(json.dumps({"pill":sys.argv[1],"main":sys.argv[2],"sub":(sys.argv[3] if len(sys.argv)>3 else ""),"v3":True},ensure_ascii=False))' "$2" "$3" ${4:+"$4"})" || exit 1
C=${4:+2000:386:0:84}; C=${C:-2000:363:0:104}
M=$(ls $W/Suyen-MarketingV2-$k-*-样片v2.mp4 | grep -v 手机); O=${M/样片v2.mp4/1比1.mp4}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$M")
nice -n 19 ffmpeg -nostdin -v error -y -i "$M" -loop 1 -i $W/stills/top$k.png -loop 1 -i $W/public/suyenc/banner_bottom_v3.webp -filter_complex \
  "[1]crop=$C,scale=1080:196,setsar=1,format=yuv420p[t];[2]crop=2000:530:0:0,scale=1080:276,setsar=1,format=yuv420p[b];[0:v]scale=1080:608,setsar=1,format=yuv420p[v];[t][v][b]vstack=inputs=3[o]" \
  -map "[o]" -map 0:a -c:v libx264 -threads 2 -preset medium -crf 23 -maxrate 6M -bufsize 12M -r 30 -c:a copy -movflags +faststart -t $D "$O" && echo "1比1 $k 好了 $O"
