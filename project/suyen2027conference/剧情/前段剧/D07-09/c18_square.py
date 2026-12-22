#!/usr/bin/env python3
"""D09《双十一》的老师重点：[做了 20 年的老板] (C0018) 16.60–33.80（老顾客越来越少……带你审视转型方向），1.1 倍，
放进 Video 5 的 1:1 版式（上 banner 0–196 / 中间 16:9 影片 196–804 不裁 / 下 banner 804–1080），加字幕。
上下 banner 用 Video 5 第 35 秒那一格当底（静态），上 banner 的字另外由 top_banner2.py 的 PNG 盖。
用法：python3 c18_square.py <C0018.MP4> <Video 5.mp4> <输出.mp4>"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

c18, v5, out = sys.argv[1:4]
FONT = '/Users/apple/video-editor/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
A, B, SP = 16.60, 33.80, 1.1
W = tempfile.mkdtemp(prefix='c18-')
# 原片秒（字是照她讲的，whisper 的「盾甲」改回「遁甲」）
SUBS = [(16.70, 18.70, '老顾客越来越少'), (18.90, 20.70, '利润越来越薄'), (20.80, 23.64, '你应该继续守，还是转型？'),
        (23.64, 27.30, '那这一次的奇门遁甲战略大会'), (27.40, 30.60, '我会用年度的趋势预测'), (30.70, 33.80, '来带你审视转型方向')]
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
ins = ['-i', c18, '-loop', '1', '-i', f'{W}/plate.png']
for p in pngs: ins += ['-loop', '1', '-i', p]
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y', '-threads', '2'] + ins + ['-filter_complex', fc, '-map', '[vo]', '-map', '[ao]',
                '-t', f'{T:.3f}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
                '-b:a', '192k', '-threads', '2', out], check=True)
print(f'好了: {out}  {T:.2f} 秒')
