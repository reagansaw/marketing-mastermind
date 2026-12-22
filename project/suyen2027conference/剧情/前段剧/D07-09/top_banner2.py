#!/usr/bin/env python3
"""1:1 上 banner 换两行字（照 Video 5 原图：金色胶囊里深红字 + 下面一行金色大字）。
罗盘、卫星、地球、红底都留着，只在字的地方盖底色。
用法：python3 top_banner2.py <有原 banner 的 1:1 片> <输出.png> "胶囊字" "大字"
输出 1080x1080 透明 PNG（只有上面 188 高有东西），另存一张 -预览.png。"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

src, out, PILL, MAIN = sys.argv[1:5]
FONT = '/Users/apple/video-editor/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '10', '-i', src, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
frame = Image.frombytes('RGB', (1080, 1080), raw)
BG = frame.getpixel((600, 15))
S = 2; W, H = 1080 * S, 188 * S
F = lambda s: ImageFont.truetype(FONT, s)
probe = ImageDraw.Draw(Image.new('L', (1, 1)))

cover = Image.new('L', (W, H), 0); d = ImageDraw.Draw(cover)
d.rounded_rectangle([148 * S, 6 * S, 760 * S, 100 * S], radius=40 * S, fill=255)
d.rounded_rectangle([150 * S, 84 * S, 935 * S, 186 * S], radius=24 * S, fill=255)
cover = cover.filter(ImageFilter.GaussianBlur(7 * S))
layer = Image.new('RGBA', (W, H), BG + (0,)); layer.putalpha(cover)

GOLD = [(0, (255, 246, 218)), (0.4, (255, 224, 138)), (0.62, (242, 182, 64)), (1, (201, 130, 30))]


def gradient(w, h, top_, bot, stops):
    g = Image.new('RGB', (1, h))
    for y in range(h):
        k = min(max((y - top_) / max(bot - top_, 1), 0), 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= k <= b:
                u = (k - a) / (b - a); g.putpixel((0, y), tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3))); break
    return g.resize((w, h))


def skew(im, k=0.14):
    return im.transform((im.width + int(im.height * k), im.height), Image.AFFINE, (1, k, -im.height * k, 0, 1, 0), Image.BICUBIC)


# 1) 胶囊：金色渐层圆角条 + 深红字
ps = 44 * S
while probe.textlength(PILL, font=F(ps)) > 560 * S: ps -= 2 * S
tw = int(probe.textlength(PILL, font=F(ps))); padx, ph = 34 * S, int(ps * 1.55)
PW, PH = tw + padx * 2, ph
pill = Image.new('RGBA', (PW + 20 * S, PH + 20 * S), (0, 0, 0, 0))
m = Image.new('L', pill.size, 0); ImageDraw.Draw(m).rounded_rectangle([10 * S, 10 * S, 10 * S + PW, 10 * S + PH], radius=PH // 2, fill=255)
sh = Image.new('RGBA', pill.size, (60, 0, 8, 0)); sh.putalpha(ImageChops.offset(m, 0, 4 * S).filter(ImageFilter.GaussianBlur(5 * S)).point(lambda v: v * 0.5))
pill.alpha_composite(sh)
g = gradient(pill.width, pill.height, 10 * S, 10 * S + PH, [(0, (255, 244, 205)), (0.5, (248, 214, 140)), (1, (226, 170, 80))]).convert('RGBA'); g.putalpha(m)
pill.alpha_composite(g)
ImageDraw.Draw(pill).text((10 * S + padx, 10 * S + (PH - ps * 1.18) / 2), PILL, font=F(ps), fill=(150, 20, 32))
pill = skew(pill, 0.08)
layer.alpha_composite(pill, (500 * S - pill.width // 2 - 40 * S, 52 * S - pill.height // 2))

# 2) 大字：金色渐层 + 深红描边 + 投影
size = 64 * S
while probe.textlength(MAIN, font=F(size)) > 760 * S: size -= 2 * S
tw = int(probe.textlength(MAIN, font=F(size))); th = int(size * 1.3)
pad = 30 * S; TW, TH = tw + pad * 2, th + pad * 2
mask = Image.new('L', (TW, TH), 0); ImageDraw.Draw(mask).text((pad, pad), MAIN, font=F(size), fill=255)
stroke = Image.new('L', (TW, TH), 0); ImageDraw.Draw(stroke).text((pad, pad), MAIN, font=F(size), fill=255, stroke_width=8 * S, stroke_fill=255)
txt = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
shadow = Image.new('RGBA', (TW, TH), (40, 0, 6, 0)); shadow.putalpha(ImageChops.offset(stroke, 0, 6 * S).filter(ImageFilter.GaussianBlur(6 * S)).point(lambda v: v * 0.6))
txt.alpha_composite(shadow)
dark = Image.new('RGBA', (TW, TH), (90, 8, 18, 0)); dark.putalpha(ImageChops.offset(stroke, 0, 4 * S)); txt.alpha_composite(dark)
red = Image.new('RGBA', (TW, TH), (122, 15, 28, 0)); red.putalpha(stroke); txt.alpha_composite(red)
gold = gradient(TW, TH, pad + int(size * 0.12), pad + int(size * 1.08), GOLD).convert('RGBA'); gold.putalpha(mask); txt.alpha_composite(gold)
txt = skew(txt)
layer.alpha_composite(txt, (540 * S - txt.width // 2, 136 * S - TH // 2))

full = Image.new('RGBA', (1080, 1080), (0, 0, 0, 0))
full.alpha_composite(layer.resize((1080, 188), Image.LANCZOS), (0, 0))
full.save(out)
prev = frame.convert('RGBA'); prev.alpha_composite(full); prev.crop((0, 0, 1080, 220)).save(out.replace('.png', '-预览.png'))
print('好了:', out)
