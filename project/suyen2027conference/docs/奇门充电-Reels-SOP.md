# 奇门充电 每日 Reels SOP

> **2026-12-12 起改用 skill `qimen-chongdian`（`.claude/skills/qimen-chongdian/SKILL.md`）**：影片、文案、aigoal 排程一条龙都在那里。这份留作影片部分的历史纪录。

Reagan 2026-12-09 定封面、2026-12-10 定 banner（第一天、第二天照这个做过）。第 3 天起**每一集都照这份走**。

## 成品长什么样

Instagram Reels 1080×1920，30fps：

| 段落 | 内容 |
|---|---|
| 第 1 帧 | 该集封面（上 IG 时选这一帧当封面） |
| 之后整支 | 上 banner（1080×358，y300）＋原片（1080×604，y658）＋下 banner（1080×358，y1262），底色 `#24164f` |

声音用原片的，延后 1 帧对齐。

## 两张 banner（Reagan 2026-12-10 给的）

- **下 banner 永远不变**：`v2/bottom.png`（= Downloads 的 `MasterSuyen QMR Day 1 Bottom Banner.png`，2027 战略大会）。
- **上 banner**：以 `MasterSuyen QMR Day 1 Top Banner.png` 为准。第一天直接用原图（`v2/top-day1.png`）。之后每一集**只换中间那行**「第N天，xxx，xxx。」，其余（奇门充电胶囊、不再靠感觉做决定）全部不动。
  - 做法：`v2/qimen-top-plate.png` 是原图拿掉中间那行的底图，`remotion/src/QimenTopV2.tsx` 用思源宋体 Heavy 白字＋淡阴影把新标题写回去（位置字级已对过原图）。字多会自动缩，整行不超过 1540px。

## 每一集的步骤

1. **认片**：原片在 iCloud `Master Suyen/奇门充电/`。**档名不等于第几天**（D2.MP4＝第一天、D1.MP4＝第二天、D3.MP4＝第三天），看片头左上角的标题定。片头横版封面的字和左上角标题若不一样，问 Reagan 用哪个。
2. **在 `remotion/src/Root.tsx` 加两个 composition**（照 Day1/Day2 抄）：
   - `IgThumbDay<N>`（`IgThumb`，1080×1920）：`day`「第N天」、`line1`/`line2` 标题拆两行（第一行带逗号）、`en` 英文一句（Reagan 没给就先拟，标出来让他确认）。字级自动跟字数走，保证字不盖脸。
   - `QimenTopV2Day<N>`（`QimenTopV2`，1736×576）：`title`「第N天，xxx，xxx。」
3. **出图**（在 `remotion/` 里，两个 PUBLIC_DIR 不同，分两次跑）：
   ```bash
   STILLS_DIR=~/Downloads/奇门充电-IG/thumb PUBLIC_DIR=~/Downloads/奇门充电-IG/thumb nice -n 19 node scripts/stills.mjs '[["IgThumbDayN","thumb-dayN",0]]'
   STILLS_DIR=~/Downloads/奇门充电-IG/v2 PUBLIC_DIR=~/Downloads/奇门充电-IG/v2 nice -n 19 node scripts/stills.mjs '[["QimenTopV2DayN","top-dayN",0]]'
   ```
4. **给 Reagan 看**：封面＋版面拼一张试版图，**他点头才渲染**。
5. **渲染**：
   ```bash
   project/suyen2027conference/pipeline/qimen_reel.sh <原片档名> thumb/thumb-dayN.jpg v2/top-dayN.jpg DayN-第N天-Reels.mp4
   ```
6. **检查**：抽第 0、1、中间、结尾几帧看版面，确认长度和声音。
7. **交片**：成品复制到 iCloud `Master Suyen/奇门充电/`（跟原片同一个资料夹），档名 `DayN-第N天-Reels.mp4`（Reagan 2026-12-10）。

英文那句：片头横版封面上有英文就照抄（第三天 "Take action, build wealth."），没有才自己拟。

## 封面设计（不要改）

- 极简：深色夜空底、老师身后**一个**罗盘圆环、右上角 SUYEN logo（透明底原图）。
- 字体全部思源黑体 Heavy（`SourceHanSansSC-Heavy.otf`）。
- 「第N天」是 logo 色渐层胶囊；标题纯白大字，左对齐。
- 人像用影片 1920 宽封面帧抠的版本（`thumb/person-cut.png`），不要用 WhatsApp 那张（会糊）。
- **不要**星空、光晕、霓虹、文字阴影这种「很 AI」的东西。

## 素材位置

工作夹 `~/Downloads/奇门充电-IG/`（大档不进 repo）：
- 封面：`thumb/`（person-cut.png、suyen-logo-clean.png、SourceHanSansSC-Heavy.otf）
- banner：`v2/`（top-day1.png、qimen-top-plate.png、bottom.png、SourceHanSerifSC-Heavy.otf）
- 程式：`remotion/src/IgThumb.tsx`、`remotion/src/QimenTopV2.tsx`、`project/suyen2027conference/pipeline/qimen_reel.sh`
- 旧版（12-09 的 ChatGPT 横幅做法，已不用）：`remotion/src/QimenTopBanner.tsx`
