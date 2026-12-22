#!/usr/bin/env python3
"""W3《借三个月》的老师重点：[别人求救，你救不救] (C0027) 11.45–36.25（别人求救……再决定出手），1.1 倍，
放进 Video 5 的 1:1 版式（上 banner 0–196 / 中间 16:9 影片 196–804 不裁 / 下 banner 804–1080），加字幕。
上下 banner 用 Video 5 第 35 秒那一格当底（静态），上 banner 的字另外由 top_banner2.py 的 PNG 盖。
用法：python3 c27_square.py <C0027.MP4> <Video 5.mp4> <输出.mp4>"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

c27, v5, out = sys.argv[1:4]
FONT = '/Users/apple/video-editor/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
A, B, SP = 11.45, 36.25, 1.1
W = tempfile.mkdtemp(prefix='c27-')
# 原片秒（照她讲的；开头的「真假混／有一种局」不要，结尾的「正能量」不要）
SUBS = [(11.60, 12.92, '别人求救'), (12.92, 16.20, '你要不要拿公司的钱去救呢？'), (16.90, 19.68, '一句「只有你能够帮到我」'),
        (19.68, 23.38, '可能会让你赔上整个团队的薪水'), (23.90, 26.24, '这一次的奇门战略大会'), (26.24, 29.70, '我会从年度格局来谈风险'),
        (29.90, 32.10, '带你先看代价'), (32.10, 33.92, '划清界限'), (33.92, 36.25, '再决定出手')]
F = ImageFont.truetype(FONT, 46)

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '35', '-i', v5, '-frames:v', '1', f'{W}/plate.png'], check=True)
pngs = []
for i, (a, b, t) in enumerate(SUBS):
    im = Image.new('RGBA', (1080, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = (1080 - d.textlength(t, font=F)) / 2; y = 786 - 60
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x, y + 4), t, font=F, fill=(0, 0, 0, 230), stroke_width=3, stroke_fill=(0, 0, 0, 230))
    sh = sh.filter(ImageFilter.GaussianBlur(7)); im.alpha_composite(sh); im.alpha_composite(sh)
    ImageDraw.Draw(im).text((x, y), t, font=F, fill=(255, 255, 255))
    im.save(f'{W}/s{i}.png'); pngs.append(f'{W}/s{i}.png')

T = (B - A) / SP
fc = (f'[0:v]trim={A}:{B},setpts=(PTS-STARTPTS)/{SP},fps=30,scale=1080:608:flags=lanczos,setsar=1[m];'
      f'[1:v]scale=1080:1080,setsar=1[p];[p][m]overlay=0:196[b0];')
for i, (a, b, _) in enumerate(SUBS):
    fc += f"[b{i}][{2 + i}:v]overlay=0:0:enable='between(t,{(a - A) / SP:.3f},{(b - A) / SP:.3f})'[b{i + 1}];"
fc += (f'[b{len(SUBS)}]format=yuv420p[vo];'
       f'[0:a]atrim={A}:{B},asetpts=PTS-STARTPTS,atempo={SP},afade=t=in:d=0.03,afade=t=out:st={T - 0.05:.3f}:d=0.05,aresample=48000[ao]')
ins = ['-i', c27, '-loop', '1', '-i', f'{W}/plate.png']
for p in pngs: ins += ['-loop', '1', '-i', p]
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y', '-threads', '2'] + ins + ['-filter_complex', fc, '-map', '[vo]', '-map', '[ao]',
                '-t', f'{T:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
                '-b:a', '192k', '-threads', '2', out], check=True)
print(f'好了: {out}  {T:.2f} 秒')
