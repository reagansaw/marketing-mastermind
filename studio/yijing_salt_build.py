"""跨年《今晚用盐洗手》：ElevenLabs 口播 ＋ HeyGen Master ＋ 6 段 B-roll。只搭画布，不 Run。做法同 yijing_flip_build.py。"""
import os, re
import yijing_flip_build as f
IDS = os.path.join(f.HERE, 'yijing_salt_workflow.json')
DOC = os.path.join(f.HERE, '../project/suyen2027conference/docs/跨年-盐洗手-文案.md')
f.SAY = {p: re.search(rf'\n{p}\n```\n(.*?)\n```', open(DOC, encoding='utf-8').read(), re.S).group(1) for p in ('P1', 'P2')}
LADY = 'the hands of a Malaysian Chinese woman in her forties, short natural nails without polish, sleeves of a royal blue blazer folded back above the wrists'
SAME = 'Reference image 1 shows the hands, the sleeves and the kitchen sink: keep them exactly the same. '
f.IMGS = {
 'I1': ('盐落在手心', [], f'Close shot over an ordinary Malaysian home kitchen sink: {LADY}. The left palm is open and holds a small heap of coarse white salt, the right hand holds a small spoon just above it, a plain glass jar of salt beside the steel sink.'),
 'I2': ('搓盐', ['I1'], SAME + 'Now both palms are pressed together, rubbing the salt between them, some white grains falling into the sink. No spoon in the hands. Close shot.'),
 'I3': ('老板拉下铁闸', [], 'A Malaysian Chinese shop owner in his forties, seen from behind, wrinkled navy polo shirt, pulls down the metal roller shutter of his small empty shoplot at night. Bare shelves inside, cool street light. No signboard. Wide shot.'),
 'I4': ('小水慢慢冲', ['I1'], 'Reference image 1 shows the hands, the blue sleeves, the kitchen and the steel tap: keep them the same. The glass jar and the spoon are gone, the sink is completely empty. Both hands are cupped together under a thin gentle stream of clear water from the steel tap, a little white salt is washing off the palms and the water falls into the empty steel sink. Close shot.'),
 'I5': ('抹干手，拿电话', ['I1'], SAME + 'Now one hand holds a small clean dark red towel, the other hand picks up a mobile phone from the counter, the phone screen faces away from the camera. Close shot.'),
 'I6': ('2027 天亮，拉开窗帘', [], 'New Year morning inside a Malaysian terrace house: a Malaysian Chinese woman in a plain cream blouse, seen from behind, stands at a large window with both hands on the curtains, which are half open. Outside the window: a bright golden sunrise above green trees and terrace house roofs. Golden light falls onto her and the floor. All lamps are off. Medium wide shot from inside the room.'),
}
f.CLIPS = {
 'B1': ('盐落在手心', 'I1', None, 5, 'The spoon tips and coarse salt falls into the open palm in fine detail, then the spoon moves away. Slow push-in.'),
 'B2': ('搓盐', 'I2', None, 6, 'The two palms rub together slowly in small circles, grains of salt fall into the sink. Locked camera.'),
 'B3': ('拉下铁闸', 'I3', None, 5, 'He pulls the shutter down until it closes, then rests one palm on it and lowers his head. Locked camera.'),
 'B4': ('小水慢慢冲', 'I4', None, 9, 'A thin stream of water runs over the hands, they turn and rub slowly, the salt dissolves and the water runs clear. Very slow push-in.'),
 'B5': ('抹干手，拿电话', 'I5', None, 5, 'She finishes wiping, puts the towel down and lifts the phone with both hands, thumbs start typing. The screen is never visible. Locked camera.'),
 'B6': ('天亮，拉开窗帘', 'I6', None, 6, 'She pulls both curtains fully open, bright golden morning light floods the room, she takes one calm breath. Slow push forward.'),
}
if __name__ == '__main__':
    print({p: len(re.findall(r'[\u4e00-\u9fff]', s)) for p, s in f.SAY.items()}, 'B-roll 秒', sum(c[3] for c in f.CLIPS.values()))
    f.save(IDS, 'Suyen · 跨年 今晚用盐洗手 · Master＋B-roll', {}, ['I1', 'I3', 'I6'])
