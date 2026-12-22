"""W1–W3 加 MAGI-2 版（Reagan 2026-12-17：影片用 MAGI-2，不用 Seedance）。
复制 HappyWan 那三格的提示词，改成 1:1 方形、1080p、15 秒，接同样的角色卡。HappyWan 格子不动。只搭不跑。"""
import copy, json, sys, time
sys.path.insert(0, '/Users/apple/video-editor/studio')
from studio_api import call
WID = 'd67c561a-9271-4f5d-b9ed-359509bfca08'
cur = call('get_workflow', workflow_id=WID)
json.dump(cur, open(f'/private/tmp/claude-501/s/887709631332/scratchpad/canvas-backup-{int(time.time())}.json', 'w'), ensure_ascii=False)
nodes, edges = cur['nodes'], cur['edges']; by = {n['id']: n for n in nodes}
for v in ['qn', 'tf', 'jq']:
    t, vid = by[f'{v}_txt'], by[f'{v}_vid']
    txt = t['data']['config']['text'].replace('15秒，9:16竖屏', '15秒，1:1方形画面').replace('9:16', '1:1')
    txt = txt.replace('站位全段不变', '构图：人物都在画面中间偏上，头顶留一点空间，脸不要太靠下（下面要放字幕）。\n站位全段不变')
    for nid, src, dy in [(f'{v}_mtxt', t, 0), (f'{v}_mvid', vid, 0)]:
        n = by.get(nid) or copy.deepcopy(src)
        n['id'] = nid; y = src['position']['y'] + 260
        x = src['position']['x'] + 900
        n['position'] = {'x': x, 'y': y}; n['positionAbsolute'] = {'x': x, 'y': y}
        if nid.endswith('_mtxt'):
            n['data']['label'] = src['data']['label'].replace('HappyWan', 'MAGI-2').replace('15 秒', '15 秒 · 1:1'); n['data']['config']['text'] = txt
        else:
            n['data']['label'] = src['data']['label'].replace('HappyWan', 'MAGI-2').replace('15 秒', '15 秒 · 1:1')
            c = n['data']['config']; [c.pop(k, None) for k in ('resultUrl', 'resultUrls', 'status', 'taskId', 'error')]
            c.update({'model': 'magi-2', 'resolution': '1080p', 'aspectRatio': '1:1', 'duration': '15', 'shotDurations': [15],
                      'generationType': 'reference-to-video'}); c.pop('qualityMode', None)
        if nid not in by: nodes.append(n); by[nid] = n
    for e in [e for e in edges if e['target'] == f'{v}_vid']:
        ne = dict(e, id=e['id'].replace(f'{v}_vid', f'{v}_mvid').replace(f'{v}_txt', f'{v}_mtxt'), target=f'{v}_mvid',
                  source=f'{v}_mtxt' if e['source'] == f'{v}_txt' else e['source'])
        if not any(x['id'] == ne['id'] for x in edges): edges.append(ne)
r = call('save_workflow', workflow_id=WID, name=cur['name'], nodes=nodes, edges=edges)
print(r.get('validation'), r.get('node_count'))
