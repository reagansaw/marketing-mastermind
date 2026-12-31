"""《今晚用盐洗手》粗剪。python3 edit.py still|full"""
import subprocess,sys,os
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/519761134744/scratchpad/'; V=S+'salt/'; H1=V+'v/HP1.mp4'; H2=V+'v/HP2.mp4'
if not os.path.exists(H2): H2=None
OFF=2.05                                   # P2 原声时间 - OFF = 成片时间；P2 从 8.25 起用（前面是重复的第一遍）
B=lambda n:V+f'B{n}.mp4'
# (成片起, 止, 档, 档内起, 速度, 放大起, 放大止)
SH=[(0,2.05,H1,0,1,1,1.03),(2.05,3.65,B(1),.3,1,1,1),(3.65,6.2,H1,3.65,1,1.12,1.16),
(6.2,8.98,B(1),1.9,1,1.12,1.12),(8.98,11.4,B(2),0,1,1,1.03),(11.4,14.7,B(3),.1,1.5,1,1.04),(14.7,16.1,B(2),3.2,1,1.2,1.25),
(16.1,20.0,B(4),0,1,1,1),(20.0,24.0,B(4),3.9,1,1.12,1.12),(24.0,27.4,H2,24.0+OFF,1,1,1.04),(27.4,28.9,H2,27.4+OFF,1,1.15,1.17),
(28.9,32.9,B(5),.5,1,1,1.04),(32.9,35.75,H2,32.9+OFF,1,1,1.03),(35.75,41.05,B(6),.2,1,1,1),(41.05,43.75,H2,41.05+OFF,1,1.12,1.14),(43.75,49.2,H2,43.75+OFF,1,1,1.08)]
# 字幕：* 包住的是黄字
SUB=[(0,2.05,'*12月31号*\n今晚'),(2.05,3.6,'记得用*盐洗手*'),(3.65,6.15,'把一整年的不顺\n*洗掉它*'),
(6.25,7.8,'抓一点*家里的盐*'),(7.8,8.95,'放在手心'),(8.98,9.9,'慢慢搓'),(9.9,11.4,'搓到*有一点热*'),
(11.45,12.7,'*收不到的钱*'),(12.7,13.65,'*跑掉的客人*'),(13.65,14.65,'还有*小人*'),(14.7,16.0,'*全部搓走*'),
(16.1,17.6,'然后开水喉'),(17.6,18.95,'水开*小小*'),(18.95,20.0,'慢慢冲'),(20.05,21.8,'一边冲，一边念'),
(21.9,22.9,'*盐去旧*'),(22.9,24.0,'*水来财*'),(24.0,25.85,'我将*否极泰来*'),(25.85,27.35,'*越来越好*'),(27.4,28.9,'*关键在后面*'),
(28.95,29.95,'手抹干了'),(29.95,31.1,'发一句*祝福*'),(31.1,32.9,'给一个*你在乎的人*'),(32.95,33.95,'做完这些'),(33.95,35.7,'你将*否极泰来*'),
(35.8,38.2,'把2026年的衰运\n*通通删掉*'),(38.8,41.05,'迎接美好的*2027*'),(41.1,42.85,'💬留言\n*「否极泰来」*'),(42.85,43.75,'*接好运*'),
(43.8,44.95,'再转给那个'),(44.95,47.2,'觉得自己\n*什么都做不好*的人'),(47.2,49.2,'叫他今晚\n*也洗一洗*')]
F=lambda n:ImageFont.truetype(S+'edit/black.otf',n)
def png(t,p,bubble=False):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((330,56,750,132),12,fill=(200,24,44,255)); d.text((540,93),'跨年・盐洗手',font=F(46),fill='white',anchor='mm')
    if bubble:
        d.rounded_rectangle((90,470,800,650),34,fill=(220,248,198,255)); d.polygon([(700,640),(790,640),(770,700)],fill=(220,248,198,255))
        d.text((130,520),'新年快乐！',font=F(48),fill=(25,40,25),anchor='lm'); d.text((130,595),'祝你 2027 否极泰来',font=F(48),fill=(25,40,25),anchor='lm')
    if t:
        L=t.replace('💬','').split('\n'); hl=False
        size=104
        while max(d.textlength(l.replace('*',''),font=F(size)) for l in L)>940: size-=4
        y=1390-(len(L)-1)*(size*1.2)/2
        for l in L:
            x=540-d.textlength(l.replace('*',''),font=F(size))/2
            for i,part in enumerate(l.split('*')):
                if i: hl=not hl
                if part: d.text((x,y),part,font=F(size),fill=(255,221,51) if hl else 'white',stroke_width=9,stroke_fill=(20,16,14),anchor='lm'); x+=d.textlength(part,font=F(size))
            y+=size*1.2
    im.save(p)
def run(c): subprocess.run(['ffmpeg','-v','error','-y','-threads','4']+c,check=True)
def zoom(a,b,n): return f"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,scale=w='2*trunc(1080*({a}+({b}-{a})*n/{n})/2)':h='2*trunc(1920*({a}+({b}-{a})*n/{n})/2)':eval=frame:flags=bicubic,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.25"
def pan(a,b,n): return f"scale=1620:2880:force_original_aspect_ratio=increase,crop=1620:2880,zoompan=z='{a}+({b}-{a})*on/{n}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)*0.25':d=1:s=1080x1920:fps=25"
if sys.argv[1]=='still':
    ps=[]
    T=[1,2.8,5,7,10.8,13.2,15.4,18.4,23.4,25,28,31.8,35,40.2,42,48]
    for i,t in enumerate(T):
        s=next(x for x in SH if x[0]<=t<x[1]); sub=next((x[2] for x in SUB if x[0]<=t<x[1]),'')
        png(sub,f'o{i}.png',30.2<=t<32.9); f=s[2]; at=s[3]+(t-s[0])*s[4]
        if f is None: f,at=H1,3+i%5
        z=s[5]+(s[6]-s[5])*(t-s[0])/(s[1]-s[0])
        run(['-ss',f'{at}','-i',f,'-i',f'o{i}.png','-filter_complex',f'[0]{zoom(z,z,1)}[a];[a][1]overlay=0:0,scale=360:640,drawbox=0:0:360:640:white:3','-frames:v','1',f's{i}.png']); ps.append(f's{i}.png')
    run(sum([['-i',p] for p in ps],[])+['-filter_complex',''.join(f'[{i}]' for i in range(16))+'xstack=inputs=16:layout='+'|'.join(f'{(i%8)*360}_{(i//8)*640}' for i in range(16)),'-q:v','3','检查图.jpg'])
else:
    from concurrent.futures import ThreadPoolExecutor
    def seg(k):
        a,b,f,at,sp,z0,z1=SH[k]; n=round(b*25)-round(a*25)
        run(['-ss',f'{at}','-i',f,'-an','-vf',f'setpts=(PTS-STARTPTS)/{sp},fps=25,{pan(z0,z1,n)},setsar=1,tpad=stop_mode=clone:stop=10','-frames:v',str(n),'-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',f'seg{k:02d}.mp4'])
    with ThreadPoolExecutor(3) as ex: list(ex.map(seg,range(len(SH))))
    open('l.txt','w').write(''.join(f"file 'seg{k:02d}.mp4'\n" for k in range(len(SH)))); run(['-f','concat','-i','l.txt','-c','copy','base.mp4'])
    # 字幕轨：逐段 PNG 用 concat 拼成一条透明轨
    ev=[];cur=0.0
    cuts=sorted({0,49.2,30.2,32.9,*[x for s in SUB for x in s[:2]]})
    with open('o.txt','w') as fo:
        for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
            m=(a+b)/2; png(next((s[2] for s in SUB if s[0]<=m<s[1]),''),f'f{i}.png',30.2<=m<32.9); fo.write(f"file 'f{i}.png'\nduration {b-a:.3f}\n")
        fo.write(f"file 'f{i}.png'\n")
    amb=[(k,s) for k,s in enumerate(SH) if '/B' in s[2]]
    inp=['-i','base.mp4','-f','concat','-i','o.txt','-i',V+'v/P1.mp3','-i',V+'v/P2.mp3']; fc=['[0][1]overlay=0:0:eof_action=repeat,format=yuv420p[v]','[2]atrim=0:6.18,asetpts=PTS-STARTPTS,afade=t=out:st=6.1:d=0.08,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur=6.2[p1]','[3]atrim=8.25:51.25,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,aresample=48000,aformat=channel_layouts=stereo[p2]','[p1][p2]concat=n=2:v=0:a=1[vo]']
    ls=[]
    for j,(k,s) in enumerate(amb):
        inp+=['-ss',f'{s[3]}','-t',f'{(s[1]-s[0])*s[4]}','-i',s[2]]; d=s[1]-s[0]
        fc.append(f'[{4+j}:a]atempo={s[4]},volume=0.35,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.1,afade=t=out:st={d-.15}:d=0.15,adelay={int(s[0]*1000)}:all=1[a{j}]'); ls.append(f'[a{j}]')
    fc.append('[vo]'+''.join(ls)+f'amix=inputs={len(ls)+1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000[a]')
    run(inp+['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t','49.2','-c:v','libx264','-preset','medium','-crf','18','-c:a','aac','-b:a','192k','-movflags','+faststart','salt.mp4'])
