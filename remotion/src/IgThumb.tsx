// 奇门充电 Instagram Reels 封面（9:16 1080×1920）v6 —— 极简版
// Reagan 2026-12-09：用回夜空 + 圆环那一版，logo 放右上角，整体要 minimalist。
// 只留：深色底、一个罗盘圆环、大标题、人像、logo。没有星空、内圈、放射线、文字阴影。
// 字体：思源黑体 Heavy。人像、logo 用原图不改。
// 素材放 PUBLIC_DIR（~/Downloads/奇门充电-IG/thumb）：person-cut.png、suyen-logo-clean.png、SourceHanSansSC-Heavy.otf
import React from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

export type IgThumbProps = { day: string; line1: string; line2: string; en: string };

const HAN = 'SourceHanSansSCHeavy';
const fontHandle = delayRender('load Source Han Sans SC Heavy');
new FontFace(HAN, `url(${staticFile('SourceHanSansSC-Heavy.otf')})`).load()
  .then((f) => { document.fonts.add(f); continueRender(fontHandle); })
  .catch((e) => { console.error(e); continueRender(fontHandle); });

const FONT = `"${HAN}", sans-serif`;
const C = { orange: '#ee8a3a', coral: '#d4566a', plum: '#9a4a82', cream: '#fff4e6' };
const LOGO_GRAD = `linear-gradient(100deg, ${C.orange} 0%, ${C.coral} 55%, ${C.plum} 100%)`;
const W = 1080, H = 1920;

// 一个罗盘圆环：圆心在人像身后
const Dial: React.FC = () => {
  const cx = 830, cy = 1430, R = 430;
  return (
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0 }}>
      <defs>
        <linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stopColor={C.orange} /><stop offset="0.55" stopColor={C.coral} /><stop offset="1" stopColor={C.plum} />
        </linearGradient>
      </defs>
      <circle cx={cx} cy={cy} r={R} fill="none" stroke="url(#lg)" strokeWidth={4} />
      {Array.from({ length: 72 }, (_, i) => {
        const a = (i / 72) * Math.PI * 2, major = i % 9 === 0;
        const r1 = R + 16, r2 = r1 + (major ? 34 : 14);
        return (
          <line key={i} x1={cx + Math.cos(a) * r1} y1={cy + Math.sin(a) * r1} x2={cx + Math.cos(a) * r2} y2={cy + Math.sin(a) * r2}
            stroke={major ? C.cream : C.orange} strokeWidth={major ? 3 : 2} opacity={major ? 0.85 : 0.45} />
        );
      })}
    </svg>
  );
};

// 标题字级跟字数走：每行 ≤3 字用 196，4 字缩到 150，保证不盖到老师的脸
const headSize = (a: string, b: string) => {
  const n = Math.max(...[a, b].map((t) => t.replace(/[，,。.！!？?]/g, '').length));
  return n <= 3 ? 196 : n === 4 ? 150 : n === 5 ? 124 : 104;
};

export const IgThumb: React.FC<IgThumbProps> = ({ day, line1, line2, en }) => {
  const hs = headSize(line1, line2);
  return (
  <AbsoluteFill style={{ background: '#150d40', overflow: 'hidden', fontFamily: FONT, color: '#fff' }}>
    <AbsoluteFill
      style={{
        background: [
          'radial-gradient(circle 520px at 830px 1430px, rgba(212,86,106,0.30), transparent 72%)',
          'linear-gradient(180deg, #23104f 0%, #150d40 45%, #0f0a34 100%)',
        ].join(','),
      }}
    />
    <Dial />

    {/* logo：原图，右上角 */}
    <Img src={staticFile('suyen-logo-clean.png')} style={{ position: 'absolute', right: 36, top: 44, width: 190, height: 190 }} />

    {/* 节目名 */}
    <div style={{ position: 'absolute', left: 64, top: 290 }}>
      <div style={{ fontSize: 84, lineHeight: 1.05, letterSpacing: 6 }}>奇门充电</div>
      <div style={{ fontSize: 28, lineHeight: 1.4, marginTop: 12, color: C.cream, letterSpacing: 1, opacity: 0.85 }}>
        从丙午到丁未｜随机发布｜7 Dec 2026 – 31 Jan 2027
      </div>
    </div>

    {/* 人像：原图不改 */}
    <Img src={staticFile('person-cut.png')} style={{ position: 'absolute', right: -14, bottom: 0, height: 1010 }} />

    {/* 主标题：左对齐，不碰脸 */}
    <div style={{ position: 'absolute', left: 60, top: 566, whiteSpace: 'nowrap' }}>
      <div style={{ display: 'inline-block', padding: '8px 34px 12px', borderRadius: 999, background: LOGO_GRAD, fontSize: 64, lineHeight: 1.2, letterSpacing: 8 }}>{day}</div>
      <div style={{ fontSize: hs, lineHeight: 1.1, marginTop: 18, marginLeft: -8 }}>{line1}</div>
      <div style={{ fontSize: hs, lineHeight: 1.1, marginLeft: -8 }}>{line2}</div>
      <div style={{ fontSize: 30, lineHeight: 1.4, marginTop: 22, color: C.cream, letterSpacing: 1, whiteSpace: 'pre-line', opacity: 0.85 }}>{en}</div>
    </div>

    {/* 关注 */}
    <div style={{ position: 'absolute', left: 64, top: 1400, fontSize: 25, lineHeight: 1.5, color: C.cream, opacity: 0.85 }}>
      关注我<br />YouTube<br />Facebook<br />Telegram
    </div>
  </AbsoluteFill>
);
};
