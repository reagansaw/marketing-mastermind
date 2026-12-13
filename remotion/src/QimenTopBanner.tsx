// 奇门充电 每集上 banner（2172×724）：用第一天那张横幅当底，只换中间那行大字。
// 底图 qimen-top-day1.png 放 PUBLIC_DIR（~/Downloads/奇门充电-IG/thumb）。
import React from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const HAN = 'SourceHanSansSCHeavy';
const fontHandle = delayRender('load Source Han Sans SC Heavy');
new FontFace(HAN, `url(${staticFile('SourceHanSansSC-Heavy.otf')})`).load()
  .then((f) => { document.fonts.add(f); continueRender(fontHandle); })
  .catch((e) => { console.error(e); continueRender(fontHandle); });

// 立体字：紫色厚度一层层往右下叠，再加一点青色边光（照原横幅的字）
const extrude = Array.from({ length: 9 }, (_, i) => `${i + 1}px ${i + 1}px 0 ${i < 4 ? '#7a4fe0' : '#3f1d8f'}`).join(', ');

export const QimenTopBanner: React.FC<{ title: string; fontSize?: number }> = ({ title, fontSize = 118 }) => (
  <AbsoluteFill>
    <Img src={staticFile('qimen-top-day1.png')} style={{ width: 2172, height: 724 }} />
    {/* 盖掉原本那行字：用底色，边缘羽化 */}
    <div
      style={{
        position: 'absolute', left: 330, top: 238, width: 1580, height: 178,
        background: 'linear-gradient(180deg, #11185e 0%, #131657 55%, #11256f 100%)',
        WebkitMaskImage: 'linear-gradient(90deg, transparent 0, #000 60px, #000 calc(100% - 60px), transparent 100%), linear-gradient(180deg, transparent 0, #000 14px, #000 calc(100% - 22px), transparent 100%)',
        WebkitMaskComposite: 'source-in',
        maskImage: 'linear-gradient(90deg, transparent 0, #000 60px, #000 calc(100% - 60px), transparent 100%), linear-gradient(180deg, transparent 0, #000 14px, #000 calc(100% - 22px), transparent 100%)',
        maskComposite: 'intersect',
      }}
    />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 250, height: 160, display: 'flex', alignItems: 'center', justifyContent: 'center', paddingLeft: 30 }}>
      <div style={{ position: 'relative', fontFamily: `"${HAN}"`, fontSize, letterSpacing: 2, transform: 'skewX(-8deg)', whiteSpace: 'nowrap' }}>
        <span style={{ position: 'absolute', inset: 0, color: '#3f1d8f', textShadow: `${extrude}, 0 0 24px rgba(80,220,255,0.55)` }}>{title}</span>
        <span
          style={{
            position: 'relative',
            background: 'linear-gradient(180deg, #ffffff 0%, #eeeaff 45%, #b9b0f5 100%)',
            WebkitBackgroundClip: 'text', color: 'transparent',
          }}
        >
          {title}
        </span>
      </div>
    </div>
  </AbsoluteFill>
);
