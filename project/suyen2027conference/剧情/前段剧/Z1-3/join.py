#!/usr/bin/env python3
"""Z1–Z3 1:1 整支：剧情（1:1）→ 闪白 + 刷一下 → 老师重点 → 叠化 → 老师 CTA（照《过路财神》join_v5.py）。
老师片段都已经是 1:1 有上下 banner 的；BANNER 有给就把新的上 banner 盖在所有老师段上。
用法：python3 join.py <Z1|Z2|Z3> <剧情-1比1.mp4> <输出.mp4>"""
import os, subprocess, sys

DL = os.path.expanduser('~/Downloads/剧情广告-上下banner')
SRC = f'{DL}/src'
V1, V2, V5 = f'{SRC}/Video1-身弱-MarketingVideo1.mp4', f'{SRC}/Video2-犯太岁-MarketingVideo2.mp4', f'{SRC}/Video5.mp4'
EP = {
    # 对号入座（12-18）：Z1、Z2 接 Video 2 犯太岁，Z3 接 Video 1 身弱；上 banner 整条盖掉原本三行（用 Video 5 两行底，top_banner2.py 预览图）
    'Z1': dict(parts=[(V2, 0.00, 22.45), (V2, 32.95, 43.75, 33.37)], banner=f'{DL}/Z1-看年份/top-Z1.png'),
    'Z2': dict(parts=[(V2, 0.00, 22.45), (V2, 32.95, 43.75, 33.37)], banner=f'{DL}/Z2-跨年前/top-Z2.png'),
    'Z3': dict(parts=[(V1, 0.00, 13.95), (V1, 24.55, 41.95, 25.00)], banner=f'{DL}/Z3-还剩多少/top-Z3.png'),
}
ep, drama, out = sys.argv[1:4]
cfg = EP[ep]
SFX = '/Users/apple/video-editor/remotion/public/sfx22/回忆-刷一下.mp3'
X1, X2 = 0.4, 0.25
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

srcs = []
for p in cfg['parts']:
    if p[0] not in srcs: srcs.append(p[0])
ins = ['-i', drama, '-i', SFX] + sum((['-i', s] for s in srcs), [])
BI = None
if cfg['banner']: BI = len(srcs) + 2; ins += ['-loop', '1', '-i', cfg['banner']]

d1 = dur(drama)
fc = '[0:v]fps=30,scale=1080:1080,format=yuv420p,setsar=1,settb=AVTB[d];[0:a]aresample=48000[da];'
if BI: fc += f'[{BI}:v]split={len(cfg["parts"])}' + ''.join(f'[tb{i}]' for i in range(len(cfg['parts']))) + ';'
lens = []
for i, p in enumerate(cfg['parts']):
    f, a, b = p[:3]; va = p[3] if len(p) > 3 else a; k = srcs.index(f) + 2
    pad = f',tpad=start_mode=clone:start_duration={va - a:.3f}' if va > a else ''
    fc += f'[{k}:v]trim={va}:{b},setpts=PTS-STARTPTS{pad},fps=30,scale=1080:1080,format=yuv420p,setsar=1[r{i}];'
    fc += (f'[r{i}][tb{i}]overlay=0:0,format=yuv420p,settb=AVTB[t{i}];' if BI else f'[r{i}]settb=AVTB[t{i}];')
    fc += f'[{k}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[ta{i}];'
    lens.append(b - a)
o1 = d1 - X1; offs = [o1]
for L in lens[:-1]: offs.append(offs[-1] + L - X2)
total = d1 + sum(lens) - X1 - X2 * (len(lens) - 1)
fc += f'[d][t0]xfade=transition=fadewhite:duration={X1}:offset={o1:.3f}[x0];[da][ta0]acrossfade=d={X1}:c1=tri:c2=tri[y0];'
for i in range(1, len(lens)):
    fc += (f'[x{i - 1}][t{i}]xfade=transition=fade:duration={X2}:offset={offs[i]:.3f}[x{i}];'
           f'[y{i - 1}][ta{i}]acrossfade=d={X2}:c1=tri:c2=tri[y{i}];')
n = len(lens) - 1
fc += (f'[1:a]adelay={int((o1 - 0.15) * 1000)}:all=1,volume=0.9[sw];'
       f'[y{n}][sw]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', f'[x{n}]', '-map', '[ao]',
                '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30',
                '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k', '-threads', '2', '-movflags', '+faststart', out], check=True)
print(f'好了: {out}  剧情 {d1:.1f}s + 老师 ' + ' + '.join(f'{L:.1f}s' for L in lens) + f' = {total:.1f}s')
