#!/bin/zsh
# Marketing V2 机械步骤：剪片 → 抠像（VP9 透明 webm，关键帧密，Chrome <Video> 才不会解码出错）→ 追脸 → 成片转写
# 用法：zsh run_prep.sh 2 3 4 …    大档都在 ~/Downloads/marketing-v2（不进 repo）
set -e
H=${0:A:h}; W=~/Downloads/marketing-v2; SRC=$H/../../../../remotion/src; TOOLS=$H/../../../../tools
for n in "$@"; do
  k=epmv$(printf %02d $n); V=$W/public/suyenh/$k.mp4
  echo "== $k"
  nice -n 19 python3 $H/prep_mv.py $n
  nice -n 19 $TOOLS/subjectmatte $V $W/m_$k.mp4 >/dev/null
  nice -n 19 ffmpeg -v error -y -threads 2 -i $V -i $W/m_$k.mp4 -filter_complex "[1:v]format=gray,erosion,erosion,gblur=sigma=1.3,lutyuv=y='clip((val-28)*1.18,0,255)'[m];[0:v][m]alphamerge,format=yuva420p[v]" \
    -map "[v]" -an -c:v libvpx-vp9 -pix_fmt yuva420p -deadline good -cpu-used 4 -row-mt 1 -g 15 -b:v 8M -auto-alt-ref 0 $W/public/suyenh/pf/$k.webm
  nice -n 19 $TOOLS/facetrack $V $W/face_$k.json >/dev/null
  python3 - $W/face_$k.json $SRC $k <<'PY'
import json, sys
d = json.load(open(sys.argv[1])); S, k = sys.argv[2], sys.argv[3]
def sm(v, n=7):
    h = n // 2; return [round(sum(v[max(0, i - h):i + h + 1]) / len(v[max(0, i - h):i + h + 1]), 1) for i in range(len(v))]
x, y = sm(d['x']), sm(d['y'])
json.dump({'x': x, 'y': y}, open(f'{S}/suyenh-face-{k}.json', 'w'))
json.dump({'x': x, 'y': [round(v + 150, 1) for v in y]}, open(f'{S}/suyenh-track-{k}.json', 'w'))
print(f'{k} 脸 x {min(x):.0f}–{max(x):.0f} y {min(y):.0f}–{max(y):.0f}')
PY
  nice -n 19 ffmpeg -v error -y -i $V -vn -ac 1 -ar 16000 $W/$k.wav
  nice -n 19 uvx --offline --from mlx-whisper mlx_whisper $W/$k.wav --model mlx-community/whisper-large-v3-turbo --output-format json --output-dir $W \
    --word-timestamps True --condition-on-previous-text False --language zh --initial-prompt "以下是简体中文的句子。林舒苑，奇门遁甲，奇门八神，值符，丁未年，财库，犯太岁。" >/dev/null 2>&1
  echo "$k 好了"
done
