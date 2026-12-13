#!/usr/bin/env python3
"""Marketing V2 第 02–11 支：读成片逐字稿 → 产生合成规格 remotion/src/mv2-epmvNN.json，并重写 MarketingV2Gen.tsx / MV2Root.tsx。
样式照第 01 支 v2（Reagan 12-10 定稿）：大字方正、放人后层；B-roll 先放标示卡；介绍段＝金框照片墙＋名牌；片尾「旺一整年」＋「马上报名」，不放活动 logo。
大字、B-roll 用「她讲的那几个字」定位（讲到才出现），时间从成片逐字稿 ~/Downloads/marketing-v2/epmvNN.json 来。
用法：uvx --offline --from jieba python gen_mv.py 2 3 …   （不给就是有逐字稿的全部）"""
import json, os, re, statistics, sys
import jieba   # 跑法：uvx --offline --from jieba python gen_mv.py …
jieba.setLogLevel(60)
for _w in ["值符", "命坐", "财星", "丁未年", "奇门八神", "奇门遁甲", "林舒苑", "刑冲破害", "丑未戌子", "旺一整年", "财库年"]: jieba.add_word(_w, 2000)
H = os.path.dirname(os.path.abspath(__file__))
W = os.path.expanduser('~/Downloads/marketing-v2')
SRC = os.path.normpath(os.path.join(H, '..', '..', '..', '..', 'remotion', 'src'))

# 听写错字 → 正字（字幕照她讲的话，只改听错的）
CORR = [('林苏妍', '林舒苑'), ('林苏元', '林舒苑'), ('林苏彦', '林舒苑'), ('林顺利', '林舒苑'), ('林苏研', '林舒苑'), ('林苏严', '林舒苑'),
        ('薛老师', '舒苑老师'), ('孙老师', '舒苑老师'), ('苏联老师', '舒苑老师'), ('苏元老师', '舒苑老师'),
        ('丁卫', '丁未'), ('定位年', '丁未年'), ('2027定位', '2027丁未'), ('定卫', '丁未'),
        ('忘一整年', '旺一整年'), ('摁一整年', '旺一整年'), ('on一整年', '旺一整年'), ('On一整年', '旺一整年'), ('嗯一整年', '旺一整年'),
        ('其门', '奇门'), ('盾甲', '遁甲'), ('顿甲', '遁甲'), ('态税', '太岁'), ('胎税', '太岁'), ('太税', '太岁'), ('属牛养狗', '鼠牛羊狗'), ('属牛羊狗', '鼠牛羊狗'),
        ('身枪', '身强'), ('锯起来', '聚起来'), ('聚聚起来', '聚起来'), ('执辅', '值符'), ('指腹', '值符'), ('子府', '值符'), ('直符', '值符'),
        ('财心', '财星'), ('才兴旺', '财星旺'), ('营业而', '营业额'), ('行冲迫害', '刑冲破害'), ('刑冲迫害', '刑冲破害'), ('丑未敘子', '丑未戌子'), ('丑未叙子', '丑未戌子'),
        ('借队', '借对'), ('林苏云', '林舒苑'), ('苏妍老师', '舒苑老师'), ('因火', '阴火'), ('造土', '燥土'), ('催望', '催旺'), ('忘记忘', '旺气旺'), ('忘记旺', '旺气旺'), ('指腐', '值符'), ('命座', '命坐'), ('财新', '财星'), ('翁一整年', '旺一整年'), ('林舒苑的人生', '林舒苑你的人生'), ('3天', '三天'), ('10年', '十年'), ('单止', '单只'), ('鼠牛养狗', '鼠牛羊狗'), ('忘了一整年', '旺一整年'), ('命做', '命坐'), ('奇门大神', '奇门八神'), ('丑未虚子', '丑未戌子'), ('不得你每', '不等于每'), ('大事', '大势'), ('萤火', '阴火'), ('灶土', '燥土'), ('卫是', '未是'), ('财运道', '财运到'), ('财运倒', '财运到'), ('在错决定', '再错决定')]
PUNCT = set('，。、？！,.?!：:；; 　"“”')

# 每支的规格：open = 开场左右两个大字；heroes = (位置 L/R/C, 字, 她讲到的字, 颜色)；brolls = (编号, 从哪几个字, 到哪几个字, 卡上的说明, [(叠字, 讲到的字, 颜色)])；final = 片尾大字
SPEC = {
    2: dict(open=[('2027', '2027')],
            heroes=[('R', '做对 3 件事', '要怎样')],
            brolls=[('B02-1', '鼠牛羊狗', '犯太岁', '【生肖】红色年画底，金色的鼠、牛、羊、狗四个生肖剪影依次亮起', [('鼠 牛 羊 狗', '鼠牛羊狗'), ('犯太岁', '犯太岁', 'red')]),
                    ('B02-2', '不单只', '更多的钱', '乌云压在老街商铺上空，云散开，金光照下来，铺子一间间亮灯', [('避太岁 赚更多', '避免')]),
                    ('B02-3', '结合自己', '奇门八神', '【奇门八神·共用】幽暗大殿地面八道金色符印围成一圈依次亮起（值符 螣蛇 太阴 六合 白虎 玄武 九地 九天），中间升起光柱', [('奇门八神', '奇门八神')]),
                    ('B02-4', '愿意为你', '更旺', '演员：长辈主动把资料推到主角面前，大家伸手相握（贵人）', [('主动出钱出力', '主动'), ('遇到贵人', '贵人')]),
                    ('B02-5', '教你如何', '运气', '挂满红灯笼的中式老街，金色烟花在上空绽开', [('迎接 2027', '迎接')])],
            final=('旺一整年', '旺一整年')),
    3: dict(open=[('2027', '2027'), ('丁未年', '丁未年')],
            heroes=[('L', '事业方向', '事业战略'), ('R', '催旺财运', '催旺')],
            brolls=[('B03-1', '从五行', '好运', '古铜罗盘悬在暗处，金木水火土五种元素绕着它旋转', [('五行', '五行')]),
                    ('B03-2', '丁是', '火生土', '火焰落进干燥黄土，裂纹里亮起金色，远处水墨山峦', [('火生土', '火生土')]),
                    ('B03-3', '教你如何', '旺气', '金色梯田在日出中一层层亮起，云海翻动', [('迎接 2027', '迎接')])],
            final=('旺一整年', '旺一整年')),
    4: dict(open=[('八字', '八字'), ('身强', '身强')],
            heroes=[('L', '更上一层楼', '更上一层楼')],
            brolls=[('B04-1', '把你们的财', '有把握', '无数金色光点从四面八方飞来，聚在一只大铜元宝上方', [('聚财', '聚起来')]),
                    ('B04-2', '如何打开', '财富', '金色石阶从云海通到山顶发光的中式宫殿，台阶一级级亮起', [('打开财库', '打开')]),
                    ('B04-3', '奇门八神的优势', '财运', '【奇门八神·共用】幽暗大殿地面八道金色符印围成一圈依次亮起（值符 螣蛇 太阴 六合 白虎 玄武 九地 九天），中间升起光柱', [('奇门八神', '奇门八神'), ('发挥到极致', '发挥')])],
            final=('旺一整年', '旺一整年')),
    5: dict(open=[('水命人', '水命'), ('走财运', '走财运')],
            heroes=[('L', '更上一层楼', '更上一层楼'), ('R', '财来财去', '财来财去', 'red')],
            brolls=[('B05-1', '但财运', '抓得住', '演员（只拍手）：双手捧着金色的水，水和金粒从指缝漏光', [('抓得住吗', '抓得住', 'red')]),
                    ('B05-2', '借助奇门八神', '聚起来', '山泉汇进铜聚宝盆，水面泛金光，金色光点旋转聚拢', [('奇门八神', '奇门八神'), ('聚财', '聚起来')]),
                    ('B05-3', '让你更好', '财运', '演员（只拍手）：在古代沙盘上落下一枚金色棋子，城市模型一格格亮起', [('布局 2027', '布局')])],
            final=('旺一整年', '旺一整年')),
    6: dict(open=[('忙一整年', '忙了')],
            heroes=[('L', '关键点', '关键点'), ('R', '掌握财运', '掌握')],
            brolls=[('B06-1', '营业额', '赚到钱', '演员：老板深夜在店里对账本，钞票进来又从另一边流走', [('没赚到钱', '没有什么', 'red')]),
                    ('B06-2', '没有机会', '过了', '演员：老板拿笔停在合约上迟迟不签，合约最后被另一只手抽走', [('天天等', '天天等'), ('怕选错 怕赔钱', '怕选错', 'red')]),
                    ('B06-3', '如何借助', '年运', '俯拍地面巨大的金色九宫格奇门盘，光线一格格亮起', [('八神 八门', '八神'), ('布局 2027', '布局')])],
            final=('旺一整年', '旺一整年')),
    7: dict(open=[('命坐值符', '命坐'), ('财星旺', '财星')],
            heroes=[('L', '值符能量', '越是值符')],
            brolls=[('B07-1', '财库年', '留得住财', '铜财库的门开着，金币从地上的裂缝一直漏下去', [('财库年', '财库年'), ('留得住吗', '留得住', 'red')]),
                    ('B07-2', '越要懂得', '硬扛责任', '演员：老板一个人扛沉重木箱爬长长的石阶，越走越慢', [('借力', '借助'), ('不硬扛', '而不是', 'red')]),
                    ('B07-3', '这样才能', '聚起来', '夜空中一颗金色亮星落下光柱，照进铜财库，金光往中间聚拢', [('打开财库', '财库的力量'), ('聚财', '聚起来')]),
                    ('B07-4', '如何结合', '奇门八神', '【奇门八神·共用】幽暗大殿地面八道金色符印围成一圈依次亮起（值符 螣蛇 太阴 六合 白虎 玄武 九地 九天），中间升起光柱', [('奇门八神', '奇门八神')])],
            final=('旺一整年', '旺一整年')),
    8: dict(open=[('丁未年', '丁未'), ('财库年', '财库年')],
            heroes=[('L', '引动财库', '引动')],
            brolls=[('B08-1', '想要抓住', '财运趋势', '夜空中浮着巨大的金色奇门年盘，底下是城市夜景', [('看懂趋势', '看懂')]),
                    ('B08-2', '让财运流动', '守财', '金色光河从山谷宝库流出，穿过街道流进一间间亮灯的商铺', [('主动求财', '主动求财'), ('稳稳守财', '守财')]),
                    ('B08-3', '去看懂', '能量', '演员（背影）：商人站在山顶看日出，脚下罗盘图案亮起金光', [('奇门八神', '奇门八神')])],
            final=('旺一整年', '旺一整年')),
    9: dict(open=[('2027', '2027'), ('丁未年', '丁未年')],
            heroes=[('L', '火生土', '火生土'), ('R', '大势', '大势')],
            brolls=[('B09-1', '你正想', '换赛道', '演员：上班族把东西收进纸箱，转身走向一扇明亮的玻璃大门', [('升职', '升职'), ('换工作', '换工作'), ('换赛道', '换赛道')]),
                    ('B09-2', '什么位置', '赚钱', '演员（背影）：上班族站在雾中十字路口，一条路亮起金光，长辈朝他伸手', [('位置 方向 贵人', '什么位置'), ('只忙不赚', '忙不赚', 'red')]),
                    ('B09-3', '事业应该', '方向走', '一艘帆船在日出金色海面上顺风前进', [('往哪走', '哪一个方向')])],
            final=('顺势而为', '顺势而为')),
    10: dict(open=[('后悔', '后悔'), ('10 倍', '十倍', 'red')],
             heroes=[('L', '刑冲破害', '刑冲破害', 'red'), ('R', '丑未戌子', '丑未戌子'), ('L', '做对关键', '做对')],
             brolls=[('B10-1', '现在还', '赔进去', '演员：男人深夜在餐桌前抱头，桌上散满红字账单，手机股票图往下跌', [('身家赔进去', '身家', 'red')]),
                     ('B10-2', '再结合', '能量', '【奇门八神·共用】幽暗大殿地面八道金色符印围成一圈依次亮起（值符 螣蛇 太阴 六合 白虎 玄武 九地 九天），中间升起光柱', [('奇门八神', '奇门八神')]),
                     ('B10-3', '就能够', '财富', '外面风雨交加，一扇厚重铜门稳稳关上，门内金库安然', [('守住一整年', '守住')]),
                     ('B10-4', '怎样结合', '奇门布局', '演员：同一个男人白天在明亮办公室，看着上涨的图表露出笑容', [('八字 + 奇门布局', '能量八字')])],
             final=('反赚不亏', '反赚不亏')),
    11: dict(open=[('合作', '合作机会'), ('变多了', '变多了')],
             heroes=[('L', '签约前', '签约前')],
             brolls=[('B11-1', '不等于', '带财', '演员：热闹的商务酒会，很多商人交换名片、碰杯、握手', [('≠ 带财', '不等于', 'red')]),
                     ('B11-2', '你的合作', '看清', '演员：两人微笑握手，镜头下移到桌下，一人手里藏着另一份合约', [('强强联手？', '强强联手'), ('暗藏算计？', '暗藏', 'red')]),
                     ('B11-3', '怎么用八字', '守住财库', '演员：两位商人在明亮会议室真诚握手签约，窗外金色日出', [('借对贵人', '借对贵人'), ('守住财库', '守住财库')])],
             final=('旺一整年', '旺一整年')),
}

def chars_of(k):
    d = json.load(open(f'{W}/{k}.json'))
    segs = []
    wid = 0
    for s in d['segments']:
        cs = []
        for w in s.get('words', []):
            t = w['word'].strip()
            if not t: continue
            n = len(t); wid += 1
            for i, c in enumerate(t):
                a = w['start'] + (w['end'] - w['start']) * i / n
                cs.append([c, a, w['start'] + (w['end'] - w['start']) * (i + 1) / n, wid])
        segs.append(cs)
    # 修正错字（可以变长变短：新字平分旧字的时间）
    flat = [c for s in segs for c in s]; sid = [i for i, s in enumerate(segs) for _ in s]
    txt = ''.join(c[0] for c in flat)
    for a, b in CORR:
        while True:
            # 比对时跳过标点
            clean = [(i, c[0]) for i, c in enumerate(flat) if c[0] not in PUNCT]
            ct = ''.join(x for _, x in clean); k0 = ct.find(a)
            if k0 < 0: break
            idx = [clean[j][0] for j in range(k0, k0 + len(a))]
            t0, t1, sg, w0 = flat[idx[0]][1], flat[idx[-1]][2], sid[idx[0]], flat[idx[0]][3]
            new = [[ch, t0 + (t1 - t0) * j / len(b), t0 + (t1 - t0) * (j + 1) / len(b), w0] for j, ch in enumerate(b)]
            lo, hi = idx[0], idx[-1] + 1
            flat[lo:hi] = new; sid[lo:hi] = [sg] * len(b)
    out = [[] for _ in segs]
    for c, s in zip(flat, sid): out[s].append(c)
    return [s for s in out if s]

def main(n):
    k = f'epmv{n:02d}'; sp = SPEC[n]
    segs = chars_of(k)
    pieces = json.load(open(f'{H}/{k}-pieces.json')); dur = pieces['dur']
    face = json.load(open(f'{SRC}/suyenh-face-{k}.json')); fx = statistics.median(face['x'])
    clean = [c for s in segs for c in s if c[0] not in PUNCT]
    ct = ''.join(c[0] for c in clean)
    def find(ph, after=0.0, must=True):
        p = ph.replace(' ', ''); i = 0
        while True:
            j = ct.find(p, i)
            if j < 0:
                if must: raise SystemExit(f'{k}: 找不到「{ph}」（{after:.2f} 秒以后）\n逐字稿：{ct}')
                return None
            if clean[j][1] >= after - 0.01: return clean[j][1], clean[j + len(p) - 1][2]
            i = j + 1
    def seg_end(t):
        for s in segs:
            if s[0][1] - 0.01 <= t <= s[-1][2] + 0.01: return s[-1][2]
        return t + 1.5
    heroes, sfx, brolls, hits = [], [], [], [0.05]
    def size_for(text, slot):
        L = len(text.replace(' ', '')) - 0.2 * sum(ch.isdigit() for ch in text) + 0.3 * text.count(' ')
        sz = {1: 320, 2: 300, 3: 220, 4: 160, 5: 130}.get(round(L), 110)
        room = (fx - 190 - 80) if slot == 'L' else (1840 - (fx + 190)) if slot == 'R' else 1700
        return int(min(sz, room / max(1.0, L * 1.2)))
    def slot_xy(slot, text, size):
        L = len(text.replace(' ', '')) - 0.2 * sum(ch.isdigit() for ch in text) + 0.3 * text.count(' '); w = L * size * 1.2
        if slot == 'L': return int(max(80 + w / 2, fx - 190 - w / 2)), 250
        if slot == 'R': return int(min(1840 - w / 2, fx + 190 + w / 2)), 250
        return 960, 150
    # 介绍段 → 照片墙（整张照片、不要人）＋名牌
    intro = None
    nm = find('我是林舒苑', must=False)
    if nm:
        hi = find('大家好', max(0, nm[0] - 2.5), must=False)
        a = hi[0] if hi and hi[0] < nm[0] else nm[0]
        e = find('瓶颈', a, must=False) or find('企业', a, must=False)
        b_ = e[1] + 0.12
        # 介绍是从别支借来的（02 03 04 05 07 借 IMG_9171 餐厅那段）：照片墙要盖满整段借来的片，不然会闪一下餐厅画面
        main_src = max(set(x['src'] for x in pieces['pieces']), key=lambda s_: sum(x['end'] - x['start'] for x in pieces['pieces'] if x['src'] == s_))
        for x in pieces['pieces']:
            if x['src'] != main_src and x['start'] <= e[1] <= x['end'] + 0.3:
                a = min(a, x['start'] + 0.05); b_ = max(b_, x['end'] + 2 / 30)
                # pieces 的时间跟成片实际的接点会差 0.1–0.25 秒：直接从成片量接点
                import subprocess
                t0 = x['end'] - 0.4
                r = subprocess.run(['ffmpeg', '-ss', f'{t0:.3f}', '-t', '1.2', '-i', f'{W}/public/suyenh/{k}.mp4', '-vf', "select='gt(scene,0.12)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
                cuts = [t0 + float(m) for m in re.findall(r'pts_time:([0-9.]+)', r)]
                if cuts: b_ = max(b_, cuts[0] + 3 / 30)
                else: b_ = max(b_, x['end'] + 0.35)
        intro = (round(a - 0.05, 3), round(b_, 3))
    photos, nametag, shrink = [], None, []
    if intro:
        a, b = intro
        marks = [('十年', '十年 无数企业', 'web-screen'), ('找到', '找到方向', 'web-teach'), ('突破', '突破瓶颈', 'web-group')]
        cuts = [(a, '', 'web-stage')] + [(t[0], lab, img) for ph, lab, img in marks if (t := find(ph, a, must=False)) and t[0] < b]
        for i, (t, lab, img) in enumerate(cuts):
            t1 = cuts[i + 1][0] if i + 1 < len(cuts) else b
            photos.append([img, round(t, 3), round(t1, 3), lab]); sfx.append([round(t - 0.02, 3), '闪回' if i == 0 else '综艺咚'])
            if lab: heroes.append(dict(text=lab, at=round(t + 0.15, 3), until=round(t1, 3), x=960, y=860 if img == 'web-teach' else 150, size=120 if len(lab) > 4 else 170, anim='呐喊声波', layer='behind'))
        nt = find('林舒苑', a)[0]
        nametag = dict(at=round(nt, 3), until=round(min(nt + 2.9, b - 0.05), 3), x=int(fx + 180), y=760); sfx.append([round(nt, 3), '亮一下'])
        shrink = [[a, b, 0]]
    def busy(t):  # 这个时间在 B-roll 或照片墙里 → 人后层的字看不到
        return any(x['from'] - 0.05 <= t <= x['to'] for x in brolls) or (intro and intro[0] - 0.05 <= t <= intro[1])
    # B-roll（先排，后面放人后层大字要避开）
    for code, fp, tp, label, over in sp['brolls']:
        f0 = find(fp); t1 = find(tp, f0[0])
        a, b = round(f0[0] - 0.05, 3), round(t1[1] + 0.12, 3)
        # AI Studio 跑好的影片放 public/suyenbr/mv2/<编号>.mp4（奇门八神共用 BALL_8shen.mp4）；有就用，没有就放标示卡
        fn = 'BALL_8shen' if '奇门八神·共用' in label else code.replace('-', '_')
        src = f'mv2/{fn}' if os.path.exists(f'{W}/public/suyenbr/mv2/{fn}.mp4') else ''
        brolls.append(dict(code=code, label=label, src=src, **{'from': a, 'to': b}))
        sfx += [[round(a - 0.03, 3), '回忆-刷一下'], [round(b - 0.03, 3), '闪回']]
        ov = []
        for o in over:
            txt, ph = o[0], o[1]; tone = o[2] if len(o) > 2 else 'gold'
            t = find(ph, a - 0.3)[0]
            ov.append((txt, max(t, a + 0.1), tone))
        for i, (txt, t, tone) in enumerate(ov):
            u = ov[i + 1][1] - 0.02 if i + 1 < len(ov) else b - 0.02
            L = len(txt.replace(' ', ''))
            heroes.append(dict(text=txt, at=round(t, 3), until=round(u, 3), x=440, y=820, size=130 if L <= 4 else 100 if L <= 6 else 84, tone=tone, anim='呐喊声波', layer='front'))
            sfx.append([round(t, 3), '咚咚重音心头震' if tone == 'red' else '综艺咚'])
    # 人后层大字
    behind = []
    for i, o in enumerate(sp['open']):
        txt, ph = o[0], o[1]; tone = o[2] if len(o) > 2 else 'gold'
        behind.append(('L' if i == 0 else 'R', txt, ph, tone))
    for o in sp['heroes']:
        behind.append((o[0], o[1], o[2], o[3] if len(o) > 3 else 'gold'))
    placed, last = [], 0.0
    for slot, txt, ph, tone in behind:
        t = find(ph, 0 if slot in 'LR' and not placed else 0)[0]
        if busy(t): print(f'⚠ {k}「{txt}」在 B-roll / 照片墙里，看不到，跳过'); continue
        sz = size_for(txt, slot); x, y = slot_xy(slot, txt, sz)
        placed.append(dict(text=txt, at=round(t, 3), until=0, x=x, y=y, size=sz, tone=tone, layer='behind', slot=slot))
    # 开场一对：同时收；其他：到句尾，至少 1.3 秒，最多 3.5 秒，不跨进 B-roll / 照片墙 / 同位置的下一个字
    stops = sorted([x['from'] for x in brolls] + ([intro[0]] if intro else []))
    for i, h in enumerate(placed):
        u = max(seg_end(h['at']) + 0.1, h['at'] + 1.3)
        if i == 0 and len(placed) > 1 and placed[1]['slot'] == 'R': u = max(u, seg_end(placed[1]['at']) + 0.1)
        if i == 1 and placed[0]['slot'] == 'L': u = max(u, placed[0].get('u', u))
        u = min(u, h['at'] + 3.5, *[s - 0.02 for s in stops if s > h['at']], *[p['at'] - 0.02 for p in placed if p['at'] > h['at'] and p['slot'] == h['slot']])
        h['until'] = round(u, 3); h['u'] = u
    if len(placed) > 1 and placed[0]['slot'] == 'L' and placed[1]['slot'] == 'R' and placed[1]['at'] - placed[0]['at'] < 3:
        placed[0]['until'] = placed[1]['until'] = round(min(max(placed[0]['until'], placed[1]['until']), min([s - 0.02 for s in stops if s > placed[1]['at']] + [placed[1]['at'] + 3.5])), 3)
    for h in placed:
        sfx.append([round(h['at'] - 0.02, 3), '综艺咚咚两声鼓点转场音效' if '2027' in h['text'] else '咚咚重音心头震' if h['tone'] == 'red' else ('咚' if h['slot'] == 'L' else '综艺咚')])
        hits.append(h['at']); h.pop('slot'); h.pop('u'); heroes.append(h)
    # 邀请：3 天完全免费 ＋ 2027 奇门战略大会
    after = intro[1] if intro else 0
    t3 = find('三天', after)
    tz = find('战略', t3[0], must=False) or find('分享', t3[0], must=False)
    fin_t = find(sp['final'][1], t3[0])
    end3 = min((tz[1] if tz else t3[0] + 3) + 0.6, fin_t[0] - 0.05, *[x['from'] - 0.02 for x in brolls if x['from'] > t3[0]])
    heroes.append(dict(text='3 天完全免费', at=round(t3[0], 3), until=round(end3, 3), x=960, y=150, size=120, ls=0.1, layer='behind'))
    sfx.append([round(t3[0] - 0.02, 3), '咚']); hits.append(t3[0])
    if tz and tz[0] < end3 - 0.5:
        heroes.append(dict(text='2027 奇门战略大会', at=round(max(tz[0] - 0.6, t3[0] + 0.5), 3), until=round(end3, 3), x=int(max(420, fx - 560)), y=440, size=84, ls=0.08, rule=True, layer='behind'))
        sfx.append([round(max(tz[0] - 0.6, t3[0] + 0.5), 3), '综艺咚咚两声鼓点转场音效'])
    # 片尾
    heroes.append(dict(text=sp['final'][0], at=round(fin_t[0], 3), until=dur, x=960, y=150, size=150, ls=0.2, layer='behind'))
    sfx.append([round(fin_t[0] - 0.02, 3), '亮一下']); hits.append(fin_t[0])
    cta = round(max(fin_t[1] - 0.2, dur - 1.8), 3)
    heroes.append(dict(text='马上报名', at=cta, until=dur, x=420, y=800, size=110, ls=0.12, tone='red', anim='呐喊声波', layer='front'))
    sfx.append([cta, '叮咚提示音2'])
    # 字幕：一句一行，>14 字在标点或中间切开
    subs = []
    def emit(cs):
        cs = [c for c in cs]
        body = [c for c in cs if c[0] not in PUNCT]
        if not body: return
        if len(body) > 14:
            mid = len(cs) // 2
            cands = [i for i, c in enumerate(cs) if c[0] in PUNCT and 4 < i < len(cs) - 4]
            if cands: cut = min(cands, key=lambda i: abs(i - mid)) + 1
            else:   # 没有标点：用 jieba 找词和词之间切，下一行不要用「了的吗呢着过」开头
                bound, pos = set(), 0
                for wd in jieba.cut(''.join(c[0] for c in cs)): pos += len(wd); bound.add(pos)
                ws = [i for i in range(4, len(cs) - 3) if i in bound and cs[i][0] not in '了的吗呢着过地得年']
                cut = min(ws, key=lambda i: abs(i - mid)) if ws else mid
            emit(cs[:cut]); emit(cs[cut:]); return
        txt = ''.join(c[0] for c in cs).strip('，。、？！,.?! ')
        txt = re.sub(r'[,，、]', ' ', txt).replace('。', ' ').replace('.', ' ').strip()
        txt = re.sub(r'(\d)年', r'\1 年', txt)
        subs.append([txt, round(body[0][1], 3), round(body[-1][2], 3)])
    for s in segs: emit(s)
    for i in range(len(subs)):   # 接到下一句开头（不留空），最后一句到片尾
        nx = subs[i + 1][1] - 0.02 if i + 1 < len(subs) else dur
        if nx - subs[i][2] < 0.8: subs[i][2] = round(nx, 3)
    spec = dict(dur=dur, origin=f'{fx / 19.2:.0f}% 35%', hits=sorted(set(round(h, 3) for h in hits)), shrink=shrink, heroes=heroes, brolls=brolls,
                photos=photos, nametag=nametag, sfx=sorted(sfx), subs=subs)
    json.dump(spec, open(f'{SRC}/mv2-{k}.json', 'w'), ensure_ascii=False, indent=1)
    print(f'{k}: {dur:.2f} 秒，大字 {len(heroes)}，B-roll {len(brolls)}，字幕 {len(subs)}，照片墙 {"有" if photos else "无"}')

def write_tsx(ns):
    imp, body, reg = [], [], []
    for n in ns:
        k = f'epmv{n:02d}'
        imp += [f"import FC_{n:02d} from './suyenh-face-{k}.json';", f"import TK_{n:02d} from './suyenh-track-{k}.json';", f"import SP_{n:02d} from './mv2-{k}.json';"]
        body += [f"regEp('{k}' as any, SP_{n:02d}.dur, FC_{n:02d}, TK_{n:02d});", f"export const MarketingV2_{n:02d}: React.FC = () => <MVGen id=\"{k}\" spec={{SP_{n:02d} as unknown as MVSpec}} />;"]
        reg.append(n)
    open(f'{SRC}/MarketingV2Gen.tsx', 'w').write('// ⚠ pipeline/marketing-v2/gen_mv.py 产生的，不要手改\nimport React from \'react\';\nimport { regEp } from \'./SuyenHooksE\';\nimport { MVGen } from \'./MarketingV2\';\nimport type { MVSpec } from \'./MarketingV2\';\n' + '\n'.join(imp) + '\n\n' + '\n'.join(body) + '\n')
    comps = '\n'.join(f"    <Composition id=\"MarketingV2-{n:02d}\" component={{G.MarketingV2_{n:02d}}} durationInFrames={{suyenEFrames('epmv{n:02d}' as any)}} fps={{30}} width={{1920}} height={{1080}} />" for n in reg)
    open(f'{SRC}/MV2Root.tsx', 'w').write(f"""// Marketing V2 独立入口用（ENTRY=src/mv2-index.ts）；02 以后的部分由 gen_mv.py 重写
import React from 'react';
import {{ Composition }} from 'remotion';
import {{ suyenEFrames }} from './SuyenHooksE';
import {{ MarketingV2_01 }} from './MarketingV2';
import * as G from './MarketingV2Gen';
export const MV2Root: React.FC = () => (
  <>
    <Composition id="MarketingV2-01" component={{MarketingV2_01}} durationInFrames={{suyenEFrames('epmv01' as any)}} fps={{30}} width={{1920}} height={{1080}} />
{comps}
  </>
);
""")

if __name__ == '__main__':
    ns = [int(x) for x in sys.argv[1:]] or [n for n in SPEC if os.path.exists(f'{W}/epmv{n:02d}.json')]
    for n in ns: main(n)
    done = [n for n in SPEC if os.path.exists(f'{SRC}/mv2-epmv{n:02d}.json')]
    write_tsx(done)
    print('写好 MarketingV2Gen.tsx：', done)
