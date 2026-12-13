// SuyenPoster 用到的字体和青海波（从旧 SuyenContent.tsx 搬出来，封面可以单独渲）
import React from 'react';
import { staticFile, delayRender, continueRender } from 'remotion';
const W = 1080, H = 1920;
const LTH = '"LTH"';
const Seigaiha: React.FC<{ color?: string; o?: number; r?: number }> = ({ color = '#FFFFFF', o = 0.08, r = 46 }) => {
  const id = `sgh${r}`;
  return (
    <svg width={W} height={H} style={{ position: 'absolute', inset: 0, opacity: o, pointerEvents: 'none' }}>
      <defs>
        <pattern id={id} width={r * 2} height={r} patternUnits="userSpaceOnUse">
          {[0, r].map((x0) => [1, 0.72, 0.44].map((k) => (
            <circle key={`${x0}-${k}`} cx={x0} cy={r} r={r * k} fill="none" stroke={color} strokeWidth={2.2} />
          )))}
          {[1, 0.72, 0.44].map((k) => <circle key={`m${k}`} cx={r / 2 * 2} cy={r / 2 + r / 2} r={r * k} fill="none" stroke={color} strokeWidth={2.2} />)}
        </pattern>
      </defs>
      <rect width={W} height={H} fill={`url(#${id})`} />
    </svg>
  );
};
const useFonts = () => {
  const [h] = React.useState(() => delayRender('suyenc-font'));
  React.useEffect(() => {
    new FontFace('LTH', `url(${staticFile('ivyga/fonts/LantingheiSC-Heavy.ttf')})`).load()
      .then((ff) => { (document as any).fonts.add(ff); continueRender(h); }).catch((e) => { console.error(e); continueRender(h); });
  }, [h]);
};
export { LTH, Seigaiha, useFonts };
