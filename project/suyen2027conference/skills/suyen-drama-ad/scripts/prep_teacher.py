#!/usr/bin/env python3
"""老师的横版原片 → 直版满屏的一段（跟着她的脸左右裁）+ 抠像 + 脸轨迹，给 Remotion 的「人后大字」用。
用法：python3 prep_teacher.py <id> <原片代号> <起始脸x> <起始脸y> <a-b> [<a-b> ...]
  例：python3 prep_teacher.py dq_c0006 C0006 864 290 11.5-21.55
      python3 prep_teacher.py dq_cta   C0048 1000 356 4.30-7.40 7.70-11.85 13.57-23.10 27.10-31.90
出来：remotion/public/suyenc/<id>.mp4（1080x1920，1.1 倍速）、pf/<id>.webm（抠像）、src/suyenc-face-<id>.json、<id>.json（每段在成片的起止）
起始脸 x y = 第一段第一格她的脸在 1920x1080 原片的哪里（抽一格看）。外面套 heavy-run.sh。"""
import json, os, subprocess, sys, tempfile
SPEED = 1.1; CW = 608                                   # 9:16 从 1080 高的原片裁，宽 608
ident, code, fx, fy = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
keep = [tuple(float(v) for v in a.split("-")) for a in sys.argv[5:]]
root = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(root, "remotion", "public", "sfx22")): root = os.path.dirname(root)
raw = os.path.join(os.environ.get("SUYEN_RAW", os.path.join(root, "raw")), code + ".MP4")
pub = os.path.join(root, "remotion/public/suyenc"); T = tempfile.mkdtemp(prefix="suyen-prep-")
def run(cmd): subprocess.run(["nice", "-n", "19"] + cmd, check=True)
ff = ["ffmpeg", "-v", "error", "-y", "-threads", "2"]

# 1) 先剪好接好（还是横的、原速），拿去找脸
cut = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];" for i, (a, b) in enumerate(keep))
cut += "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[v][a]"
run(ff + ["-i", raw, "-filter_complex", cut, "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-c:a", "pcm_s16le", f"{T}/h.mov"])
run([os.path.join(root, "tools/facetrack"), f"{T}/h.mov", f"{T}/face_h.json", fx, fy])
xs = json.load(open(f"{T}/face_h.json"))["x"]

# 2) 裁框跟着脸：前后 1 秒平均，每半秒一个点，中间直线
def avg(i): w = xs[max(0, i - 30): i + 31]; return sum(w) / len(w)
pts = [(i / 30, min(1920 - CW, max(0, round(avg(i) - CW / 2)))) for i in range(0, len(xs), 15)] + [(len(xs) / 30 + 1, min(1920 - CW, max(0, round(avg(len(xs) - 1) - CW / 2))))]
expr = str(pts[-1][1])
for (t0, x0), (t1, x1) in reversed(list(zip(pts, pts[1:]))): expr = f"if(lt(t\\,{t1:.3f})\\,{x0}+({x1 - x0})*(t-{t0:.3f})/{t1 - t0:.3f}\\,{expr})"
os.makedirs(os.path.join(pub, "pf"), exist_ok=True); out = os.path.join(pub, ident + ".mp4")
open(f"{T}/fc.txt", "w").write(f"[0:v]crop={CW}:1080:'{expr}':0,scale=1080:1920:flags=lanczos,setpts=PTS/{SPEED},fps=30,setsar=1[v];[0:a]atempo={SPEED},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
run(ff + ["-i", f"{T}/h.mov", "-filter_complex_script", f"{T}/fc.txt", "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out])

# 3) 抠像 + 脸轨迹（做法同 content/matte.sh）
env = dict(os.environ, MIN_OVERLAP="0.02")
subprocess.run(["nice", "-n", "19", os.path.join(root, "tools/subjectmatte"), out, f"{T}/m.mp4"], check=True, env=env, stdout=subprocess.DEVNULL)
run([os.path.join(root, "tools/facetrack"), out, os.path.join(root, f"remotion/src/suyenc-face-{ident}.json"), "540", str(round(float(fy) * 1920 / 1080))])
run(ff + ["-i", out, "-i", f"{T}/m.mp4", "-filter_complex", "[1:v]format=gray,erosion,erosion,gblur=sigma=1.3,lutyuv=y='clip((val-28)*1.18,0,255)'[m];[0:v][m]alphamerge,format=yuva420p[v]",
          "-map", "[v]", "-an", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-deadline", "realtime", "-cpu-used", "8", "-b:v", "6M", "-auto-alt-ref", "0", os.path.join(pub, "pf", ident + ".webm")])

# 4) 每段在成片的起止（原片秒 → 成片秒要用）
t, pieces = 0.0, []
for a, b in keep: pieces.append({"raw": [a, b], "at": round(t, 3)}); t += (b - a) / SPEED
json.dump({"id": ident, "raw": code, "speed": SPEED, "dur": round(t, 3), "pieces": pieces}, open(os.path.join(root, f"remotion/src/suyend/{ident}.json"), "w"), indent=1)
print("好了:", out, f"{t:.2f}s")
