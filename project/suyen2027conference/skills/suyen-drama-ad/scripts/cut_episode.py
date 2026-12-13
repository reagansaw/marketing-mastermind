#!/usr/bin/env python3
"""Suyen 剧情广告 · 精剪：① 戏剧开头 → ② content（老师讲痛点）→ ③ CTA，直版 1080x1920。
②③ 正式做法是先用 Remotion 渲好（人后大字，见 SKILL 第 6.1 节），json 里写 {"video": "remotion/out/xxx.mp4"}，这里只负责剧情那段和接起来。
用法：python3 cut_episode.py <这一集的.json>      例子在 examples/
Suyen Style：全部字兰亭黑特粗、白字柔和阴影没有描边、玫红 + 米黄；所有字在安全区（x 60–1010，y 250–1250）。
剧情：剪掉空白，剪点一推一拉盖住跳接，配剧情 BGM；闪白 + 刷一下转去老师；老师两段 1.1 倍速，配 Suyen 的 BGM。
只用 ffmpeg + PIL。8GB Mac：外面套 heavy-run.sh。原片和 BGM 放 suyen/raw/（get_raw.py 拉）。成片写在 json 旁边。"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

cfg_path = os.path.abspath(sys.argv[1]); cfg = json.load(open(cfg_path)); cdir = os.path.dirname(cfg_path)
root = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(root, "remotion", "public", "sfx22")): root = os.path.dirname(root)
RAW = os.environ.get("SUYEN_RAW", os.path.join(root, "raw"))
SFX = lambda n: os.path.join(root, "remotion/public/sfx22", n + ".mp3")
BGM_SUYEN = os.path.join(root, "remotion/public/audio/bgm-zhushen-loop.mp3")     # 内容片一直用的那一首
FONT = os.path.join(root, "remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf")
W = tempfile.mkdtemp(prefix="suyen-drama-")
ROSE, DEEP, CREAM, WHITE = (210, 64, 90), (168, 39, 69), (243, 230, 196), (255, 255, 255)   # 她简介海报的颜色
SAFE_TOP, SAFE_BOT = 250, 1250    # 安全区：字整个落在 y 250–1250
COLLAR_BOT = 1430                 # 剧情大特写（脸占满画面）时，字幕只能放下巴下面的衣领，这是唯一出安全区的地方
WIN_Y, WIN_H = 480, 1140          # 老师那一格：题目在上面的玫红底（y 250–470），字幕压在她胸口
SPEED = 1.1                       # 老师两段 1.1 倍速（项目规矩）
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "160k", "-threads", "2"]
LOUD = "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000"
F = lambda s: ImageFont.truetype(FONT, s)
def run(cmd): subprocess.run(["nice", "-n", "19", "ffmpeg", "-v", "error", "-y"] + cmd, check=True)
def find(name):
    for p in (name, os.path.join(cdir, name), os.path.join(root, name), os.path.join(RAW, name), os.path.join(RAW, name + ".MP4"), os.path.join(RAW, "bgm-drama", name + ".mp3")):
        if os.path.isfile(p): return p
    sys.exit(f"找不到 {name} —— 原片和 BGM 先跑 get_raw.py，剧情片先从 studio 下载")

def text(im, lines, size, bottom=None, top=None, fill=WHITE, last=None):
    """居中写几行字，柔和阴影、没有描边。bottom = 最后一行的底，top = 第一行的顶；last = 最后一行的颜色"""
    lh = int(size * 1.32); y0 = top if top is not None else bottom - lh * len(lines)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); pos = []
    for k, t in enumerate(lines):
        x = (1080 - ds.textlength(t, font=F(size))) / 2; pos.append((x, y0 + k * lh, t)); ds.text((x, y0 + k * lh + 5), t, font=F(size), fill=(0, 0, 0, 215))
    sh = sh.filter(ImageFilter.GaussianBlur(9)); im.alpha_composite(sh); im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    for k, (x, y, t) in enumerate(pos): d.text((x, y), t, font=F(size), fill=(last if last and k == len(pos) - 1 else fill))
    return im
def clear(): return Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
def fit(t, size, width=940):
    while ImageDraw.Draw(clear()).textlength(t, font=F(size)) > width: size -= 4
    return size
def banner(small, big, foot=None):
    """老师那两段的底：玫红渐层，题目两行在 y 250–470（安全区里）"""
    im = Image.new("RGBA", (1080, 1920), DEEP + (255,)); d = ImageDraw.Draw(im)
    for y in range(1920):
        k = 1 - abs(y - 700) / 1220; d.line([(0, y), (1080, y)], fill=tuple(int(DEEP[c] + (ROSE[c] - DEEP[c]) * max(k, 0)) for c in range(3)) + (255,))
    text(im, ["林舒苑 · 奇门遁甲战略导师"], 38, top=176, fill=CREAM)
    text(im, [small], fit(small, 58), top=262); text(im, [big], fit(big, 108), top=338, fill=CREAM)
    if foot: text(im, [foot], 28, top=1700, fill=(240, 200, 210))
    return im
def overlays(label, subs, first_input):
    s = "".join(f"[{label}{i}][{first_input + i}:v]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[{label}{i + 1}];" for i, (a, b) in enumerate(subs))
    return s, f"[{label}{len(subs)}]"

# ── ① 戏剧开头 ──
D = cfg["drama"]; keep = D["keep"]; dur1 = sum(k[1] - k[0] for k in keep); freeze = D.get("freeze", 0.6)
times, pngs = [], []
for i, sub in enumerate(D["subs"]):                      # [开始, 结束, [行...], "collar"(可省：大特写时放衣领)]
    collar = len(sub) > 3; line = "".join(sub[2])           # 剧情字幕一律一排（Reagan：不要两排、字小一点）；太长就在 json 里拆成两句
    text(clear(), [line], fit(line, D.get("sub_size", 60)), bottom=COLLAR_BOT if collar else SAFE_BOT - 10).save(f"{W}/s{i}.png"); times.append((sub[0], sub[1])); pngs.append(f"{W}/s{i}.png")
if D.get("hook_text"):                                   # 画面大字：{"lines", "from", "to", "top"}，只在脸不在那里的时候出现
    h = D["hook_text"]; text(clear(), h["lines"], h.get("size", 92), top=h.get("top", SAFE_TOP + 12), last=CREAM).save(f"{W}/hook.png"); times.append((h["from"], h["to"])); pngs.append(f"{W}/hook.png")
fc = ""
for i, k in enumerate(keep):                             # 剪点一推一拉（1.0 / 1.06）盖住跳接；可以在 keep 第三格自己写倍数
    z = k[2] if len(k) > 2 else (1.0 if i % 2 == 0 else 1.06)
    fc += f"[0:v]trim={k[0]}:{k[1]},setpts=PTS-STARTPTS,fps=30,scale={int(1080 * z / 2) * 2}:{int(1920 * z / 2) * 2}:flags=lanczos,crop=1080:1920,setsar=1[v{i}];"
    fc += f"[0:a]atrim={k[0]}:{k[1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={k[1] - k[0] - 0.03:.3f}:d=0.03[a{i}];"
fc += "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[kV][kA];[kV]tpad=stop_mode=clone:stop_duration={freeze}[b0];"
o, last = overlays("b", times, 2); fc += o
fc += f"[kA]apad=pad_dur={freeze}[cap];[1:a]adelay={int(dur1 * 1000)}:all=1,volume=1.4[hit];[cap][hit]amix=inputs=2:duration=first:normalize=0,{LOUD}[ao]"
ins = ["-i", find(D["file"]), "-i", SFX("咚")]
for p in pngs: ins += ["-i", p]
run(ins + ["-filter_complex", fc, "-map", last, "-map", "[ao]"] + ENC + [f"{W}/p1.mp4"]); d1 = dur1 + freeze

# ── ② ③ 老师：横版原片裁到她身上放大，1.1 倍速 ──
def teacher(part, C, out, foot=None):
    if C.get("video"):                                   # 已经用 Remotion 渲好的一段（人后大字版，见 SKILL 第 6 节）：直接拿来用
        run(["-i", find(C["video"]), "-vf", "fps=30,scale=1080:1920:in_color_matrix=bt601:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p,setsar=1", "-af", "aresample=48000",
             "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"] + ENC + [out])   # Remotion 出来是全范围 bt601，不转会偏粉
        return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out]))
    keep = C["keep"]; crop = C.get("crop", [947, 1000, 527, 60]); dur = sum(b - a for a, b in keep) / SPEED   # 裁框 [宽, 高, x, y]，宽:高 = 1080:1140
    banner(C["title"][0], C["title"][1], foot).save(f"{W}/{part}bg.png")
    times = [(s[0] / SPEED, s[1] / SPEED) for s in C["subs"]]
    for i, sub in enumerate(C["subs"]): text(clear(), sub[2], 76, bottom=SAFE_BOT - 10).save(f"{W}/{part}{i}.png")
    fc = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
    fc += "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[kV][kA];"
    fc += f"[kV]setpts=PTS/{SPEED},fps=30,crop={crop[0]}:{crop[1]}:{crop[2]}:{crop[3]},scale=1080:{WIN_H}:flags=lanczos[v];[1:v][v]overlay=0:{WIN_Y}:shortest=1[{part}0];"
    o, last = overlays(part, times, 2); fc += o + f"[kA]atempo={SPEED},{LOUD}[a]"
    ins = ["-i", find(C["file"]), "-loop", "1", "-i", f"{W}/{part}bg.png"]
    for i in range(len(times)): ins += ["-i", f"{W}/{part}{i}.png"]
    run(ins + ["-filter_complex", fc, "-map", last, "-map", "[a]", "-t", f"{dur:.3f}"] + ENC + [out]); return dur

d2 = teacher("c", cfg["content"], f"{W}/p2.mp4")
CTA = {  # 默认 CTA：[报名 CTA] (C0048) 的定稿剪法（原片目录.md）
    "file": "C0048", "crop": [947, 1000, 527, 60], "title": ["1月8-10日 · Zoom 线上 · 完全免费", "2027 奇门战略大会"],
    "keep": [[4.30, 7.40], [7.70, 11.85], [13.57, 23.10], [27.10, 31.90]],
    "subs": [[0.0, 1.75, ["我为大家准备了"]], [1.8, 4.05, ["三天完全免费的"]], [4.1, 7.25, ["2027 年", "奇门战略大会"]], [7.28, 8.88, ["你在 2027 年"]], [8.92, 12.18, ["那么混乱的", "赤马红羊年"]],
             [12.24, 14.53, ["依然抓准趋势"]], [14.58, 16.78, ["落实你想要的结果"]], [16.94, 19.13, ["那么马上报名"]], [19.16, 21.58, ["我们到时见"]]],
}
CTA.update(cfg.get("cta", {}))
d3 = teacher("e", CTA, f"{W}/p3.mp4")   # 不放免责小字（Reagan 2026-12-13）

# ── 接起来：闪白 + 刷一下转去老师；老师 → CTA 叠化；两首 BGM 在转场交接 ──
X1, X2 = 0.4, 0.3; o1 = d1 - X1; o2 = d1 + d2 - X1 - X2; total = d1 + d2 + d3 - X1 - X2
vb, vs = D.get("bgm_vol", 0.2), cfg.get("bgm_vol", 0.18)
fc = (f"[0:v]settb=AVTB[x0];[1:v]settb=AVTB[x1];[2:v]settb=AVTB[x2];[x0][x1]xfade=transition=fadewhite:duration={X1}:offset={o1:.3f}[x01];[x01][x2]xfade=transition=fade:duration={X2}:offset={o2:.3f}[vo];"
      f"[0:a][1:a]acrossfade=d={X1}:c1=tri:c2=tri[y01];[y01][2:a]acrossfade=d={X2}:c1=tri:c2=tri[voice];"
      f"[3:a]silenceremove=start_periods=1:start_threshold=-45dB,atrim=0:{d1:.3f},volume={vb},afade=t=in:d=0.3,afade=t=out:st={o1 - 0.5:.3f}:d=0.9[b1];"
      f"[4:a]atrim=0:{total - o1:.3f},volume={vs},afade=t=in:d=0.8,afade=t=out:st={total - o1 - 1.2:.3f}:d=1.2,adelay={int(o1 * 1000)}:all=1[b2];"
      f"[5:a]adelay={int((o1 - 0.15) * 1000)}:all=1,volume=0.9[sw];"
      f"[voice][b1][b2][sw]amix=inputs=4:duration=first:normalize=0,volume=-1.1dB,alimiter=limit=0.84,aresample=48000[ao]")
out = os.path.join(cdir, cfg["out"])
run(["-i", f"{W}/p1.mp4", "-i", f"{W}/p2.mp4", "-i", f"{W}/p3.mp4", "-i", find(D.get("bgm", "广告剧情")), "-stream_loop", "-1", "-i", BGM_SUYEN, "-i", SFX("回忆-刷一下"),
     "-filter_complex", fc, "-map", "[vo]", "-map", "[ao]", "-t", f"{total:.3f}"] + ENC + ["-movflags", "+faststart", out])
print(f"好了: {out}  ① {d1:.1f}s  ② {d2:.1f}s  ③ {d3:.1f}s  共 {total:.1f}s")
