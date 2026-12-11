---
name: suyen-testimonial
description: 把林舒苑（Suyen）奇门遁甲的「学员见证」横版影片做成 1:1 上下 banner 版、60 秒以内：转逐字稿 → 抓学习后的改变 → 定标题 → 出分镜表给人点头 → 渲染。学员见证、testimonial、见证影片、学员分享、1比1 见证 时用。
---

# Suyen 学员见证 → 1:1 成片（2026-12-11 定稿，第一支：Lara）

## 成品规格（照做，别自己改）

1080×1080，**最长 59.5 秒**（要在 1 分钟内）。

| 区块 | 高度 | 内容 |
|---|---|---|
| 上 banner | 220 | 去云底图（只留左罗盘、右上卫星、右下地球），**只有两行**：左上金色小胶囊「学员见证」＋ 放大的金色大字。**没有**第三行红胶囊 |
| 中间影片 | 608 | 横版原片缩到 1080×608，**完全不裁边**（原片自己的字幕留着） |
| 下 banner | 252 | 2027 战略大会原图（`banner_bottom_v3.webp`），裁掉上下的空红色，不切到 2027 火焰和 ZOOM WEBINAR |

- 超过 59.5 秒：**从片尾剪**（通常剪掉最后的 SUYEN 标志动画），留一点「您的成功是我的荣耀」结尾卡，最后 0.7 秒画面和声音一起淡出。学员讲的话**不剪**。如果学员讲话本身就超过 59 秒，先停下来问人要剪哪一句。
- 声音不调整（原片已经混好），只重新编码成 AAC。

## 字体和颜色（上 banner 两行字）

- **字体：兰亭黑-简 特黑**（英文名 Lantinghei SC Heavy，PostScript 名 FZLTTHK--GBK1-0，方正 Founder 出品，© 2010）
  - 档案：`remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf`（`marketing-v2/public/ivyga/fonts/` 也有一份）
  - 程式里叫 `LTH`。「学员见证」胶囊和金色大字都用这个字体。
  - Canva、PS、剪映里要配同一个字：选「兰亭黑-简 特黑」或「Lantinghei SC Heavy」。
- **金色大字**：字面是由上到下的渐层 `#FFF6DA → #FFE08A → #F2B640 → #C9821E`，后面一层是深红 `#7A0F1C` 粗描边加投影 `#5A0812`，整行往右斜 8°。
- **「学员见证」胶囊**：底色是渐层 `#FFF3D0 → #F6D489 → #E2AE55`，字是深红 `#8E1424`，也是斜 8°。
- **banner 底色**：`#CD3751`。

## 流程

1. **转逐字稿**：用 `whisper` skill（mlx-whisper）。initial-prompt 写「林舒苑老师，奇门遁甲，学员见证」。名字和听不清的地方，截影片画面上的字幕来对（例：「DarkFord」其实是 dato，「门灯」其实是明灯，「新闻老师」其实是舒苑老师）。
   工作夹放 `~/Downloads/<学员名>_testimonial/`，不要放进 repo。
2. **抓重点**：学员**学习后有什么改变**、跟着舒苑老师学的改变。列 4–5 点，最有力的那句原话标出来。
3. **定标题**：上 banner 只要一行金色大字，**最好是学员自己讲的话**，约 8–11 个字（再长字就会变小）。给 2–3 个方案，推荐一个。
   - 例：Lara →「老师像黑暗中的一盏明灯」
4. **出分镜表给人看**（人点头之前不渲染）：
   ```bash
   zsh .claude/skills/suyen-testimonial/render.sh preview "<原片>" "<金色大字>" ~/Downloads/<学员名>_testimonial
   ```
   用 SendUserFile 把 `分镜表.png` 发出去，再附一张表：时间、画面、字幕。
5. **人说 OK 才渲染**：
   ```bash
   NAME="学员见证-<学员名>-1比1" zsh .claude/skills/suyen-testimonial/render.sh final "<原片>" "<金色大字>" ~/Downloads/<学员名>_testimonial
   ```
6. **验**：长度 ≤ 60 秒；截开头、中间、结尾三格，确认三块都对、字没切到、结尾停在结尾卡上。然后用 SendUserFile 把成片发出去。
7. **交片**：成片先放在 `~/Downloads/<学员名>_testimonial/`（不要放进 `remotion/`）。要不要复制到 iCloud 的 `Master Suyen/` 资料夹，先问 Reagan（见 memory suyen-deliver-to-icloud）。

## 依赖

- `remotion/src/TopBanner.tsx`：`sub` 传空字串就会走 `TwoLine` 版式（胶囊靠左、大字放大）。12-11 加的，提交 `7b4edd7`。
- 底图：`~/Downloads/marketing-v2/public/suyenc/banner_top_v3_clean.png`、`banner_bottom_v3.webp`。
- 胶囊要换别的字：`PILL="…" zsh render.sh …`。
- 三行版（MV2 广告）的做法另外看 `project/suyen2027conference/docs/1比1-上下banner.md`，跟这个不一样。
