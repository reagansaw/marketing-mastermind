"""IMG_9117「别再跟人讲目标了」· 剪点 + 字幕（改错字）→ remotion/src/img9117-cut.json
用法：python3 img9117_prep.py <whisper json>   （whisper 跑在 ~/Downloads/IMG_9117-edit/audio16k.wav 上）
剪法：只收紧气口——字跟字之间 > GAP 秒的空白剪到 KEEP 秒；不删句子。"""
import json, sys, os

GAP, KEEP, PAD = 0.45, 0.22, 0.08
# Reagan 12-05 第二轮：前面奇怪的句子拿掉、「拿手好菜…奇门八神」整段拿掉直接接「让自己成为一道光」、片尾「这样子 好」不要
CUTS = [(20.1, 21.6, '一岁醒都不可以哭'), (30.5, 34.25, '然后必须有什么 有那个'), (43.3, 46.3, '压力的这种 这种氛围下'),
        (74.1, 75.4, '不然你是很难做'), (96.1, 100.3, '但是活到没有目标的来 他们又给活出那人生的精彩'),
        (281.7, 332.9, '拿手好菜 … 奇门八神 … 把它挖出来'), (339.5, 9999, '这样子 好')]
cut = lambda t: any(a <= t < b for a, b, _ in CUTS)
FIX = [('十八半五亿', '十八般武艺'), ('私比给更有福', '施比受更有福'), ('素素', '术数'), ('迷惊', '迷津'), ('KPR', 'KPI'),
       ('考费', '考 fail'), ('一小就连拜六礼拜', '从小就连礼拜六礼拜天'), ('他们又给活出那人生的精彩', '他们又要活出人生的精彩'),
       ('没有目标的来', '没有目标的同时'), ('充满的内耗', '充满了内耗'), ('会可怜吗', '会不会很可怜'), 
       ('它在来究竟', '它到底在讲'), ('变化的太快', '变化得太快'), ('多么的重要', '多么重要'), ('你玄学', '玄学'),
       ('以前帝王都一直在用着的这个', '以前帝王一直在用的'), ('至高境界', '至高境界'), ('哇到底', '到底')]
PUNCT = '，。,.!?！？、'

d = json.load(open(sys.argv[1]))
allw = [w for s in d['segments'] for w in s['words']]
words = [w for w in allw if not cut(w['start'])]
removed = [w['start'] for w in allw if cut(w['start'])]
# 1) 保留区段：把字依序串起来，空白 > GAP 就断开
keep = []
a, b = words[0]['start'] - PAD, words[0]['end']
for w in words[1:]:
    if w['start'] - b > GAP:
        keep.append([max(0, a), b + PAD]); a = w['start'] - PAD
    b = max(b, w['end'])
keep.append([a, b + PAD + 0.3])
# 相邻区段之间留 KEEP 秒呼吸：把前一段尾巴延长
for i in range(len(keep) - 1):
    keep[i][1] = min(keep[i][1] + KEEP - 2 * PAD, keep[i + 1][0])
# 尾巴不能吃进被拿掉的字
for k in keep:
    r = [x for x in removed if k[0] < x < k[1]]
    if r: k[1] = min(r) - 0.02
def to_out(t):
    acc = 0.0
    for s, e in keep:
        if t < s: return acc
        if t <= e: return acc + (t - s)
        acc += e - s
    return acc
# 2) 字幕：每个 whisper 段一条，改错字、去标点
subs = []
for s in d['segments']:
    s = dict(s, words=[w for w in s['words'] if not cut(w['start'])])
    if not s['words']: continue
    txt = ''.join(w['word'] for w in s['words']).strip()
    for x, y in FIX: txt = txt.replace(x, y)
    txt = ''.join(c if c not in PUNCT else ' ' for c in txt).strip()
    if not txt: continue
    st, en = to_out(s['words'][0]['start']), to_out(s['words'][-1]['end']) + 0.1
    subs.append({'t': round(st, 3), 'e': round(en, 3), 'text': txt, 'src': round(s['words'][0]['start'], 2)})
out = {'keep': [[round(s, 3), round(e, 3)] for s, e in keep], 'total': round(sum(e - s for s, e in keep), 3), 'subs': subs}
dst = os.path.join(os.path.dirname(__file__), '../../../remotion/src/img9117-cut.json')
json.dump(out, open(dst, 'w'), ensure_ascii=False, indent=0)
print('段数', len(keep), '原片', round(words[-1]['end'], 1), '→ 成片', out['total'], '秒；字幕', len(subs), '条')
