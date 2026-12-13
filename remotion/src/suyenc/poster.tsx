// Suyen 内容片首页海报 · 固定模板（Reagan 2026-11-21：「use this as reference for all future, just change content only」「要这样的 exactly」）
// 参考图：「2028 是黄金年 / 但你撑得过 2027 吗？/ 赤马红羊 · 2026–2027 两年大转变」（skills/suyen-content-rose/examples/poster-ref-2028.jpg）
// 版式（1080×1920，参考图 941×1672 ×1.148 量的）：
//   左边一条暗红奇门盘纹 · 右上卫星地球 + SUYEN logo · 金色宋体大字 l1（数字／短词）· 米金宋体 l2
//   · 红色笔刷底 + 白色粗黑体 brush · 金色斜体宋体大字 big + 白色粗黑体 bigTail · 金色笔刷底线
//   · 撕纸边米黄卡（左红色剪影图示 | 竖线 | 三行暗红粗字）· 右边老师粉红西装抱罗盘 · 底部米杏青海波
// 只换内容：传 props 就好，版式不要动。
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { LTH, Seigaiha, useFonts } from './posterKit';

const SERIF = '"Songti SC", "STSong", "Noto Serif SC", serif';
const goldFill = (top = '#FFF6C8', mid = '#F5CF5A', bot = '#C98A1A'): React.CSSProperties => ({
  background: `linear-gradient(180deg, ${top} 0%, ${mid} 48%, ${bot} 100%)`, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent',
});
const SHADOW = 'drop-shadow(0 3px 0 rgba(110,20,10,0.75)) drop-shadow(0 12px 18px rgba(40,0,20,0.5))';


// 金属浮雕金字：底下 10 层深棕厚度 + 金色渐层本体 + 上缘高光 + 外光晕（参考图那种立体金字）
const GoldText: React.FC<{ text: string; size: number; font?: string; skew?: number; pale?: boolean; depth?: number }> = ({ text, size, font = SERIF, skew = 0, pale, depth = 10 }) => {
  const base: React.CSSProperties = { fontFamily: font, fontWeight: 900, fontSize: size, lineHeight: 1, whiteSpace: 'nowrap', letterSpacing: '-0.01em' };
  const grad = pale ? 'linear-gradient(180deg, #FFFFF4 0%, #FCEFC6 38%, #EFD08A 62%, #C9944A 100%)' : 'linear-gradient(180deg, #FFFBE0 0%, #FFE787 22%, #F6C640 46%, #E9A61C 64%, #FFE27A 80%, #B9760E 100%)';
  return (
    <div style={{ position: 'relative', display: 'inline-block', transform: skew ? `skewX(${skew}deg)` : undefined, filter: 'drop-shadow(0 0 26px rgba(255,200,120,0.35)) drop-shadow(0 18px 22px rgba(40,0,15,0.55))' }}>
      {Array.from({ length: depth }).map((_, i) => (
        <span key={i} style={{ ...base, position: 'absolute', left: i * 0.35, top: i + 1, color: i < depth - 2 ? '#6B2A0C' : '#3E1406' }}>{text}</span>
      ))}
      <span style={{ ...base, position: 'relative', background: grad, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent', WebkitTextStroke: `${Math.max(1, size / 110)}px rgba(255,240,190,0.55)` }}>{text}</span>
    </div>
  );
};

export type PosterProps = {
  l1: string;              // 第一行金色宋体大字（参考：2028）
  l2: string;              // 第二行米金宋体（参考：是黄金年）
  l2Size?: number;         // l2 超过 4 个字才调小（预设 162）
  brush: string;           // 红笔刷上的白字（参考：但你撑得过）
  big: string;             // 金色斜体宋体大字（参考：2027）
  bigTail?: string;        // 大字后面的白字（参考：吗？）
  icon: React.ReactNode;   // 卡片左边红色剪影图示（约 150×120）
  card: [string, string, string];  // 卡片三行
  photo?: string;          // 老师去背照（预设 suyenc/cover/suyen_pink_cut.png，从参考海报抠的，位置照原图）
};

// 暗红奇门盘纹（参考图左边那条）
const ChartColumn: React.FC = () => (
  <svg width={430} height={660} viewBox="0 0 430 660" style={{ position: 'absolute', left: 52, top: 160 }}>
    <defs><linearGradient id="cc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#4A0A26" stopOpacity={0.55} /><stop offset="0.85" stopColor="#4A0A26" stopOpacity={0.35} /><stop offset="1" stopColor="#4A0A26" stopOpacity={0} /></linearGradient></defs>
    <rect x={0} y={0} width={430} height={660} fill="url(#cc)" />
    {Array.from({ length: 22 }).map((_, r) => Array.from({ length: 9 }).map((__, c) => {
      const w = 26 + ((r * 7 + c * 3) % 4) * 6;
      return <rect key={`${r}-${c}`} x={14 + c * 46} y={14 + r * 29} width={w} height={14} fill="#B0476A" opacity={0.28 + ((r + c) % 3) * 0.08} />;
    }))}
  </svg>
);
// 毛边滤镜：feTurbulence 把边缘推成手刷 / 撕纸那种不规则
const RoughFilters: React.FC = () => (
  <svg width={0} height={0} style={{ position: 'absolute' }}>
    <filter id="rough-brush" x="-5%" y="-20%" width="110%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.035 0.18" numOctaves={3} seed={7} result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={22} xChannelSelector="R" yChannelSelector="G" /></filter>
    <filter id="rough-paper" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves={4} seed={3} result="n" /><feDisplacementMap in="SourceGraphic" in2="n" scale={16} xChannelSelector="R" yChannelSelector="G" /></filter>
    <filter id="paper-grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={5} result="g" /><feColorMatrix in="g" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.42  0 0 0 0 0.3  0 0 0 0.08 0" result="g2" /><feComposite in="g2" in2="SourceGraphic" operator="in" result="g3" /><feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="g3" /></feMerge></filter>
  </svg>
);
// 红色笔刷（毛边）
const RedBrush: React.FC<{ w: number; h: number }> = ({ w, h }) => (
  <svg width={w} height={h} viewBox="0 0 640 140" preserveAspectRatio="none" style={{ position: 'absolute', inset: 0 }}>
    <defs><linearGradient id="rb" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#9C0B24" /><stop offset="0.12" stopColor="#E01E36" /><stop offset="0.6" stopColor="#E8263D" /><stop offset="1" stopColor="#B3122C" /></linearGradient></defs>
    <g filter="url(#rough-brush)"><path d="M0 34 C18 22 40 30 70 18 C160 8 300 14 420 10 C520 6 600 12 634 22 C626 40 640 60 630 78 C640 96 624 112 632 128 C540 134 420 130 300 136 C190 140 80 132 18 138 C26 116 4 100 12 82 C2 64 16 50 0 34 Z" fill="url(#rb)" /></g>
    {[30, 52, 74, 96, 116].map((y, i) => <path key={i} d={`M${20 + i * 6} ${y} C200 ${y - 4} 420 ${y + 3} ${610 - i * 8} ${y - 2}`} stroke="#F04456" strokeWidth={2} opacity={0.35} fill="none" />)}
  </svg>
);
// 金色笔刷底线（两头尖）
const GoldStroke: React.FC = () => (
  <svg width={540} height={40} viewBox="0 0 540 40" style={{ position: 'absolute', left: 80, top: 1096 }}>
    <defs><linearGradient id="gs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#FFE36A" stopOpacity={0.2} /><stop offset="0.2" stopColor="#FFE36A" /><stop offset="0.8" stopColor="#F2B72A" /><stop offset="1" stopColor="#F2B72A" stopOpacity={0.1} /></linearGradient></defs>
    <path d="M0 28 C120 12 300 4 540 6 C390 18 210 30 4 38 Z" fill="url(#gs)" />
  </svg>
);
// 撕纸边米黄卡
const TornCard: React.FC<{ w: number; h: number }> = ({ w, h }) => {
  const pts: string[] = []; const n = 46;
  for (let i = 0; i <= n; i++) pts.push(`${(i / n) * w},${8 + ((i * 37) % 7) * 1.6}`);
  for (let i = 0; i <= 18; i++) pts.push(`${w - 6 - ((i * 13) % 5) * 1.6},${(i / 18) * h}`);
  for (let i = n; i >= 0; i--) pts.push(`${(i / n) * w},${h - 8 - ((i * 29) % 7) * 1.6}`);
  for (let i = 18; i >= 0; i--) pts.push(`${6 + ((i * 17) % 5) * 1.8},${(i / 18) * h}`);
  return (
    <svg width={w} height={h} style={{ position: 'absolute', inset: 0, filter: 'drop-shadow(0 14px 26px rgba(50,0,20,0.35))' }}>
      <defs><linearGradient id="tc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#FFF4DC" /><stop offset="1" stopColor="#F6DDB4" /></linearGradient></defs>
      <g filter="url(#rough-paper)"><polygon points={pts.join(' ')} fill="url(#tc)" filter="url(#paper-grain)" /></g>
    </svg>
  );
};

export const SuyenPoster: React.FC<PosterProps> = ({ l1, l2, brush, big, bigTail = '', icon, card, l2Size = 162, photo = 'suyenc/cover/suyen_pink_cut.png' }) => {
  useFonts();
  return (
    <AbsoluteFill style={{ background: 'linear-gradient(180deg, #8A1150 0%, #9B1652 22%, #A3184F 40%, #9E1A4F 55%, #B32B5C 66%, #CF5A78 76%, #EBA39C 86%, #F8D8C2 94%, #FBE6D3 100%)', overflow: 'hidden' }}>
      {/* 右上紫色光 */}
      <div style={{ position: 'absolute', right: -260, top: -220, width: 900, height: 760, background: 'radial-gradient(closest-side, rgba(150,80,200,0.55), rgba(150,80,200,0) 75%)' }} />
      <ChartColumn />
      <div style={{ position: 'absolute', left: -120, top: 220, width: 900, height: 980, background: 'radial-gradient(closest-side, rgba(255,120,150,0.22), transparent 75%)' }} />
      <RoughFilters />
      <Img src={staticFile('suyenc/cover/top_sat.png')} style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 300, filter: 'hue-rotate(-14deg) saturate(1.18) contrast(1.05) brightness(0.95)',
        WebkitMaskImage: 'linear-gradient(180deg, #000 45%, transparent 100%), linear-gradient(90deg, transparent 0%, #000 35%)', WebkitMaskComposite: 'source-in', maskImage: 'linear-gradient(180deg, #000 45%, transparent 100%), linear-gradient(90deg, transparent 0%, #000 35%)', maskComposite: 'intersect' }} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 1460, bottom: 0, overflow: 'hidden',
        WebkitMaskImage: 'linear-gradient(180deg, transparent 0%, #000 35%)', maskImage: 'linear-gradient(180deg, transparent 0%, #000 35%)' }}><Seigaiha color="#E3A58F" o={0.45} r={42} /></div>

      {/* l1：金色宋体大字 */}
      <div style={{ position: 'absolute', left: 96, top: 290 }}>
        <GoldText text={l1} size={300} />
      </div>
      {/* l2：米金宋体 */}
      <div style={{ position: 'absolute', left: 78, top: 584 }}>
        <GoldText text={l2} size={l2Size} pale depth={7} />
      </div>
      {/* 红笔刷 + 白字 */}
      <div style={{ position: 'absolute', left: 40, top: 768, width: 630, height: 142 }}>
        <RedBrush w={630} h={142} />
        <div style={{ position: 'absolute', left: 58, top: 24, fontFamily: LTH, fontSize: 92, lineHeight: 1, color: '#FFFFFF', whiteSpace: 'nowrap', filter: 'drop-shadow(0 3px 0 rgba(90,0,20,0.6))' }}>{brush}</div>
      </div>
      {/* 金色斜体大字 + 白字 */}
      <div style={{ position: 'absolute', left: 58, top: 880, whiteSpace: 'nowrap', display: 'flex', alignItems: 'flex-end' }}>
        <GoldText text={big} size={236} skew={-11} />
        {bigTail && <span style={{ fontFamily: LTH, fontSize: 108, lineHeight: 1.05, color: '#FFFFFF', marginLeft: 14, marginBottom: 22, filter: SHADOW }}>{bigTail}</span>}
      </div>
      <GoldStroke />

      {/* 撕纸边米黄卡 */}
      <div style={{ position: 'absolute', left: 40, top: 1172, width: 560, height: 236 }}>
        <TornCard w={560} h={236} />
        <div style={{ position: 'absolute', left: 30, top: 0, width: 170, height: 236, display: 'flex', alignItems: 'center', justifyContent: 'center' }}>{icon}</div>
        <div style={{ position: 'absolute', left: 210, top: 44, width: 3, height: 148, background: '#8E1E2E' }} />
        <div style={{ position: 'absolute', left: 230, top: 38, fontFamily: LTH, fontSize: 44, lineHeight: 1.36, color: '#A3192F', whiteSpace: 'nowrap' }}>
          {card.map((t, i) => <div key={i}>{t}</div>)}
        </div>
      </div>

      {/* 老师 */}
      <Img src={staticFile(photo)} style={{ position: 'absolute', left: 84, top: 4, width: 1080, height: 1920, filter: 'drop-shadow(0 22px 36px rgba(60,0,20,0.3))' }} />
    </AbsoluteFill>
  );
};

// 卡片图示（红色剪影）
export const IconGoat: React.FC = () => (
  <svg width={150} height={124} viewBox="0 0 150 124"><path fill="#B8162C" d="M118 10c10 0 22 8 26 18-6-3-12-4-16-2 6 6 8 14 6 22l-10 2-6 10c-4 4-10 4-14 2l-2 34h-8l-2-28c-8 2-20 2-28 0l-4 28h-8l-2-30c-6-2-10-8-12-14l-6 2c-4 0-6-4-4-8 4-6 14-10 26-10h30c4-6 10-12 18-14-2-6 0-12 6-12z" /></svg>
);
export const IconGlass: React.FC = () => (
  <svg width={110} height={136} viewBox="0 0 120 150">
    <path d="M14 10 H106 L93 134 Q92 142 83 142 H37 Q28 142 27 134 Z" fill="#B8162C" />
    <path d="M25 46 H95 L86 128 Q85 133 80 133 H40 Q35 133 34 128 Z" fill="#E15A6A" />
    <path d="M25 46 Q42 38 60 46 T95 46" fill="none" stroke="#FFF1EA" strokeWidth={5} />
    <path d="M42 60 L46 116" stroke="#FFF1EA" strokeWidth={7} strokeLinecap="round" opacity={0.75} />
  </svg>
);
