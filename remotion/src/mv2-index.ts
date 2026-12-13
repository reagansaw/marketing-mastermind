// Marketing V2 独立入口：只注册这批片，不载其他合成（别的合成一载入就抓字体，渲染时会卡 delayRender）
// 用法：ENTRY=src/mv2-index.ts PUBLIC_DIR=~/Downloads/marketing-v2/public node scripts/render.mjs MarketingV2-01 <out.mp4>
import { registerRoot } from 'remotion';
import { MV2Root } from './MV2Root';
registerRoot(MV2Root);
