#!/usr/bin/env python3
"""乐《过路财神》1:1 整支：剧情（1:1）→ 闪白 + 刷一下 → Video 5 重点（0–20.3）→ 叠化 → Video 5 CTA（30.8–43.8）。
Video 5（Drive「Video 5.mp4」）本身已经有上下 banner 和 BGM，所以 banner 自然只在老师出现才有。
跳过 20.3–30.8 的自我介绍（Reagan：拿最大的重点，整支 1 分钟内）。
12-15 Reagan：不讲水命人 → 老师从 4.05 的「财运到（「但」在 3.86–4.04），不等于你抓得住」开始（拿掉「2027 年丁未水命人走财运。但」），
片里字幕的「但」字抹掉；上 banner 换成一行「财运来了，不等于你抓得住」（make_top_banner.py 做的 PNG）。
用法：python3 join_v5.py <剧情-1比1.mp4> <Video 5.mp4> <上banner.png> <输出.mp4>"""
import subprocess, sys

drama, v5, top, out = sys.argv[1:5]
SFX = '/Users/apple/video-editor/remotion/public/sfx22/回忆-刷一下.mp3'
PARTS = [(4.05, 20.05), (30.80, 43.80)]   # Video 5 的秒；切点都在没讲话的地方（-30 dB 以下）；20.1 起就溶进舞台画面，所以 20.05 收
VSTART = {1: 31.27}   # CTA 那段画面从 31.27 开始（30.8–31.27 是「突破瓶颈」合照，Reagan 不要）；前面用她第一格定住补满，声音照样从 30.8 起，口型不跑
DAN = (371, 738, 34, 36, 6.62)   # 片里字幕「但」字的框 x y w h，到 Video 5 的 6.62 秒字幕换句
TAIL = {0: 0.30}   # 「财来财去」的「去」在 19.84–19.98，叠化 0.25 秒会把它淡掉 → 讲完后补 0.3 秒（画面定格、声音静音），叠化落在补的这段
X1, X2 = 0.4, 0.25                          # 剧情 → 老师 闪白；两段老师之间叠化
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
d1 = dur(drama); dA = PARTS[0][1] - PARTS[0][0] + TAIL.get(0, 0); dB = PARTS[1][1] - PARTS[1][0]
o1 = d1 - X1; o2 = o1 + dA - X2; total = d1 + dA + dB - X1 - X2
fc = f'[0:v]fps=30,format=yuv420p,setsar=1,settb=AVTB[d];[0:a]aresample=48000[da];[3:v]split=2[tb0][tb1];'
for i, (a, b) in enumerate(PARTS):
    va = VSTART.get(i, a); pad = f',tpad=start_mode=clone:start_duration={va - a:.3f}' if va > a else ''
    fc += (f'[1:v]trim={va}:{b},setpts=PTS-STARTPTS{pad}{f',tpad=stop_mode=clone:stop_duration={TAIL[i]}' if i in TAIL else ''},fps=30,scale=1080:1080,format=yuv420p,setsar=1[r{i}];'
           + (f"[r{i}]delogo=x={DAN[0]}:y={DAN[1]}:w={DAN[2]}:h={DAN[3]}:enable='lt(t,{DAN[4] - a:.2f})'[r{i}d];" if i == 0 else f'[r{i}]null[r{i}d];')
           + f'[r{i}d][tb{i}]overlay=0:0,format=yuv420p,settb=AVTB[t{i}];'
           f'[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000{f',apad=pad_dur={TAIL[i]}' if i in TAIL else ''}[ta{i}];')
fc += (f'[d][t0]xfade=transition=fadewhite:duration={X1}:offset={o1:.3f}[x1];[x1][t1]xfade=transition=fade:duration={X2}:offset={o2:.3f}[vo];'
       f'[da][ta0]acrossfade=d={X1}:c1=tri:c2=tri[y1];[y1][ta1]acrossfade=d={X2}:c1=tri:c2=tri[voice];'
       f'[2:a]adelay={int((o1 - 0.15) * 1000)}:all=1,volume=0.9[sw];'
       f'[voice][sw]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y', '-i', drama, '-i', v5, '-i', SFX, '-loop', '1', '-i', top, '-filter_complex', fc,
                '-map', '[vo]', '-map', '[ao]', '-t', f'{total:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
                '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2', '-b:a', '192k', '-threads', '2', '-movflags', '+faststart', out], check=True)
print(f'好了: {out}  剧情 {d1:.1f}s + 重点 {dA:.1f}s + CTA {dB:.1f}s = {total:.1f}s')
