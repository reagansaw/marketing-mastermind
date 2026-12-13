#!/usr/bin/env python3
"""Marketing V2（iPhone 横拍 4K 原片 IMG_91xx）剪片：去开头口令、去重来、去底噪、补介绍段、句间停顿剪短 → 整支 1.1 倍。
用法：python3 prep_mv.py 1          （第 01 支）
原片：~/Downloads/marketing-v2/IMG_91xx.MOV（从 iCloud Master Suyen/Marketing V2 复制来）
输出（大档不进 repo）：~/Downloads/marketing-v2/public/suyenh/mvNN.mp4 + 本资料夹 mvNN-pieces.json
切点来自逐字转写（~/Downloads/marketing-v2/IMG_91xx.json），这里再量真实静音吸附到字缝。"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
W = os.path.expanduser('~/Downloads/marketing-v2')
SPEED, GAP, PRE, POST = 1.1, 0.40, 0.08, 0.22
# 底噪：高通 80Hz 去冷气低频 + FFT 降噪（nf 底噪 -40dB，降 12dB，人声不变薄）
DENOISE = 'highpass=f=80,afftdn=nr=12:nf=-40:tn=1'
INTRO = ('IMG_9171', 24.56, 35.96, 24.40, 36.20, '大家好，我是林舒苑，你的人生战略导师…突破事业的瓶颈')
# (原片, 起点提示, 止点提示, 最早起点, 最晚止点, 内容)
PLAN = {
    1: [('IMG_9158', 2.66, 18.74, 2.30, 19.00, '八字身弱的人…打开你的钱库去开取财运'),
        INTRO,
        ('IMG_9158', 28.68, 34.80, 28.40, 35.60, '我准备了三天完全免费的 2027 年奇门遁甲战略大会'),
        ('IMG_9158', 41.64, 53.88, 41.30, 54.90, '告诉你怎么样的八字奇门八神…让你旺一整年')],
    2: [('IMG_9162', 2.42, 27.80, 2.20, 27.95, '2027年生肖鼠牛羊狗…让你的财运更旺'),
        INTRO,
        ('IMG_9162', 28.30, 39.86, 27.95, 41.80, '那接下来我举办了三天完全免费的奇门战略大会…旺一整年')],
    3: [('IMG_9163', 3.94, 28.46, 3.70, 28.55, '2027年丁未年从五行的角度…可以催旺你的财运'),
        INTRO,
        ('IMG_9163', 28.80, 40.66, 28.50, 42.40, '那接下来我有三天完全免费的奇门遁甲战略大会…旺一整年')],
    4: [('IMG_9164', 2.44, 20.26, 2.20, 20.60, '八字身强的人…去迎接更大的财富呢'),
        INTRO,
        ('IMG_9164', 20.86, 38.54, 20.50, 40.30, '那舒苑老师准备了三天完全免费的2027年奇门战略分享…旺一整年')],
    5: [('IMG_9166', 3.06, 26.52, 2.90, 26.60, '2027年丁未水命人走财运…而不是财来财去'),
        INTRO,
        ('IMG_9166', 27.00, 39.42, 26.60, 41.20, '那舒苑老师呢就准备了三天完全免费的…旺一整年')],
    6: [('IMG_9171', 1.86, 58.20, 1.40, 59.90, '你有没有发现…让你旺一整年（自带介绍段）')],
    7: [('IMG_9173', 13.50, 17.50, 13.40, 17.70, '2027年，奇门命坐值符、财星又旺的人来说（第二次开头）'),
        ('IMG_9173', 18.42, 30.70, 18.20, 30.72, '财库年到了…而不是硬扛责任'),
        ('IMG_9173', 38.00, 45.20, 37.95, 45.40, '这样才能在丁未年把财库的力量打开，同时把财富聚起来（重讲那次）'),
        INTRO,
        ('IMG_9173', 45.20, 51.66, 45.20, 51.70, '那接下来我准备了三天完全免费的2027年奇门战略分享'),
        ('IMG_9173', 57.90, 68.32, 57.70, 69.90, '让我告诉你命坐值符财星旺的人…旺一整年')],
    8: [('IMG_9175', 3.74, 33.20, 3.50, 33.25, '2027丁未年是财库年…我是林舒苑，你的人生战略导师'),
        ('IMG_9175', 36.10, 44.18, 36.05, 44.21, '我在过去的十年帮助过无数的企业…突破事业瓶颈'),
        ('IMG_9175', 49.94, 67.28, 49.85, 69.00, '接下来我准备了三天完全免费的…让自己旺一整年')],
    9: [('IMG_9176', 7.84, 33.86, 7.60, 33.90, '2027丁未年，你正想要升职（第一次讲坏的「换扫」不要）…我是林舒苑，你的人生战略导师'),
        ('IMG_9176', 36.18, 57.46, 36.10, 59.20, '我在过去的十年帮助过无数的企业…顺势而为')],
    10: [('IMG_9177', 7.30, 23.58, 7.00, 23.90, '你是否曾经做过让你后悔十倍的决定…丑未戌子'),
         ('IMG_9177', 29.66, 64.50, 29.40, 66.20, '那2027丁未年你需要做对几个关键…反赚不亏')],
    11: [('IMG_9178', 4.66, 51.32, 4.30, 53.00, '2027丁未年，合作机会变多了…让你旺一整年（自带介绍段）')],
}
def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-1500:]); sys.exit(1)
    return r
_sil = {}
def silences(src):
    if src not in _sil:
        for nz in ['-35dB', '-30dB', '-25dB']:
            r = run(['nice', '-n', '10', 'ffmpeg', '-v', 'info', '-threads', '2', '-i', f'{W}/{src}.wav', '-af', f'silencedetect=noise={nz}:d=0.12', '-f', 'null', '-'])
            st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r.stderr)]
            en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r.stderr)]
            _sil[src] = list(zip(st, en))
            if len(_sil[src]) >= 3: break
    return _sil[src]
def snap(src, a, b, amin, bmax, tail=False):
    sil = silences(src)
    c = [e for s, e in sil if s <= a + 0.05 and a - 0.4 <= e <= a + 0.3]
    a2 = (min(c, key=lambda e: abs(e - a)) if c else a) - PRE
    c = [(s, e) for s, e in sil if b - 0.3 <= s <= b + 0.4]
    b2 = bmax if tail else (min(c[0][0] + POST, c[0][1] - 0.02) if c else b + POST)
    a2, b2 = max(a2, amin), min(b2, bmax)
    out, cur = [], a2
    for s, e in sil:   # 段内 >GAP 的停顿剪短
        if s > cur + 0.15 and e < b2 - 0.15 and e - s > GAP:
            out.append((cur, s + POST)); cur = e - PRE
    out.append((cur, b2))
    return [(round(x, 3), round(y, 3)) for x, y in out]
n = int(sys.argv[1]); key = f'epmv{n:02d}'
plan = PLAN[n]
cuts = []
for i, (src, a, b, amin, bmax, txt) in enumerate(plan):
    for x, y in snap(src, a, b, amin, bmax, tail=i == len(plan) - 1):
        cuts.append((src, x, y, txt))
raw = sum(y - x for _, x, y, _ in cuts)
print(f'{key}: 原片接起来 {raw:.2f} 秒 → 成片 {raw / SPEED:.2f} 秒（{len(cuts)} 刀）')
tmp = []
for i, (src, a, b, _) in enumerate(cuts):
    p = f'{W}/_p{i}.mov'
    run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-threads', '2', '-ss', f'{a}', '-to', f'{b}', '-i', f'{W}/{src}.MOV',
         '-vf', 'scale=1920:1080:flags=lanczos,fps=30,setsar=1,format=yuv420p', '-af', f'{DENOISE},afade=t=in:d=0.006,afade=t=out:st={b - a - 0.008:.3f}:d=0.006,aresample=48000,loudnorm=I=-16:TP=-1.5',
         '-c:v', 'libx264', '-crf', '15', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '1', p])
    tmp.append(p)
lst = f'{W}/_list.txt'; open(lst, 'w').write(''.join(f"file '{p}'\n" for p in tmp))
OUT = f'{W}/public/suyenh/{key}.mp4'; os.makedirs(os.path.dirname(OUT), exist_ok=True)
run(['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-threads', '2', '-f', 'concat', '-safe', '0', '-i', lst,
     '-vf', f'setpts=PTS/{SPEED},fps=30', '-af', f'atempo={SPEED},loudnorm=I=-16:TP=-1.5', '-c:v', 'libx264', '-crf', '16', '-preset', 'fast', '-pix_fmt', 'yuv420p',
     '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', OUT])
for p in tmp + [lst]: os.remove(p)
t, meta = 0.0, []
for (src, a, b, txt) in cuts:
    d = (b - a) / SPEED; meta.append({'src': src, 'a': a, 'b': b, 'start': round(t, 3), 'end': round(t + d, 3), 'text': txt}); t += d
json.dump({'speed': SPEED, 'dur': round(t, 3), 'pieces': meta}, open(f'{H}/{key}-pieces.json', 'w'), ensure_ascii=False, indent=1)
print(f'{key} {t:.2f}s → {OUT}')
