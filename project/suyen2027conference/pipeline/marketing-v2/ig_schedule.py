"""Marketing V2 广告 11→01，每天一支，发 IG＋FB Reels（aigoal 排程）。

AG_ENV=<scratchpad>/ag.env python3 -I ig_schedule.py plan|list|upload|schedule HH:MM
  plan      只印日期表和文案检查，不连网
  list      列出 aigoal 里已经排的 IG 贴文（排之前、之后都跑）
  upload    上传影片和封面（不公开），网址记在 ~/Downloads/marketing-v2/ig-uploads.json，可续传
  schedule  真的排程；排过的记在 ig-scheduled.json，重跑不会重复
HH:MM 是马来西亚时间。
"""
import glob, importlib.util, json, os, re, sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '../../../..'))
W = os.path.expanduser('~/Downloads/marketing-v2')
DOC = os.path.join(REPO, 'project/suyen2027conference/docs/IG-Reels-文案-MarketingV2.md')
UP, DONE = os.path.join(W, 'ig-uploads.json'), os.path.join(W, 'ig-scheduled.json')
MYT = timezone(timedelta(hours=8))
START = (2026, 12, 12)  # 12-12 Reagan 改：11 当天 14:30（他自己排），10→01 从 12-13 每天 10:00，IG＋FB


def load(p):
    return json.load(open(p)) if os.path.exists(p) else {}


def save(p, d):
    json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)


def items(hhmm):
    h, m = map(int, hhmm.split(':'))
    caps = {a: (t.strip(), c.strip()) for a, t, c in
            re.findall(r'^## (\d\d) · (.+?)\n.*?```\n(.*?)\n```', open(DOC, encoding='utf-8').read(), re.S | re.M)}
    assert len(caps) == 11, sorted(caps)
    out = []
    for i, n in enumerate(range(11, 0, -1)):
        k = f'{n:02d}'
        title, cap = caps[k]
        v = glob.glob(f'{W}/Suyen-MarketingV2-{k}-*-1比1.mp4')
        assert len(v) == 1, (k, v)
        assert len(re.findall(r'#\S+', cap)) == 5 and '——' not in cap and len(cap) <= 2200, k
        at = datetime(*START, h, m, tzinfo=MYT) + timedelta(days=i)
        out.append(dict(k=k, title=title, caption=cap, video=v[0], cover=f'{W}/covers/cover{k}.jpg', at=at))
    return out


def api():
    p = os.path.join(REPO, '.claude/skills/qimen-chongdian/scripts/aigoal.py')
    s = importlib.util.spec_from_file_location('aigoal', p)
    a = importlib.util.module_from_spec(s)
    s.loader.exec_module(a)
    return a


def main():
    cmd, hhmm = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '10:00')
    if cmd == 'list':
        d = api().req('GET', '/api/social/schedule')
        if 'posts' not in d:
            raise SystemExit(d)
        for x in sorted(d['posts'], key=lambda x: x['publish_at']):
            if x['platform'] == 'instagram' and x['publish_at'] >= '2026-12-12':
                print(x['publish_at'], x['status'], x.get('type'), x['id'], (x.get('caption') or '')[:24].replace('\n', ' '))
        return
    its = items(hhmm)
    if cmd == 'plan':
        for x in its:
            print(x['at'].strftime('%m-%d %a %H:%M'), x['k'], x['title'], len(x['caption']), os.path.exists(x['cover']))
        return
    a, up = api(), load(UP)
    if cmd == 'upload':
        for x in its:
            if x['k'] not in up:
                up[x['k']] = dict(video=a.upload_video(x['video']), cover=a.upload_img(x['cover']))
                save(UP, up)
            print(x['k'], 'uploaded')
    elif cmd == 'schedule':
        done = load(DONE)
        for x in its:
            if x['k'] in done:
                print(x['k'], 'already scheduled'); continue
            assert x['at'] > datetime.now(MYT) + timedelta(minutes=10), (x['k'], '时间已过')
            at = x['at'].astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:00.000Z')
            r = a.req('POST', '/api/social/schedule', {
                'page_id': a.PAGE_ID, 'platforms': ['facebook', 'instagram'], 'type': 'reel', 'publish_at': at,
                'caption': x['caption'], 'video_url': up[x['k']]['video'], 'cover_url': up[x['k']]['cover'], 'title': x['title']})
            if not (r.get('ok') and r.get('created')):
                raise SystemExit(f"{x['k']} schedule failed: {r}")
            done[x['k']] = dict(at=at, ids=[(c['platform'], c['id']) for c in r['created']])
            save(DONE, done)
            print(x['k'], at, done[x['k']]['ids'], r.get('warnings'))


main()
