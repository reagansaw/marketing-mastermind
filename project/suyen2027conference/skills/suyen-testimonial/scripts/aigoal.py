"""学员见证 · aigoal 排程小工具（FB＋IG Reels ＋ email ＋ WhatsApp community）
（从 qimen-chongdian/scripts/aigoal.py 抄来，多了：指定时间 time、影片尺寸 w/h、list 认得 tag）

连线：Reagan 贴的 BASE / TOKEN / TENANT 存成一个 env 档（chmod 600，放 scratchpad，绝不进 repo、不印出来），
用环境变量 AG_ENV 指过来：  AG_ENV=/path/ag.env python3 -I aigoal.py <指令> ...

指令：
  upload <成品.mp4> <封面.jpg>     上传影片和封面（只是存档，不公开）→ 印出两个网址
  draft <spec.json>                存成 aigoal 草稿（不公开）＋产生 email 预览 html（spec 同资料夹 dayN-email.html）
  upload-img <图.jpg>              只上传一张图（WhatsApp 封面）→ 印出网址
  schedule <spec.json>             真的排程：IG reel＋FB 一般影片，再排 email、WhatsApp（跟在 IG Reel 后面发）。只有 Reagan 说「可以，排程」才跑
  fb-video <旧 FB 排程 id> <spec>   把已排好的 FB Reel 换成一般影片（aigoal 一次换掉，不会重复）
  wa-swap <旧 cq_ id> <IG 排程 id> <spec>   换 WhatsApp 封面／文字：取消旧的、排新的，照样跟在 IG Reel 后面
  list [tag]                       列出这次的排程和 email，确认用

spec.json：
{
  "key": "lara", "date": "2026-12-13", "time": "14:00",   # 马来西亚时间（UTC+8）；预设 14:00
  "w": 1080, "h": 1080,                        # 影片尺寸，见证片是 1:1
  "tag": "学员见证",                            # list 用这个字认出这次的排程（caption / 标题 / WhatsApp 文字里要有）
  "video_url": "https://app.aigoal.ai/avatars/sv-....mp4",
  "cover_url": "https://app.aigoal.ai/avatars/att-....jpg",
  "wa_cover_url": "https://app.aigoal.ai/avatars/att-....jpg",   # WhatsApp 封面（wa-cover.sh 出的那张）
  "title": "学员见证｜标题",                    # FB 影片标题
  "caption": "IG/FB 文案全文",
  "email_subject": "{name} 你是不是……，其实是因为……",
  "email_body": "亲爱的{name}，\\n\\n……\\n\\n👉 现在就开始今天的奇门充电：{link}\\n\\n……",
  "wa_text": "你是不是也这样：\\n……\\n\\n👇 点这里，现在就开始\\n{link}\\n\\n……"   # WhatsApp community，照片用 wa_cover_url
}
"""
import base64, json, os, re, sys, urllib.request

PAGE_ID = '1313035621900548'  # Master Suyen Lim - 奇门战略大会（IG 2027suyenlimconference）
WA_GROUP = ('120363433044249977@g.us', '2027 Master Suyen 奇门战略大会')  # WhatsApp community

env = dict(l.strip().split('=', 1) for l in open(os.environ['AG_ENV']) if '=' in l and not l.startswith('#'))
BASE = env['BASE'].strip()
H = {'Authorization': 'Bearer ' + env['TOKEN'].split()[0], 'x-impersonate-tenant': env['TENANT'].split()[0]}


def req(method, path, body=None, raw=None, ctype='application/json'):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    h = dict(H)
    if data is not None:
        h['content-type'] = ctype
    r = urllib.request.Request(BASE + path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(r, timeout=300) as x:
            return json.loads(x.read())
    except urllib.error.HTTPError as e:
        return {'http': e.code, 'body': e.read().decode()[:800]}


def upload_video(p):
    size = os.path.getsize(p)
    s = req('POST', '/api/social/video-upload/start', {'size': size, 'mime': 'video/mp4'})
    if not s.get('ok'):
        raise SystemExit(f'upload start failed: {s}')
    vid, ch, off = s['id'], int(s.get('chunk') or 8 * 1024 * 1024), 0
    with open(p, 'rb') as f:
        while off < size:
            f.seek(off)
            r = req('PUT', f'/api/social/video-upload/chunk?id={vid}&offset={off}', raw=f.read(ch), ctype='application/octet-stream')
            if not r.get('ok'):
                raise SystemExit(f'chunk failed: {r}')
            off = int(r['have'])
    r = req('POST', '/api/social/video-upload/finish', {'id': vid})
    return BASE + r['url']


def upload_img(p):
    r = req('POST', '/api/attach/upload', {'data': 'data:image/jpeg;base64,' + base64.b64encode(open(p, 'rb').read()).decode()})
    return BASE + r['url']


def email_draft(spec):
    body = spec['email_body']
    blocks = [{'t': 'text', 'text': p.strip()} for p in re.split(r'\n{2,}', body) if p.strip()]
    pre = re.sub(r'\s+', ' ', body.replace('{link}', '')).strip()[:150]
    return {'subject': spec['email_subject'], 'preheader': pre, 'blocks': blocks}


def at_of(spec):
    import datetime as dt
    t = dt.datetime.fromisoformat(f"{spec['date']}T{spec.get('time', '14:00')}") - dt.timedelta(hours=8)  # 马来西亚 → UTC
    return t.strftime('%Y-%m-%dT%H:%M:00.000Z')


def check(spec):
    for k in ('caption', 'email_subject', 'email_body', 'wa_text'):
        assert '——' not in spec.get(k, ''), f'{k} 有长破折号，Reagan 不要'
    if spec.get('wa_text'):
        assert '{link}' in spec['wa_text']
        assert spec.get('wa_cover_url'), '缺 wa_cover_url：先用 wa-cover.sh 出 WhatsApp 封面，再 upload-img'
    assert '{link}' in spec['email_body'] and '{name}' in spec['email_body'] and '{name}' in spec['email_subject']


def cmd_draft(path):
    spec = json.load(open(path)); check(spec)
    d = {'v': 1, 'want': {'facebook': True, 'instagram': True, 'tiktok': False},
         'storyOnly': {'facebook': False, 'instagram': False}, 'pageId': PAGE_ID, 'type': 'reel',
         'caption': spec['caption'], 'link': '', 'title': spec['title'], 'mode': 'schedule',
         'when': {'date': spec['date'], 'time': spec.get('time', '14:00')}, 'moreWhen': [],
         'media': [{'url': spec['video_url'], 'kind': 'video', 'name': spec['video_url'].split('/')[-1], 'w': spec.get('w', 1080), 'h': spec.get('h', 1080)}],
         'cover': spec['cover_url'], 'firstComment': '', 'commentsOff': False, 'trial': '', 'aiGenerated': False, 'collab': '',
         'poll': {'on': False, 'opts': ['', ''], 'keepOpen': False},
         'email': {'on': True, 'subject': spec['email_subject'], 'tag': '', 'tags': [], 'body': spec['email_body'],
                   'btn': {'text': '', 'href': ''}, 'utm': {'campaign': '', 'content': ''}, 'img': ''},
         'commentChains': {'fb': [], 'ig': [], 'touched': False}}
    r = req('POST', '/api/social/drafts', {'at': at_of(spec), 'title': spec['title'], 'draft': d})
    print('draft', r.get('ok'), (r.get('draft') or {}).get('id'), r if not r.get('ok') else '')
    pv = req('POST', '/api/email/preview', {'draft': email_draft(spec)})
    if pv.get('html'):
        out = os.path.join(os.path.dirname(os.path.abspath(path)), f"{spec['key']}-email.html")
        open(out, 'w').write(pv['html']); print('email preview', out)


def post_video(spec, platform, replace=None):
    """IG 发 reel；FB 发一般影片（见证是 1:1，FB Reels 只收直式。FB 一般影片不收封面，FB 自己选一格）"""
    ig = platform == 'instagram'
    b = {'page_id': PAGE_ID, 'platforms': [platform], 'type': 'reel' if ig else 'video', 'publish_at': at_of(spec),
         'caption': spec['caption'], 'video_url': spec['video_url'], 'title': spec['title']}
    if ig:
        b['cover_url'] = spec['cover_url']
    if replace:
        b['replace_ids'] = [replace]
    P = req('POST', '/api/social/schedule', b)
    if not (P.get('ok') and P.get('created')):
        raise SystemExit(f'{platform} schedule failed: {P}')
    print(platform, b['type'], [c['id'] for c in P['created']], 'warnings', P.get('warnings'))
    return P['created'][0]['id']


def wa_send(spec, ig_id):
    W = req('POST', '/api/community/send', {'text': spec['wa_text'], 'media': [{'url': spec['wa_cover_url'], 'type': 'image'}],
                                            'when': 'schedule', 'after_row_id': ig_id,
                                            'group_id': WA_GROUP[0], 'group_name': WA_GROUP[1], 'source': 'social'})
    print('whatsapp', W)
    return W


def cmd_fb_video(old, path):
    spec = json.load(open(path)); check(spec)
    hit = [x for x in req('GET', '/api/social/schedule')['posts'] if x['id'] == old]
    if not hit or hit[0]['platform'] != 'facebook' or hit[0]['status'] != 'scheduled':
        raise SystemExit(f'{old} 不是还在等的 FB 排程，没有动')
    post_video(spec, 'facebook', replace=old)


def cmd_wa_swap(old, ig_id, path):
    spec = json.load(open(path)); check(spec)
    W = wa_send(spec, ig_id)  # 先排新的，成功才取消旧的
    if not W.get('ok'):
        raise SystemExit('新的没排成，旧的没有动')
    print('cancel old', req('POST', '/api/community/cancel', {'id': old}), '→ 一定要再 list，确认只剩一则 WhatsApp')


def cmd_schedule(path):
    spec = json.load(open(path)); check(spec)
    at = at_of(spec)
    ig_id = post_video(spec, 'instagram')
    post_video(spec, 'facebook')
    E = req('POST', '/api/email/broadcast', {'draft': email_draft(spec), 'tag': '', 'at': at, 'source': 'social',
                                            'after_row_id': ig_id, 'tags': []})
    print('email', E)
    if spec.get('wa_text'):
        wa_send(spec, ig_id)
    for x in req('GET', '/api/social/drafts').get('drafts', []):
        if x.get('draft', {}).get('when', {}).get('date') == spec['date'] and x.get('title') == spec['title']:
            req('POST', '/api/social/drafts/delete', {'id': x['id']})


def cmd_list(tag='学员见证'):
    d = req('GET', '/api/social/schedule')
    for x in d['posts']:
        if tag in (x.get('caption') or '') + (x.get('title') or ''):
            print(x['platform'], x.get('type'), x['status'], x['publish_at'], x['id'], x.get('group_id'))
    for x in d.get('extras', []):
        if x['platform'] == 'email' and x['status'] == 'scheduled' and '{name}' in x.get('caption', ''):
            print('email', x['status'], x['publish_at'], x['extra_id'], x['group_id'], x.get('audience'), x['caption'][:40])
        if x['platform'] == 'whatsapp' and x['status'] == 'scheduled' and tag in x.get('caption', ''):
            print('whatsapp', x['status'], x['publish_at'], x['extra_id'], x['group_id'], x['caption'][:30].replace('\n', ' '))
    print('email_balance', d.get('email_balance'))


if __name__ == '__main__':
    c = sys.argv[1]
    if c == 'upload':
        print('video_url', upload_video(sys.argv[2])); print('cover_url', upload_img(sys.argv[3]))
    elif c == 'upload-img':
        print('wa_cover_url', upload_img(sys.argv[2]))
    elif c == 'fb-video':
        cmd_fb_video(*sys.argv[2:4])
    elif c == 'wa-swap':
        cmd_wa_swap(*sys.argv[2:5])
    elif c == 'draft':
        cmd_draft(sys.argv[2])
    elif c == 'schedule':
        cmd_schedule(sys.argv[2])
    elif c == 'list':
        cmd_list(*sys.argv[2:3])
