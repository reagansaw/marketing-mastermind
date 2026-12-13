// 奇门充电 每集上 banner v2（1736×576）——Reagan 2026-12-10 给的「MasterSuyen QMR Day 1 Top Banner」为准。
// 底图 qimen-top-plate.png = 第一天那张拿掉中间那行字；只换中间那行，其余（奇门充电、不再靠感觉做决定）不动。
// 字体：思源宋体 Heavy（Source Han Serif SC Heavy），白字＋淡阴影，照原图。
// 素材放 PUBLIC_DIR（~/Downloads/奇门充电-IG/v2）：qimen-top-plate.png、SourceHanSerifSC-Heavy.otf
import React from 'react';
import { AbsoluteFill, Img, staticFile, delayRender, continueRender } from 'remotion';

const SERIF = 'SourceHanSerifSCHeavy';
const h = delayRender('load Source Han Serif SC Heavy');
new FontFace(SERIF, `url(${staticFile('SourceHanSerifSC-Heavy.otf')})`).load()
  .then((f) => { document.fonts.add(f); continueRender(h); })
  .catch((e) => { console.error(e); continueRender(h); });

// 第一天那行 12 个字宽约 1460px；字多就等比缩，保证整行 ≤1500px
const sizeFor = (t: string) => Math.min(126, Math.floor(1540 / [...t].length));

export const QimenTopV2: React.FC<{ title: string }> = ({ title }) => (
  <AbsoluteFill>
    <Img src={staticFile('qimen-top-plate.png')} style={{ width: 1736, height: 576 }} />
    <div style={{ position: 'absolute', left: 0, right: 0, top: 214, height: 160, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'translateX(-18px)' }}>
      <div style={{ fontFamily: `"${SERIF}"`, fontSize: sizeFor(title), color: '#fff', whiteSpace: 'nowrap', lineHeight: 1, textShadow: '0 4px 10px rgba(10,5,40,0.55)' }}>
        {title}
      </div>
    </div>
  </AbsoluteFill>
);
