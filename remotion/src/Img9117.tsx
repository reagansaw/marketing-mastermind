// IMG_9117「别再跟人讲目标了」· 林舒苑拿书挡脸口播（竖版 1080×1920）· 预览版
// Reagan 12-05：脸放 emoji/贴图（之后用 aigoal studio 生）、部分放 B-roll（studio 生，没好之前放「等待画面」）、BGM 悲伤共鸣、整支 1.1 倍
// 第二轮：1.3 倍（12-05 晚 Reagan：太快，改 1.2 倍）、消杂音（voice_clean.wav）、前面奇怪的句子和「拿手好菜…八神」拿掉直接接光、片尾留言「精彩人生」、BGM 垫底（暂时用 content/img9117_bgm.py 合成的钢琴，studio aiMusic 出来再换）
// 素材在 PUBLIC_DIR=~/Downloads/IMG_9117-edit/public：proxy1080.mp4、ivyga/fonts、suyenph、（之后）broll/<id>.mp4、sticker.png、bgm.mp3
// 数据：img9117-cut.json（keep 剪点=原片秒、subs=剪后秒，由 project/.../content/img9117_prep.py 产生）、img9117-head.json（tools/headtrack）
import React from 'react';
import { AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, staticFile, useCurrentFrame, delayRender, continueRender, Easing } from 'remotion';
import CUT from './img9117-cut.json';
import HEAD from './img9117-head.json';
import VO from './img9117-vo-shots.json';

const FPS = 30, SPEED = 1.2, W = 1080, H = 1920;
const KEEP = CUT.keep as [number, number][];
const clamp = { extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const };
// 原片秒 → 剪后秒（未加速）
const cutOf = (src: number) => { let acc = 0; for (const [s, e] of KEEP) { if (src < s) return acc; if (src <= e) return acc + src - s; acc += e - s; } return acc; };
// 剪后秒 → 原片秒
const srcOf = (c: number) => { let acc = 0; for (const [s, e] of KEEP) { if (c <= acc + e - s) return s + c - acc; acc += e - s; } return KEEP[KEEP.length - 1][1] + (c - acc); };   // 超过就是片尾 CTA 的尾巴
const outOf = (src: number) => cutOf(src) / SPEED;   // 原片秒 → 成片秒
const TALK_F = Math.round((CUT.total / SPEED) * FPS);
const CTA_SEC = 4.6, CTA_F = Math.round(CTA_SEC * FPS);
export const img9117Frames = TALK_F + CTA_F;
const BGM_VOL = 0.3;

// ---- 要放 B-roll 的地方（原片秒）；file 有了就放真片，没有就「等待画面」----
const BROLL: { id: string; a: number; b: number; label: string; file?: string }[] = [
  { id: 'b01_books', a: 27.66, b: 33.6, label: '小孩埋在百科全书里' },
  { id: 'b02_weekend', a: 33.62, b: 39.72, label: '周末被拉去上课 · 回头看秋千' },
  { id: 'b03_exam', a: 53.24, b: 58.12, label: '考卷红叉 · 老师皱眉' },
  { id: 'b04_layers', a: 63.62, b: 67.08, label: '空教室 · 书本一层层压着' },
  { id: 'b05_office', a: 75.5, b: 80.26, label: '深夜办公室加班' },
  { id: 'b06_ai', a: 80.26, b: 86.84, label: '旁边坐着 AI 机器人' },
  { id: 'b07_panic', a: 172.14, b: 180.02, label: '人潮快速流动 · 一个人站着不动' },
  { id: 'b08_lamp', a: 187.86, b: 195.14, label: '黑夜里一盏灯亮起' },
  { id: 'b09_step', a: 197.38, b: 202.12, label: '门打开 · 走出那一步' },
  { id: 'b10_bealight', a: 263.46, b: 272.12, label: '一盏灯点亮下一盏' },
];
// 她自己的上课照（真的，不用生）
const PHOTOS = { a: 220.0, b: 225.0, files: ['suyenph/hd-QiMen_Training1.jpg', 'suyenph/hd-hall_seated.jpg'] };

// ---- 字卡（原片秒），放在下半部，离脸远 ----
const CARDS: { a: number; b: number; text: string }[] = [
  { a: 0.0, b: 4.0, text: '别再跟人讲目标了' },
  { a: 101.36, b: 104.6, text: '这是多么可悲的一个年代' },
  { a: 263.46, b: 269.0, text: '你也可以成为那一道光' },
  { a: 332.96, b: 340.0, text: '你不仅看到光\n你也变成一道光' },
];

const LTH = '"LTH"';
const useFont = () => {
  const [h] = React.useState(() => delayRender('font'));
  React.useEffect(() => { new FontFace('LTH', `url(${staticFile('ivyga/fonts/LantingheiSC-Heavy.ttf')})`).load()
    .then((ff) => { document.fonts.add(ff); continueRender(h); }).catch(() => continueRender(h)); }, [h]);
};

const Talk: React.FC = () => {
  let acc = 0;
  return <>{KEEP.map(([s, e], i) => {
    const from = Math.round((acc / SPEED) * FPS); acc += e - s;
    const dur = Math.round((acc / SPEED) * FPS) - from;
    return <Sequence key={i} from={from} durationInFrames={dur}>
      <OffthreadVideo src={staticFile('proxy1080.mp4')} muted startFrom={Math.round(s * FPS)} playbackRate={SPEED} style={{ width: W, height: H }} />
      <Audio src={staticFile('voice_clean.wav')} startFrom={Math.round(s * FPS)} playbackRate={SPEED} />
    </Sequence>;
  })}</>;
};

// 贴图跟头：头的位置 = 人像分割最上面那条的中心，前后各 6 个样本平均（不抖）
const Sticker: React.FC = () => {
  const t = useCurrentFrame() / FPS, src = srcOf(t * SPEED);
  const n = HEAD.x.length, k = src * FPS / HEAD.step;
  let sx = 0, sy = 0, c = 0;
  for (let j = Math.round(k) - 6; j <= Math.round(k) + 6; j++) { const q = Math.min(n - 1, Math.max(0, j)); sx += HEAD.x[q]; sy += HEAD.y[q]; c++; }
  // 头顶带中心往左下偏：她从书的左边露出眼镜（12-05 检查图）
  const x = sx / c - 130, y = sy / c + 150, size = 560;
  return <div style={{ position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size, display: 'flex', alignItems: 'center', justifyContent: 'center',
    fontSize: size * 0.86, lineHeight: 1, filter: 'drop-shadow(0 6px 10px rgba(0,0,0,0.25))' }}>🙂</div>;
};

const Waiting: React.FC<{ id: string; label: string; len: number }> = ({ id, label, len }) => {
  const f = useCurrentFrame(), o = interpolate(f, [0, 6, len - 6, len], [0, 1, 1, 0], clamp);
  const pulse = 0.55 + 0.45 * Math.abs(Math.sin(f / 18));
  return <AbsoluteFill style={{ opacity: o, background: 'linear-gradient(180deg,#1b2233 0%,#0d1018 100%)', alignItems: 'center', justifyContent: 'center' }}>
    <div style={{ border: '4px dashed rgba(232,199,126,0.7)', borderRadius: 28, width: 860, height: 1380, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', gap: 36 }}>
      <div style={{ fontFamily: LTH, fontSize: 96, color: '#E8C77E', opacity: pulse }}>等待画面</div>
      <div style={{ fontFamily: LTH, fontSize: 46, color: '#fff', textAlign: 'center', padding: '0 60px', lineHeight: 1.35 }}>{label}</div>
      <div style={{ fontFamily: 'monospace', fontSize: 34, color: 'rgba(255,255,255,0.55)' }}>B-roll · {id}</div>
    </div>
  </AbsoluteFill>;
};

const Broll: React.FC = () => <>{BROLL.map((b) => {
  const from = Math.round(outOf(b.a) * FPS), len = Math.round(outOf(b.b) * FPS) - from;
  return <Sequence key={b.id} from={from} durationInFrames={len}>
    {b.file ? <OffthreadVideo src={staticFile(b.file)} muted style={{ width: W, height: H, objectFit: 'cover' }} /> : <Waiting id={b.id} label={b.label} len={len} />}
  </Sequence>;
})}</>;

const Photos: React.FC = () => {
  const from = Math.round(outOf(PHOTOS.a) * FPS), len = Math.round(outOf(PHOTOS.b) * FPS) - from, half = Math.round(len / 2);
  return <Sequence from={from} durationInFrames={len}>
    {PHOTOS.files.map((p, i) => <Sequence key={p} from={i * half} durationInFrames={half}><KenBurns src={p} len={half} /></Sequence>)}
  </Sequence>;
};
const KenBurns: React.FC<{ src: string; len: number }> = ({ src, len }) => {
  const f = useCurrentFrame(), s = interpolate(f, [0, len], [1.08, 1.18]), o = interpolate(f, [0, 6, len - 6, len], [0, 1, 1, 0], clamp);
  return <AbsoluteFill style={{ opacity: o, background: '#000' }}>
    <Img src={staticFile(src)} style={{ position: 'absolute', inset: 0, width: W, height: H, objectFit: 'cover', transform: `scale(${s})` }} />
  </AbsoluteFill>;
};

const Cards: React.FC = () => <>{CARDS.map((c, i) => {
  const from = Math.round(outOf(c.a) * FPS), len = Math.max(30, Math.round(outOf(c.b) * FPS) - from);
  return <Sequence key={i} from={from} durationInFrames={len}><Card text={c.text} len={len} /></Sequence>;
})}</>;
const Card: React.FC<{ text: string; len: number }> = ({ text, len }) => {
  const f = useCurrentFrame(), o = interpolate(f, [0, 8, len - 8, len], [0, 1, 1, 0], clamp);
  const y = interpolate(f, [0, 12], [30, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  return <div style={{ position: 'absolute', left: 0, right: 0, top: 1120, opacity: o, transform: `translateY(${y}px)`, textAlign: 'center', whiteSpace: 'pre-line',
    fontFamily: LTH, fontSize: 92, lineHeight: 1.2, color: '#fff', WebkitTextStroke: '3px #1a120c', paintOrder: 'stroke fill', textShadow: '0 4px 0 #1a120c' }}>{text}</div>;
};

const Subs: React.FC = () => {
  const c = (useCurrentFrame() / FPS) * SPEED;
  const s = (CUT.subs as { t: number; e: number; text: string }[]).find((x) => c >= x.t && c < x.e);
  if (!s) return null;
  return <div style={{ position: 'absolute', left: 60, right: 60, top: 1500, textAlign: 'center', fontFamily: LTH, fontSize: 64, lineHeight: 1.25, color: '#fff',
    WebkitTextStroke: '8px rgba(0,0,0,0.85)', paintOrder: 'stroke fill' }}>{s.text}</div>;
};


// ---- 片尾：留言「精彩人生」（她的画面继续跑、静音，字和留言框都在下半部，离脸远）----
const CtaTail: React.FC = () => {
  const last = KEEP[KEEP.length - 1][1];
  return <Sequence from={TALK_F} durationInFrames={CTA_F}>
    <OffthreadVideo src={staticFile('proxy1080.mp4')} muted startFrom={Math.round(last * FPS)} playbackRate={SPEED} style={{ width: W, height: H }} />
  </Sequence>;
};
const CTA_WORD = '精彩人生';
const CtaComment: React.FC = () => {
  const f = useCurrentFrame(), t = f / FPS;
  const dim = interpolate(t, [0, 0.4], [0, 0.45], clamp);
  const head = interpolate(t, [0, 0.35], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.6)) });
  const box = interpolate(t, [0.5, 0.9], [260, 0], { ...clamp, easing: Easing.out(Easing.cubic) });
  const typed = CTA_WORD.slice(0, Math.max(0, Math.min(CTA_WORD.length, Math.floor((t - 1.3) / 0.28) + 1)));
  const press = t > 2.75 && t < 2.95 ? 0.9 : 1;
  const sent = interpolate(t, [3.0, 3.3], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.8)) });
  const out = interpolate(t, [CTA_SEC - 0.3, CTA_SEC], [1, 0], clamp);
  return <AbsoluteFill style={{ opacity: out }}>
    <AbsoluteFill style={{ background: `linear-gradient(180deg, rgba(0,0,0,0) 45%, rgba(20,8,12,${dim + 0.25}) 70%)` }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 1040, textAlign: 'center', transform: `scale(${head})`, fontFamily: LTH, color: '#fff',
      fontSize: 84, lineHeight: 1.25, WebkitTextStroke: '3px #1a120c', paintOrder: 'stroke fill', textShadow: '0 4px 0 #1a120c' }}>
      想活出你的精彩人生？<br /><span style={{ fontSize: 64, color: '#F3E6C4' }}>在留言打上</span>
    </div>
    <div style={{ position: 'absolute', left: 70, right: 70, top: 1330, transform: `translateY(${box}px)`, opacity: interpolate(t, [0.5, 0.7], [0, 1], clamp),
      background: '#fff', borderRadius: 60, height: 120, display: 'flex', alignItems: 'center', padding: '0 20px 0 36px', boxShadow: '0 10px 30px rgba(0,0,0,0.35)' }}>
      <div style={{ flex: 1, fontFamily: LTH, fontSize: 52, color: typed ? '#1F2B45' : '#9aa0aa' }}>{typed || '添加留言…'}{typed && t < 2.75 && Math.floor(f / 8) % 2 ? '|' : ''}</div>
      <div style={{ width: 150, height: 86, borderRadius: 43, background: '#D2405A', color: '#fff', fontFamily: LTH, fontSize: 40, display: 'flex',
        alignItems: 'center', justifyContent: 'center', transform: `scale(${press})` }}>发送</div>
    </div>
    <div style={{ position: 'absolute', right: 90, top: 1500, transform: `scale(${sent})`, transformOrigin: 'right center', background: '#D2405A', color: '#fff',
      borderRadius: 40, padding: '22px 40px', fontFamily: LTH, fontSize: 56, boxShadow: '0 8px 24px rgba(0,0,0,0.3)' }}>{CTA_WORD} ✦</div>
    <Sequence from={Math.round(0.5 * FPS)}><Audio src={staticFile('sfx/whoosh_up.mp3')} volume={0.6} /></Sequence>
    <Sequence from={Math.round(1.3 * FPS)} durationInFrames={Math.round(1.2 * FPS)}><Audio src={staticFile('sfx/typing.mp3')} volume={0.5} /></Sequence>
    <Sequence from={Math.round(3.0 * FPS)}><Audio src={staticFile('sfx/pop.mp3')} volume={0.8} /></Sequence>
  </AbsoluteFill>;
};

// BGM 垫底：前 0.8 秒淡入，片尾最后 1 秒淡出
const Bgm: React.FC = () => <Audio src={staticFile('bgm.wav')} volume={(f) => BGM_VOL * interpolate(f, [0, 24, img9117Frames - 30, img9117Frames], [0, 1, 1, 0], clamp)} />;

export const Img9117: React.FC = () => {
  useFont();
  return <AbsoluteFill style={{ background: '#000' }}>
    <Talk />
    <CtaTail />
    <Sticker />
    <Broll />
    <Photos />
    <Cards />
    <Subs />
    <Sequence from={TALK_F} durationInFrames={CTA_F}><CtaComment /></Sequence>
    <Bgm />
  </AbsoluteFill>;
};

// ================= 第 2 版：VO 混剪（她的声音当旁白，画面换成活动片，content/img9117_vo_shots.py 产生 shots）=================
const Voice: React.FC = () => {
  let acc = 0;
  return <>{KEEP.map(([s, e], i) => {
    const from = Math.round((acc / SPEED) * FPS); acc += e - s;
    return <Sequence key={i} from={from} durationInFrames={Math.round((acc / SPEED) * FPS) - from}>
      <Audio src={staticFile('voice_clean.wav')} startFrom={Math.round(s * FPS)} playbackRate={SPEED} />
    </Sequence>;
  })}</>;
};
const Shot: React.FC<{ file: string; d: number }> = ({ file, d }) => {
  const f = useCurrentFrame(), z = interpolate(f, [0, d], [1.0, 1.06]);
  return <AbsoluteFill style={{ overflow: 'hidden', background: '#000' }}>
    <OffthreadVideo src={staticFile(file)} muted style={{ width: W, height: H, transform: `scale(${z})` }} />
  </AbsoluteFill>;
};
const Shots: React.FC = () => <>{(VO.shots as { f: number; d: number; file: string }[]).map((x) =>
  <Sequence key={x.file} from={x.f} durationInFrames={x.d + 1}><Shot file={x.file} d={x.d} /></Sequence>)}</>;

export const Img9117VO: React.FC = () => {
  useFont();
  return <AbsoluteFill style={{ background: '#000' }}>
    <Voice />
    <Shots />
    <AbsoluteFill style={{ background: 'linear-gradient(180deg, rgba(0,0,0,0) 62%, rgba(0,0,0,0.45) 100%)' }} />
    <Cards />
    <Subs />
    <Sequence from={TALK_F} durationInFrames={CTA_F}><Shot file={VO.cta} d={CTA_F} /><CtaComment /></Sequence>
    <Bgm />
  </AbsoluteFill>;
};
