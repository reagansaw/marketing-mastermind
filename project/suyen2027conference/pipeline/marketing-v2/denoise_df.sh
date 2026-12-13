#!/bin/zsh
# Reagan 12-10：外面嘈杂声一定要消掉 → 剪好的 epmvNN.mp4 声音再过一次 DeepFilterNet3（AI 降噪），画面不动。
# 原档备份在 public/suyenh/orig/（第一次才备份）。用法：zsh denoise_df.sh 01 02 …
W=~/Downloads/marketing-v2; S=$W/public/suyenh; D=$W/dn; mkdir -p $S/orig $D/out
for k in "$@"; do
  [ -f $S/orig/epmv$k.mp4 ] || cp $S/epmv$k.mp4 $S/orig/epmv$k.mp4
  ffmpeg -v error -y -i $S/orig/epmv$k.mp4 -vn -ac 1 -ar 48000 $D/epmv$k.wav
  nice -n 19 uvx --offline -p 3.11 --from deepfilternet==0.5.6 --with torch==2.1.2 --with torchaudio==2.1.2 --with soundfile deepFilter $D/epmv$k.wav -o $D/out >/dev/null 2>&1 || { echo "$k 降噪失败"; continue; }
  nice -n 19 ffmpeg -v error -y -i $S/orig/epmv$k.mp4 -i $D/out/epmv${k}_DeepFilterNet3.wav -map 0:v -map 1:a -c:v copy -af apad -c:a aac -b:a 256k -ar 48000 -ac 1 -shortest -movflags +faststart $S/epmv$k.tmp.mp4 && mv $S/epmv$k.tmp.mp4 $S/epmv$k.mp4
  a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $S/orig/epmv$k.mp4); b=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $S/epmv$k.mp4)
  echo "$k 好了 $a → $b 秒"
done
