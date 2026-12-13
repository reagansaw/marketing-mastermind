// Marketing V2 · 2027 广告（iPhone 横拍原片 IMG_91xx，16:9，1.1 倍速）
// 剪片：project/suyen2027conference/pipeline/marketing-v2/prep_mv.py；方案：同资料夹 11支-方案.md
// 素材在 ~/Downloads/marketing-v2/public（PUBLIC_DIR），不进 repo
import React from 'react';
import { AbsoluteFill } from 'remotion';
import { Frame, Hero as Hero0, Cutaway, NameTag, PhotoBG, Sfx, Flare, InkVig, OPEN_DROP, regEp, LTH, CREAM } from './SuyenHooksE';
import type { Cam, Grade } from './SuyenHooksE';
// 这批片的大字一律方正（Reagan 12-10）
const Hero: React.FC<React.ComponentProps<typeof Hero0>> = (p) => <Hero0 {...p} flat />;
import FC_MV01 from './suyenh-face-epmv01.json';
import TK_MV01 from './suyenh-track-epmv01.json';

// B-roll 还没在 studio 生成：先放占位卡，写清楚这段要放什么
const Ph: React.FC<{ code: string; label: string }> = ({ code, label }) => (
  <AbsoluteFill style={{ background: 'radial-gradient(ellipse at 45% 45%, #3A2A18 0%, #120E0A 75%)', alignItems: 'center', justifyContent: 'center' }}>
    <div style={{ border: '3px dashed rgba(232,199,126,0.75)', padding: '34px 54px', maxWidth: 1050, marginRight: 380, textAlign: 'center', fontFamily: LTH, color: CREAM, fontSize: 44, lineHeight: 1.5 }}>
      <div style={{ fontSize: 34, letterSpacing: '0.3em', color: '#E8C77E', marginBottom: 14 }}>B-ROLL {code}</div>{label}
    </div>
  </AbsoluteFill>
);

/* ================= 01 八字身弱的人，2027 年怎样开财运（IMG_9158 + 介绍段 IMG_9171）================= */
regEp('epmv01' as any, 42.405, FC_MV01, TK_MV01);
// 介绍段照片：suyenlim.com 官网原图（1100–1500 宽，没被 AI 放大，脸不走样；Reagan 12-10 换）
const PH01: [string, number, number, string][] = [
  ['web-stage', 13.99, 17.55, ''],
  ['web-screen', 17.55, 20.9, '十年 无数企业'],
  ['web-teach', 20.9, 22.98, '找到方向'],
  ['web-group', 22.98, 24.93, '突破瓶颈'],   // 实际接点 24.83（餐厅画面别露出来，Reagan 12-10）
];
export const MarketingV2_01: React.FC = () => {
  const cam: Cam = { hits: [0.05, 1.02, 5.6, 25.84, 39.72], pushes: [[8.8, 10.7, 1.04], [30.3, 33.4, 1.04]], origin: '52% 35%', shrink: [[13.99, 24.93, 0]] };
  const grade: Grade = () => [1, 1, 0];
  const id = 'epmv01' as any;
  return (
    <Frame id={id} cam={cam} grade={grade} dust={25.84}
      behind={<>
        <Hero text="八字" at={0.05} until={2.0} x={480} y={250} size={300} dur={0.32} glow={0.6} />
        <Hero text="身弱" at={1.02} until={2.0} x={1450} y={250} size={300} dur={0.32} tone="red" glow={0.6} />
        <Hero text="丁未年" at={5.6} until={8.75} x={470} y={260} size={210} ls={0.08} glow={0.5} />
        <Hero text="把握时机" at={8.8} until={10.7} x={470} y={250} size={150} />
        <Hero text="等趋势" at={9.82} until={10.7} x={1540} y={250} size={140} />
        <PhotoBG shots={PH01} />  {/* 12-10 Reagan：不要金框，整张满版（官网原图够清楚） */}
        {PH01.filter(([, , , l]) => l).map(([, a, b, label]) => <Hero key={a} text={label} at={a + 0.15} until={b} x={960} y={label === '找到方向' ? 860 : 150} size={label.length > 4 ? 120 : 170} ls={0.12} anim="呐喊声波" />)}
        <Hero text="3 天完全免费" at={25.84} until={30.25} x={960} y={150} size={120} ls={0.1} glow={0.5} />
        <Hero text="2027 奇门战略大会" at={27.54} until={30.25} x={420} y={440} size={84} ls={0.08} rule />
        <Hero text="奇门八神" at={32.48} until={35.38} x={460} y={260} size={170} />
        <Hero text="身弱也能旺" at={34.98} until={35.38} x={1450} y={260} size={120} anim="呐喊声波" />
        <Hero text="旺一整年" at={39.72} until={42.4} x={960} y={150} size={150} ls={0.2} glow={0.6} />
      </>}
      front={<>
        <Cutaway id={id} src="mv2/B01_1" from={2.06} to={5.55} focus={[1010, 520]} />
        <InkVig from={2.06} to={5.55} />
        <Hero text="隐藏的财" at={2.58} until={5.5} x={420} y={820} size={130} tone="cream" anim="呐喊声波" />
        <Cutaway id={id} src="mv2/B01_2" from={10.7} to={13.99} focus={[1010, 520]} />
        <Hero text="打开钱库" at={10.76} until={13.95} x={420} y={820} size={130} anim="呐喊声波" />
        <NameTag at={14.6} until={17.5} x={1180} y={760} />
        <Cutaway id={id} src="mv2/B01_3" from={35.42} to={39.68} focus={[1010, 520]} />
        <Hero text="迎接 2027" at={37.26} until={39.66} x={440} y={820} size={120} anim="呐喊声波" />
        <Hero text="马上报名" at={40.6} until={42.4} x={420} y={800} size={110} ls={0.12} tone="red" anim="呐喊声波" />
        <Flare at={0.05} k={0.6} /><Flare at={25.84} k={0.45} /><Flare at={39.72} k={0.55} />
      </>}
      sfx={<>
        {OPEN_DROP}
        <Sfx at={1.0} s="咚" />
        <Sfx at={2.03} s="回忆-刷一下" />
        <Sfx at={2.6} s="诡异的滴水声" />
        <Sfx at={5.55} s="闪回" />
        <Sfx at={5.6} s="综艺咚咚两声鼓点转场音效" />
        <Sfx at={8.8} s="咚" />
        <Sfx at={9.8} s="综艺咚" />
        <Sfx at={10.68} s="回忆-刷一下" />
        <Sfx at={10.78} s="木鱼敲击回响音效" />
        <Sfx at={13.97} s="闪回" />
        <Sfx at={14.6} s="亮一下" />
        <Sfx at={17.55} s="复古胶片滚动" len={0.6} />
        <Sfx at={20.9} s="综艺咚" />
        <Sfx at={22.98} s="综艺咚" />
        <Sfx at={25.84} s="咚" />
        <Sfx at={27.54} s="综艺咚咚两声鼓点转场音效" />
        <Sfx at={32.48} s="木鱼敲击回响音效" />
        <Sfx at={34.98} s="正确" />
        <Sfx at={35.4} s="回忆-刷一下" />
        <Sfx at={37.26} s="综艺咚咚两声鼓点转场音效" />
        <Sfx at={39.68} s="闪回" />
        <Sfx at={39.72} s="亮一下" />
        <Sfx at={40.6} s="叮咚提示音2" />
      </>}
      subs={[['八字身弱的人', 0.0, 1.98], ['你们的财很多都隐藏起来', 2.0, 4.58], ['要怎样在丁未年', 4.6, 6.58], ['到你的财运一样有来', 6.6, 8.76],
        ['把握时机等趋势', 8.8, 10.72], ['打开你的钱库 去开取财运', 10.74, 13.97], ['大家好，我是林舒苑', 14.05, 15.98], ['你的人生战略导师', 16.0, 17.56],
        ['我在过去的十年帮助过无数的企业', 17.58, 20.88], ['帮助他们找到方向', 20.9, 22.98], ['突破事业的瓶颈', 23.0, 24.6], ['我准备了三天完全免费的', 24.63, 27.5],
        ['2027 年奇门遁甲战略大会', 27.52, 30.26], ['告诉你怎么样的八字奇门八神', 30.3, 33.42], ['就算你的八字身弱', 33.45, 35.38], ['也一样能够迎接', 35.42, 37.22],
        ['2027 年的财气运气', 37.26, 39.68], ['让你旺一整年', 39.72, 42.4]]}
    />
  );
};

/* ================= 02–11：产生器 pipeline/marketing-v2/gen_mv.py 写出 mv2-epmvNN.json，这里照规格画 ================= */
export type MVSpec = {
  dur: number; origin: string; hits: number[]; shrink: [number, number, number][];
  heroes: { text: string; at: number; until: number; x: number; y: number; size: number; tone?: 'gold' | 'red' | 'cream'; anim?: string; rule?: boolean; ls?: number; layer: 'behind' | 'front' }[];
  brolls: { code: string; label: string; src?: string; from: number; to: number }[];
  photos: [string, number, number, string][];
  nametag?: { at: number; until: number; x: number; y: number };
  sfx: [number, string][];
  subs: [string, number, number][];
};
export const MVGen: React.FC<{ id: string; spec: MVSpec }> = ({ id, spec }) => {
  const cam: Cam = { hits: spec.hits, pushes: [], origin: spec.origin, shrink: spec.shrink };
  const grade: Grade = () => [1, 1, 0];
  const H = (h: MVSpec['heroes'][number], i: number) => <Hero key={i} text={h.text} at={h.at} until={h.until} x={h.x} y={h.y} size={h.size} tone={h.tone as any} anim={h.anim as any} rule={h.rule} ls={h.ls} />;
  return (
    <Frame id={id as any} cam={cam} grade={grade} dust={spec.hits[spec.hits.length - 2] ?? 0}
      behind={<>
        {spec.photos.length > 0 && <PhotoBG shots={spec.photos} />}
        {spec.heroes.filter((h) => h.layer === 'behind').map(H)}
      </>}
      front={<>
        {spec.brolls.map((b) => <Cutaway key={b.code} id={id as any} src={b.src || ''} from={b.from} to={b.to} focus={[1000, 520]} bg={b.src ? undefined : <Ph code={b.code} label={b.label} />} />)}
        {spec.heroes.filter((h) => h.layer === 'front').map(H)}
        {spec.nametag && <NameTag at={spec.nametag.at} until={spec.nametag.until} x={spec.nametag.x} y={spec.nametag.y} />}
        <Flare at={0.05} k={0.6} />
      </>}
      sfx={<>{OPEN_DROP}{spec.sfx.map(([at, s], i) => <Sfx key={i} at={at} s={s as any} />)}</>}
      subs={spec.subs}
    />
  );
};
