"""W1、W2 的 MAGI-2 被安全审查挡下（2026-12-17）：把激烈的动作和情绪字眼改温和，只改 qn_mtxt / tf_mtxt。"""
import sys
sys.path.insert(0, '/Users/apple/video-editor/studio')
from studio_api import call
WID = 'd67c561a-9271-4f5d-b9ed-359509bfca08'
R = {
 'qn_mtxt': [('一开口就吵，太太越翻越快、越讲越大声，最后老板安静苦笑', '一开口就紧张，太太越翻越快，最后老板安静地苦笑'),
             ('陈太太把手机重重拍在柜台上，计算机都跳了一下，她的脸是大特写', '陈太太把手机放到柜台上推到他面前，她的脸是大特写'),
             ('前 3 秒是全片动作最大、声音最大的地方。', ''), ('陈太太拍手机，抬头瞪着他。', '陈太太把手机推过去，抬头看着他，很着急。'),
             ('手机拍在木头柜台', '手机放在木头柜台')],
 'tf_mtxt': [('阿嬷一手拍大腿、一手举着红色旧书，脸是大特写，第 0.3 秒就叫出第一句', '阿嬷一手拿着红色旧书，惊讶地抬头，脸是大特写，第 0.3 秒就讲出第一句'),
             ('前 3 秒是全片动作最大、声音最大的地方。', ''), ('阿嬷拍大腿，大叫。', '阿嬷很惊讶地讲。'),
             ('女儿指着自己，慌。', '女儿指着自己，有点担心。'), ('爸爸手上的橘子掉到地上滚走。', '爸爸愣住，手上的橘子放回茶几。'),
             ('橘子掉在地上滚的声音', '剥橘子的声音')],
}
cur = call('get_workflow', workflow_id=WID)
for n in cur['nodes']:
    if n['id'] in R:
        t = n['data']['config']['text']
        for a, b in R[n['id']]:
            assert a in t, (n['id'], a[:15]); t = t.replace(a, b)
        n['data']['config']['text'] = t
r = call('save_workflow', workflow_id=WID, name=cur['name'], nodes=cur['nodes'], edges=cur['edges'])
print(r.get('validation'))
