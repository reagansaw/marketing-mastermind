F="'Lantinghei SC','兰亭黑-简','PingFang SC','Noto Sans SC','Microsoft YaHei',sans-serif"
H="'FZLTZHK--GBK1-0','Lantinghei SC Heavy',"+F
R,D,G,I='#D03F58','#3B0F18','#EFDFB3','#2A1418'
def row(inner,pad='14px 40px 4px'): return f'<tr><td class="px" style="padding:{pad};font-size:17px;line-height:1.85;color:{I};">{inner}</td></tr>\n'
def b(t,c=R): return f'<b style="font-family:{H};font-weight:900;color:{c};">{t}</b>'
def h(t): return f'<div class="big" style="font-family:{H};font-size:28px;line-height:1.4;font-weight:900;color:{I};">{t}</div>'
def card(ic,t): return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px;background:#FFF3F5;border:1px solid #F0C9D0;border-radius:12px;"><tr><td width="48" align="center" style="padding:13px 0 13px 10px;font-size:22px;">{ic}</td><td style="padding:13px 16px 13px 8px;font-size:17px;line-height:1.6;color:{I};">{t}</td></tr></table>'
def take(n,t,d): return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 10px;border:1.5px solid #E6D9B8;border-radius:12px;"><tr><td width="56" align="center" valign="middle" style="padding:14px 0 14px 14px;"><div style="font-family:{H};width:40px;height:40px;line-height:40px;border-radius:50%;background:{R};color:{G};font-size:18px;font-weight:900;text-align:center;">{n}</div></td><td style="padding:14px 16px;line-height:1.6;color:{I};"><b style="font-family:{H};font-weight:900;font-size:18px;">{t}</b><br><span style="color:#5E4A4C;font-size:15px;">{d}</span></td></tr></table>'
def btn(t): return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td align="center" bgcolor="{R}" style="border-radius:999px;"><a class="btn" href="{{link}}" target="_blank" style="font-family:{H};display:block;padding:17px 20px;font-size:19px;line-height:1.2;font-weight:900;color:#FFFFFF;text-decoration:none;border-radius:999px;">{t}</a></td></tr></table>'
def zod(e,t): return f'<td align="center" width="25%" style="padding:4px;"><div style="font-size:34px;line-height:1.3;">{e}</div><div style="font-family:{H};font-size:22px;font-weight:900;color:{G};">{t}</div></td>'
def build(hero,logo):
    s=row(f'<img src="{logo}" width="58" alt="SUYEN" style="display:block;border:0;margin-left:auto;">','18px 40px 0')
    s+=row('亲爱的{name}，','4px 40px 0')
    s+=row(h(f'先数一数，你家里有几个人<br>属<span style="color:{R};">鼠、牛、狗、羊</span>？'),'10px 40px 4px')
    s+=row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:{D};border-radius:16px;"><tr><td style="padding:20px 14px 18px;"><div style="font-family:{H};text-align:center;font-size:20px;font-weight:900;color:#FFFFFF;padding-bottom:10px;">这 4 个生肖，2027 年犯太岁</div><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>'+zod('🐭','鼠')+zod('🐮','牛')+zod('🐶','狗')+zod('🐑','羊')+'</tr></table></td></tr></table>')
    s+=row(f'可能是你自己，<br>也可能是{b("另一半、孩子")}，<br>或者每天跟你一起打拼的伙伴。')
    s+=row('一听到「犯太岁」，心里就开始担心：','18px 40px 10px')
    s+=row(card('💼',f'{b("事业")}会不会遇到阻碍？')+card('💰',f'{b("财运")}会不会受影响？')+card('❤️',f'{b("感情、健康")}，会不会出问题？'),'0 40px 4px')
    s+=row(f'《犯太岁·逆运之战》特别场<br>圆满结束了。❤️<br>那天没来到，老师为你感到一点点惋惜，<br>所以{b("特地录了这个视频")}，把重点讲给你听。','16px 40px 14px')
    s+=row(f'<a href="{{link}}" target="_blank"><img src="{hero}" width="520" alt="林舒苑老师讲 2027 年犯太岁的 4 个生肖，点这里看视频" style="display:block;width:100%;height:auto;border:0;border-radius:16px;"></a>','0 40px 4px')
    s+=row(btn('▶ 现在就看这 2 分钟'),'14px 40px 4px')
    s+=row(h('2 分钟后，你会带走'),'26px 40px 12px')
    s+=row(take(1,'为什么古人那么怕犯太岁','先看懂，心里才不慌')+take(2,'2027 年哪 4 个生肖犯太岁','马上检查自己和家人')+take(3,'犯太岁怎样化解','3 步：看变化、做比较、做判断'),'0 40px 4px')
    s+=row(f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="background:#FFF9E8;border-left:4px solid #C9A14A;border-radius:6px;padding:16px 18px;font-size:18px;line-height:1.8;color:{I};">{b("犯太岁不可怕，",I)}<br>可怕的是不懂得怎样应对，<br>也没有{b("提前布局")}。</td></tr></table>','14px 40px 4px')
    s+=row(f'看完，转发给 {b("1 位")}属鼠、牛、狗、羊的<br>家人或朋友，让他也早一点准备。','16px 40px 14px')
    s+=row(btn('▶ 看视频，转发给家人'),'0 40px 6px')
    s+=row(f'更完整的内容，<br>老师会在 {b("2027 战略大会")}里讲。<br>1 月 8、9、10 日见。','16px 40px 28px')
    f=f'<tr><td align="center" style="background:{D};padding:24px;font-size:13px;line-height:1.8;color:#FFFAEB;"><div style="font-family:{H};font-weight:900;color:{G};font-size:15px;">还没加入我们？</div><div>大会最新资讯、奇门知识，都会在这里分享</div><div style="padding-top:8px;"><a href="https://2027qimenconference.suyenlim.com/r/g/ymnJnH9" style="color:{G};">WhatsApp 社群</a> · <a href="https://www.instagram.com/2027suyenlimconference/" style="color:{G};">Instagram</a> · <a href="https://www.facebook.com/profile.php?id=61595862565095" style="color:{G};">Facebook</a></div>UNSUB</td></tr>'
    f=f.replace('UNSUB','<div style="padding-top:12px;font-size:11px;color:#C9B9A0;">不想再收到这类信件？<a href="{unsubscribe_link}" style="color:#C9B9A0;">取消订阅</a></div>')
    return f'''<!DOCTYPE html>
<html lang="zh-Hans"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light">
<title>2027 年这 4 个生肖犯太岁，你家里有吗？</title>
<style>body{{margin:0;padding:0;background:#F3EAD3;}}@media (max-width:620px){{.wrap{{width:100% !important;}}.px{{padding-left:18px !important;padding-right:18px !important;}}.big{{font-size:24px !important;}}}}</style></head>
<body style="margin:0;padding:0;background:#F3EAD3;">
<div style="display:none;max-height:0;overflow:hidden;font-size:1px;line-height:1px;color:#F3EAD3;">鼠、牛、狗、羊。老师用 2 分钟讲完 3 个重点。</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#F3EAD3;"><tr><td align="center" style="padding:24px 12px;">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#FFFFFF;border-top:6px solid {R};font-family:{F};">
{s}{f}</table></td></tr></table></body></html>'''
if __name__=='__main__':
    import sys
    open(sys.argv[3],'w').write(build(sys.argv[1],sys.argv[2]))
