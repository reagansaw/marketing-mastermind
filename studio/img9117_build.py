"""IMG_9117「别再跟人讲目标了」· 竖版 9:16 B-roll + 挡脸贴图画布。只搭画布，不 Run（Run 由 Reagan 按）。
用法：python3 img9117_build.py            新建
      python3 img9117_build.py --update   原地改（已跑出的结果保留）"""
import json, sys
from studio_api import call

WORKFLOW_ID = 'ac3712a3-e94b-4a57-969c-93d595b2b3e2'   # 12-05 建好，之后用 --update
NAME = 'IMG_9117 · 别再跟人讲目标了 · B-roll 10 场 + 挡脸贴图 + 悲伤 BGM · 20261205'

PEOPLE = ("Photorealistic live-action, cinematic, shot on a cinema camera, natural skin texture, believable Malaysian Chinese people "
          "(none is a celebrity; no woman with a short bob and glasses), natural hands with five fingers, faces consistent, no morphing. "
          "Soft melancholic grade, muted warm-neutral colours, no yellow or sepia filter, no purple. No text, no subtitles, no logos, no watermark. No audio.")
LIGHT = ("Cinematic, photorealistic, soft volumetric light, light haze, warm gold light against deep blue-black shadows, quiet and hopeful. "
         "No text, no letters, no Chinese characters, no logos, no watermark. No purple. No audio.")

# (id, 用在哪一句, 秒数, 类型 people/light, 提示)
SCENES = [
    ('b01_books', '0:28「小小你必须百科全书全部会完」', 5, 'people',
     "At night in a small HDB-flat bedroom, a Malaysian Chinese girl about 7 years old sits at a desk buried under a tall stack of encyclopedias and "
     "workbooks, one desk lamp, she rubs her tired eyes and keeps writing. Slow push-in, quiet and heavy."),
    ('b02_weekend', '0:34「十八般武艺 · 礼拜六礼拜自己的时间都没有」', 5, 'people',
     "Weekend morning: a Malaysian Chinese boy about 9 carries a violin case and a heavy school bag, his mother walks fast ahead holding his wrist past a "
     "playground where other children play; he looks back at the swings. Handheld tracking shot, sad."),
    ('b03_exam', '0:53「你都不可以考 fail · 老师又影响到他的 KPI」', 5, 'people',
     "Close-up of an exam paper on a classroom desk covered with red crosses and a low score circled in red; a teenage student's hands grip the paper "
     "edges tightly; rack focus to a teacher in the background frowning at a clipboard. Slow push-in."),
    ('b04_layers', '1:04「压力是一层一层一层压下来的」', 5, 'people',
     "A Malaysian Chinese secondary-school student in uniform sits alone in an empty classroom at dusk, head down on the desk, surrounded by towering "
     "piles of textbooks and test papers on every side; slow overhead crane shot rising up, the student getting smaller and smaller."),
    ('b05_office', '1:16「等到你做工的时候 · 你看起来恐怖」', 5, 'people',
     "Late at night in a Kuala Lumpur open-plan office, one young Malaysian Chinese employee in his late 20s still at his desk under a single light, "
     "staring at a laptop full of red targets, the rest of the floor dark and empty; he exhales and loosens his collar. Slow push-in."),
    ('b06_ai', '1:22「你还要面临 AI 的挑战 · 竞争者也不是人」', 5, 'people',
     "In a cold modern office, a young Malaysian Chinese employee sits at a desk facing a sleek white humanoid robot sitting at the next desk, typing at "
     "inhuman speed with screens of code flashing; the employee slowly turns to look at it, worried. Cold blue light, slow lateral dolly."),
    ('b07_panic', '2:53「时代变化得太快 · 他 panic，他乱了」', 5, 'people',
     "A busy city crossing in Kuala Lumpur at dusk: crowds rush past in blurred time-lapse streaks while one young Malaysian Chinese woman stands "
     "completely still in the middle, lost, looking around. Locked-off camera, the crowd blurs around her."),
    ('b08_lamp', '3:08「每一个人都希望有一盏灯 · 指引迷津」', 5, 'light',
     "A dark misty night path in a quiet forest; far ahead one warm paper lantern slowly lights up and glows, its golden light spreading through the fog "
     "and revealing the path. Slow push-in toward the lantern."),
    ('b09_step', '3:17「不用走太远 · 就走出那一步就好了」', 5, 'light',
     "A dark room; a door slowly opens and warm golden sunlight floods in across the floor; a person's foot in a simple sneaker takes one step forward "
     "into the light (only feet visible, no face). Low angle, slow motion."),
    ('b10_bealight', '4:23「当你找到那一道光 · 你也可以成为那一道光」', 5, 'light',
     "On a dark hillside at blue hour, one person holding a glowing paper lantern (seen from behind, no face) lights the lantern of the next person, "
     "who lights the next, a line of warm lights spreading into the distance. Slow lateral dolly."),
]

STICKERS = [
    ('s1_sun', '挡脸贴图 A · 微笑小太阳（呼应「一道光」）',
     "A single cute glossy 3D emoji-style sticker: a round warm golden smiling sun face with soft rays, gentle closed-eye happy smile, rosy cheeks, "
     "thick clean white sticker outline. Centered, filling 80% of the frame, front view."),
    ('s2_smile', '挡脸贴图 B · 经典微笑 emoji',
     "A single glossy 3D yellow smiling-face emoji sticker, warm gentle smile, rosy cheeks, thick clean white sticker outline. Centered, filling 80% "
     "of the frame, front view."),
    ('s3_lantern', '挡脸贴图 C · 微笑小灯笼',
     "A single cute glossy 3D emoji-style sticker: a round glowing red-and-gold Chinese paper lantern with a gentle smiling face, warm inner glow, thick "
     "clean white sticker outline. Centered, filling 80% of the frame, front view."),
]
STICKER_BG = (" Background: perfectly flat solid pure green #00FF00 chroma-key colour, no gradient, no shadow on the background, nothing else in "
              "the frame. No text, no logo, no watermark.")

NOTE = """IMG_9117「别再跟人讲目标了」（林舒苑挡书口播 5 分多钟）
① 挡脸贴图：3 个选项（小太阳 / 微笑 emoji / 小灯笼），绿底方便我抠。先跑这 3 张，挑一个跟我说。
（12-05 第二轮：整支 1.3 倍、「拿手好菜 / 奇门遁甲」那段剪掉，所以 b11 奇门盘已删；片尾留言「精彩人生」）
② B-roll 10 场，竖版 9:16，每场 5 秒，Seedance 2.5 · 1080p · 没声音。
   有人的场景（小孩、学生、上班族）用别的演员，不是林舒苑。
   光 / 灯笼那 3 场先跑第一帧图，满意再跑影片。
③ BGM：悲伤、有共鸣，3 分多钟，前段低沉，大约 2:03 转成有希望（讲到「一盏明灯」）。没有人声。
建议先跑 b01、b08 各一支看效果，再跑其余。
跑完开着画布一两分钟，结果才存回来；跟我说，我把「等待画面」换成真的。"""

BGM = ("Instrumental background music for an emotional Chinese talking-head reel, no vocals, about 3 minutes 16 seconds, 66 BPM, A minor. "
       "0:00–2:03 sad and resonant: soft solo felt piano with slow broken chords (Am–F–C–G), warm low cello pad, lots of space, intimate, a little "
       "lonely, like quietly understanding someone's pressure. 2:03 onward the mood turns hopeful: a gentle rising piano melody, light strings swell, "
       "major-key feeling (C–G–Am–F), warm and uplifting but still calm. Fade out at the end. Keep it under a voice: no drums, no busy high notes.")

OUTH = {'aiImage': 'result', 'aiVideo': 'result', 'fileUpload': 'output', 'aiMusic': 'result'}

def build():
    nodes, edges, types = [], [], {}
    def node(i, t, x, y, label, config, w=None, h=None):
        n = {'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'data': {'label': label, 'config': config}}
        if w: n['width'] = w; n['height'] = h; n['style'] = {'width': w, 'height': h}
        nodes.append(n); types[i] = t
    def edge(src, tgt, th):
        edges.append({'id': f'e_{src}_{tgt}_{th}', 'source': src, 'sourceHandle': OUTH.get(types.get(src)), 'target': tgt,
                      'targetHandle': th, 'type': 'deletable'})
    node('note', 'stickyNote', 0, -520, '使用说明', {'text': NOTE}, 980, 380)
    for k, (sid, label, prompt) in enumerate(STICKERS):
        x = k * 840
        node(f'{sid}_txt', 'textInput', x, -60, f'{label} · 提示', {'text': prompt + STICKER_BG})
        node(f'{sid}_img', 'aiImage', x + 420, -60, label,
             {'model': 'gpt-image-2', 'gptImage2Mode': 't2i', 'imageInputCount': 0, 'aspectRatio': '1:1', 'resolution': '2K',
              'gptImage2Quality': 'high', 'status': 'idle'})
        edge(f'{sid}_txt', f'{sid}_img', 'prompt')
    for k, (sid, where, dur, kind, beats) in enumerate(SCENES):
        y = 420 + k * 460
        vid_cfg = {'model': 'seedance-2.5', 'qualityMode': 'hd', 'generationType': 'text-to-video', 'aspectRatio': '9:16', 'resolution': '1080p',
                   'duration': str(dur), 'multiShot': False, 'generateAudio': False, 'refImageCount': 0, 'referenceAudioCount': 0,
                   'referenceVideoCount': 0, 'status': 'idle'}
        if kind == 'light':
            node(f'{sid}_img_txt', 'textInput', 0, y, f'{where} · 第一帧提示', {'text': 'A vertical 9:16 cinematic still. ' + beats + ' ' + LIGHT})
            node(f'{sid}_img', 'aiImage', 420, y, f'① 第一帧 · {where}',
                 {'model': 'gpt-image-2', 'gptImage2Mode': 't2i', 'imageInputCount': 0, 'aspectRatio': '9:16', 'resolution': '2K',
                  'gptImage2Quality': 'high', 'status': 'idle'})
            edge(f'{sid}_img_txt', f'{sid}_img', 'prompt')
            vtxt = f"{dur}-second vertical 9:16 cinematic shot, one continuous shot, no cuts. @image1 is the first frame. " + beats + ' ' + LIGHT
            vid_cfg['refImageCount'] = 1
        else:
            vtxt = f"{dur}-second vertical 9:16 video, one continuous shot. " + beats + ' ' + PEOPLE
        node(f'{sid}_vid_txt', 'textInput', 840, y, f'{where} · 影片提示', {'text': vtxt})
        node(f'{sid}_vid', 'aiVideo', 1260, y, f'② 影片 · {where}（{dur} 秒）', vid_cfg)
        edge(f'{sid}_vid_txt', f'{sid}_vid', 'prompt')
        if kind == 'light': edge(f'{sid}_img', f'{sid}_vid', 'ref-image-1')
    # ---- BGM ----
    node('bgm_txt', 'textInput', 1700, -60, 'BGM 提示', {'text': BGM})
    node('bgm', 'aiMusic', 2120, -60, 'BGM · 悲伤共鸣 → 希望（约 3 分 16 秒）', {'prompt': BGM, 'instrumental': True, 'duration': 196, 'status': 'idle'})
    edge('bgm_txt', 'bgm', 'prompt')
    return nodes, edges

if __name__ == '__main__':
    nodes, edges = build()
    wid = WORKFLOW_ID if '--update' in sys.argv else None
    if wid:
        cur = call('get_workflow', workflow_id=wid); cur = cur.get('workflow', cur)
        old = {n['id']: n for n in cur['nodes']}
        if any(n['data']['config'].get('status') == 'running' for n in old.values()) and '--force' not in sys.argv:
            sys.exit('还在跑，等跑完再改')
        for n in nodes:
            o = old.get(n['id']); oc = o['data']['config'] if o else {}
            if o and (oc.get('resultUrl') or oc.get('historyId') or oc.get('status') == 'running'):
                n['data']['config'] = oc; n['position'] = o.get('position', n['position'])
    res = call('save_workflow', **({'workflow_id': wid} if wid else {}), name=NAME, nodes=nodes, edges=edges)
    print(json.dumps({k: v for k, v in res.items() if k in ('workflow_id', 'created', 'edit_url', 'node_count', 'edge_count', 'error', 'body')}, ensure_ascii=False))
    if 'workflow_id' in res:
        v = call('validate_workflow', workflow_id=res['workflow_id'])
        print('ready_to_run', v.get('ready_to_run'), 'errors', v.get('validation', {}).get('errors'), 'warnings', v.get('validation', {}).get('warnings'))
