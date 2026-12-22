#!/usr/bin/env python3
"""乐《过路财神》只剪剧情那一段（给 Reagan 先看）。规矩照 suyen-drama-ad 6.2：剪空白、一推一拉、
兰亭黑白字柔和阴影无描边、字幕 60px 一排、底 y=1240、画面大字、定格 0.6 秒 +「咚」。
BGM：0–4.7 秒喜剧1（欢呼），电话一响切伤感，音量 0.2。
用法：python3 cut_drama.py <happywan.mp4> <输出.mp4>      1:1 版前面加 CROP_Y=200"""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = '/Users/apple/video-editor'
FONT = f'{ROOT}/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
SFX = lambda n: f'{ROOT}/remotion/public/sfx22/{n}.mp3'
BGM = lambda n: f'{ROOT}/raw/bgm-drama/{n}.mp3'
src, out = sys.argv[1], sys.argv[2]
W = tempfile.mkdtemp(prefix='glcs-')
WHITE, CREAM = (255, 255, 255), (243, 230, 196)
F = lambda s: ImageFont.truetype(FONT, s)

# 源片的秒 [起, 止]；第三格 = 放大倍数（一推一拉盖住跳接）
KEEP = [[0.00, 4.70, 1.0], [5.40, 8.30, 1.06], [8.95, 11.70, 1.0], [11.90, 15.95, 1.06], [16.90, 19.30, 1.0]]
# 剪好之后的秒
SUBS = [
    [0.55, 2.45, '进了！八十万全部进了！'],   # 0–0.55 秒脸占满画面，没有不盖脸的位置，字等镜头拉开
    [2.50, 4.68, '十年了！终于等到这一笔！'],
    [4.95, 6.40, '陈老板，下个月的货款'],
    [6.40, 7.58, '今天要清了哦。'],
    [7.75, 8.55, '银行讲……'],
    [8.55, 10.33, '厂房那笔 loan，这个月到期。'],
    [10.45, 11.95, '爸……我澳洲的学费'],
    [11.95, 13.10, '这个礼拜要 send。'],
    [13.70, 14.38, '八十万……'],
    [14.90, 17.40, '在我户口，住了一个晚上。'],
]
HOOK = (['等了十年，八十万终于进账'], 0.60, 2.45)   # 放字幕上面一行（胸口），放顶上会盖到他抬起来的脸
FREEZE = 0.6
dur = sum(b - a for a, b, _ in KEEP)


def fit(t, size, width=940):
    while ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(t, font=F(size)) > width: size -= 4
    return size


def text(lines, size, bottom=None, top=None, last=None):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    lh = int(size * 1.32); y0 = top if top is not None else bottom - lh * len(lines)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); pos = []
    for k, t in enumerate(lines):
        x = (1080 - ds.textlength(t, font=F(size))) / 2; pos.append((x, y0 + k * lh, t))
        ds.text((x, y0 + k * lh + 5), t, font=F(size), fill=(0, 0, 0, 215))
    sh = sh.filter(ImageFilter.GaussianBlur(9)); im.alpha_composite(sh); im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    for k, (x, y, t) in enumerate(pos): d.text((x, y), t, font=F(size), fill=(last if last and k == len(pos) - 1 else WHITE))
    return im


times, pngs = [], []
for i, (a, b, t) in enumerate(SUBS):
    text([t], fit(t, 60), bottom=1240).save(f'{W}/s{i}.png'); times.append((a, b)); pngs.append(f'{W}/s{i}.png')
text(HOOK[0], fit(HOOK[0][0], 76), bottom=1150, last=CREAM).save(f'{W}/hook.png'); times.append(HOOK[1:]); pngs.append(f'{W}/hook.png')

fc = ''
for i, (a, b, z) in enumerate(KEEP):
    fc += f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale={int(1080 * z / 2) * 2}:{int(1920 * z / 2) * 2}:flags=lanczos,crop=1080:1920,setsar=1[v{i}];'
    fc += f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[a{i}];'
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(KEEP))) + f'concat=n={len(KEEP)}:v=1:a=1[kV][kA];[kV]tpad=stop_mode=clone:stop_duration={FREEZE}[b0];'
N = 5  # 前面 5 个声音输入：0 片、1 咚、2 咚（开头急拉）、3 喜剧1、4 伤感
for i, (a, b) in enumerate(times):
    fc += f"[b{i}][{N + i}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[b{i + 1}];"
last = f'[b{len(times)}]'
CY = os.environ.get('CROP_Y')   # 1:1 版：CROP_Y=200 → 从 y=200 裁 1080x1080（字幕底 1240 → 方形里 1040）
if CY: fc += f'{last}crop=1080:1080:0:{CY}[sq];'; last = '[sq]'
T = dur + FREEZE; cut = KEEP[0][1] - KEEP[0][0]
fc += (f'[kA]apad=pad_dur={FREEZE}[cap];'
       f'[1:a]adelay={int(dur * 1000)}:all=1,volume=1.4[hit];'
       f'[2:a]adelay=650:all=1,volume=0.9[hit0];'
       f'[3:a]silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{cut:.2f},volume=0.2,afade=t=out:st={cut - 0.4:.2f}:d=0.4[m1];'
       f'[4:a]silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{T - cut:.2f},volume=0.2,afade=t=in:d=0.5,afade=t=out:st={T - cut - 0.5:.2f}:d=0.5,adelay={int(cut * 1000)}:all=1[m2];'
       f'[cap][hit][hit0][m1][m2]amix=inputs=5:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
ins = ['-i', src, '-i', SFX('咚'), '-i', SFX('咚'), '-i', BGM('喜剧1'), '-i', BGM('伤感')]
for p in pngs: ins += ['-i', p]
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', last, '-map', '[ao]',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
                '-b:a', '160k', '-threads', '2', '-movflags', '+faststart', out], check=True)
print(f'好了: {out}  {T:.1f} 秒')
