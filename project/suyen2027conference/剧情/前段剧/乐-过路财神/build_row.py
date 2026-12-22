"""在前段剧画布（d67c561a…）最下面加一排：乐《过路财神》3 张角色卡 + HappyWan。
已经有的格子一律不动；这一排的格子已经存在就只改提示词（保留结果）。只搭不跑。
用法：python3 build_row.py"""
import copy, json, os, sys, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../../studio'))
from studio_api import call

WID = 'd67c561a-9271-4f5d-b9ed-359509bfca08'
Y = 10500
NAME = '乐《过路财神》'

CARD = ('一张横版真实摄影的角色设定图，纯中灰色无缝背景，柔和均匀的影棚平光，平均分成左、中、右三格，三格是同一个人、同一套衣服，格与格之间有细细的白色分隔线。'
        '人物是{who}，长相像真实的本地人，不是演员脸、不是韩系偶像造型，{look}'
        '左格：胸部以上正面特写，{face}真实皮肤纹理，看得到细小毛孔和自然的光影明暗，肤色不均匀的地方照实留着，皮肤半哑光，没有美颜、没有磨皮；{expr}直视镜头。'
        '中格：正面全身站姿，站得笔直、双手自然下垂，衣领以上整个头部完全抹去不显示，衣领上方是空的灰色背景。'
        '右格：背面全身站姿，看得到后脑的发型和衣服的背面。画面里没有任何文字和标志。')

CARDS = [
    ('cR', '图R 陈哥', CARD.format(
        who='一位五十五岁的马来西亚华人生意老板，典型的东亚华人长相',
        look='短发、两鬓灰白、往后梳整齐，微胖、肚子有点凸，脸上刮得干净。他穿一件深蓝色 polo 衫，卡其色长裤，咖啡色皮便鞋，左手腕一只金色手表。',
        face='方圆脸，单眼皮的细长眼睛，眼角有笑纹，鼻头圆，肤色偏黄带一点晒黑，',
        expr='表情开心得意地大笑，')),
    ('cS', '图S 老婆', CARD.format(
        who='一位五十岁的马来西亚华人太太，典型的东亚华人长相',
        look='齐肩的黑色烫卷发，身材中等偏丰满。她穿一件墨绿色碎花短袖雪纺上衣，黑色七分裤，米色平底鞋，右手腕一只绿色玉镯。',
        face='圆脸，单眼皮，细眉，淡妆、口红颜色很淡，肤色偏白，',
        expr='表情惊喜地笑、眼睛有点湿，')),
    ('cT', '图T 儿子', CARD.format(
        who='一位二十二岁的马来西亚华人大学生，典型的东亚华人长相、单眼皮的细长眼睛',
        look='短黑发、刘海稍长，偏瘦。他穿一件白色 T 恤，外面一件浅灰色连帽 hoodie 拉链没拉，深蓝色牛仔裤，白色球鞋。',
        face='瘦长脸，单眼皮，眉毛浓，下巴有一点青春痘的痕迹，肤色偏白，',
        expr='表情有点不好意思、欲言又止，')),
]

VIDEO = """No subtitles. No on-screen text.
20秒，9:16竖屏，短剧片段：一家人吃晚饭，爸爸收到八十万进账开心得跳起来，下一秒货款、银行 loan、儿子学费一个接一个来，八十万在户口只住了一个晚上。整段是一个连续镜头，不剪接。
风格：现在红的 AI 短剧那种情绪张力，真人实拍质感，前面全家欢呼、热闹，电话一响开心一下子僵住，最后安静、苦笑。每一秒都有人在讲话，一句顶一句，没有冷场。细腻 35mm 胶片颗粒，皮肤看得到毛孔，不磨皮、不美颜、没有塑料感或 CG 感。
@image1 等角色设定图三格都是同一个人，只参考脸、发型、身材和衣服，不要画出格子、分隔线和灰底。
陈哥（@image1）：五十五岁的马来西亚华人生意老板，短发、两鬓灰白、往后梳，微胖，穿深蓝色 polo 衫、卡其色长裤，左手腕金色手表。
老婆（@image2）：五十岁的马来西亚华人太太，齐肩黑色烫卷发，穿墨绿色碎花短袖上衣，右手腕绿色玉镯。
儿子（@image3）：二十二岁的马来西亚华人大学生，短黑发、偏瘦，白色 T 恤外面浅灰色 hoodie。
母亲：七十五岁的马来西亚华人老太太，白发梳成小髻，穿浅色唐装上衣，坐在圆桌后面，只笑、不讲话，当背景。
站位全段不变：圆桌，陈哥在画面中间（面向镜头），老婆在他左边（画面左），儿子在他右边（画面右），母亲坐在后面正中。不交叉、不换位。
场景：吉隆坡双层排屋的饭厅，晚上，一张圆木桌，桌上八九样家常菜（白斩鸡、蒸鱼、炒青菜、汤）、白饭碗、筷子、两三个玻璃杯，后面是木头饭柜和一扇窗。暖黄吊灯挂在圆桌正上方。墙上没有任何可读的字。

【手持摄影机，跟着情绪推近、摇动；关键时刻急推到脸部特写。第 0.3 秒就有人开口。】
【头 3 秒最重要】第一格不是静止画面：陈哥的手机屏幕亮起来照在他脸上，他已经从椅子上弹起来、一掌拍在桌上，一双筷子被震飞在半空；他的脸是大特写，第 0.3 秒就吼出第一句；第 1 秒镜头往后急拉成中景，露出圆桌和四个人的站位。前 3 秒是全片动作最大、声音最大的地方。
0–3s：陈哥拍桌站起来，双手举高，手机握在手上。
台词：陈哥：「进了！八十万全部进了！」
3–5s：老婆扑过去抱住他，儿子举起杯子站起来，母亲在后面笑。
台词：老婆：「十年了！终于等到这一笔！」
5–8s：大家还在笑，陈哥手里的手机已经在响；他按开外放，笑容一下僵住。
台词：电话里一个男人的声音：「陈老板，下个月的货款，今天要清了哦。」
8–11s：他话还没回，老婆手上的手机也在震，她低头看一眼，笑容不见了，脸沉下来。
台词：老婆：「银行讲……厂房那笔 loan，这个月到期。」
11–14s：儿子慢慢放下杯子，坐回去，低着头小声讲。
台词：儿子：「爸……我澳洲的学费，这个礼拜要 send。」
14–17s：全桌安静。陈哥慢慢坐下，低头看手机，大拇指一直往下滑。
台词：陈哥：「八十万……」
17–20s：镜头急推到陈哥脸部大特写，他苦笑，把手机反过来盖在桌上。
台词：陈哥：「在我户口，住了一个晚上。」

光影：圆桌正上方的暖黄吊灯从上往下照（光源）；电话响起之后，手机屏幕的冷白光照在他脸上（光行为）；前面暖黄热闹，后面暖黄里带一点冷（色调）。
声音：碗筷碰撞、全家的笑声和欢呼；手机铃声和震动；每一句都接着上一句，中间没有空白；第 1 秒急拉那一下和第 17 秒急推那一下各有一声低沉的「咚」（短剧定格音效）。没有配乐。
台词讲马来西亚口语华语（马来西亚华人口音，不是中国大陆或台湾口音），每句都只讲一次，口型同步。
不要：剪接、跳切、慢动作、字幕、画面上任何字和数字、手机屏幕上出现任何可读的字或数字、品牌标志、水印、多余手指、变脸、换衣服、穿模、人物换位、背景音乐。
No subtitles, no on-screen text, no watermark."""


def main():
    cur = call('get_workflow', workflow_id=WID)
    if 'nodes' not in cur: sys.exit(f'读不到画布: {cur}')
    bak = f'/private/tmp/claude-501/s/887709631332/scratchpad/canvas-backup-{int(time.time())}.json'
    json.dump(cur, open(bak, 'w'), ensure_ascii=False)
    nodes, edges = cur['nodes'], cur['edges']
    byid = {n['id']: n for n in nodes}
    tmpl = {k: byid[k] for k in ['cN_txt', 'cN_img', 'jk_txt', 'jk_vid']}
    done_before = sum(1 for n in nodes if n['data'].get('config', {}).get('resultUrl'))

    def put(nid, kind, x, y, label, text=None):
        if nid in byid:
            n = byid[nid]
            if text is not None: n['data']['config']['text'] = text
            return
        n = copy.deepcopy(tmpl[kind]); n['id'] = nid
        n['position'] = {'x': x, 'y': y}; n['positionAbsolute'] = {'x': x, 'y': y}
        n['data']['label'] = label
        c = n['data']['config']
        if kind.endswith('_txt'): c['text'] = text
        elif kind == 'cN_img':
            n['data']['config'] = {'model': 'gpt-image-2', 'aspectRatio': '16:9', 'resolution': '2K', 'gptImage2Mode': 't2i',
                                   'gptImage2Quality': 'high', 'imageInputCount': 0}
        else:
            n['data']['config'] = {'model': 'happywan', 'duration': '20', 'elements': [], 'fixedLens': False, 'multiShot': False,
                                   'shotCount': 1, 'resolution': '480p', 'aspectRatio': '9:16', 'qualityMode': 'fast',
                                   'generateAudio': True, 'refImageCount': len(CARDS), 'shotDurations': [20],
                                   'generationType': 'reference-to-video', 'referenceAudioCount': 0, 'referenceVideoCount': 0}
        nodes.append(n); byid[nid] = n

    def edge(s, t, th, sh=None):
        eid = f'e_{s}_{t}_{th}'
        if not any(e['id'] == eid for e in edges):
            edges.append({'id': eid, 'type': 'deletable', 'source': s, 'target': t, 'sourceHandle': sh, 'targetHandle': th})

    for i, (cid, who, text) in enumerate(CARDS):
        y = Y + 420 * i
        put(f'{cid}_txt', 'cN_txt', 0, y, f'{NAME} · {who} 角色卡 · 提示词', text)
        put(f'{cid}_img', 'cN_img', 460, y, f'{NAME} · {who} 角色卡')
        edge(f'{cid}_txt', f'{cid}_img', 'prompt')
        edge(f'{cid}_img', 'gl_vid', f'ref-image-{i + 1}', 'output')
    put('gl_txt', 'jk_txt', 960, Y, f'{NAME} · HappyWan 一镜到底（20 秒） · 提示词', VIDEO)
    put('gl_vid', 'jk_vid', 1420, Y, f'{NAME} · HappyWan 一镜到底（20 秒）')
    edge('gl_txt', 'gl_vid', 'prompt')

    v = call('validate_workflow', nodes=nodes, edges=edges)
    print('validate:', str(v)[:500])
    res = call('save_workflow', workflow_id=WID, name=cur['name'], nodes=nodes, edges=edges)
    print('save:', str(res)[:300])
    after = call('get_workflow', workflow_id=WID)
    done_after = sum(1 for n in after['nodes'] if n['data'].get('config', {}).get('resultUrl'))
    print(f'有结果的格子：前 {done_before}，后 {done_after}；格子 {len(after["nodes"])}；备份 {bak}')


if __name__ == '__main__':
    main()
