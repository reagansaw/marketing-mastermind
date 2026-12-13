// Marketing V2 独立入口用（ENTRY=src/mv2-index.ts）；02 以后的部分由 gen_mv.py 重写
import React from 'react';
import { Composition } from 'remotion';
import { suyenEFrames } from './SuyenHooksE';
import { MarketingV2_01 } from './MarketingV2';
import * as G from './MarketingV2Gen';
export const MV2Root: React.FC = () => (
  <>
    <Composition id="MarketingV2-01" component={MarketingV2_01} durationInFrames={suyenEFrames('epmv01' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-02" component={G.MarketingV2_02} durationInFrames={suyenEFrames('epmv02' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-03" component={G.MarketingV2_03} durationInFrames={suyenEFrames('epmv03' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-04" component={G.MarketingV2_04} durationInFrames={suyenEFrames('epmv04' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-05" component={G.MarketingV2_05} durationInFrames={suyenEFrames('epmv05' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-06" component={G.MarketingV2_06} durationInFrames={suyenEFrames('epmv06' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-07" component={G.MarketingV2_07} durationInFrames={suyenEFrames('epmv07' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-08" component={G.MarketingV2_08} durationInFrames={suyenEFrames('epmv08' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-09" component={G.MarketingV2_09} durationInFrames={suyenEFrames('epmv09' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-10" component={G.MarketingV2_10} durationInFrames={suyenEFrames('epmv10' as any)} fps={30} width={1920} height={1080} />
    <Composition id="MarketingV2-11" component={G.MarketingV2_11} durationInFrames={suyenEFrames('epmv11' as any)} fps={30} width={1920} height={1080} />
  </>
);
