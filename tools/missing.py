#!/usr/bin/env python3
"""开工前查缺什么档案。照片、影片、声音都不进 GitHub，换电脑后跑这个就知道要跟用户拿什么。
用法：python3 tools/missing.py                       全部 project
      python3 tools/missing.py suyen2027conference 横版广告   只查一种片（「共用」会一起查）
清单写在 project/<名字>/素材清单.md；「放哪里」有 <…> 的，是每一支都要当次给的档。"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
want_project = sys.argv[1] if len(sys.argv) > 1 else None
want_kind = sys.argv[2] if len(sys.argv) > 2 else None
lists = sorted(glob.glob(os.path.join(ROOT, 'project', want_project or '*', '素材清单.md')))
if not lists:
    sys.exit(f'找不到 {want_project} 的素材清单.md')
seen = False
for path in lists:
    print(f'\n# {os.path.basename(os.path.dirname(path))}')
    kind, rows = None, {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('## '):
            kind = line[3:].strip(); rows[kind] = []
        m = re.match(r'\|\s*(.+?)\s*\|\s*`(.+?)`\s*\|', line)
        if m and kind:
            rows[kind].append(m.groups())
    if want_kind and want_kind not in rows:
        print('没有这个片种。可以选：' + '、'.join(rows)); continue
    seen = True
    for kind, items in rows.items():
        if want_kind and kind not in (want_kind, '共用'):
            continue
        ask = [(w, p) for w, p in items if '<' in p]
        miss = [(w, p) for w, p in items if '<' not in p and not glob.glob(os.path.join(ROOT, os.path.expanduser(p)))]
        print(f'\n## {kind}：' + (f'缺 {len(miss)} 样' if miss else '固定的档案齐了'))
        for w, p in miss: print(f'  缺    {w}  →  {p}')
        for w, p in ask: print(f'  要给  {w}  →  {p}')
if not seen: sys.exit(1)
