"""跨年《把这张纸倒过来》否→泰：ElevenLabs 口播 ＋ HeyGen Master ＋ 5 段动态 B-roll。只搭画布，不 Run。
老师整支都讲，剪的时候把 B-roll 盖上去，嘴形才全程对得上。口播和 HeyGen 只能在网页按；图和影片可以代跑。
建过的原地更新，已有结果会带回去。ID 记在 yijing_flip_workflow.json。"""
import json, os, re, sys
from studio_api import call
from yijing_voice_build import clone, voice
from yijing_master_build import MOTION, VSTYLE, PHOTO_URL, upload
HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'yijing_flip_workflow.json')
DOC = os.path.join(HERE, '../project/suyen2027conference/docs/跨年-把否转成泰-文案.md')
KEEP = ('status', 'resultUrl', 'resultUrls', 'selectedResultIndex', 'historyId', 'audioDuration', 'taskId')
t = open(DOC, encoding='utf-8').read()
SAY = {p: re.search(rf'\n{p}\n```\n(.*?)\n```', t, re.S).group(1) for p in ('P1', 'P2')}

LOOK = ('Real phone photo, candid, vertical 9:16, warm evening lamp light in an ordinary Malaysian Chinese home, slight grain, natural skin with pores. '
        'No text, no letters, no characters, no numbers, no logos, no watermark. Exactly two natural hands at most.')
PAPER = 'a plain cream sheet of paper on a dark wooden table'
KEEPLINES = 'Copy the six black ink lines from reference image 1 exactly: same number, same order from top to bottom, same solid and broken lines, hand-painted with a brush.'
IMGS = {
 'I1': ('否卦在桌上，手准备转', ['pi'], f'{KEEPLINES} They are painted on {PAPER}, seen straight from above. One hand rests on the left edge of the paper and one hand on the right edge, ready to turn it. A brush pen and a cup of Chinese tea at the side.'),
 'I2': ('转完，变成泰卦', ['tai', 'I1'], f'{KEEPLINES} Reference image 2 is the same table: keep the same table, tea cup, brush pen, light, camera angle and the same hands. The paper has been turned around by 180 degrees and now shows the lines of reference image 1.'),
 'I3': ('毛笔画线', ['pi'], f'{KEEPLINES} They are painted on {PAPER}. A hand holds a brush pen and is just finishing the lowest line, ink still wet and shiny. Close view from above at a slight angle.'),
 'I4': ('写今年最塞的事', [], f'Close side view of a middle-aged Malaysian Chinese man\'s hand holding a pen, about to write on {PAPER}. The paper is still blank. Behind the hand, out of focus: a phone lying face down and a few unpaid bills with unreadable blurred print.'),
 'I5': ('拉下铁闸', [], 'A Malaysian Chinese shop owner in his forties, seen from behind, wrinkled navy polo shirt, pulls down the metal roller shutter of his small empty shoplot at night. Bare shelves inside, cool street light. No signboard. Wide shot.'),
 'I6': ('天亮，泰卦在窗边', ['tai'], f'{KEEPLINES} They are painted on a plain cream sheet of paper that stands on a wooden window sill. Golden New Year morning sunlight comes in through the window, a small green plant beside it, soft view of Malaysian terrace house roofs outside.'),
}
CLIPS = {
 'B1': ('整张转 180 度（钩子＋揭晓都用这段）', 'I1', 'I2', 6, 'Both hands turn the sheet of paper smoothly around on the table by 180 degrees in one slow continuous rotation, flat on the table, then let go and rest. The ink lines stay sharp and do not change shape. Camera locked straight above.'),
 'B2': ('毛笔画线', 'I3', None, 5, 'The brush slowly finishes the lowest line and lifts off the paper. The other lines do not change. Very slow push-in.'),
 'B3': ('手准备写字', 'I4', None, 4, 'The hand hesitates, the pen tip trembles slightly above the paper, then lowers toward it and pauses. No writing appears. Locked camera.'),
 'B4': ('拉下铁闸', 'I5', None, 5, 'He pulls the shutter down until it closes, then rests one palm on it and lowers his head. Locked camera.'),
 'B5': ('天亮', 'I6', None, 5, 'Golden sunlight slowly moves across the paper and grows brighter, plant leaves sway lightly. The ink lines do not change. Very slow push-in.'),
}
SOUND = ' Natural speed, one continuous shot, no cuts. Nobody speaks. Quiet natural room sound only, no music, no voice.'

def build(urls):
    nodes, edges = [], []
    def node(i, ty, x, y, label, config, desc='', w=300, h=211):
        nodes.append({'id': i, 'type': ty, 'position': {'x': x, 'y': y}, 'width': w, 'height': h, 'data': {'label': label, 'description': desc, 'config': {**config, 'label': label}}})
    def edge(s, sh, d, dh): edges.append({'id': f'{s}-{d}-{dh}', 'type': 'deletable', 'source': s, 'target': d, 'sourceHandle': sh, 'targetHandle': dh})
    def up(i, x, y, label): node(i, 'fileUpload', x, y, label, {'fileType': 'image', 'fileUrl': urls[i], 'resultUrl': urls[i], 'fileName': i + '.jpg'}, h=300)
    node('note', 'stickyNote', 0, -300, '怎么用', {'text': '① 口播 P1、P2 各按 Generate voice\n② 先按 P1 的数字人（短），看眼神有没有看旁边，满意才按 P2\n③ 右边的图和 B-roll 可以叫 Claude 代跑\n老师整支都讲，剪接时才把 B-roll 盖上去'}, w=620, h=220)
    nodes.append({**clone, 'position': {'x': 0, 'y': 0}}); up('photo', 0, 300, 'Master 照片（9:16）')
    for k, (p, name) in enumerate((('P1', '钩子（先试这段）'), ('P2', '做法 → 否极泰来 → CTA'))):
        y = k * 380
        node(f't{p}', 'textInput', 420, y, f'文案 · {p} {name}', {'text': SAY[p]}, h=200)
        node(p, 'aiVoice', 800, y, f'口播 · {p} {name}', {**voice, 'elevenStyle': VSTYLE, 'status': 'idle', 'resultUrl': None, 'audioDuration': None}, '🟢 按 Generate voice')
        node(f'H{p}', 'aiAvatar', 1180, y, f'HeyGen Master · {p} {name}', {'model': 'heygen', 'resolution': '1080p', 'prompt': MOTION, 'negativePrompt': '', 'status': 'idle', 'taskId': None, 'resultUrl': None}, '🟢 声音满意才按')
        edge(f't{p}', None, p, 'text'); edge('cl', 'result', p, 'voice-id'); edge('photo', 'output', f'H{p}', 'image'); edge(p, 'result', f'H{p}', 'audio')
    if 'pi' in urls: up('pi', 1700, 0, '否卦 · 线条参考'); up('tai', 1700, 380, '泰卦 · 线条参考')
    for k, (i, (name, refs, pr)) in enumerate(IMGS.items()):
        y = k * 480
        node(f'{i}_t', 'textInput', 2080, y, f'{i} 图提示', {'text': pr + ' ' + LOOK}, h=200)
        node(i, 'aiImage', 2440, y, f'{i} · {name}', {'model': 'seedream-5-pro', 'seedreamMode': 'i2i' if refs else 't2i', 'imageInputCount': len(refs), 'aspectRatio': '9:16', 'resolution': '2K', 'status': 'idle'})
        edge(f'{i}_t', None, i, 'prompt')
        for n, r in enumerate(refs): edge(r, 'output' if r in ('pi', 'tai') else 'result', i, f'image-{n}')
    for k, (b, (name, a, z, dur, mv)) in enumerate(CLIPS.items()):
        y = k * 480
        node(f'{b}_t', 'textInput', 2880, y, f'{b} 动作', {'text': mv + SOUND}, h=200)
        node(b, 'aiVideo', 3240, y, f'{b} · {name}', {'model': 'magi-2', 'generationType': 'image-to-video', 'aspectRatio': '9:16', 'resolution': '1080p', 'duration': str(dur), 'generateAudio': True, 'refImageCount': 0, 'referenceVideoCount': 0, 'referenceAudioCount': 0, 'multiShot': False, 'status': 'idle'}, f'{dur} 秒')
        edge(f'{b}_t', None, b, 'prompt'); edge(a, 'result', b, 'first-frame')
        if z: edge(z, 'result', b, 'last-frame')
    return nodes, edges

def save(ids, name, urls, dry):
    st = json.load(open(ids)) if os.path.exists(ids) else {}
    st['urls'] = {**st.get('urls', {}), **urls, 'photo': json.load(open(PHOTO_URL))['url']}
    nodes, edges = build(st['urls']); wid = st.get('workflow_id')
    if wid:
        old = {n['id']: n['data']['config'] for n in call('get_workflow', workflow_id=wid)['nodes']}
        for n in nodes:
            o = old.get(n['id'], {})
            if n['type'] in ('aiVoice', 'aiAvatar', 'aiImage', 'aiVideo') and o.get('resultUrl'): n['data']['config'].update({k: o[k] for k in KEEP if k in o})
    r = call('save_workflow', **({'workflow_id': wid} if wid else {}), name=name, nodes=nodes, edges=edges)
    if 'workflow_id' not in r: raise SystemExit(json.dumps(r, ensure_ascii=False)[:2500])
    st['workflow_id'] = r['workflow_id']; json.dump(st, open(ids, 'w'))
    print(r['edit_url']); v = call('validate_workflow', workflow_id=st['workflow_id']); v.pop('summary', None); print(json.dumps(v, ensure_ascii=False)[:900])
    d = call('run_nodes', workflow_id=st['workflow_id'], node_ids=dry, dry_run=True)
    print('ready', [x['title'] for x in d.get('ready', [])], 'blocked', d.get('blocked'))

if __name__ == '__main__':
    urls = {k: upload(os.path.join(sys.argv[1], k + '.jpg')) for k in ('pi', 'tai')} if len(sys.argv) > 1 else {}
    save(IDS, 'Suyen · 跨年 把这张纸倒过来（否→泰）· Master＋B-roll', urls, ['I1', 'I3', 'I4', 'I5', 'I6'])
