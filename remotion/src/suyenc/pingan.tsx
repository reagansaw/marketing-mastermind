// 跨年平安指南 · 对口型广告 v6（Reagan 12/16 定口播 + 排版）
// 底片：C0055 48–107s 竖裁上半身 → aigoal Lip Sync Pro 对上 F5 克隆声音（58.4s）。合成秒 = 成片秒。
// 这一层是 1080×1920 的「中间内容」；上下 banner 之后用 drama_banner.py 加（画面下移 150，上 banner 300、下 banner 361）。
// 所以看得到的范围是内容坐标 y 150–1409：大字、字幕、小卡都放这一段里。
// 素材（不进 git）放 ~/Downloads/跨年平安-1216/public：suyenc/pingan.mp4、suyenc/pf/pingan.webm、suyenc/pingan/P1–P5.png、lp1–3.png
import React from 'react';
import { AbsoluteFill, Audio, Easing, Img, interpolate, staticFile } from 'remotion';
import { W, f, clamp, useT, ease, win, pop, LTH, WHITE, useFonts, Sfx, Plate, Hero, Chip, Flash, Subs, applyTheme, ROSE, ROSE_DEEP, CREAM, NAVY } from '../SuyenContent';
import type { Ep, Cam, Sub } from '../SuyenContent';
import FACE from '../suyenc-face-pingan.json';

const DUR = 58.43;
export const framesPingan = f(DUR);
const ep: Ep = { id: 'pingan', dur: DUR, face: FACE as any, tail: 0 };

// 字幕：一句一排，≤ 11 字
const SUBS: Sub[] = [
  ['注意！', 0.15, 1.0], ['你的八字里', 1.0, 1.9], ['如果有这四个字', 1.9, 3.15], ['跨年这个月', 3.15, 3.95], ['可能有血光之灾', 3.95, 5.6],
  ['来，我教你三招', 5.6, 7.3], ['怎样避开', 7.3, 8.3], ['这四个字就是', 8.5, 9.75], ['午、寅、戌、未', 9.75, 12.0],
  ['我讲一个最简单的', 12.18, 13.78], ['跨年回乡、去倒数', 13.78, 15.4], ['很多人都会开夜车', 15.55, 16.96], ['开到半夜', 16.96, 18.0],
  ['明明已经在打瞌睡了', 18.0, 20.04], ['还说：「快到了啦', 20.04, 21.3], ['再撑一下」', 21.3, 22.32],
  ['万一撞车', 22.32, 23.62], ['人受伤了', 23.62, 24.54], ['这个就是我们讲的', 24.54, 25.68], ['血光之灾', 25.68, 26.9],
  ['如果你的八字', 27.14, 28.18], ['刚好有这四个字', 28.18, 29.48], ['民间有一个方法', 29.48, 30.98], ['可以去解决', 30.98, 31.88],
  ['就是主动见红', 31.88, 33.2], ['去捐血', 33.2, 33.86], ['或者去洗牙', 33.86, 35.0], ['以小血挡大血', 35.0, 36.5],
  ['我已经把完整的三招', 36.9, 38.62], ['都放在指南里', 38.62, 39.8],
  ['恭喜你报名', 40.2, 41.32], ['2027 奇门战略大会', 41.32, 42.88], ['在大会还没开始', 42.88, 44.38], ['我想先送你一份', 44.38, 45.6], ['《跨年平安指南》', 45.6, 46.84],
  ['输入你的生日', 46.84, 48.48], ['30 秒就能查到', 48.48, 50.1], ['你的八字', 50.1, 50.74], ['有没有这四个字', 50.74, 52.04], ['对上哪一个', 52.04, 52.86], ['跨年要避开什么', 52.86, 54.3],
  ['现在就在下面', 54.64, 55.88], ['留言「跨年指南」', 55.88, 56.98], ['我免费送给你', 56.98, DUR],
];

// 整画面 B-roll 照片（慢推）；P 片里没有林舒苑，字幕照常
const PHOTOS: [string, number, number, number?][] = [['P1', 12.18, 15.32], ['P2', 15.32, 22.32], ['P3', 22.32, 27.02], ['P4', 33.2, 34.3], ['P5', 34.3, 36.6]];
// 落地页手机画面（整画面）
const PHONE: [number, number] = [46.84, 51.6];

const inAny = (t: number, xs: [number, number][]) => xs.some(([a, b]) => t >= a && t < b);
// 字幕高度：平常 1150；胸口有小卡 / 手机 / 照片上有卡时 1260
const yAt = (t: number) => inAny(t, [[2.54, 5.6], [36.9, 39.8], [40.2, 42.9],  [PHONE[0], PHONE[1]], [51.6, 54.3], [55.88, DUR]]) ? (t >= 49.0 ? 1245 : 1270) : (t >= 49.0 ? 1245 : 1150);

const Photo: React.FC<{ src: string; from: number; to: number; dir?: number }> = ({ src, from, to, dir = 1 }) => {
  const t = useT();
  if (t < from - 0.01 || t > to) return null;
  const o = win(t, from, to, 0.18, 0.18), k = 1.04 + 0.07 * ease(t, from, to - from, Easing.inOut(Easing.sin)), x = dir * 14 * ease(t, from, to - from);
  return (
    <AbsoluteFill style={{ opacity: o, background: '#000' }}>
      <Img src={staticFile(`suyenc/pingan/${src}.png`)} style={{ position: 'absolute', inset: 0, width: W, height: 1920, objectFit: 'cover', transform: `translateX(${x}px) scale(${k})` }} />
    </AbsoluteFill>
  );
};

// 手机外框 + 截图（截图是 1170×2532）
const PhoneMock: React.FC<{ src: string; x: number; y: number; w: number; k?: number; o?: number }> = ({ src, x, y, w, k = 1, o = 1 }) => {
  const h = w * 2532 / 1170, b = w * 0.045;
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w + 2 * b, height: h + 2 * b, borderRadius: w * 0.13, background: '#111', padding: b, opacity: o,
      transform: `scale(${k})`, transformOrigin: 'center center', boxShadow: '0 30px 60px rgba(0,0,0,0.45)' }}>
      <div style={{ width: w, height: h, borderRadius: w * 0.1, overflow: 'hidden', background: '#fff' }}>
        <Img src={staticFile(`suyenc/pingan/${src}.png`)} style={{ width: w, height: h }} />
      </div>
    </div>
  );
};

// 整画面：落地页操作（填生日 → 结果），后面是玫红底
const PhoneScene: React.FC<{ from: number; to: number }> = ({ from, to }) => {
  const t = useT();
  if (t < from - 0.01 || t > to) return null;
  const o = win(t, from, to, 0.2, 0.25), k = 0.92 + 0.08 * ease(t, from, 0.45, Easing.out(Easing.back(1.4)));
  const sw = 48.95, showRes = t >= sw, tap = t >= sw - 0.35 && t < sw;
  return (
    <AbsoluteFill style={{ opacity: o, background: `radial-gradient(circle at 50% 40%, #E2586A 0%, ${ROSE_DEEP} 75%)` }}>
      <PhoneMock src={showRes ? 'lp3' : 'lp2'} x={540 - 230 - 21} y={215} w={460} k={k} />
      {tap && <div style={{ position: 'absolute', left: 540 - 50, top: 215 + 21 + 0.413 * 460 * 2532 / 1170 - 50, width: 100, height: 100, borderRadius: 50,
        border: `6px solid ${CREAM}`, opacity: 1 - ease(t, sw - 0.35, 0.35), transform: `scale(${0.6 + ease(t, sw - 0.35, 0.35)})` }} />}
    </AbsoluteFill>
  );
};

// 留言气泡（左下胸口，离脸远）
const Comment: React.FC<{ at: number; until: number }> = ({ at, until }) => {
  const t = useT();
  if (t < at || t > until) return null;
  const k = pop(t, at, 0.45), o = 1 - ease(t, until - 0.2, 0.2);
  return (
    <div style={{ position: 'absolute', left: 60, top: 930, opacity: o, transform: `scale(${k})`, transformOrigin: 'left bottom', display: 'flex', alignItems: 'center', gap: 18 }}>
      <div style={{ background: WHITE, borderRadius: '30px 30px 30px 8px', padding: '18px 30px', boxShadow: '0 14px 30px rgba(0,0,0,0.3)', border: `5px solid ${ROSE}` }}>
        <div style={{ fontFamily: LTH, fontSize: 30, color: '#888', letterSpacing: '0.04em' }}>留言</div>
        <div style={{ fontFamily: LTH, fontSize: 62, color: ROSE, letterSpacing: '0.04em', lineHeight: 1.15 }}>跨年指南</div>
      </div>
    </div>
  );
};

// 片尾小字（已在排版里定）
const Fine: React.FC<{ at: number }> = ({ at }) => {
  const t = useT();
  if (t < at) return null;
  return (
    <div style={{ position: 'absolute', left: 60, width: W - 120, top: 1380, textAlign: 'center', fontFamily: LTH, fontSize: 24, lineHeight: 1.35, color: 'rgba(255,255,255,0.92)',
      textShadow: '0 2px 4px rgba(0,0,0,0.7)', opacity: ease(t, at, 0.3) }}>＊捐血、洗牙为传统习俗做法，捐血前请确认身体状况；传统八字提醒，无法预测意外</div>
  );
};

export const SuyenPingan: React.FC = () => {
  useFonts(); applyTheme(2);
  const t = useT();
  const cam: Cam = { hits: [0.05, 4.52, 9.8, 10.33, 10.88, 11.45, 32.52, 41.32, 56.24], pushes: [[0.2, 5.6, 1.06], [27.14, 32.4, 1.06], [54.64, DUR, 1.07]] };
  const shakes = [4.52];
  const total = f(DUR);
  return (
    <AbsoluteFill style={{ background: '#000' }}>
      <Plate ep={ep} cam={cam} shakes={shakes} layer="bg" />
      {/* 人后大字（白墙：玫红 / 藏青轮流，字拆两边避开头） */}
      <Hero text="血光" at={4.52} until={5.6} x={185} y={440} size={165} tone="rose" anim="呐喊声波" />
      <Hero text="之灾" at={4.62} until={5.6} x={905} y={440} size={165} tone="rose" anim="呐喊声波" />
      <Hero text="3" at={6.76} until={8.3} x={210} y={470} size={300} tone="navy" />
      <Hero text="招" at={6.86} until={8.3} x={870} y={470} size={230} tone="navy" />
      <Hero text="午" at={9.8} until={12.05} x={170} y={360} size={175} tone="rose" />
      <Hero text="寅" at={10.33} until={12.05} x={925} y={360} size={175} tone="navy" />
      <Hero text="戌" at={10.88} until={12.05} x={170} y={640} size={175} tone="navy" />
      <Hero text="未" at={11.45} until={12.05} x={925} y={640} size={175} tone="rose" />
      <Hero text="见" at={32.52} until={33.2} x={210} y={470} size={230} tone="rose" anim="呐喊声波" />
      <Hero text="红" at={32.62} until={33.2} x={870} y={470} size={230} tone="rose" anim="呐喊声波" />
      <Hero text="20" at={41.32} until={42.9} x={200} y={470} size={230} tone="navy" />
      <Hero text="27" at={41.42} until={42.9} x={880} y={470} size={230} tone="navy" />
      <Hero text="跨年" at={56.24} until={DUR} x={175} y={430} size={150} tone="rose" />
      <Hero text="指南" at={56.34} until={DUR} x={915} y={430} size={150} tone="rose" />
      <Plate ep={ep} cam={cam} shakes={shakes} layer="person" />
      <Plate ep={ep} cam={cam} shakes={shakes} layer="face" />

      {/* 前景：只放胸口以下 */}
      <Chip text="八字有这 4 个字？" at={2.54} until={5.6} x={540} y={1060} tone="cream" size={58} />
      <Chip text="完整 3 招 · 都在指南里" at={38.32} until={39.8} x={540} y={1060} tone="navy" size={56} />
      <Chip text="✓ 报名成功" at={40.36} until={42.9} x={540} y={1060} tone="navy" size={62} rot={-4} />
      {t >= 45.6 && t < PHONE[0] + 0.2 && <PhoneMock src="lp1" x={770} y={620} w={240} k={pop(t, 45.6, 0.4)} o={1 - ease(t, PHONE[0], 0.2)} />}
      <Chip text="输入生日 · 30 秒查到" at={51.6} until={54.3} x={540} y={1060} tone="cream" size={58} />
      <Comment at={55.88} until={DUR} />

      {/* 整画面 B-roll + 落地页 */}
      {PHOTOS.map(([s, a, b], i) => <Photo key={s} src={s} from={a} to={b} dir={i % 2 ? -1 : 1} />)}
      <Chip text="跨年开夜车" at={12.6} until={15.3} x={540} y={420} tone="rose" size={64} />
      <Chip text="「快到了啦，再撑一下」" at={20.58} until={22.3} x={420} y={400} tone="cream" size={52} rot={-2} />
      <Hero text="血光之灾" at={25.68} until={27.0} x={540} y={640} size={190} tone="rose" anim="呐喊声波" />
      <Chip text="捐血" at={33.4} until={34.3} x={540} y={420} tone="rose" size={70} />
      <Chip text="洗牙" at={34.52} until={36.6} x={540} y={420} tone="navy" size={70} />
      <PhoneScene from={PHONE[0]} to={PHONE[1]} />

      <Flash at={0} k={0.85} />
      <Fine at={49.0} />
      <Subs subs={SUBS} yAt={yAt} />

      {/* 音效（剪映 2-2 包） */}
      <Sfx at={0} s="一滴水滴声" /><Sfx at={0.05} s="开场音效咚" />
      <Sfx at={2.54} s="气泡弹出" /><Sfx at={4.52} s="咚咚重音心头震" /><Sfx at={6.76} s="综艺咚" />
      {[9.8, 10.33, 10.88, 11.45].map((a) => <Sfx key={a} at={a} s="咚" />)}
      <Sfx at={12.18} s="回忆-刷一下" /><Sfx at={20.58} s="气泡弹出" /><Sfx at={22.32} s="猛然一惊" /><Sfx at={25.68} s="咚咚重音心头震" />
      <Sfx at={32.52} s="综艺咚" /><Sfx at={33.2} s="回忆-刷一下" /><Sfx at={35.0} s="亮一下" />
      <Sfx at={38.32} s="叮" /><Sfx at={40.36} s="正确" /><Sfx at={41.32} s="综艺咚咚两声鼓点转场音效" /><Sfx at={45.6} s="啵1" />
      <Sfx at={PHONE[0]} s="回忆-刷一下" /><Sfx at={48.6} s="鼠标单击" /><Sfx at={48.95} s="叮" />
      <Sfx at={55.88} s="呼2" /><Sfx at={56.24} s="叮收银机提示音1" />
      <Audio src={staticFile('audio/bgm-zhushen-loop.mp3')} loop volume={(fr) => 0.16 * Math.min(1, fr / f(0.4)) * Math.min(1, (total - fr) / f(0.8))} />
    </AbsoluteFill>
  );
};
