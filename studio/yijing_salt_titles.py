"""大标题版：在 base.mp4（无字底片）上逐帧叠弹出大字。python3 boom.py still|full"""
import subprocess,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
FT={}
def F(n):
    if n not in FT: FT[n]=ImageFont.truetype('black.otf',n)
    return FT[n]
Y,W,R=(255,222,0),(255,255,255),(226,20,40)
M,T='M','T'   # M=老师的格子（字放胸口，脸下面）；T=B-roll（字放上半，不挡手）
# 起, 止, 位置, 小字(红底), 大字, 大字颜色, 重点(加大弹+低音)
C=[(0,2.05,M,'12月31号・今晚','用盐洗手',Y,1),(2.05,3.65,T,'12月31号・今晚','用盐洗手',Y,0),
(3.65,5.42,M,'','一整年的\n不顺',W,0),(5.42,6.2,M,'','洗掉它！',Y,1),
(6.2,7.85,T,'第1步','抓一点盐',Y,1),(7.85,8.98,T,'第1步','放在手心',W,0),(8.98,9.92,T,'第2步','慢慢搓',Y,1),(9.92,11.4,T,'第2步','搓到有点热',W,0),
(11.4,12.68,T,'','收不到的钱',W,0),(12.68,13.7,T,'','跑掉的客人',W,0),(13.7,14.7,T,'','小人',W,0),(14.7,16.1,T,'','全部搓走！',Y,1),
(16.1,17.65,T,'第3步','开水喉',Y,1),(17.65,18.98,T,'第3步','水开小小',W,0),(18.98,20.1,T,'第3步','慢慢冲',W,0),(20.1,21.9,T,'','一边冲\n一边念',W,0),
(21.9,22.95,T,'跟着念','盐去旧',Y,1),(22.95,24.0,T,'跟着念','水来财',Y,1),(24.0,25.88,M,'跟着念','否极泰来',Y,1),(25.88,27.4,M,'跟着念','越来越好',Y,0),
(27.4,28.9,M,'','关键在后面',Y,1),(28.9,29.95,T,'第4步','手抹干',W,0),(29.95,31.1,T,'第4步','发一句祝福',Y,1),(31.1,32.9,T,'给一个','你在乎的人',W,0),
(32.9,33.92,M,'','做完这些',W,0),(33.92,35.75,M,'你将','否极泰来',Y,1),
(35.75,37.7,T,'','2026衰运',W,0),(37.7,38.85,T,'','通通删掉！',Y,1),(38.85,39.9,T,'','迎接美好的',W,0),(39.9,41.05,T,'','2027',Y,1),
(41.05,42.85,M,'💬','否极泰来',Y,1),(42.85,43.75,M,'','接好运',Y,0),(43.75,44.95,M,'','转给那个',W,0),(44.95,47.18,M,'觉得自己','什么都\n做不好的人',W,0),(47.18,48.3,M,'','叫他今晚',W,0),(48.3,49.2,M,'','也洗一洗！',Y,1)]
def art(small,big,col):
    small='留言' if small=='💬' else small
    im=Image.new('RGBA',(1300,900),(0,0,0,0)); d=ImageDraw.Draw(im); L=big.split('\n')
    n=300
    while max(d.textlength(l,font=F(n)) for l in L)>(930 if len(L)==1 else 860): n-=5
    if len(L)>1: n=min(n,205)
    h=int(n*1.08); tot=h*len(L)+(130 if small else 0); y=450-tot/2
    if small:
        w=d.textlength(small,font=F(82))/2+36; d.rounded_rectangle((650-w,y,650+w,y+118),14,fill=R); d.text((650,y+57),small,font=F(82),fill='white',anchor='mm'); y+=130
    s=max(12,n//14)
    for l in L:
        d.text((650,y+h/2),l,font=F(n),fill=col,stroke_width=s,stroke_fill=(12,10,10),anchor='mm'); y+=h
    return im
A=[art(*c[3:6]) for c in C]
POP=[1.45,1.22,1.05,.96,1.0]; POP0=[1.18,1.06,.98,1.0]
def layer(fr,t,k):
    a,b,pos,_,_,_,key=C[k]; i=int(round((t-a)*25)); p=(POP if key else POP0); z=p[min(i,len(p)-1)]
    if i==0 and k==0: z=1.0            # 第一格就是完整大标题（封面也好看）
    im=A[k]
    if z!=1: im=im.resize((int(1300*z),int(900*z)),Image.BILINEAR)
    cy=1120 if pos==M else (390 if a>=38.8 else 440)
    fr.paste(im,(540-im.width//2,cy-im.height//2),im)
def bar(d,t):
    if t>=3.65: d.rounded_rectangle((320,44,760,128),12,fill=(200,24,44)); d.text((540,85),'跨年・盐洗手',font=F(52),fill='white',anchor='mm')
def bubble(d,t):
    if 30.2<=t<32.9:
        d.rounded_rectangle((90,665,760,825),30,fill=(220,248,198)); d.polygon([(660,815),(740,815),(730,865)],fill=(220,248,198))
        d.text((125,711),'新年快乐！',font=F(46),fill=(25,40,25),anchor='lm'); d.text((125,779),'祝你 2027 否极泰来',font=F(46),fill=(25,40,25),anchor='lm')
def comp(buf,t):
    fr=Image.fromarray(buf); d=ImageDraw.Draw(fr); bar(d,t); bubble(d,t)
    k=next((k for k,c in enumerate(C) if c[0]-.001<=t<c[1]-.001),None)
    if k is not None: layer(fr,t,k)
    return fr
def frame(t):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t}','-i','base.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(1920,1080,3)
if sys.argv[1]=='still':
    X=[0,3,4.6,5.8,7,9.6,12.2,15.2,17,22.4,25,28,30.8,35,38.2,40.6,42,46.5]
    S=Image.new('RGB',(9*300,2*534),'white')
    for i,t in enumerate(X): S.paste(comp(frame(t),t).resize((296,526)),(i%9*300,i//9*534))
    S.save('大字检查图.jpg',quality=90)
else:
    rd=subprocess.Popen(['ffmpeg','-v','error','-i','base.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    # 低音「砰」：45-110Hz 衰减，压在老师声音下面
    sr=48000; m=np.zeros(int(49.2*sr))
    for c in C:
        if c[6]:
            q=np.arange(int(.32*sr))/sr; f=45+75*np.exp(-q*28); x=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-q*13)*.30; i=int(c[0]*sr); x=x[:len(m)-i]; m[i:i+len(x)]+=x
    (m*32767).astype(np.int16).tofile('boom.raw')
    wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','25','-i','-','-i','跨年盐洗手-成片.mp4','-f','s16le','-ar','48000','-ac','1','-i','boom.raw','-filter_complex','[2]aformat=channel_layouts=stereo[b];[1:a][b]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=0[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','跨年盐洗手-大字版.mp4'],stdin=subprocess.PIPE)
    n=0
    while len(b:=rd.stdout.read(1080*1920*3))==1080*1920*3: wr.stdin.write(comp(np.frombuffer(b,np.uint8).reshape(1920,1080,3),n/25).tobytes()); n+=1
    wr.stdin.close(); wr.wait(); print('frames',n)
