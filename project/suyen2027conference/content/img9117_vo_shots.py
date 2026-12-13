"""IMG_9117 第 2 版：她的声音当旁白（VO），画面全部换成活动片（~/Downloads/Video、Video 2、IMG_0731.mp4）混剪。
全片彩色（Reagan 12-05：要颜色，不要黑白）；明灯之前略偏冷、明灯之后饱和度稍高。
用法：python3 img9117_vo_shots.py   → ~/Downloads/IMG_9117-vo/public/shots/*.mp4 + remotion/src/img9117-vo-shots.json
不用：Allianz 那个资料夹（片尾 CTA 规矩：不要 Allianz）、Daniel Powter 访谈（画面烧了字幕）。IMG_0731 = SY_INTRO 的 4K 版。"""
import json, os, subprocess
HOME = os.path.expanduser('~')
D = f'{HOME}/Downloads'
OUT = f'{HOME}/Downloads/IMG_9117-vo/public/shots'
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
SPEED, TURN = 1.2, 187.86
C = {
    'tia': f'{D}/Video/Qimen Charging -Tiarasa 2025/SUYEN-TIARASA.mp4',
    'rec': f'{D}/Video/Qimen Charging - Song Yan -Daniel Powter 2024/1_SuYen Energy Recharge.mp4',
    'eco': f'{D}/Video/Qimen Charging - EcoPark-Feb 2026/SY-RECHARGE-SA-KL.mp4',
    'mel': f'{D}/Video 2/Encorp Melaka 2023/SY_EM-D2.mp4',
    'kl':  f'{D}/Video 2/QimenFengShui KL trip 2023/2023 SY_FENGSHUIDAYTRIP-D1.mp4',
    'hup': f'{D}/Video 2/HUPSENG Setia Alam/SY-HUPSENG-V1.mp4',
    'img': f'{D}/IMG_0731.mp4',
}
# (旁白原片秒＝这一格从她讲到哪一句开始, 片源, 片源起点秒, 竖裁中心 0–1)
SHOTS = [
    # 开场：内耗、烦恼
    (0.0, 'tia', 1.0, 0.45), (4.66, 'tia', 52.0, 0.55), (9.5, 'rec', 82.0, 0.5),
    # 一出生就有目标、父母、百科全书、十八般武艺、周末
    (13.18, 'tia', 17.0, 0.5), (17.72, 'tia', 37.0, 0.45), (21.86, 'kl', 37.0, 0.5), (27.66, 'mel', 37.0, 0.5), (36.06, 'rec', 107.0, 0.5),
    # 压力底层、学校、老师 KPI、一层一层
    (39.72, 'mel', 7.0, 0.5), (49.04, 'tia', 32.0, 0.5), (53.24, 'mel', 82.0, 0.5), (58.76, 'kl', 62.0, 0.5), (63.62, 'rec', 12.0, 0.5),
    (67.82, 'hup', 52.0, 0.5),
    # 做工、AI
    (75.5, 'kl', 82.0, 0.5), (78.06, 'kl', 2.0, 0.5), (81.78, 'mel', 52.0, 0.5),
    # 还要讲目标？可悲的年代、内耗、AI、废掉武功
    (88.1, 'rec', 77.0, 0.5), (93.56, 'rec', 82.0, 0.45), (101.36, 'tia', 82.0, 0.5), (104.94, 'tia', 52.0, 0.4), (109.18, 'hup', 57.0, 0.5),
    (113.96, 'rec', 102.0, 0.5), (117.4, 'mel', 87.0, 0.5),
    # 有没有一个系统、落地、欢乐、贡献
    (121.9, 'tia', 92.0, 0.5), (127.98, 'mel', 67.0, 0.5), (134.98, 'tia', 117.0, 0.5), (143.06, 'tia', 97.0, 0.5), (148.12, 'eco', 52.0, 0.5),
    # 施比受、迷茫、不懂、太多 KPI
    (152.46, 'mel', 92.0, 0.6), (156.78, 'rec', 21.0, 0.5), (161.82, 'kl', 67.0, 0.5), (166.3, 'hup', 77.0, 0.5),
    # 时代太快、panic、乱了
    (172.14, 'rec', 122.0, 0.5), (176.16, 'rec', 152.0, 0.5), (179.0, 'rec', 57.0, 0.5), (182.62, 'rec', 87.0, 0.5),
    # ---- 转折：一盏明灯（颜色回来）----
    (187.86, 'eco', 62.0, 0.5), (191.9, 'rec', 197.0, 0.5), (193.58, 'rec', 192.0, 0.5), (197.38, 'tia', 7.0, 0.45),
    (202.88, 'tia', 142.0, 0.55), (206.74, 'tia', 202.0, 0.4), (211.36, 'eco', 52.0, 0.5),
    # 身为玄学老师、20 年、过万学生
    (216.66, 'img', 12.0, 0.5), (220.0, 'img', 32.0, 0.5), (222.28, 'eco', 82.0, 0.5), (225.02, 'mel', 122.0, 0.5),
    (229.22, 'img', 17.0, 0.5), (235.66, 'img', 22.0, 0.5),
    # 玄学 = 人生哲学；钱、健康、感情、事业（快切）
    (240.0, 'mel', 102.0, 0.4), (244.86, 'tia', 42.0, 0.4), (248.46, 'eco', 37.0, 0.5), (250.08, 'tia', 177.0, 0.5),
    (251.0, 'tia', 202.0, 0.45), (251.84, 'kl', 47.0, 0.55), (252.78, 'tia', 167.0, 0.45),
    # 贡献社会、找到那道光、成为那道光、生命影响生命
    (257.14, 'eco', 12.0, 0.55), (261.86, 'eco', 62.0, 0.5), (266.44, 'eco', 47.0, 0.5), (269.66, 'tia', 187.0, 0.5),
    (272.94, 'rec', 162.0, 0.5), (278.18, 'eco', 42.0, 0.5),
    # 收尾：让自己成为一道光
    (332.96, 'img', 7.0, 0.5), (336.98, 'img', 37.0, 0.5),
]
CTA_SHOT = ('tia', 222.0, 0.5)

cut = json.load(open(os.path.join(REPO, 'remotion/src/img9117-cut.json')))
K = cut['keep']
def out_of(src):
    acc = 0.0
    for s, e in K:
        if src < s: return acc / SPEED
        if src <= e: return (acc + src - s) / SPEED
        acc += e - s
    return acc / SPEED
talk = cut['total'] / SPEED
os.makedirs(OUT, exist_ok=True)

def extract(name, clip, ss, dur, focus, sad):
    path = os.path.join(OUT, name)
    grade = 'eq=saturation=1.0:contrast=1.04,colorbalance=bs=0.02' if sad else 'eq=saturation=1.12:contrast=1.03'
    vf = f"scale=-2:1920,crop=1080:1920:'(iw-1080)*{focus}':0,{grade},fps=30,format=yuv420p"
    subprocess.run(['nice', '-n', '19', 'ffmpeg', '-v', 'error', '-y', '-threads', '2', '-ss', str(ss), '-t', f'{dur + 0.3:.2f}', '-i', C[clip],
                    '-an', '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '15', path], check=True)

shots = []
for i, (src, clip, ss, focus) in enumerate(SHOTS):
    a = out_of(src)
    b = out_of(SHOTS[i + 1][0]) if i + 1 < len(SHOTS) else talk
    if b - a < 0.3: continue
    name = f's{i:02d}_{clip}_{int(ss)}.mp4'
    extract(name, clip, ss, b - a, focus, src < TURN)
    shots.append({'f': round(a * 30), 'd': round((b - a) * 30), 'file': f'shots/{name}'})
c, ss, focus = CTA_SHOT
extract('cta.mp4', c, ss, 4.8, focus, False)
json.dump({'shots': shots, 'cta': 'shots/cta.mp4'}, open(os.path.join(REPO, 'remotion/src/img9117-vo-shots.json'), 'w'), indent=0)
print('shots', len(shots), 'talk', round(talk, 1), 's')
