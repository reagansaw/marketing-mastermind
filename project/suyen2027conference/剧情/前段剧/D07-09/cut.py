#!/usr/bin/env python3
"""D07–D09 剧情段（照《过路财神》cut_drama.py）：剪空白、一推一拉盖跳接、兰亭黑白字柔和阴影、画面大字、定格 0.6 秒 +「咚」、
前段 BGM（欢乐/紧张）→ 反转那一刻切伤感，音量 0.2，loudnorm −14。直接出 1:1（从 9:16 裁 CROP_Y 起 1080 高）。
字幕写原片（HappyWan）的秒，自动换算成剪好的秒。
用法：python3 cut.py <D07|D08|D09> <happywan.mp4> <输出-1比1.mp4>"""
import subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = '/Users/apple/video-editor'
FONT = f'{ROOT}/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
SFX = lambda n: f'{ROOT}/remotion/public/sfx22/{n}.mp3'
BGM = lambda n: f'{ROOT}/raw/bgm-drama/{n}.mp3'
WHITE, CREAM = (255, 255, 255), (243, 230, 196)
F = lambda s: ImageFont.truetype(FONT, s)

EP = {
    'D07': dict(  # 怒《赢了官司》
        keep=[[0.00, 9.85, 1.0], [10.35, 12.75, 1.06], [14.55, 16.25, 1.0], [17.95, 19.75, 1.06]],
        subs=[(0.46, 2.95, '赢了！两年，终于赢了！'), (2.96, 4.25, '林老板……'), (4.30, 6.28, '他们公司，上个月已经清盘了。'),
              (6.30, 7.65, '判他赔八十万咯！'), (7.70, 9.85, '清盘了，一分钱都拿不回来。'), (10.46, 11.85, '还有……我们的律师费'),
              (11.90, 12.75, '三十八万。'), (15.14, 16.25, '赢了官司……'), (18.46, 19.75, '输了身家。')],
        hook=('打了两年官司，终于赢了', 0.50, 2.90), turn=2.95, bgm=('喜剧1', '伤感'), crop=200),
    'D08': dict(  # 怒《白纸黑字》
        keep=[[0.95, 10.00, 1.0], [11.35, 15.40, 1.06], [16.85, 19.85, 1.0]],
        subs=[(1.30, 3.05, '告！告到他赔为止！'), (3.08, 4.20, '黄老板，'), (4.24, 5.48, '这份合约……你有看过吗？'),
              (5.50, 6.70, '当然 sign 啦！'), (6.76, 8.10, '十年兄弟咯！'), (8.12, 8.78, '第十二条，'), (8.80, 10.00, '你自己 sign 的。'),
              (11.56, 13.40, '所有亏损……由你负责。'), (14.18, 15.40, '两百万……'), (17.14, 18.20, '钱他拿，'), (18.26, 19.85, '死猫我吃？')],
        hook=('十年兄弟，要告到他赔', 0.40, 2.10), turn=8.12, bgm=('TemptScandal', '伤感'), crop=200),
    'D09': dict(  # 哀《双十一》
        keep=[[0.00, 2.85, 1.0], [3.85, 6.30, 1.06], [7.90, 15.15, 1.0], [15.95, 17.35, 1.06], [18.05, 19.85, 1.0]],
        subs=[(0.50, 2.80, '爆单了！三千张！'), (4.26, 6.28, '明天再请两个人来 pack！'), (8.48, 9.48, '咦？怎么停了？'),
              (10.12, 10.85, '平台讲……'), (10.90, 12.78, '我们的店，要审核。'), (12.80, 13.96, '审核几时好？'),
              (13.98, 15.10, '那些钱咧？'), (16.22, 17.35, '八年的店……'), (18.30, 19.85, '一个 email 就没了。')],
        hook=('双十一，八年网店第一次爆单', 0.55, 2.75), turn=7.90, bgm=('喜剧1', '伤感'), crop=200),
}
ep, src, out = sys.argv[1:4]
C = EP[ep]; KEEP = C['keep']; CY = C['crop']
W = tempfile.mkdtemp(prefix=f'{ep}-')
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
