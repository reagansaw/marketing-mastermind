"""跨年《易经最后一卦》小狐狸画面画布：1 张定样 → 10 张同一只狐狸 → 11 段影片。只搭画布，不 Run。
建过的原地更新，ID 记在 yijing_fox_workflow.json。大字、字幕后制叠，图里不要字。"""
import json, os
from studio_api import call
HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'yijing_fox_workflow.json')

FOX = ('a small wild red fox with rust-orange fur, a white chest, black paws, amber eyes, a small notch in its left ear '
       'and a long bushy tail with a white tip')
STYLE = ('Photorealistic wildlife cinematography, real wet fur texture, natural water physics, a quiet Eastern landscape with mist and '
         'layered mountains, restrained colours, soft film grain. Vertical 9:16. Keep the upper third calm and uncluttered for a title. '
         'No text, no letters, no logos, no watermark, no people, no cartoon look.')
SAME = 'Keep exactly the same fox as in the reference image: same face, same notch in the left ear, same fur, same white tail tip. Change only the scene. '
# 编号: (秒, 口播, 画面标题, 提示)
SHOTS = {
 'S1': ('0–4', '最后一卦，不叫成功', '河中间，看着你',
        f'{FOX}, swimming in the middle of a wide dark river at night, only its head and the top of its back above the water, looking straight at the camera with determined eyes. '
        'Low camera right at the water surface, close shot, ripples spreading from its chest. Cold blue moonlight, a thin mist.'),
 'S2': ('4–8', '河还没有过完', '很大的河，很小的狐狸',
        'High wide view from above: the fox is a tiny shape swimming alone across a huge dark river, a thin V-shaped wake behind it, the far shore only a faint line in the mist. Cold blue moonlight.'),
 'S3': ('8–13', '快到岸了，尾巴湿了', '尾巴湿了',
        'The fox seen from behind in shallow water a few steps from a pebble shore, its long tail soaked, heavy and dripping, dragging in the water. Medium shot at water level, pre-dawn blue light.'),
 'S4': ('13–16', '差一点点，就到了', '差一点点',
        'Side view close shot: the fox in the water stretches its head and neck toward a dark rock at the edge of the shore, a clear gap of water still between its nose and the rock. Tense, still moment, pre-dawn blue light.'),
 'S5': ('16–21', '2026 最后一天，还没完成？', '对岸在放烟花',
        'The wet fox sits alone on a rock in the middle of the river, seen from behind, looking at a distant modern city skyline on the far shore with small golden New Year fireworks above it. The gold light reflects on the dark water. Lonely mood.'),
 'S6': ('21–26', '还没赚到，还没做到', '看着自己的倒影',
        'The tired wet fox stands on a flat rock with its head lowered, looking at its own blurred reflection in the dark water. Close shot from the side, dim blue light, water dripping from its chin.'),
 'S7': ('26–32', '没达成，不代表你输了', '抬头，第一道光',
        'The same rock at the first light of dawn: the wet fox lifts its head, the first warm golden light touches its face and eyes. Close portrait, three-quarter view, background still blue. A turning point from cold to warm.'),
 'S8': ('32–35', '你只是，还没过完河', '再下水',
        'The fox steps forward from the rock into the river again, front legs already in the water, body leaning ahead, calm and determined. Side view, medium shot, golden dawn light on the water.'),
 'S9': ('35–41', '后面，还有路', '岸上还有路',
        'Wide view from the river: the fox swims toward the shore, and beyond the shore a winding path leads up through green hills into misty mountains under a golden sunrise. The fox is small in the lower third.'),
 'S10': ('41–49', '转给他，会慢慢变好', '有人在岸上等他',
        'The wet fox reaches the shallow water at the shore, and a second fox, slightly bigger with darker fur, stands on the pebbles facing it and waits for it. The two foxes look at each other, a little space between them. Warm early morning light, side view, medium wide shot.'),
 'S11': ('49–56', '留言「否极泰来」· 2027 更好的一年', '一起看日出',
        'The two foxes sit side by side on the shore, seen from behind, watching a large golden sun rise over the river and the misty mountains. Their fur is dry and glowing at the edges. Wide calm shot, the foxes in the lower third, a big open golden sky above.'),
}
SOUND = ' Real animal movement, natural speed, one continuous shot, no cuts. Only natural water and wind sounds, no music, no speech.'
# 编号: (秒数，比口播多约 1 秒给剪接, 动作)
VIDEOS = {
 'S1': (5, 'The fox keeps swimming slowly toward the camera, small ripples moving out from its chest, eyes fixed on the camera. It blinks once. The camera floats gently at water level.'),
 'S2': (5, 'The tiny fox swims slowly forward, its V-shaped wake stretching behind it, mist drifting across the water. The high camera rises very slowly.'),
 'S3': (6, 'The fox wades slowly forward toward the shore, its soaked tail dragging through the water and dripping. It pauses and glances back at its tail. Steady camera at water level.'),
 'S4': (4, 'The fox stretches its neck toward the rock but does not reach it, the gap of water stays between them. Small waves push against its chest. Locked camera.'),
 'S5': (6, 'The fox sits still, only its ears and wet tail tip move a little. Small golden fireworks open and fade in the distance and their light flickers on the water. Very slow push-in.'),
 'S6': (6, 'The fox looks down at its reflection, water drips from its chin and breaks the reflection into ripples. It breathes slowly and its ears drop a little. Locked camera.'),
 'S7': (7, 'The fox lifts its head slowly, golden light spreads across its face, its wet fur moves slightly in the breeze, it takes one breath. Very slow push-in.'),
 'S8': (4, 'The fox takes two calm steps forward into the river and begins to swim. The camera follows sideways at the same speed.'),
 'S9': (7, 'The fox swims steadily toward the shore while mist opens slowly around the winding path and the hills, sunlight growing brighter. The camera rises gently to reveal the path.'),
 'S10': (9, 'The wet fox walks slowly out of the shallow water toward the second fox. The second fox takes one step forward and they gently touch noses. Then both stay still. Slow push-in.'),
 'S11': (9, 'The two foxes sit side by side, the sun rises slowly, one fox leans its head lightly against the other. Golden light spreads over the river. The camera pulls back very slowly.'),
}
NOTE = '\n'.join(['怎么用（照顺序）',
 '① 先跑「第1步 · S1 定样」，看狐狸喜不喜欢',
 '② 喜欢，才跑第2步 S2–S11（全部照 S1 那只狐狸）',
 '③ 图全部看过，再跑第3步 11 段影片（一次最多 3 段）',
 '画面没有字；老师的声音、大字、字幕剪接时叠上去'])

nodes, edges = [], []
def node(i, t, x, y, label, config, desc='', w=300, h=300):
    nodes.append({'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'width': w, 'height': h, 'data': {'label': label, 'description': desc, 'config': {'label': label, **config}}})
def edge(s, sh, t, th):
    edges.append({'id': f'{s}-{t}-{th}', 'type': 'deletable', 'source': s, 'target': t, 'sourceHandle': sh, 'targetHandle': th})

node('note', 'stickyNote', 0, -300, '怎么用', {'text': NOTE}, w=520, h=220)
for k, (code, (sec, line, title, p)) in enumerate(SHOTS.items()):
    first = code == 'S1'
    x, y = (0, 0) if first else (900 + ((k - 1) % 5) * 720, ((k - 1) // 5) * 520)
    step = '第1步 · S1 定样' if first else f'第2步 · {code}'
    node(f'{code}_t', 'textInput', x, y, f'{code} 提示 · {title}', {'text': (p if first else SAME + p) + ' ' + STYLE}, w=300, h=200)
    node(code, 'aiImage', x + 340, y, f'{step} · {title}',
         {'model': 'seedream-5-pro', 'seedreamMode': 't2i' if first else 'i2i', 'imageInputCount': 0 if first else 1, 'aspectRatio': '9:16', 'resolution': '2K', 'status': 'idle'},
         f'🟢 {sec} 秒 · {line}' + ('' if first else ' · 等 S1 好了再按'))
    edge(f'{code}_t', None, code, 'prompt')
    if not first: edge('S1', 'result', code, 'image-0')
for k, (code, (dur, p)) in enumerate(VIDEOS.items()):
    x, y = 900 + (k % 5) * 720, 1150 + (k // 5) * 520
    node(f'{code}_vt', 'textInput', x, y, f'{code} 动作提示', {'text': p + SOUND}, w=300, h=200)
    node(f'{code}_v', 'aiVideo', x + 340, y, f'第3步 · {code} 影片 · {SHOTS[code][2]}',
         {'model': 'magi-2', 'generationType': 'image-to-video', 'aspectRatio': '9:16', 'resolution': '1080p', 'duration': str(dur), 'generateAudio': True,
          'refImageCount': 0, 'referenceVideoCount': 0, 'referenceAudioCount': 0, 'multiShot': False, 'status': 'idle'}, f'🟢 等 {code} 的图好了再按')
    edge(f'{code}_vt', None, f'{code}_v', 'prompt')
    edge(code, 'result', f'{code}_v', 'first-frame')

if __name__ == '__main__':
    wid = json.load(open(IDS))['workflow_id'] if os.path.exists(IDS) else None
    r = call('save_workflow', **({'workflow_id': wid} if wid else {}), name='Suyen · 跨年 易经最后一卦 · 小狐狸画面', nodes=nodes, edges=edges)
    if 'workflow_id' not in r: raise SystemExit(json.dumps(r, ensure_ascii=False)[:2000])
    json.dump({'workflow_id': r['workflow_id']}, open(IDS, 'w'))
    print(r.get('edit_url'))
    v = call('validate_workflow', workflow_id=r['workflow_id']); v.pop('summary', None); print(json.dumps(v, ensure_ascii=False)[:1500])
    print(json.dumps(call('run_nodes', workflow_id=r['workflow_id'], node_ids=['S1'], dry_run=True), ensure_ascii=False)[:1200])
