"""Suyen · 跨年平安指南 · 1 分钟对口型广告（retarget 旧 leads）。
一张画布：她的原片（底）＋ 口播音档 → AI Video Edit（lipsync-v2）对口型。只搭画布，不 Run（Run 花 Reagan 的点数，他自己按）。
文案：project/suyen2027conference/docs/跨年平安指南-对口型广告-文案.md（v6 排版）
用法：python3 pingan_lipsync_build.py（建过的原地更新，ID 记在 pingan_workflow.json）"""
import json, os
from studio_api import call
from suyen_eps_build import REAL
import urllib.request

WORK = os.path.expanduser('~/Downloads/跨年平安-1216')
SRC = os.path.join(WORK, 'src', 'pingan_src.mp4')
VO = os.path.join(WORK, 'vo', 'pingan_vo.mp3')


def upload(path, ctype):
    fn = os.path.basename(path)
    up = call('create_upload', filename=fn, size_bytes=os.path.getsize(path))
    req = urllib.request.Request(up['upload_url'], data=open(path, 'rb').read(), method='PUT', headers=up.get('headers') or {'Content-Type': ctype})
    urllib.request.urlopen(req, timeout=600).read()
    return call('finish_upload', path=up['path'], file_name=fn)['file_url']

HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'pingan_workflow.json')
NAME = 'Suyen · 跨年平安指南 v6 · 对口型＋5 张 B-roll 照片（未 Run）'

NOTE = '\n'.join([
    '使用说明（v6 口播，12/16）',
    '① 「底片」和「口播音档」已经上传好（林舒苑竖版原片一段＋F5 克隆声音 58 秒）。',
    '② 按「对口型 · lipsync-v2」的 Run。',
    '③ B-roll 是 5 张照片（gpt-image-2 · 9:16 · 2K），各自按 Run；不生成影片，Remotion 里做慢推镜。',
    '演员一律马来西亚华人，不是林舒苑；画面里不要字（字后制叠）。',
    '出来后回 repo 加上下 banner、字幕（字不盖脸）。',
])
VSTYLE = ('Photorealistic documentary photo, Malaysia, shot on a cinema camera, natural light, shallow depth of field. '
          'No text, no letters, no readable signs, no numbers, no logos, no watermark.')
# 编号 → (秒数, 盖在哪一句, 照片提示)
BROLL = {
 'P1': ('12–15', '跨年回乡、去倒数',
        'A vertical 9:16 photo. Night on a Malaysian highway seen from a bridge: a long stream of cars heading home for the holidays, '
        'red tail lights and white headlights in long lines, distant New Year fireworks bursting gold over the city skyline on the horizon. No close-up people.'),
 'P2': ('15–22', '开夜车，打瞌睡还硬撑',
        'A vertical 9:16 photo. Night, inside a car on a Malaysian highway: a tired Malaysian Chinese man in his 30s at the wheel, eyelids heavy, '
        'one hand rubbing his eyes, dashboard glow on his face, red tail lights of cars ahead blurred through the windscreen. Medium close-up from the passenger side. ' + REAL),
 'P3': ('22–27', '万一撞车 · 血光之灾',
        'A vertical 9:16 photo. A dark rainy highway at night, wet asphalt reflecting blurred red and blue emergency lights far down the road, '
        'a road warning triangle in the foreground, out of focus, tense mood. No crash shown, no injured people, no blood, no gore.'),
 'P4': ('32–34', '主动见红 · 捐血',
        'A vertical 9:16 photo. A bright, clean Malaysian blood donation centre: a healthy Malaysian Chinese man in his 30s sits relaxed in a donation chair, '
        'sleeve rolled up, a blood bag on the stand beside him, a friendly nurse in a white uniform checking it; he gives a small calm smile. Medium shot, soft daylight. ' + REAL),
 'P5': ('34–36', '去洗牙',
        'A vertical 9:16 photo. A modern bright Malaysian dental clinic: a Malaysian Chinese woman in her 30s reclined in a dental chair having her teeth cleaned, '
        'a dentist in a mask and gloves with a scaler, overhead dental lamp, calm and clean, no blood. Medium shot. ' + REAL),
}


def build(src_url='', vo_url=''):
    nodes, edges = [], []

    def node(i, t, x, y, label, config, desc=None, w=None, h=None):
        nd = {'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'data': {'label': label, 'config': {'label': label, **config}}}
        if desc: nd['data']['description'] = desc
        if w: nd['width'], nd['height'] = w, h
        nodes.append(nd)

    def edge(s, sh, t, th):
        edges.append({'id': f'e_{s}_{t}_{th}', 'source': s, 'sourceHandle': sh, 'target': t, 'targetHandle': th, 'type': 'deletable'})

    node('note', 'stickyNote', 0, -380, '使用说明', {'text': NOTE}, w=720, h=260)
    node('src', 'fileUpload', 0, 0, '底片 · 林舒苑口播（竖版 MP4）', {'fileType': 'video', 'fileUrl': src_url, 'resultUrl': src_url, 'fileName': os.path.basename(SRC) if src_url else ''},
         '🟢 放她正面讲话的原片')
    node('vo', 'fileUpload', 0, 320, '口播音档（58 秒 MP3 · F5 克隆）', {'fileType': 'audio', 'fileUrl': vo_url, 'resultUrl': vo_url, 'fileName': os.path.basename(VO) if vo_url else ''},
         '🟢 放林舒苑声音的口播')
    # lipsync-v2（Lip Sync Pro）是 AI Avatar 节点的模型，不是 aiVideoEdit；接口 video / audio。API 不能跑，要在画布按 Run（约 0.48 credit/秒音频）
    node('lip', 'aiAvatar', 420, 260, '对口型 · Lip Sync Pro（lipsync-v2）',
         {'model': 'lipsync-v2', 'resolution': '480p', 'order': 'meanwhile', 'prompt': '', 'negativePrompt': '',
          'status': 'idle', 'taskId': None, 'resultUrl': None}, '🟢 底片＋口播音档已接好')
    edge('src', 'output', 'lip', 'video')
    edge('vo', 'output', 'lip', 'audio')

    for k, (code, (sec, lab, still)) in enumerate(BROLL.items()):
        y, x0 = k * 380, 1000
        node(f'{code}_img_txt', 'textInput', x0, y, f'{code} · 照片提示', {'text': still + ' ' + VSTYLE})
        node(f'{code}_img', 'aiImage', x0 + 420, y, f'照片 · {code} {lab}（{sec} 秒）',
             {'model': 'gpt-image-2', 'gptImage2Mode': 't2i', 'imageInputCount': 0, 'aspectRatio': '9:16', 'resolution': '2K',
              'gptImage2Quality': 'high', 'status': 'idle'})
        edge(f'{code}_img_txt', None, f'{code}_img', 'prompt')
    return nodes, edges


if __name__ == '__main__':
    wid = json.load(open(IDS)).get('workflow_id') if os.path.exists(IDS) else None
    src_url = upload(SRC, 'video/mp4') if os.path.exists(SRC) else ''
    vo_url = upload(VO, 'audio/mpeg') if os.path.exists(VO) else ''
    nodes, edges = build(src_url, vo_url)
    res = call('save_workflow', **({'workflow_id': wid} if wid else {}), name=NAME, nodes=nodes, edges=edges)
    if 'workflow_id' not in res:
        raise SystemExit(json.dumps(res, ensure_ascii=False)[:2000])
    json.dump({'workflow_id': res['workflow_id']}, open(IDS, 'w'))
    v = call('validate_workflow', workflow_id=res['workflow_id'])
    print(json.dumps({'edit_url': res.get('edit_url'), 'validate': v}, ensure_ascii=False, indent=1)[:3000])
