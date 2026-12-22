#!/usr/bin/env python3
"""Video 5 的上 banner 换字：盖掉「水命人，2027 走财运？」胶囊和原来那行字，换成一行「财运来了，不等于你抓得住」。
罗盘、卫星、地球、红底都留着（只在字的地方盖底色，其他地方透明）。
用法：python3 make_top_banner.py <Video 5.mp4> <输出.png>（1080x1080 透明 PNG，直接 overlay 在老师那两段）"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

v5, out = sys.argv[1:3]
FONT = '/Users/apple/video-editor/remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf'
TEXT = '财运到，不代表你能抓得住'   # 12-15 Reagan 改
raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', '10', '-i', v5, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
frame = Image.frombytes('RGB', (1080, 1080), raw)
BG = frame.getpixel((600, 15))   # 胶囊上面的红底

S = 2   # 2 倍画再缩小，边比较顺
W, H = 1080 * S, 188 * S
# 1) 盖字：胶囊 + 原来那行字，羽化的底色（避开左边罗盘、右边卫星和地球）
cover = Image.new('L', (W, H), 0); d = ImageDraw.Draw(cover)
d.rounded_rectangle([148 * S, 6 * S, 760 * S, 100 * S], radius=40 * S, fill=255)
d.rounded_rectangle([150 * S, 84 * S, 935 * S, 186 * S], radius=24 * S, fill=255)
cover = cover.filter(ImageFilter.GaussianBlur(7 * S))
layer = Image.new('RGBA', (W, H), BG + (0,)); layer.putalpha(cover)

# 2) 新字：金色渐层 + 深红描边 + 投影，往右斜（照原图）
size = 68 * S; f = ImageFont.truetype(FONT, size)   # 照原 banner 的字大小（每字约 68px），同一个字体（兰亭黑特粗）
tw = int(ImageDraw.Draw(Image.new('L', (1, 1))).textlength(TEXT, font=f)); th = int(size * 1.3)
pad = 30 * S; TW, TH = tw + pad * 2, th + pad * 2
mask = Image.new('L', (TW, TH), 0); ImageDraw.Draw(mask).text((pad, pad), TEXT, font=f, fill=255)
stroke = Image.new('L', (TW, TH), 0); ImageDraw.Draw(stroke).text((pad, pad), TEXT, font=f, fill=255, stroke_width=8 * S, stroke_fill=255)
grad = Image.new('RGB', (1, TH)); top_, bot = pad + int(size * 0.12), pad + int(size * 1.08)
stops = [(0, (255, 246, 218)), (0.4, (255, 224, 138)), (0.62, (242, 182, 64)), (1, (201, 130, 30))]
for y in range(TH):
    k = min(max((y - top_) / (bot - top_), 0), 1)
    for (a, ca), (b, cb) in zip(stops, stops[1:]):
        if a <= k <= b:
            u = (k - a) / (b - a); grad.putpixel((0, y), tuple(int(ca[i] + (cb[i] - ca[i]) * u) for i in range(3))); break
grad = grad.resize((TW, TH))
txt = Image.new('RGBA', (TW, TH), (0, 0, 0, 0))
shadow = Image.new('RGBA', (TW, TH), (40, 0, 6, 0)); shadow.putalpha(ImageChops.offset(stroke, 0, 6 * S).filter(ImageFilter.GaussianBlur(6 * S)).point(lambda v: v * 0.6))
txt.alpha_composite(shadow)
dark = Image.new('RGBA', (TW, TH), (90, 8, 18, 0)); dark.putalpha(ImageChops.offset(stroke, 0, 4 * S)); txt.alpha_composite(dark)
red = Image.new('RGBA', (TW, TH), (122, 15, 28, 0)); red.putalpha(stroke); txt.alpha_composite(red)
gold = grad.convert('RGBA'); gold.putalpha(mask); txt.alpha_composite(gold)
k = 0.14   # 斜体
txt = txt.transform((TW + int(TH * k), TH), Image.AFFINE, (1, k, -TH * k, 0, 1, 0), Image.BICUBIC)
cx, cy = 540 * S, 94 * S   # 罗盘和地球中间、banner 上下正中
layer.alpha_composite(txt, (cx - txt.width // 2, cy - TH // 2))

full = Image.new('RGBA', (1080, 1080), (0, 0, 0, 0))
full.alpha_composite(layer.resize((1080, 188), Image.LANCZOS), (0, 0))
full.save(out)
prev = frame.convert('RGBA'); prev.alpha_composite(full); prev.crop((0, 0, 1080, 220)).save(out.replace('.png', '-预览.png'))
print('好了:', out)
