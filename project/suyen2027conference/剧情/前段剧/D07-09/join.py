#!/usr/bin/env python3
"""D07–D09 1:1 整支：剧情（1:1）→ 闪白 + 刷一下 → 老师重点 → 叠化 → 老师 CTA（照《过路财神》join_v5.py）。
老师片段都已经是 1:1 有上下 banner 的；BANNER 有给就把新的上 banner 盖在所有老师段上。
用法：python3 join.py <D07|D08|D09> <剧情-1比1.mp4> <输出.mp4>"""
import os, subprocess, sys

S = '/private/tmp/claude-501/s/887709631332/scratchpad'
DL = os.path.expanduser('~/Downloads/剧情广告-上下banner')
V5, V10, V11 = f'{S}/v5/v5.mp4', f'{S}/drive/v10.mp4', f'{S}/drive/v11.mp4'
EP = {
    # Video 10：0–14.25「后悔十倍的决定……刑冲破害……丑未戌子」→ 跳过介绍 → 29.70–45.10 CTA（45.1 后面有一句「拜拜」）
    'D07': dict(parts=[(V10, 0.00, 14.25), (V10, 29.70, 45.10)], banner=None),
    # Video 11：0–17.50「合作机会变多……你要如何分辨和看清」→ 跳过介绍 → 27.30–41.95 CTA
    'D08': dict(parts=[(V11, 0.00, 17.50), (V11, 27.30, 41.95)], banner=None),
    # C0018 做成的 1:1（c18_square.py）→ Video 5 CTA 30.80–43.80（30.8–31.27 是合照，画面用她第一格定住）
    'D09': dict(parts=[(f'{DL}/D09-双十一/c18-1比1.mp4', 0, 15.64), (V5, 30.80, 43.80, 31.27)], banner=f'{DL}/D09-双十一/top-D09.png'),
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
