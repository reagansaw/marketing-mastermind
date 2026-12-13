#!/usr/bin/env python3
"""把一支横版原片从 Drive 拉到 suyen/raw/（raw/ 不进 git）。用法：python3 get_raw.py C0006      剧情 BGM：python3 get_raw.py bgm（10 首，放 raw/bgm-drama/）
代号对不上就去 DRIVE.md 的「横版原片」资料夹找，把档案 ID 加进下面的表。"""
import os, subprocess, sys
IDS = {  # RAW → Marketing Video 资料夹里的档案 ID（剧情广告用到的几支）
    "C0004": "1Ec2G0cb3gb7U2-0h20JJ1GFQMYPT7p1g",  # [七位数目标还没达成] → 健康
    "C0006": "1r7c_sPw5XfAuz3vlz-kiupYHt1zUrJIG",  # [翻身变赔钱] → 投资坑
    "C0009": "1Su4G0Hv_52WP-dVHnhqaZ5lxwtTRXECi",  # [贵人还是拖你下水] → 小人
    "C0027": "17l3Vu18gSN6s9R69jDWXDRdP_YNYyUyI",  # [别人求救，你救不救] → 朋友借钱 / 担保
    "C0029": "1NV6UsHoMVh4Pf1U8P2ML-nCqtjK3Xuf2",  # [全家的退路] → 家庭
    "C0048": "1fz9al6yVfdPzOzyPJLSnMMe-9fWnrA1e",  # [报名 CTA] 定稿
}
BGM = {  # 剧情用的 BGM（Reagan 2026-12-13 给的 Drive 资料夹 18ZWG14c8AUg1UriUqY2A1d2pZkzYJllr）
    "喜剧1": "1wWXodUNUzvvp2lQaLuKPoUwoslSdUNAO", "喜剧2": "1C8SCyabPKjuXhkMBrl6JNgB-CAKKgfeo", "喜剧古风": "1QDq-XSkD6EvLh3pBE844-ExZGdsUqW62",
    "伤感": "1_vb9jY-_3WY6YuUZrdv65YYrqjP0aaSs", "伤感1": "14mUWjp62grdBTC96cTFPEEmzGQnC4wbB", "伤感2": "1peo2mpV1-o71GUS_0nTjALhs-E4kHfK9", "伤感3": "1Tpyfn7dFJnaF9kGCjYtWi5KG-mzGdfBG", "伤感4": "17eUjTiRgf0PIVdQQ-_k7YaU8ZLxMxZYq",
    "广告剧情": "15DcMeJCsOts_Y7a2kPvqRmDKre0bzHJQ", "TemptScandal": "199AIvqT_S3dSViTb4uvJWpI0KSzFPqxo",
}
here = os.path.dirname(os.path.abspath(__file__)); root = here
while not os.path.isdir(os.path.join(root, "remotion", "public", "sfx22")): root = os.path.dirname(root)
raw = os.environ.get("SUYEN_RAW", os.path.join(root, "raw")); os.makedirs(raw, exist_ok=True)
URL = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"
if "bgm" in sys.argv[1:]:
    d = os.path.join(raw, "bgm-drama"); os.makedirs(d, exist_ok=True)
    for n, i in BGM.items():
        out = os.path.join(d, n + ".mp3")
        if not (os.path.exists(out) and os.path.getsize(out) > 2e5): subprocess.run(["curl", "-sL", "--max-time", "300", "-o", out, URL.format(i)], check=True)
        print(n, f"{os.path.getsize(out) / 1e6:.1f}MB")
for c in [a for a in sys.argv[1:] if a != "bgm"]:
    out = os.path.join(raw, c + ".MP4")
    if os.path.exists(out) and os.path.getsize(out) > 5e6: print("已经有:", out); continue
    if c not in IDS: sys.exit(f"{c} 不在表里，先去 DRIVE.md 的资料夹找档案 ID")
    subprocess.run(["curl", "-sL", "--max-time", "900", "-o", out, f"https://drive.usercontent.google.com/download?id={IDS[c]}&export=download&confirm=t"], check=True)
    if os.path.getsize(out) < 5e6: os.remove(out); sys.exit(f"{c} 下载到的不是影片（可能要登录 Drive），请手动下载放进 {raw}")
    print("好了:", out, f"{os.path.getsize(out) / 1e6:.0f}MB")
