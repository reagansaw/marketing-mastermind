// 奇门解盘 1对1 封面固定模板（Reagan 2026-12-15）：底图一律用他给的原图，不要改照片、不要重排。
// 原图：~/Documents/ChatGPT/2027 奇门战略大会/换掉老搭档-舒苑品牌红-透明Logo封面.png → public/jiepan/base.png
// 只做一件事：用底色盖掉原标题（y 340–655，头发从 y 664 开始，不要盖到），在同一位置打新的两行字。
import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { LTH, useFonts } from '../SuyenContent';

const BG = '#D03F58';
export const JiepanCover: React.FC<{ t1: string; t2: string; s1?: number; s2?: number; y1?: number; y2?: number }> = ({ t1, t2, s1 = 152, s2 = 109, y1 = 360, y2 = 533 }) => {
  useFonts();
  const line = (t: string, s: number, y: number) => <div style={{ position: 'absolute', left: 76, top: y, fontFamily: LTH, fontSize: s, lineHeight: 1, color: '#fff', whiteSpace: 'nowrap' }}>{t}</div>;
  return (
    <AbsoluteFill>
      <Img src={staticFile('jiepan/base.png')} style={{ width: 1080, height: 1920 }} />
      <div style={{ position: 'absolute', left: 0, top: 340, width: 1080, height: 316, background: BG }} />
      {line(t1, s1, y1)}
      {line(t2, s2, y2)}
    </AbsoluteFill>
  );
};
// 校准用：打原标题，应该跟原图几乎一样
export const JiepanCoverRef: React.FC = () => <JiepanCover t1="换掉老搭档" t2="公司还能赚钱吗？" />;
