"""IMG_9117 临时 BGM：悲伤 → 转希望的钢琴 + 弦乐垫（程序合成，零版权，等 aigoal studio 的 aiMusic 生出来再换）
用法：uv run --with numpy python3 img9117_bgm.py <out.wav> <总秒> <转折秒>
A 段（0→转折）：Am–F–C–G 慢分解和弦，低、空；B 段（转折→尾）：C–G–Am–F，多一条高音旋律，弦乐垫变亮。"""
import sys, wave, numpy as np
out, TOTAL, TURN = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SR, BPM = 44100, 66
BEAT = 60 / BPM; BAR = BEAT * 4
N = int(TOTAL * SR) + SR * 4
mix = np.zeros(N)
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = {'Am': [57, 60, 64], 'F': [53, 57, 60], 'C': [48, 55, 60, 64], 'G': [55, 59, 62], 'Em': [52, 55, 59]}
BASS = {'Am': 45, 'F': 41, 'C': 48, 'G': 43, 'Em': 40}

def piano(t0, m, vel, dur=3.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    w = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (1.2 + 0.9 * h)) for h, a in [(1, 1), (2, .45), (3, .22), (4, .1), (5, .05)])
    w *= np.minimum(1, t / 0.006) * vel
    i = int(t0 * SR); mix[i:i + n] += w[:max(0, min(n, N - i))]

def pad(t0, notes, dur, vel):
    n = int(dur * SR); t = np.arange(n) / SR
    env = np.minimum(1, t / 1.6) * np.minimum(1, (dur - t) / 1.6)
    w = sum(np.sin(2 * np.pi * hz(m) * d * t + d) for m in notes for d in (0.997, 1.0, 1.003))
    i = int(t0 * SR); mix[i:i + n] += (w * env * vel / len(notes))[:max(0, min(n, N - i))]

A, B = ['Am', 'F', 'C', 'G'], ['C', 'G', 'Am', 'F']
MEL = {'C': [76, 74, 72, 67], 'G': [74, 71, 74, 79], 'Am': [72, 71, 69, 64], 'F': [69, 72, 77, 76]}
t, k = 0.0, 0
turn_bar = round(TURN / BAR) * BAR
while t < TOTAL:
    hope = t >= turn_bar
    ch = (B if hope else A)[k % 4]
    notes = CH[ch]
    piano(t, BASS[ch] - 12 + 12, 0.32)
    arp = [notes[0], notes[-1] + 12 if hope else notes[1], notes[1] + 12, notes[-1]]
    for j in range(8):
        piano(t + j * BEAT / 2, arp[j % 4] + (12 if hope and j % 4 == 2 else 0), 0.13 if j % 2 else 0.17)
    pad(t, [m + 12 for m in notes] if hope else notes, BAR + 1.6, 0.05 if hope else 0.035)
    if hope:
        for j, m in enumerate(MEL[ch]): piano(t + j * BEAT, m, 0.16)
    t += BAR; k += 1
mix = mix[:int(TOTAL * SR)]
fade = int(4 * SR); mix[-fade:] *= np.linspace(1, 0, fade)
mix[:SR * 2] *= np.linspace(0, 1, SR * 2)
mix = mix / np.max(np.abs(mix)) * 0.8
w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix * 32767).astype(np.int16).tobytes()); w.close()
print('ok', out, round(TOTAL, 1), 's; turn at bar', round(turn_bar, 2))
