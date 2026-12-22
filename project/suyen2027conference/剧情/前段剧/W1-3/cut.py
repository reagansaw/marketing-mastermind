#!/usr/bin/env python3
"""W1–W3 剧情段（照《过路财神》cut_drama.py）：剪空白、一推一拉盖跳接、兰亭黑白字柔和阴影、画面大字、定格 0.6 秒 +「咚」、
前段 BGM（欢乐/紧张）→ 反转那一刻切伤感，音量 0.2，loudnorm −14。直接出 1:1（从 9:16 裁 CROP_Y 起 1080 高）。
字幕写原片（HappyWan）的秒，自动换算成剪好的秒。
用法：python3 cut.py <W1|W2|W3> <happywan.mp4> <输出-1比1.mp4>"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = '/Users/apple/video-editor'
FONT = f'{ROOT}/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
SFX = lambda n: f'{ROOT}/remotion/public/sfx22/{n}.mp3'
BGM = lambda n: f'{ROOT}/raw/bgm-drama/{n}.mp3'
WHITE, CREAM = (255, 255, 255), (243, 230, 196)
F = lambda s: ImageFont.truetype(FONT, s)

EP = {
    'W1': dict(  # 《钱去哪了》HappyWan 9:16（MAGI-2 两次被安全审查挡）
        keep=[[0, 2.85, 1.0], [3.85, 5.95, 1.06], [6.25, 9.85, 1.0], [11.95, 15.0, 1.06]],
        subs=[(0.05, 1.34, '生意这么好，'), (1.40, 2.80, '户口怎么只剩三千？'), (3.90, 5.90, '钱有啦……都在外面。'),
              (6.30, 8.45, '这个欠半年，这个欠一年……'), (8.50, 9.80, '加起来四十万？！'), (12.00, 13.20, '赚是有赚，'),
              (13.30, 14.95, '就是拿不回来。')],
        hook=('生意很好，钱去哪了？', 0.50, 2.75), turn=3.85, bgm=('TemptScandal', '伤感'), crop=40),
    'W2': dict(  # 《全家犯太岁》HappyWan 9:16
        keep=[[0, 4.55, 1.0], [4.55, 8.50, 1.0], [8.60, 11.85, 1.06], [12.35, 15.0, 1.0]],
        subs=[(0.05, 1.00, '哎哟！'), (1.50, 3.32, '属鼠、属牛、属羊、属狗，'), (3.32, 4.50, '今年犯太岁！'),
              (4.80, 7.20, '我属羊……阿弟属鼠……'), (7.30, 8.45, '你属牛的嘛！'), (8.60, 10.78, '我……昨天才 sign 了那个'),
              (10.78, 11.80, '五十万的 project 咧。'), (12.50, 14.90, '那现在要躲，还是要拼？')],
        hook=('属鼠、牛、羊、狗的，先看这支', 0.40, 2.90), turn=8.60, bgm=('喜剧1', '伤感'), crop=100),
    'W3': dict(  # 《借三个月》MAGI-2 1:1 第二次（第一次两只手各一支手机，提示词改成只有一支）
        keep=[[0, 2.75, 1.0], [2.95, 4.98, 1.06], [5.25, 7.70, 1.0], [8.40, 12.40, 1.06], [13.40, 15.10, 1.0]],
        subs=[(0.05, 2.68, 'boss，这个月的薪水……不够发。'), (3.00, 3.72, '怎么会？'), (3.90, 4.95, '上个月还有的！'),
              (5.30, 7.65, '你转了十五万给你那个老同学咯。'), (9.30, 11.06, '阿 Wai……接电话啦……'), (11.06, 12.38, '他讲三个月就还……'),
              (13.50, 15.05, '一句「只有你能帮我」……')],
        hook=('薪水发不出，钱借给了老同学', 0.50, 2.65), turn=5.25, bgm=('TemptScandal', '伤感'), crop=200),
}
ep, src, out = sys.argv[1:4]
C = EP[ep]; KEEP = C['keep']; CY = C['crop']
W = tempfile.mkdtemp(prefix=f'{ep}-')
wh = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src]).decode().split(',')
SQ = int(wh[0]) == int(wh[1])
FREEZE = 0.6
dur = sum(b - a for a, b, _ in KEEP)


def m(t):  # 原片秒 → 剪好的秒（落在剪掉的空白里就贴到下一段开头）
    acc = 0
    for a, b, _ in KEEP:
        if t < a: return acc
        if t <= b: return acc + t - a
        acc += b - a
    return acc


def fit(t, size, width=940):
    while ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(t, font=F(size)) > width: size -= 4
    return size


def text(lines, size, bottom, last=None):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    lh = int(size * 1.32); y0 = bottom - lh * len(lines)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); pos = []
    for k, t in enumerate(lines):
        x = (1080 - ds.textlength(t, font=F(size))) / 2; pos.append((x, y0 + k * lh, t))
        ds.text((x, y0 + k * lh + 5), t, font=F(size), fill=(0, 0, 0, 215))
    sh = sh.filter(ImageFilter.GaussianBlur(9)); im.alpha_composite(sh); im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    for k, (x, y, t) in enumerate(pos): d.text((x, y), t, font=F(size), fill=(last if last and k == len(pos) - 1 else WHITE))
    return im


times, pngs = [], []
for i, (a, b, t) in enumerate(C['subs']):
    s, e = m(a), m(b)
    if e - s < 0.2: continue
    text([t], fit(t, 60), bottom=CY + 1040).save(f'{W}/s{i}.png'); times.append((s, e)); pngs.append(f'{W}/s{i}.png')
h, ha, hb = C['hook']
text([h], fit(h, 76), bottom=CY + 950, last=CREAM).save(f'{W}/hook.png'); times.append((ha, hb)); pngs.append(f'{W}/hook.png')

fc = ''
for i, (a, b, z) in enumerate(KEEP):
    if SQ:  # MAGI-2 直接出 1:1：放大后裁回 1080 方形，再垫进 1080×1920 的 CY 位置（字幕座标照旧）
        fc += f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale={int(1080 * z / 2) * 2}:{int(1080 * z / 2) * 2}:flags=lanczos,crop=1080:1080,pad=1080:1920:0:{CY},setsar=1[v{i}];'
    else:
        fc += f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale={int(1080 * z / 2) * 2}:{int(1920 * z / 2) * 2}:flags=lanczos,crop=1080:1920,setsar=1[v{i}];'
    fc += f'[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b - a - 0.03:.3f}:d=0.03[a{i}];'
fc += ''.join(f'[v{i}][a{i}]' for i in range(len(KEEP))) + f'concat=n={len(KEEP)}:v=1:a=1[kV][kA];[kV]tpad=stop_mode=clone:stop_duration={FREEZE}[b0];'
N = 5  # 0 片、1 咚（定格）、2 咚（开头急拉）、3 前段 BGM、4 伤感
for i, (a, b) in enumerate(times):
    fc += f"[b{i}][{N + i}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[b{i + 1}];"
fc += f'[b{len(times)}]crop=1080:1080:0:{CY}[sq];'
T = dur + FREEZE; cut = m(C['turn'])
fc += (f'[kA]apad=pad_dur={FREEZE}[cap];'
       f'[1:a]adelay={int(dur * 1000)}:all=1,volume=1.4[hit];'
       f'[2:a]adelay=650:all=1,volume=0.9[hit0];'
       f'[3:a]silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{cut:.2f},volume=0.2,afade=t=out:st={max(cut - 0.4, 0):.2f}:d=0.4[m1];'
       f'[4:a]silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{T - cut:.2f},volume=0.2,afade=t=in:d=0.5,afade=t=out:st={T - cut - 0.5:.2f}:d=0.5,adelay={int(cut * 1000)}:all=1[m2];'
       f'[cap][hit][hit0][m1][m2]amix=inputs=5:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[ao]')
ins = ['-i', src, '-i', SFX('咚'), '-i', SFX('咚'), '-i', BGM(C['bgm'][0]), '-i', BGM(C['bgm'][1])]
for p in pngs: ins += ['-loop', '1', '-i', p]
subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', fc, '-map', '[sq]', '-map', '[ao]', '-t', f'{T:.3f}',
                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-ar', '48000', '-ac', '2',
                '-b:a', '192k', '-threads', '2', '-movflags', '+faststart', out], check=True)
print(f'好了: {out}  {T:.1f} 秒')
