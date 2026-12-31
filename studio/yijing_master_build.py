"""跨年《他不敢进家门》· Master 数字人画布：4 段 ElevenLabs 口播 ＋ Master 照片 → 2 段 HeyGen 数字人。只搭画布，不 Run。
旁白 V1、V2 给剧情画面用；M1、M2 是 Master 出镜讲。文案读 文案.md 的「配音稿」，一段一行。
HeyGen 不在 API 说明里，也不能代跑：Reagan 在画布上按。ID 沿用配音画布 yijing_voice_workflow.json。"""
import json, os, sys, urllib.request
from studio_api import call
from yijing_voice_build import IDS, clone, voice, text
HERE = os.path.dirname(os.path.abspath(__file__))
PHOTO_URL = os.path.join(HERE, 'yijing_master_photo.json')
MODEL, IMG = os.environ.get('HEYGEN_MODEL', 'heygen'), os.environ.get('HEYGEN_IMG', 'image')

p = [x for x in text.split('\n') if x.strip()]
PARTS = {'V1': ('旁白 ① 不敢进门', p[0:2]), 'M1': ('Master ① 他觉得自己很没用', p[2:3]),
         'V2': ('旁白 ② 全家在等他', p[3:5]), 'M2': ('Master ② 易经 → 否极泰来 → CTA', p[5:])}
MOTION = ('She keeps looking off to the side, at a person sitting just beside the camera, exactly the same eye direction as in the photo; she never looks into the lens. '
          'Candid phone-filmed interview at a tea table: calm warm talking, small natural nods, uneven natural blinking, small pauses and breaths, slight shoulder movement, fingers stay relaxed around the pen. '
          'Keep her face, glasses, hair, blue blazer, skin texture and the background exactly as in the photo. No beauty filter, no big gestures, no zoom, steady camera.')
VSTYLE = ('Natural Malaysian Chinese Mandarin accent, the way a Malaysian Chinese teacher talks to a friend over tea, not a mainland China broadcaster accent. '
          'Warm, sincere, conversational, unhurried, uneven natural pacing with small breaths and pauses, falling soft sentence endings, not reading a script')
KEEP = ('status', 'resultUrl', 'audioDuration', 'taskId')

def upload(path):
    fn = os.path.basename(path)
    up = call('create_upload', filename=fn, size_bytes=os.path.getsize(path))
    urllib.request.urlopen(urllib.request.Request(up['upload_url'], data=open(path, 'rb').read(), method='PUT', headers=up.get('headers') or {'Content-Type': 'image/jpeg'}), timeout=120).read()
    return call('finish_upload', path=up['path'], file_name=fn)['file_url']

def build(photo):
    nodes, edges = [], []
    def node(i, t, x, y, label, config, desc='', w=300, h=211):
        nodes.append({'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'width': w, 'height': h, 'data': {'label': label, 'description': desc, 'config': {'label': label, **config}}})
    def edge(s, sh, t, th): edges.append({'id': f'{s}-{t}-{th}', 'type': 'deletable', 'source': s, 'target': t, 'sourceHandle': sh, 'targetHandle': th})
    node('note', 'stickyNote', 0, -300, '怎么用', {'text': '① 4 格口播各按一次 Generate voice，先听「未济」念 jì、「否极泰来」念 pǐ\n② 声音满意，才按 2 格数字人的 Run（先按短的 Master ①）\n③ 数字人那格的模型要显示 HeyGen；不是的话，从下拉选单选 HeyGen'}, w=620, h=200)
    nodes.append({**clone, 'position': {'x': 0, 'y': 0}})
    node('photo', 'fileUpload', 0, 300, 'Master 照片（9:16）', {'fileType': 'image', 'fileUrl': photo, 'resultUrl': photo, 'fileName': 'master.jpg'}, h=300)
    for k, (c, (name, lines)) in enumerate(PARTS.items()):
        y = k * 340
        node(f't{c}', 'textInput', 420, y, f'文案 · {name}', {'text': '\n\n'.join(lines)}, h=200)
        node(c, 'aiVoice', 800, y, f'口播 · {name}', {**voice, 'elevenStyle': VSTYLE, 'status': 'idle', 'resultUrl': None, 'audioDuration': None}, '🟢 按 Generate voice')
        nodes[-1]['data']['config']['label'] = f'口播 · {name}'
        edge(f't{c}', None, c, 'text'); edge('cl', 'result', c, 'voice-id')
        if c[0] == 'M':
            node(f'H{c}', 'aiAvatar', 1200, y, f'数字人 · {name}', {'model': MODEL, 'resolution': '1080p', 'prompt': MOTION, 'negativePrompt': '', 'status': 'idle', 'taskId': None, 'resultUrl': None}, '🟢 声音听过满意才按')
            edge('photo', 'output', f'H{c}', IMG); edge(c, 'result', f'H{c}', 'audio')
    return nodes, edges

if __name__ == '__main__':
    if len(sys.argv) > 1: json.dump({'url': upload(sys.argv[1])}, open(PHOTO_URL, 'w'))
    nodes, edges = build(json.load(open(PHOTO_URL))['url'])
    wid = json.load(open(IDS))['workflow_id']
    # 已经跑出来的结果一定带回去，不然重存会清空
    old = {n['id']: n['data']['config'] for n in call('get_workflow', workflow_id=wid)['nodes']}
    old.update(json.loads(os.environ.get('RESTORE', '{}')))
    for n in nodes:
        o = old.get(n['id'], {})
        if n['type'] in ('aiVoice', 'aiAvatar') and o.get('resultUrl'): n['data']['config'].update({k: o[k] for k in KEEP if k in o})
    r = call('save_workflow', workflow_id=wid, name='Suyen · 跨年 他不敢进家门 · Master 口播＋数字人', nodes=nodes, edges=edges)
    if 'workflow_id' not in r: raise SystemExit(json.dumps(r, ensure_ascii=False)[:2500])
    print(r.get('edit_url')); print(json.dumps(r,ensure_ascii=False)[:900])
    v = call('validate_workflow', workflow_id=wid); v.pop('summary', None); print(json.dumps(v, ensure_ascii=False)[:1500])
    d = call('run_nodes', workflow_id=wid, node_ids=['HM1', 'HM2'], dry_run=True); print(json.dumps(d, ensure_ascii=False)[:900])
