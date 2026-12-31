"""跨年《他不敢进家门》配音画布：ElevenLabs 克隆「Master Suyen Reel」。只搭画布，不 Run。
文案读 project/suyen2027conference/docs/跨年-他不敢进家门-文案.md 的「配音稿」。建过的原地更新，ID 记在 yijing_voice_workflow.json"""
import json, os, re
from studio_api import call
HERE = os.path.dirname(os.path.abspath(__file__))
IDS = os.path.join(HERE, 'yijing_voice_workflow.json')
DOC = os.path.join(HERE, '../project/suyen2027conference/docs/跨年-他不敢进家门-文案.md')
SRC = '419607b0-caa3-498f-876f-8aa4cf89be1d'  # 2027 · Master 声音 · ElevenLabs 口播（只读，拿克隆声音）
STYLE = 'Malaysian Chinese Mandarin accent, warm and sincere, like comforting a close friend, calm unhurried pace, soft pauses between sentences, hopeful smile at the end'

text = re.search(r'## 配音稿.*?```\n(.*?)\n```', open(DOC, encoding='utf-8').read(), re.S).group(1)
src = {n['id']: n for n in call('get_workflow', workflow_id=SRC)['nodes']}
clone, voice = src['cl'], src['v1']['data']['config']
cfg = {**voice, 'label': '口播 · 他不敢进家门', 'elevenStyle': STYLE, 'status': 'idle', 'resultUrl': None, 'audioDuration': None}
clone = {k: clone[k] for k in ('id', 'type', 'data')} | {'position': {'x': 0, 'y': 0}, 'width': 300, 'height': 192}

def node(i, t, x, y, label, config, w, h, desc=''):
    return {'id': i, 'type': t, 'position': {'x': x, 'y': y}, 'width': w, 'height': h,
            'data': {'label': label, 'description': desc, 'config': {'label': label, **config}}}
nodes = [
    node('note', 'stickyNote', 0, -220, '怎么用', {'text': '① 按右边「口播 · 他不敢进家门」的 Generate voice\n② 听「未济」念 jì、「否极泰来」念 pǐ\n③ 念错「否」就把文案改成「痞极泰来」再按一次'}, 420, 160),
    clone,
    node('t1', 'textInput', 0, 260, '口播文案 · 他不敢进家门', {'text': text}, 300, 200),
    node('v1', 'aiVoice', 460, 120, '口播 · 他不敢进家门', cfg, 300, 211, '🟢 按 Generate voice'),
]
def edge(s, sh, t, th): return {'id': f'{s}-{t}-{th}', 'type': 'deletable', 'source': s, 'target': t, 'sourceHandle': sh, 'targetHandle': th}
edges = [edge('t1', None, 'v1', 'text'), edge('cl', 'result', 'v1', 'voice-id')]

if __name__ == '__main__':
    wid = json.load(open(IDS))['workflow_id'] if os.path.exists(IDS) else None
    r = call('save_workflow', **({'workflow_id': wid} if wid else {}), name='Suyen · 跨年 他不敢进家门 · ElevenLabs 口播', nodes=nodes, edges=edges)
    if 'workflow_id' not in r: raise SystemExit(json.dumps(r, ensure_ascii=False)[:1500])
    json.dump({'workflow_id': r['workflow_id']}, open(IDS, 'w'))
    print(r.get('edit_url'))
    print(json.dumps(call('validate_workflow', workflow_id=r['workflow_id']), ensure_ascii=False)[:1500])
