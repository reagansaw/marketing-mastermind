---
name: suyen-content-rose
description: Master Suyen（林舒苑）竖版内容片模板「玫红 style 2」——C0049–C0060 竖拍访问剪成 1 分钟内的 9:16 内容片（钩子 3 秒 + 好奇目录 + 每 5–8 秒换效果 + 片尾人后层「正能量」留言 CTA）。做 Suyen 内容片 / 竖版 / reels / 玫红模板 / 内容① 内容② 那种片时用。
---

# Suyen 竖版内容片 · 玫红模板（style 2）

> Reagan 2026-11-01：「玫瑰红的那个要作为 skills」。这一份是第一台电脑 10-31 跟 Reagan 改到定稿（内容① v6、内容② v2）的全部做法。
> **每一条都是 Reagan 亲口要求或亲口否定过的。** 冲突时：Reagan 在对话里的最新指示 > 这份 > `HANDOFF.md`（横版广告手册）。

## 0. 这个模板是什么

| | |
|---|---|
| 尺寸 | 1080×1920，30fps，竖版 |
| 素材 | **C0049–C0060**（竖拍访问，存档是横的，要 `transpose=1` 转正）。广告（横版 13 集）不能用这批，内容片才用 |
| 长度 | 每支 **< 60 秒**（正文就是整支长度） |
| 速度 | 段内停顿删掉 + 整支 **1.15 倍**（音调不变） |
| 段尾 | **一定让她讲完最后一个字**：段尾要过了最后一个字的尾音（看 `content/transcripts` 的字时间，字尾 +0.06s）。Reagan 11-02：内容② 0:44「爬不起来」的「来」被吃掉。改过的剪段 `render_eps.sh` 会自动重剪 |
| 写法 | 2026 关键字写「**快，狠，爆**」（爆，不是暴） |
| 颜色 | 她简介海报：玫红 `#D2405A`、深玫红 `#A82745`、米黄 `#F3E6C4`、藏青 `#1F2B45`、蝴蝶渐层（橙→玫红→紫）、青海波底纹 |
| 字体 | 兰亭黑特粗 Lantinghei SC Heavy（`LTH`），全部字都用它 |
| 代码 | `remotion/src/SuyenContent.tsx`（模板 + 两支定稿）；剪片 `content/` |
| 定稿样片 | `SuyenC55`（内容① 防骗 4 符号，55.4s）、`SuyenC57`（内容② 年度关键字，57.5s）。检查图不进 repo，要看就请用户给 |

同一个档里还有 **style 1 东方暗金**（`SuyenC57S1`，墨黑 + 金 + 朱砂、背景压暗、金罗盘、金尘）。Reagan 要的模板是 **style 2 玫红**；他点名才用 style 1。切换方式：合成最上面 `applyTheme(1|2)`。

---

## 1. 每支片的骨架（照内容①②抄）

```
0–3s   钩子：冷开场先放「结论那句」+ 镜头冲进 + 3D 大字在人后 + 开场音效（水滴 + 咚）
       → 第 0 秒就要看到人，不准黑屏
3s 起  好奇条：顶部 TopBanner（米黄斜角标题条，像她海报）+ 右上 IndexPanel「目录」锁住答案，讲到才一格一格解锁
之后   每 5–8 秒换一个吸睛效果（见第 3 节元件），讲到才出现
中间   一个 B-roll（全片只一个），她缩成右上小卡继续讲
最后   讲完最后一句直接收，不加片尾卡；最后 3.2 秒左下角人后层浮出「在留言打上 ↓ 正能量」玫红气泡（`CtaBehind`），整支长度不变
```

内容②只出玫红版（style 2 · `SuyenC57`，Reagan 11-02 定；金色 style 1 不用）。内容②（访问片）特别规则：**从男访问员的问题开始**（他不在镜头里，用 `QuestionCard`「学生问 ❓」把问题一个字一个字打出来），接着才是她的回答。

---

## 2. 铁律（违反就会被打回来）

### 节奏
1. **她讲话慢、字跟字中间会拖** → 一律用 `content/cutlib.py`：段内静音（−30dB、≥0.16s）删到两边各留 0.06s，再整支 1.15×。不要手动 1.1× 了事。
2. 剪点落在字和字的空隙（先用 whisper 逐字时间对过）。
3. 交片前：没有 > 0.4s 冷场（`silencedetect -40dB 0.4`）、没有黑帧（YAVG<20）。

### 人和脸
4. **字绝对不盖脸**。三层：`behind`（大字放这里，人叠在上面）→ `Plate person`（抠像 webm）→ `Plate face`（facetrack 护脸）→ 前景只放离脸远的东西（胸口以下、画面边缘）。
5. **2027 / 大字放在人头后面**（`behind` 层）。
6. **不要圆框，不要任何「瞄准框 / 角括号 / Target」**——Reagan：像 Target，对 Master 不敬。要强调她的时候用 `HandCircle`（名字是旧的，现在是**聚光灯**：周围变黑白压暗 + 一道光扫过 + 标签卡放在她头旁边，不盖脸）。
7. B-roll 时她的小卡：**右上角**（`Cutaway pipTopAt`），等右上的目录收掉才弹出来，不要右下。

### 字幕
8. 字幕：**白色兰亭黑特粗 76px、柔和阴影、没有描边**（Reagan：border line font 不专业）。位置**中下 y≈1100**。
9. **图卡放在字幕上面**；画面有图卡时字幕往下挪：一般图卡 → 1250；B-roll / 狼羊对比这种占满下半的 → 1420–1430。用 `Subs yAt={(t)=>…}` 按时间段写。
10. 照她讲的原话打，名字永远是「林舒苑」（不是林苏妍）。

### 目录 / 好奇
11. 右上 `IndexPanel` 锁住答案、讲到才解锁。**全部揭晓后约 1 秒就收掉**（内容②：2027 真假混亮相 +1.0s），标题条同时换成答案（「真 · 假 · 混」），小卡接着弹到右上。

### B-roll
12. **一支片只用 1 个 B-roll**。竖版现成：`public/suyenbr/horse_goat_v.mp4`（火马火羊）；内容①用的是图 `public/suyenc/sheep_trio.png`（Downloads「Wolf in Sheep's Clothing Trio」，去字、只留羊）。
13. 新 B-roll 在 studio.aigoal.ai 建画布，**绝不按 Run**（花 Reagan 点数，他自己按）。

### 片尾
14. **不接整屏粉红 CTA 卡**（`CTA_ON = false`）。最后 **3.2 秒**，左下角人后层自动浮出「在留言打上 ↓」+ 玫红气泡「正能量」（`CtaBehind`，在 `suyenc/kit.tsx`，每一集自动有）。没有旁白，不加长度。
15. 气泡只放左边（x 50 / y 1270），她的腿挡在前面，字不碰脸。那几秒有图卡挡到，就给 `EpShell` 传 `cta={{ y }}`。

### 声音
16. 音效只用剪映 2-2 包 `public/sfx22/`（音量表 `VOL`）。开场：`一滴水滴声` + `开场音效咚`。大字：咚 / 综艺咚；切 B-roll：回忆-刷一下；打勾：正确；警告：猛然一惊 / 咚咚重音心头震；故障字：故障音效；卡片：纸张抖动声。
17. BGM `audio/bgm-zhushen-loop.mp3`，内容片音量 0.15–0.22。

### 流程
18. **先出分镜检查图给 Reagan 看，点头才渲染。**
19. **只交高画质那一支**（第 4c 节），放进 iCloud `Master Suyen/Content 成品/`，档名 `内容N.mp4`。首页海报 + 下 banner + 片尾气泡齐了才算完成。粗剪、分镜图、备选版留在 `~/Downloads`。
20. **下 banner 用 `banner_bottom_2027.png`**：贴到 1080 宽约 361 高，盖住 y1559 以下，所以贴底的东西收在 **y ≤ 1540**。
21. **去背景噪音**：剪片那一道已经自动做（`cutlib.py`：`highpass=80` + `afftdn=nf=-28:tn=1` → 再 loudnorm）。现场冷气声、人声嗡嗡、户外风声都收掉。录音本来就很干净、或降噪听起来闷掉时，用 `DENOISE=0` 关掉重剪。
22. **镜头要呼吸：推近／拉回交替**（Reagan 11-16：「有时候 zoom in 有时候 zoom out，重点的地方要推近」）。
    用 `autoZooms(ep.dur, keys)` 产生 `cam.zooms`：每个重点（大字、印章、金句那几拍）开一个约 5 秒的推近窗（1.12–1.15 倍，进出各 0.5 秒过渡），靠太近的自动并成一段、最长 11 秒，窗跟窗之间留 ≥3.5 秒回到原尺寸。
    `keys` 一般就把 `cam.hits` 里那几个重点时间丢进去。**不要整支一直紧**——拉回来才看得出推近。
23. **字幕一行放不下就自己拆成两句**，不要让它自动换行（换行会把第二行推到 banner 上）。图卡／标签也不要跟字幕叠在同一个 y。

---

## 3. 元件表（都在 `SuyenContent.tsx`）

| 元件 | 用途 / 放哪层 |
|---|---|
| `Plate layer=bg/person/face` | 原片底、抠像人、护脸；`cam`（hits 冲击 + pushes 推镜）、`shakes`、`gray`（黑白段） |
| `Hero` | 3D 斜立体大字，`behind` 层；`anim` 缩小II（默认）/ 呐喊声波（脸附近）/ 放大 |
| `TopBanner` | 顶部米黄斜角标题条（kicker + title） |
| `IndexPanel` | 右上目录，`slots` 讲到才解锁；`pulse` 解锁前闪 |
| `MysteryTiles` | 开场 4 张问号牌 |
| `NameTag` | 名牌「林舒苑 · 奇门遁甲战略导师」 |
| `Glitch` | 故障字（假、叛逆乱） |
| `Chip` | 斜贴标签（好的羊 / 退 3 步 / ✓ 安全） |
| `Cutaway` | 全片唯一的 B-roll：`src`（suyenbr 影片）或 `image`；`pipTopAt` = 小卡右上弹出时间 |
| `HandCircle` | **聚光灯**强调（不是圈！）+ 头旁标签 |
| `Checklist` | 打勾清单 + 盖章 |
| `CircleStage` | 她缩到中间小舞台，两边出对比大字（狼？羊？/ 跟天动、跟磁场动） |
| `PhoneQimen` | 手机奇门盘画面，点一下宫位亮 |
| `Seal` | 朱砂印章字 |
| `Flash` | 闪白 / 闪红 |
| `FlipPair` | 两字翻转（慢 ↔ 快） |
| `BlindBox` | 盲盒弹开 |
| `SpeedLines` | 速度线（什么都快） |
| `LuopanRing` | 金线罗盘环（讲「大局」时锁定） |
| `Road` | 慢慢走到目的地的路 |
| `QuestionCard` | 问题卡：标签「学生问 ❓」，字一个一个打出来 + 光标（Reagan 11-02：不写「访问员」） |
| `Bug` | 正片时右上小 logo |
| `Subs` | 字幕（见铁律 8–9） |
| `CtaBehind` | 片尾人后层「正能量」气泡（每一集自动有，见铁律 14） |
| `GoldDust` / `STYLE1` | 只有 style 1 用 |

时间写法：
- 内容①（`SuyenC55`）直接写成片秒数。
- 内容②（`C57`）写 **原片秒数 `R(原片秒)`**，`mkR(subs)` 自动换成删停顿 + 1.15× 后的成片秒数。**新片一律用 `R()` 写**，以后再改剪辑不用重算时间。

---

## 4. 做一支新内容片（步骤）

前置：`HANDOFF.md` 第 3 节（npm install、导出兰亭黑字体、编 `tools/subjectmatte` 和 `tools/facetrack`、whisper）。

```bash
# 0a) 版式库插件（一台电脑装一次就好）：没有 video-craft 就装
claude plugin marketplace list                      # 看有没有 video-craft（reagansaw/jingjian）
claude plugin marketplace add reagansaw/jingjian    # 没有才跑
claude plugin install video-craft@video-craft
# 0b) 去 pipeline/内容片-style.md 给这一支加一行、定 style（预设玫红 style 2；要换风格就从版式库挑一张写进去）
# 0c) 原片（每支 1–3GB，先 df -h ~ 要 ≥5GB）
bash content/dl_raw.sh C0053

# 1) 逐字转写要用的那一段（initial prompt 写这段会出现的关键词）
ffmpeg -ss <起> -t <长> -i raw/C0053.MP4 -vn -ac 1 -ar 16000 content/transcripts/C0053_x.wav
uvx --offline --from mlx-whisper mlx_whisper content/transcripts/C0053_x.wav --model mlx-community/whisper-large-v3-turbo \
  --output-format json --output-dir content/transcripts --word-timestamps True --condition-on-previous-text False \
  --initial-prompt "以下是简体中文的句子。林舒苑，奇门遁甲，2027年，真假混，……"
# 时间要加回 <起>

# 2) 写 content/prep_c53.py（照 prep_c57b.py：PIECES = [(原片起, 原片止, '内容'), …]，钩子那句放第一段）
cd content && python3 prep_c53.py          # → remotion/public/suyenc/c53.mp4 + content/c53_pieces.json
python3 export_subs.py c53                 # → remotion/src/suyenc-c53-subs.json
#    成片再转写一次：不能少字、不能带到前一句尾音；整支要 < 60 秒

# 3) 抠像 + 脸轨迹（后两个数 = 第一帧脸中心大概位置）
cd .. && bash content/matte.sh c53 600 620  # → public/suyenc/pf/c53.webm + src/suyenc-face-c53.json

# 4) SuyenContent.tsx：import face/subs JSON → EPS 加 c53（dur 用 subs JSON 的 dur）
#    → 照 C57 写一个新合成（applyTheme(2)、R = mkR(subs)、behind / 前景 / Subs yAt / Sfx / BGM）
#    → Root.tsx 注册 SuyenC53（1080×1920、suyenCFrames('c53')）

# 5) 分镜检查图（每 2.5 秒一格 + 每个效果入场 +0.15s/+0.6s）→ 自己先逐格查（字盖脸？小卡位置？字幕被图卡挡？）→ 给 Reagan，等他点头
cd remotion && nice -n 19 node scripts/stills.mjs '[["SuyenC53","c53-00.3",0.3],["SuyenC53","c53-02.5",2.5]]'

# 6) 渲染（高画质旋钮见 4c）
CRF=12 CONCURRENCY=2 nice -n 19 node scripts/render.mjs SuyenC53 out/c53-raw.mp4
# 7) 一次压完：第 1 帧海报 + 下 banner + 响度，全部在同一道（**不要分三次压**，见 4c）
# QA：ebur128 响度 −15～−16 LUFS、峰值 ≤ −1；silencedetect −40dB 0.4s = 0；YAVG<20 黑帧 = 0
```

8GB Mac：重活一次一个、`nice -n 19`、ffmpeg `-threads 2`、渲染 `CONCURRENCY=2`；只删自己产生的档、只杀自己的 PID。

## 4c. 高画质出片（2026-11-15 定；Reagan 嫌糊之后改的）

**糊不是原片的问题，是压了太多代。** 之前一支片被压 4 次（剪片 → 接片 → 贴 banner → 接 CTA → 手机版），最后交出去只有 3.3 Mbps。现在两条规矩：

**① 每一道都调高（旋钮已经做成环境变数，预设不变）**

| 环节 | 预设 | 高画质 | 怎么给 |
|---|---|---|---|
| 剪片中间档 | crf 15 | **10** | `CUT_CRF=10` |
| 接起来 + 1.15 倍 | crf 16 | **12** | `OUT_CRF=12` |
| 抠像人像层 webm | 6M | **12M** | `MATTE_BV=12M` |
| Remotion 渲染 | crf 16 | **12** | `CRF=12` |
| B-roll 小片 | 随手 crf 18 | **12** | 自己下 `-crf 12 -preset slow` |

```bash
CUT_CRF=10 OUT_CRF=12 python3 prep_<id>.py        # 剪
MATTE_BV=12M bash content/matte.sh <id> <fx> <fy>  # 抠像
CRF=12 CONCURRENCY=2 node scripts/render.mjs <合成> out/<id>-hq-raw.mp4
```

**② 最后一定一次压完**（海报 + banner + 响度同一道，crf 16 / preset slow）：

```bash
ffmpeg -y -threads 2 -i out/<id>-hq-raw.mp4 -loop 1 -i <海报 1080x1920.png> -loop 1 -i remotion/public/suyenc/banner_bottom_2027.png \
 -filter_complex "[2]scale=1080:-2[bn];[0:v]fps=30,setsar=1[v0a];[v0a][bn]overlay=0:H-h:shortest=1[v0b];\
 [v0b][1]overlay=0:0:enable='lt(n,1)':shortest=1,format=yuv420p[v];\
 [0:a]loudnorm=I=-15:TP=-2:LRA=11,aresample=48000,aformat=channel_layouts=stereo[a]" -map "[v]" -map "[a]" \
 -c:v libx264 -crf 16 -preset slow -maxrate 20M -bufsize 40M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart <成片.mp4>
```

出来的成片约 **11–16 Mbps / 80–120MB / 60 秒**。交到 iCloud 的就是这一支（见铁律 19），**不要再压 crf 25 的手机版送上去**；真的要小档（手机流量传）才另外出一支，档名加 `-手机`。

- 海报：有 1080×1920 的直接用；只有 3:4 的，整张放中间、上下各补 240 用「边缘顺着拉」（**不要镜像、不要模糊**，Reagan 11-15 两个都否掉了）。
- 原片是 iPhone HDR（BT.2020 / HLG）的话 `cutlib.py` 会自动转 bt709，不转的话抠像的 alpha Remotion 不认（人后层的字会整个不见）。

---

## 4b. 用团队自己素材库的新片（不是 C0049–C0060）

> 11-12 加（给 Suyen 团队内部培训用）。原片从团队的 Google Drive 素材库下载，**不用** `dl_raw.sh`。

1. **原片放进 `raw/`**（或 `export SUYEN_RAW=<资料夹>`），**档名不要改**，用相机 / 手机原本的编号当 `<编号>`（例如 `C0061.MP4`、`IMG_4521.MOV`；MP4 / mov / m4v / mkv 都可以）。
2. **转不转正**：`cutlib.build(..., rot=)` 不写就自动——档名像 `C0061`（Sony 相机竖拍、存成横的）→ 转正；其他（手机竖拍）→ 不转。看错了就 `CUT_ROT=1` 或 `CUT_ROT=0` 再剪一次。画面一律填满 1080×1920，不是 9:16 的从中间裁。帧率自动读。
3. **新的一集 id**：小写、跟原片编号有关，例如 `t61a`（团队第 61 支的第 1 集）。照第 4 节步骤 1–6 做：逐字转写 → 写 `content/prep_t61a.py`（`build('C0061', PIECES, 't61a')`）→ `export_subs.py t61a` → `matte.sh t61a <脸x> <脸y>` → 合成 → **分镜检查图给负责人看，点头才渲染**。
4. 合成照 `remotion/src/suyenc/<最像的一集>.tsx` 抄一份改（共用外壳在 `suyenc/kit.tsx`），记得在 `Root.tsx` 注册。
5. **片尾**（Reagan 11-14）：讲完最后一句就结束，最后 3.2 秒人后层「正能量」气泡自动出（铁律 14）。
6. 想换别的剪辑风格：从 **video-craft**（`reagansaw/jingjian`，版式库 100 张 + 字幕样式 657 款）挑一张卡，**挑完写进 `pipeline/内容片-style.md` 那一支的格子**，跟 Claude 讲「把版式库的 X 照做进这一集」。玫红模板的铁律（字不盖脸、1 个 B-roll、片尾人后层正能量、< 60 秒）照样要守。**（这一招还没实际做过一支，做完把结果写回这里）**

---

## 5. 照哪一支抄

| 你要做的 | 看哪一支 |
|---|---|
| 清单型（几个符号、几个方法，讲到才解锁） | 内容①：`SuyenC55`，剪段 `content/prep_c55b.py` |
| 问答型（先打出学生的问题，再回答） | 内容②：`SuyenC57`，剪段 `content/prep_c57b.py` |
| 其他 13 集 | 剪段 `content/episodes.py`，合成 `remotion/src/suyenc/<id>.tsx`，一集一集出：`bash content/render_eps.sh <id>` |

每一集是什么、做到哪里，记在 `pipeline/内容片-style.md`，不记在这里。
