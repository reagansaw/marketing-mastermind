"""Suyen · Marketing V2（2027 奇门战略大会 11 支广告）· 每支一张 B-roll 画布（16:9），另外一张「共用 · 奇门八神」。
先跑第一帧图（gpt-image-2），满意再跑影片（grok-imagine-1.5 720p）。只搭画布，不 Run（Run 花 Reagan 的点数，他自己按）。
B-roll 的编号、用在哪一句、中文说明照 pipeline/marketing-v2/gen_mv.py 的 SPEC（01 照 MarketingV2.tsx），时间照成片 mv2-epmvNN.json。
用法：python3 mv2_build.py            全部（建过的原地更新，已跑出的结果保留）
      python3 mv2_build.py 2 7 0      只做第 2、7 支和共用画布（0）"""
import importlib.util, json, os, sys, types
from studio_api import call
from suyen_eps_build import STYLE, REAL, LOCK, OUTH

HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'mv2_workflows.json')
REPO = os.path.dirname(HERE)
SRC = os.path.join(REPO, 'remotion', 'src')
sys.modules.setdefault('jieba', types.SimpleNamespace(setLogLevel=lambda *a: None, add_word=lambda *a, **k: None, cut=lambda s: [s]))
_sp = importlib.util.spec_from_file_location('gen_mv', os.path.join(REPO, 'project/suyen2027conference/pipeline/marketing-v2/gen_mv.py'))
gen_mv = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(gen_mv)

TITLE = {1: '身弱', 2: '犯太岁', 3: '丁未五行', 4: '身强', 5: '水命人', 6: '忙一整年', 7: '命坐值符', 8: '财库年', 9: '事业赛道', 10: '后悔决定', 11: '合作'}
SHARED = 'BALL-8shen'   # 奇门八神共用：02-3 04-3 07-4 10-2 都用这一支
B01 = [('B01-1', 2.06, 5.55, '雾中一只古铜宝箱半埋在土里，箱缝透出微弱金光（财藏起来）'),
       ('B01-2', 10.7, 13.99, '中式金库大门缓缓打开，金光涌出，里面是发光的元宝和铜钱'),
       ('B01-3', 35.42, 39.68, '日出金光洒进中式大宅庭院，朱红大门打开，红灯笼轻晃')]

# 编号 → (第一帧提示, 影片动作)；演员一律马来西亚华人，不是 Suyen
P = {
 'B01-1': ("In a misty ancient forest clearing at dawn, an antique bronze treasure chest lies half-buried in dark earth, covered by fallen leaves and moss; "
           "a faint warm golden light leaks out through the gap under its lid. Low-angle close shot, soft fog, no people.",
           "The golden light leaking from the gap slowly pulses brighter; a few leaves drift down; fog moves gently."),
 'B01-2': ("A massive traditional Chinese treasury door of dark lacquered wood with gold studs, opened halfway; brilliant warm golden light pours out from inside "
           "where piles of glowing gold ingots (yuanbao) and strings of ancient copper coins are visible. Symmetrical eye-level shot, no people.",
           "The heavy doors slowly swing fully open and the golden light floods out toward the camera; gold dust floats in the beam."),
 'B01-3': ("A grand traditional Chinese mansion courtyard at sunrise: tall vermilion gates stand open, red lanterns hang under the curved eaves, golden morning "
           "light streams in through the gate across the stone courtyard, golden dust in the air. Wide shot, no people.",
           "Golden sunlight slowly sweeps into the courtyard through the open gates; the red lanterns sway gently; gold dust drifts."),
 SHARED: ("A vast dark ancient Chinese temple hall seen from a high three-quarter angle. On the polished black stone floor, eight large round antique-gold "
          "bronze medallions are inlaid in a perfect circle around a glowing golden Qimen nine-palace grid. Each medallion carries a clear, beautifully sculpted "
          "gold relief of one of the Eight Qimen Deities, each one instantly recognisable: "
          "(1) Zhi Fu — a majestic celestial commander in golden armour and crown holding a jade tablet, the leader, its medallion slightly larger and brightest; "
          "(2) Teng She — a winged flying serpent coiled in flames; "
          "(3) Tai Yin — a graceful moon goddess in flowing robes beside a crescent moon; "
          "(4) the deity of union and partnership (a wood deity) — two gentle robed figures standing face to face and clasping hands, a red thread of fate tied between their wrists, a blossoming plum-tree branch arching over them like a gate, symbol of harmony, marriage, matchmaking, trade and joining hands in business; "
          "(5) Bai Hu — a fierce white tiger leaping; "
          "(6) a single ancient tortoise alone, walking, with a beautifully patterned shell — ONLY a tortoise, absolutely no snake or serpent anywhere on or around this medallion; "
          "(7) Jiu Di — a calm earth deity seated on solid mountains, steady and grounded; "
          "(8) Jiu Tian — a celestial warrior goddess soaring through clouds with a sword raised to the sky. "
          "The eight figures are distinct characters (deities and sacred animals), not landscapes or abstract waves. "
          "At the centre a column of soft golden light rises toward the roof. Red lacquered pillars, red silk banners and bronze lanterns at the sides, "
          "incense haze drifting low over the floor. No people standing in the hall, no text, no readable characters.",
          "The eight deity medallions light up one after another around the circle, starting from Zhi Fu, each relief glowing gold as it lights; "
          "then the central column of light grows taller and brighter. "),
 'B02-1': ("A traditional Chinese New Year folk-print style backdrop in deep cinnabar red with fine gold patterns; four elegant golden paper-cut style "
           "silhouettes of zodiac animals stand in a row: a rat, an ox, a goat and a dog. Centered flat frontal composition, rich texture, no people, "
           "no text.",
           "The four golden zodiac silhouettes light up one by one from left to right (rat, ox, goat, dog) with a soft gold shimmer. "),
 'B02-2': ("An old Chinese shophouse street at dusk under heavy dark storm clouds; then the clouds break open in the centre and warm golden sunbeams fall onto "
           "the street; shop signboards are blank, shutters half-open. Wide street-level shot, no people.",
           "The dark clouds slowly part, golden light spreads down the street and the shop windows light up one by one. "),
 'B02-4': ("In a warm elegant tea room, a kind Malaysian Chinese elder businessman in his 60s in a dark jacket slides a folder of documents across a rosewood "
           "table toward a younger Malaysian Chinese businessman in his 30s; two other partners at the table reach in for a handshake. Warm window light, "
           "medium shot. " + REAL,
           "The elder pushes the folder forward with a warm smile and the younger man shakes his hand. Only these small movements. "),
 'B02-5': ("A traditional Chinese old street at night lined with hundreds of glowing red lanterns; golden fireworks burst in the dark sky above the curved "
           "tiled roofs. Wide low-angle shot, festive and grand, no readable signs, no people in focus.",
           "Golden fireworks bloom one after another in the sky; the lanterns sway softly in the breeze. "),
 'B03-1': ("An antique bronze luopan compass floats in darkness; around it the five elements orbit slowly as glowing forms: a flame, a drop of water, a small "
           "green sapling, a gold ingot and a clump of earth. Centered, dramatic rim light, no text.",
           "The five elements slowly orbit around the floating compass while its outer ring turns. "),
 'B03-2': ("Close-up of a flame descending onto dry cracked yellow earth; where the fire touches, the cracks glow with molten gold light; distant ink-wash "
           "mountain ridges in the background. Warm and powerful, no people.",
           "The flame settles into the earth and golden light spreads through the cracks. "),
 'B03-3': ("Endless golden rice terraces on a mountainside at sunrise above a sea of clouds; the first sunlight lights up the terraces layer by layer. "
           "Wide aerial shot, no people.",
           "The sunlight sweeps down the terraces, lighting them one layer at a time; the clouds roll gently. "),
 'B04-1': ("Countless tiny golden light particles fly in from every direction in a dark space and gather above a large antique bronze-gold ingot (yuanbao) "
           "resting on a black lacquered stand. Centered, dark background, no people.",
           "The golden particles stream in and swirl into the ingot, which glows brighter and brighter. "),
 'B04-2': ("A long stone stairway rising from a sea of clouds up to a glowing traditional Chinese palace on a mountain peak at dawn; the steps are lined with "
           "stone lanterns. Low-angle wide shot looking up the stairs, no people.",
           "The steps light up one after another with golden light from bottom to top, leading to the glowing palace. "),
 'B05-1': ("Close-up of two cupped elegant hands (only hands and wrists, cream sleeves) holding shimmering golden water with tiny gold flakes; the water slips "
           "and drips through the gaps between the fingers. Dark background, soft rim light. " + REAL,
           "Golden water keeps leaking through the fingers and falling in sparkling drops. "),
 'B05-2': ("A mountain spring flows down mossy stones into a large antique bronze treasure bowl (ju bao pen); the water surface glows gold and small golden "
           "light particles swirl and gather in it. Close-medium shot, misty forest, no people.",
           "The spring keeps flowing in and the golden particles swirl inward, gathering in the bowl. "),
 'B05-3': ("Top-down view of an ancient sand-table city model on a dark wooden table; an elegant hand (only hand and cream sleeve) places a single golden chess "
           "piece onto the board, and the city blocks around it glow. Warm candle light. " + REAL,
           "The hand sets the golden piece down and the city blocks light up one block after another around it. "),
 'B06-1': ("A Malaysian Chinese restaurant owner in his 40s sits alone in his closed restaurant late at night, checking a thick account ledger under a single "
           "lamp; on the table banknotes pile up on one side and slide off the other edge into darkness. Medium shot. " + REAL,
           "He flips a ledger page and frowns while banknotes keep slipping off the table edge. "),
 'B06-2': ("Close-up at an office desk: a Malaysian Chinese businessman's hand holds a pen hovering above a contract signature line (no readable text), "
           "hesitating; across the table another person's hand is ready to pull the contract away. Shallow depth of field. " + REAL,
           "The pen hovers and trembles, never touching the paper; the other hand slowly slides the contract away out of frame. "),
 'B06-3': ("Top-down view of a huge golden Qimen nine-palace grid inlaid in a dark stone floor of a vast hall (engraved patterns only, no readable characters), "
           "faint golden lines. No people.",
           "The nine squares light up one after another with golden light, spiralling from the centre outward. "),
 'B07-1': ("Inside an ancient bronze treasury vault with its door open, a pile of gold coins on the floor; a crack in the stone floor lets the coins keep "
           "slipping down into darkness. Moody warm light, no people.",
           "Gold coins keep sliding into the crack and disappearing; the pile slowly shrinks. "),
 'B07-2': ("A Malaysian Chinese businessman in his 40s in a white shirt carries a huge heavy wooden crate on his back alone, climbing a very long steep stone "
           "stairway up a mountain, sweating, other people far away. Wide shot from below. " + REAL,
           "He climbs slowly, step by step, getting slower under the weight. "),
 'B07-3': ("A deep night sky with one bright golden star; a beam of golden light falls from the star into an open ancient bronze treasury below, where golden "
           "light gathers toward the centre. Vertical light beam, dramatic, no people.",
           "The star glows brighter and its beam pours into the treasury; golden light swirls inward and gathers. "),
 'B08-1': ("A huge glowing antique-gold Qimen year chart (concentric rings and nine palaces, engraved patterns only, no readable characters) floats in the night "
           "sky above a modern city skyline full of lights. Wide shot, no people.",
           "The rings of the chart slowly turn and the city lights below twinkle. "),
 'B08-2': ("A river of flowing golden light pours out from an ancient treasure vault in a mountain valley and winds through an old shophouse street at dusk, "
           "lighting up each shop as it passes. Wide high-angle shot, no people.",
           "The golden river keeps flowing down the street and the shops light up one by one as it reaches them. "),
 'B08-3': ("Back view of a Malaysian Chinese businessman in a dark suit standing on a mountain summit at sunrise above a sea of clouds; on the rock at his feet "
           "a large engraved luopan compass pattern glows gold. Wide shot from behind, his face not visible. " + REAL,
           "The sun rises and the compass pattern at his feet slowly lights up gold. "),
 'B09-1': ("A Malaysian Chinese office worker in his early 30s in a light shirt puts the last items into a cardboard box on his desk, then turns toward a "
           "bright glass door at the end of the office glowing with warm light. Medium shot. " + REAL,
           "He lifts the box and walks toward the bright glass door. "),
 'B09-2': ("Back view of a young Malaysian Chinese office worker standing at a foggy crossroads of four stone paths; one path glows with warm golden light, and "
           "further along it a kind elder holds out a hand toward him. Wide shot from behind, faces not visible. " + REAL,
           "The golden path glows brighter and the elder's hand stays open, waiting. "),
 'B09-3': ("A single sailboat with full white sails glides forward on a calm sea glowing gold at sunrise, ink-wash islands in the distance. Wide shot, no people "
           "visible.",
           "The sailboat moves forward with the wind, the sun rises and sparkles on the water. "),
 'B10-1': ("A Malaysian Chinese man in his 40s sits at his dining table late at night with his head in his hands; the table is covered with bills with red "
           "stamps (no readable text) and his phone shows a falling red stock chart (abstract shapes). Dim warm lamp. " + REAL,
           "The red line on the phone keeps falling; he presses his hands harder against his head. "),
 'B10-3': ("Outside, heavy rain and storm wind; inside, a thick antique bronze vault door is closing firmly, the warm golden vault behind it calm and safe. "
           "Interior shot looking at the door, rain streaks on a window at the side, no people.",
           "The heavy door slowly swings shut and locks with a solid motion; the storm outside continues. "),
 'B10-4': ("The same kind of Malaysian Chinese man in his 40s, now in a crisp shirt in a bright modern office in daytime, looks at a monitor showing a rising "
           "green chart (abstract shapes) and smiles with relief. Warm sunlight from a big window. " + REAL,
           "The green line on the monitor keeps rising and he nods with a growing smile. "),
 'B11-1': ("A lively business networking cocktail party in a modern hotel ballroom: many Malaysian Chinese businesspeople exchange name cards, clink wine "
           "glasses and shake hands. Warm lights, shallow depth of field. " + REAL,
           "People shake hands and clink glasses; the camera slowly glides through the crowd. "),
 'B11-2': ("Two Malaysian Chinese businessmen in suits smile and shake hands across a meeting table; below the table, out of the other man's sight, one of them "
           "holds a different folded contract behind his back. Medium shot with both above and below the table visible. " + REAL,
           "The handshake continues with smiles, while the hidden hand slowly tucks the second contract away. "),
 'B11-3': ("Two Malaysian Chinese business partners in a bright meeting room shake hands sincerely after signing an agreement; behind them a big window shows a "
           "golden sunrise over the city. Medium shot. " + REAL,
           "They shake hands firmly and smile at each other; the sunrise light grows warmer. "),
}

def scenes(n):
    """[(code, 起, 止, 中文说明)]；八神那几支的编号换成共用的"""
    if n == 1: return B01
    sp = json.load(open(os.path.join(SRC, f'mv2-epmv{n:02d}.json')))
    return [(b['code'], b['from'], b['to'], b['label']) for b in sp['brolls']]

def say(n, a, b):
    sp = json.load(open(os.path.join(SRC, f'mv2-epmv{n:02d}.json')))
    return ' '.join(t[0] for t in sp['subs'] if t[2] > a + 0.1 and t[1] < b - 0.1)

def build(n):
    nodes, edges, tys = [], [], {}
    def node(i, t, x, y, label, config, w=None, h=None):
        nd = {'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'data': {'label': label, 'config': config}}
        if w: nd['width'] = w; nd['height'] = h; nd['style'] = {'width': w, 'height': h}
        nodes.append(nd); tys[i] = t
    def edge(s, t, th):
        edges.append({'id': f'e_{s}_{t}_{th}', 'source': s, 'sourceHandle': OUTH.get(tys.get(s)), 'target': t, 'targetHandle': th, 'type': 'deletable'})
    if n == 0:
        items = [(SHARED, 0, 6, '【奇门八神·共用】幽暗大殿地面八道金色符印围成一圈依次亮起，中间升起光柱')]
        lines = ['Suyen · Marketing V2 · 共用 B-roll：奇门八神（16:9）', '',
                 '这一支跑一次就好，02（B02-3）、04（B04-3）、07（B07-4）、10（B10-2）都用它。']
    else:
        items, shared = [], []
        for code, a, b, lab in scenes(n):
            if '奇门八神·共用' in lab: shared.append(f'{code} {a:.1f}–{b:.1f}s'); continue
            items.append((code, a, b, lab))
        lines = [f'Suyen · Marketing V2 第{n:02d}支 · {TITLE[n]} · B-roll（16:9）', '']
        for code, a, b, lab in items:
            lines.append(f'{code}  成片 {a:.1f}–{b:.1f}s（{b - a:.1f} 秒）{lab}')
            if n != 1: lines.append(f'        她在讲：{say(n, a, b)}')
        if shared: lines.append('奇门八神 ' + '、'.join(shared) + ' → 用「共用 · 奇门八神」那张画布，不用在这里跑。')
    lines += ['', '每个都先跑第一帧图，满意了再跑影片（grok-imagine-1.5 · 720p · 6 秒，剪的时候会配合句子长短）。',
              '演员一律是马来西亚华人，不是 Suyen。画面里不要字（字是剪辑时叠上去的）。']
    node('note', 'stickyNote', 0, -460, '使用说明', {'text': '\n'.join(lines)}, 1100, 340)
    for k, (code, a, b, lab) in enumerate(items):
        still, move = P[code]; sid = code.replace('-', '_'); y = 0 + k * 460
        node(f'{sid}_img_txt', 'textInput', 0, y, f'{code} · 第一帧提示', {'text': 'A wide 16:9 cinematic still. ' + still + ' ' + STYLE})
        node(f'{sid}_img', 'aiImage', 420, y, f'① 第一帧 · {code} {lab[:28]}',
             {'model': 'gpt-image-2', 'gptImage2Mode': 't2i', 'imageInputCount': 0, 'aspectRatio': '16:9', 'resolution': '2K', 'gptImage2Quality': 'high', 'status': 'idle'})
        edge(f'{sid}_img_txt', f'{sid}_img', 'prompt')
        node(f'{sid}_vid_txt', 'textInput', 840, y, f'{code} · 影片提示',
             {'text': '6-second wide 16:9 cinematic shot. @image1 is the first frame; keep its look, people and composition. ' + move + ' ' + LOCK + ' ' + STYLE + ' No audio.'})
        node(f'{sid}_vid', 'aiVideo', 1260, y, f'② 影片 · {code}（6 秒）',
             {'model': 'grok-imagine-1.5', 'generationType': 'image-to-video', 'qualityMode': 'fast', 'aspectRatio': '16:9', 'resolution': '720p', 'duration': '6',
              'multiShot': False, 'generateAudio': False, 'refImageCount': 1, 'referenceAudioCount': 0, 'referenceVideoCount': 0, 'status': 'idle'})
        edge(f'{sid}_vid_txt', f'{sid}_vid', 'prompt'); edge(f'{sid}_img', f'{sid}_vid', 'ref-image-1')
    return nodes, edges, [c for c, *_ in items]

def main(ns):
    ids = json.load(open(IDS)) if os.path.exists(IDS) else {}
    for n in ns:
        name = 'Suyen · Marketing V2 · 共用 B-roll：奇门八神 · 20261210' if n == 0 else f'Suyen · Marketing V2 第{n:02d}支 · B-roll（{TITLE[n]}）· 20261210'
        nodes, edges, codes = build(n)
        wid = ids.get(str(n))
        if wid:   # 原地更新：已经跑出结果的节点保留
            cur = call('get_workflow', workflow_id=wid); cur = cur.get('workflow', cur)
            old = {o['id']: o for o in cur.get('nodes', [])}
            for nd in nodes:
                o = old.get(nd['id']); oc = o['data']['config'] if o else {}
                if o and (oc.get('resultUrl') or oc.get('historyId') or oc.get('status') == 'running'):
                    nd['data']['config'] = oc; nd['position'] = o.get('position', nd['position'])
        res = call('save_workflow', **({'workflow_id': wid} if wid else {}), name=name, nodes=nodes, edges=edges)
        if 'workflow_id' not in res: print(n, 'ERROR', json.dumps(res, ensure_ascii=False)[:600]); continue
        ids[str(n)] = res['workflow_id']; json.dump(ids, open(IDS, 'w'), indent=1)
        v = call('validate_workflow', workflow_id=res['workflow_id'])
        print(json.dumps({'n': n, 'codes': codes, 'edit_url': res.get('edit_url'), 'nodes': res.get('node_count'),
                          'errors': v.get('validation', {}).get('errors'), 'empty_prompts': v.get('empty_prompts')}, ensure_ascii=False))

if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]] or [0] + list(range(1, 12)))
