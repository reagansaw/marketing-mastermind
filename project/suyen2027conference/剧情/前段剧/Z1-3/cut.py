#!/usr/bin/env python3
"""Z1–Z3 剧情段（照《过路财神》cut_drama.py）：剪空白、一推一拉盖跳接、兰亭黑白字柔和阴影、画面大字、定格 0.6 秒 +「咚」、
前段 BGM（欢乐/紧张）→ 反转那一刻切伤感，音量 0.2，loudnorm −14。直接出 1:1（从 9:16 裁 CROP_Y 起 1080 高）。
字幕写原片（HappyWan）的秒，自动换算成剪好的秒。
用法：python3 cut.py <Z1|Z2|Z3> <happywan.mp4> <输出-1比1.mp4>"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = '/Users/apple/video-editor'
FONT = f'{ROOT}/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
SFX = lambda n: f'{ROOT}/remotion/public/sfx22/{n}.mp3'
BGM = lambda n: f'{ROOT}/raw/bgm-drama/{n}.mp3'
WHITE, CREAM = (255, 255, 255), (243, 230, 196)
F = lambda s: ImageFont.truetype(FONT, s)

EP = {
    'Z2': dict(  # 《跨年前》HappyWan 720p 1:1（MAGI 被挡）
        keep=[[0, 8.25, 1.0], [8.50, 11.10, 1.0], [11.10, 12.75, 1.25], [12.75, 15.0, 1.0]],
        subs=[(0.02, 3.12, '属鼠、牛、羊、狗的，明年犯太岁，'), (3.12, 4.50, '跨年要小心啊！'), (4.55, 6.04, '他就属狗咯。'),
              (6.10, 8.15, '快到了啦，再撑一下……'), (8.60, 9.32, '老公！'), (9.32, 11.05, '好好好，停一下……'),
              (12.80, 13.86, '换人开啦，'), (13.86, 14.95, '人比较重要。')],
        hook=('跨年前，先帮家人看一眼', 0.1, 3.1), turn=8.50, bgm=('TemptScandal', '伤感'), crop=200,
        extra=[('你家有几个属鼠牛羊狗？', 0, 950, 3.2, 8.0)]),
    'Z3': dict(  # 《还剩多少》MAGI-2 1:1（改在公司办公室）
        keep=[[0, 2.60, 1.0], [2.85, 5.05, 1.0], [5.40, 7.75, 1.0], [8.90, 12.15, 1.06], [12.60, 15.0, 1.0]],
        subs=[(0.40, 2.45, '今年赚的钱，户口还剩多少？'), (2.95, 4.98, '生意不错咯……就是月底紧。'), (5.50, 6.80, '客户那笔三十万呢？'),
              (6.90, 7.70, '还没收到……'), (9.60, 10.80, '阿明又来问两万……'), (11.20, 12.10, '车子也要修。'),
              (12.85, 14.95, '赚得到，就是留不住。')],
        hook=('今年赚的钱，还剩多少？', 0.1, 2.6), turn=8.90, bgm=('TemptScandal', '伤感'), crop=200,
        extra=[('① 月底还是紧', 60, 800, 3.6, 10.2), ('② 钱收不回来', 60, 880, 6.4, 10.2), ('③ 一有钱就要花', 60, 960, 9.6, 10.2)]),
    'Z1': dict(  # 《看年份》MAGI-2 1:1
        keep=[[0, 4.10, 1.0], [4.30, 7.05, 1.06], [7.85, 9.45, 1.0], [10.20, 11.35, 1.06], [12.10, 15.0, 1.0]],
        subs=[(0.05, 2.98, '1982、1984、1985、1991 年出世的，'), (2.98, 4.08, '2027 犯太岁！'), (4.40, 5.16, '我 85 年的……'),
              (5.30, 6.94, '我老公 91 的……'), (8.30, 9.34, 'boss，你几年的？'), (10.50, 11.30, '……82 年。'),
              (12.30, 13.50, '那明年开分行……'), (13.90, 14.95, '还开不开？')],
        hook=('', 0, 0), turn=10.20, bgm=('喜剧1', '伤感'), crop=200,
        extra=[('1982', 76, 950, 0.15, 0.65), ('1982 · 1984', 76, 950, 0.65, 1.15), ('1982 · 1984 · 1985', 76, 950, 1.15, 1.65),
               ('1982 · 1984 · 1985 · 1991', 76, 950, 1.65, 3.40), ('鼠 · 牛 · 羊 · 狗', 80, 950, 3.40, 6.40)]),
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
if h:
    text([h], fit(h, 76), bottom=CY + 950, last=CREAM).save(f'{W}/hook.png'); times.append((ha, hb)); pngs.append(f'{W}/hook.png')
# 多层大字（剪好的秒）：(字, 字号, 底边离方形顶, 开始, 结束)。字号 0 = 跟 hook 一样
for j, (t, sz, bt, a, b) in enumerate(C.get('extra', [])):
    text([t], fit(t, sz or 76), bottom=CY + bt, last=CREAM).save(f'{W}/x{j}.png'); times.append((a, b)); pngs.append(f'{W}/x{j}.png')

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
