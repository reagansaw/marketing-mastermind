// 八字身心灵 Day 1 Highlight 封面：固定模板 SuyenPoster，只换内容
// ENTRY=src/suyenc/day1-thumb-index.tsx PUBLIC_DIR=~/Downloads/12Dec-Day1-Highlight/thumb/public STILLS_DIR=… node scripts/stills.mjs '[["Day1Thumb","thumb",0]]'
import React from 'react';
import { Composition, registerRoot } from 'remotion';
import { SuyenPoster } from './poster';

const IconLotus: React.FC = () => (
  <svg width={150} height={124} viewBox="0 0 150 124" fill="#B8162C">
    <path d="M75 6 C96 30 98 66 75 94 C52 66 54 30 75 6 Z" />
    <path d="M44 26 C56 32 60 42 60 54 C60 70 64 84 70 94 C46 88 34 58 44 26 Z" />
    <path d="M106 26 C94 32 90 42 90 54 C90 70 86 84 80 94 C104 88 116 58 106 26 Z" />
    <path d="M12 52 C32 50 44 62 50 76 C55 86 60 92 66 97 C38 102 16 82 12 52 Z" />
    <path d="M138 52 C118 50 106 62 100 76 C95 86 90 92 84 97 C112 102 134 82 138 52 Z" />
    <path d="M30 108 Q75 120 120 108 L114 115 Q75 125 36 115 Z" />
  </svg>
);
const Day1Thumb: React.FC = () => (
  <SuyenPoster l1="八字" l2="不只是命运" l2Size={134} brush="八字身心灵" big="Day 1" icon={<IconLotus />} card={['课程现场直击', '了解自己', '找出能量资产']} />
);
registerRoot(() => <Composition id="Day1Thumb" component={Day1Thumb} width={1080} height={1920} fps={30} durationInFrames={1} />);
