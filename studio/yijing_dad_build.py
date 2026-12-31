"""跨年《他不敢进家门》画面画布：3 张角色卡 → 12 张首帧图 → 12 段影片（老师旁白，演员不开口）。只搭画布，不 Run。
建过的原地更新，ID 记在 yijing_dad_workflow.json。大字、字幕后制叠，画面里不要字。"""
import json, os
from studio_api import call
HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'yijing_dad_workflow.json')

CN = 'of southern Chinese (Hokkien / Cantonese) descent, clearly ethnic Chinese East Asian facial features, light warm skin tone'
DAD = f'a Malaysian Chinese small shop owner, a father, 45, {CN}, short straight black hair with a little grey at the sides, slightly tired kind eyes, light stubble, a wrinkled navy polo shirt and dark trousers, a faint gentle smile'
GIRL = f'a Malaysian Chinese girl, 7, {CN}, round face, straight shoulder-length black hair with a small yellow hair clip, a plain light yellow T-shirt and blue shorts, a bright warm closed-mouth smile, happy to see her father come home'
MUM = f'a Malaysian Chinese mother, 42, {CN}, soft oval face, straight black hair tied low, a plain pale sage green blouse, a gentle warm closed-mouth smile with soft caring eyes, as if welcoming her family home'
REAL = ('Real skin with pores and small uneven details, no beauty filter, not a studio photo. ')
STYLE = ('Cinematic realistic film still, Malaysian home setting, natural mixed light, shallow depth of field, soft film grain. Vertical 9:16. '
         'Keep the upper quarter calm for a title. All mouths closed, nobody is speaking. No text, no letters, no numbers, no readable signs, no logos, no watermark.')
CARDS = {
 'K1': ('爸爸', DAD), 'K2': ('女儿', GIRL), 'K3': ('妈妈', MUM),
}
CARD_STYLE = ('Character reference photo: one person only, standing, full body, facing the camera, relaxed, mouth closed, plain light grey background, soft even daylight, no hard shadows. '
              + REAL + 'Vertical 9:16. No text, no watermark. ')
NAME = {'K1': 'the father', 'K2': 'the little girl', 'K3': 'the mother'}
# 编号: (秒, 口播, 标题, 用到的角色, 首帧, 片长, 动作)
SHOTS = {
 'D1': ('0–6', '他把车停在家门口，不敢进去', '坐在车里不敢进', ['K1'],
        'Night. View through the windscreen of an ordinary parked car, right-hand drive: the father sits alone in the driver seat, engine off, both hands still on the steering wheel, staring ahead. Warm window light of a Malaysian terrace house glows softly on his face and reflects on the glass. Medium close shot.',
        7, 'He sits still, breathes out slowly, glances toward the lit house, then looks down again. Reflections of the warm house light shift slightly on the glass. Very slow push-in.'),
 'D2': ('6–9', '店收了一间', '拉下铁闸', ['K1'],
        'Evening. The father, seen from behind, pulls down the metal roller shutter of a small empty Malaysian shophouse unit. Bare shelves inside, a few cardboard boxes on the floor. Cool street light. Wide shot.',
        5, 'He pulls the shutter down the last part of the way until it closes, then rests one palm on it and lowers his head. Locked camera.'),
 'D3': ('9–13', '答应女儿的旅行，也没去成', '女儿画的海边', ['K1'],
        'Inside the parked car at night: a child\'s crayon drawing of three people holding hands at the beach lies on the passenger seat. The father\'s hand rests beside it. Close shot from above, dim warm light. The drawing has no words.',
        5, 'His fingers slowly slide over the edge of the drawing and stop. The light is still. Slow push-in on the drawing.'),
 'D4': ('13–18', '他觉得，自己很没用，一点小事都做不好', '头靠在方向盘上', ['K1'],
        'Inside the parked car at night: the father leans his forehead on the back of his hands on the steering wheel, eyes closed. Close side view, warm house light behind him out of focus.',
        6, 'His shoulders rise and fall with one heavy breath, he stays with his forehead on his hands. Locked camera.'),
 'D5': ('18–20', '门开了，女儿跑出来', '门开了', ['K2'],
        'Night. The front door of a Malaysian terrace house is open and warm light pours onto the small porch. The little girl in slippers has just stepped out toward the open gate, happy. Seen from the street at the height of a car, wide shot.',
        4, 'The girl runs across the porch toward the camera with a smile, mouth closed. The warm light stays behind her. Locked camera.'),
 'D6': ('20–25', '爸爸，你吃饭了没有？', '隔着车窗看他', ['K1', 'K2'],
        'Night, from inside the car: in the foreground the father, seen from behind his shoulder, turns to the side window. Outside the closed window the little girl stands close with one palm on the glass, looking at him with a gentle worried smile. Warm house light behind her.',
        6, 'The girl tilts her head and looks at him softly, mouth closed. The father turns his face to her and his eyes become wet. Slow push-in.'),
 'D7': ('25–30', '桌上的菜没有人动过，全家都在等他', '一桌没动过的菜', ['K3', 'K2'],
        'A simple Malaysian Chinese dining room at night. A round table full of untouched home-cooked dishes, four clean empty bowls, one empty chair closest to the camera. The mother and the little girl sit on the far side and look toward the camera with warm smiles, mouths closed. Eye level, from the doorway.',
        6, 'The camera moves slowly from the doorway toward the empty chair. The mother gives a small nod, the girl smiles. A little steam rises from the soup.'),
 'D8': ('30–38', '最后一卦，不叫成功，叫「未济」', '坐下来，窗外放烟花', ['K1'],
        'The father sits at the family dining table in front of the untouched dishes. Through the window behind him small golden New Year fireworks open in the night sky. He looks down, moved, his face half lit by warm lamp light. Medium shot.',
        9, 'Fireworks open and fade softly outside the window. He slowly lifts his eyes from the table and his face relaxes a little. Very slow push-in.'),
 'D9': ('38–42', '没达成，不代表你输了', '女儿把饭推给他', ['K1', 'K2'],
        'At the dining table the little girl sits next to her father and pushes a bowl of rice in front of him with both hands. He looks at her, eyes wet, a small smile. Close two-shot, warm lamp light.',
        6, 'The bowl slides the last few centimetres and stops in front of him. He looks at the girl, smiles a little and gently puts his hand on her head. Locked camera.'),
 'D10': ('41–49', '否，是塞住。泰，是通了。塞到了尽头，路就会通', '路通了，去海边', ['K1', 'K2'],
        'Dawn, from the back seat of a car, right-hand drive: the father drives and the little girl sits in the front passenger seat with her seat belt on. Through the windscreen a clear empty coastal road opens toward the sea and a golden sunrise. A child\'s crayon drawing of a family at the beach is tucked at the edge of the dashboard. The drawing has no words.',
        9, 'The car drives steadily out of a shaded stretch between trees into open golden light, and the sea appears ahead. The girl points at the sea with a happy smile, mouth closed. The camera stays steady in the back seat.'),
 'D11': ('49–53', '转给那个，觉得自己什么都做不好的人', '一家人看烟花', ['K1', 'K2', 'K3'],
        'Seen from behind: the father in the middle, the mother on his left, the little girl on his right, standing close together on the porch of their terrace house, watching golden fireworks over the neighbourhood roofs. Wide calm shot, big night sky above.',
        6, 'Fireworks open slowly in the sky, the girl leans against her father and he puts an arm around both of them. Camera pulls back very slowly.'),
 'D12': ('53–58', '留言「否极泰来」· 2027', '重新拉开铁闸', ['K1'],
        'Early morning at golden sunrise: the father, seen from behind in a clean white polo shirt, pushes up the metal roller shutter of a small Malaysian shophouse. Bright golden sunlight falls into the shop. Wide shot, open sky above the shop.',
        8, 'He pushes the shutter all the way up, golden light fills the shop, he stands straight and takes one deep breath. Slow push-in, then hold still.'),
}
MOVE = ' Natural human movement and speed, one continuous shot, no cuts. All mouths stay closed, nobody speaks. Only quiet natural room and street sounds, no music, no voice.'
NOTE = '\n'.join(['怎么用（照顺序）', '① 先跑第1步 3 张角色卡，看脸喜不喜欢', '② 喜欢，才跑第2步 12 张图', '③ 图全部看过，再跑第3步影片（一次最多 3 段）',
                  '画面没有字，演员不开口；老师的声音、大字、字幕剪接时叠上去'])

nodes, edges = [], []
def node(i, t, x, y, label, config, desc='', w=300, h=300):
    nodes.append({'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'width': w, 'height': h, 'data': {'label': label, 'description': desc, 'config': {'label': label, **config}}})
def edge(s, sh, t, th):
    edges.append({'id': f'{s}-{t}-{th}', 'type': 'deletable', 'source': s, 'target': t, 'sourceHandle': sh, 'targetHandle': th})
def image(i, x, y, label, prompt, refs, desc):
    node(f'{i}_t', 'textInput', x, y, f'{i} 图提示', {'text': prompt}, h=200)
    node(i, 'aiImage', x + 340, y, label, {'model': 'seedream-5-pro', 'seedreamMode': 'i2i' if refs else 't2i', 'imageInputCount': len(refs), 'aspectRatio': '9:16', 'resolution': '2K', 'status': 'idle'}, desc)
    edge(f'{i}_t', None, i, 'prompt')
    for n, r in enumerate(refs): edge(r, 'result', i, f'image-{n}')

node('note', 'stickyNote', 0, -320, '怎么用', {'text': NOTE}, w=560, h=240)
for k, (c, (name, who)) in enumerate(CARDS.items()):
    image(c, 0, k * 520, f'第1步 · {c} 角色卡 · {name}', CARD_STYLE + who + '.', [], '🟢 先跑这张')
for k, (c, (sec, line, title, who, still, dur, move)) in enumerate(SHOTS.items()):
    y = k * 520
    keep = ' '.join(f'Reference image {n + 1} is {NAME[r]}: keep exactly the same face, age and hair.' for n, r in enumerate(who))
    cloth = '' if c == 'D12' else 'Keep their clothes from the reference images. '
    image(c, 900, y, f'第2步 · {c} · {title}', f'{keep} {cloth}Change only the pose and the scene. {still} {REAL}{STYLE}', who, f'🟢 {sec} 秒 · {line}')
    node(f'{c}_vt', 'textInput', 1700, y, f'{c} 动作提示', {'text': move + MOVE}, h=200)
    node(f'{c}_v', 'aiVideo', 2040, y, f'第3步 · {c} 影片 · {title}',
         {'model': 'magi-2', 'generationType': 'image-to-video', 'aspectRatio': '9:16', 'resolution': '1080p', 'duration': str(dur), 'generateAudio': True,
          'refImageCount': 0, 'referenceVideoCount': 0, 'referenceAudioCount': 0, 'multiShot': False, 'status': 'idle'}, f'🟢 等 {c} 的图看过再按 · {dur} 秒')
    edge(f'{c}_vt', None, f'{c}_v', 'prompt'); edge(c, 'result', f'{c}_v', 'first-frame')

if __name__ == '__main__':
    wid = json.load(open(IDS))['workflow_id'] if os.path.exists(IDS) else None
    r = call('save_workflow', **({'workflow_id': wid} if wid else {}), name='Suyen · 跨年 他不敢进家门 · 画面', nodes=nodes, edges=edges)
    if 'workflow_id' not in r: raise SystemExit(json.dumps(r, ensure_ascii=False)[:2000])
    json.dump({'workflow_id': r['workflow_id']}, open(IDS, 'w'))
    print(r.get('edit_url'), 'video sec', sum(s[5] for s in SHOTS.values()))
    v = call('validate_workflow', workflow_id=r['workflow_id']); v.pop('summary', None); print(json.dumps(v, ensure_ascii=False)[:1200])
    d = call('run_nodes', workflow_id=r['workflow_id'], node_ids=list(CARDS), dry_run=True)
    print('ready', [x['title'] for x in d.get('ready', [])], 'blocked', d.get('blocked'))
