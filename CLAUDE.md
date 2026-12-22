# video-editor · Master Suyen 影片工厂

这个 repo 是 Reagan 的影片生产线：用 **Remotion（React 做视频）+ ffmpeg + macOS Vision 抠像**把林舒苑的原片剪成广告片和内容片。

**开工前先读该项目的手册，不要凭这份文件开始动手：**

| 要做什么 | 先读 |
|---|---|
| 横版 16:9 广告（C0001–C0048） | `project/suyen2027conference/HANDOFF.md`（301 行，全部是 Reagan 批注过的，是唯一的规则来源） |
| 竖版内容片 / reels（C0049–C0060，玫红模板） | `project/suyen2027conference/skills/suyen-content-rose/SKILL.md` |
| 1:1 上下 banner 版 | `project/suyen2027conference/docs/1比1-上下banner.md` |
| 奇门充电 每日 Reels（影片＋封面＋上下 banner → 文案 → aigoal 排程） | skill `qimen-chongdian`（`project/suyen2027conference/skills/qimen-chongdian/`） |
| 学员见证 testimonial（1:1 影片 60 秒内＋Email/IG/FB/WhatsApp 文案＋aigoal 排程） | skill `suyen-testimonial`（`project/suyen2027conference/skills/suyen-testimonial/`） |
| 剧情广告（戏剧开头 → 老师 → CTA、上下 banner、FB 文案） | `project/suyen2027conference/skills/suyen-drama-ad/SKILL.md` |
| 落地页 / lead magnet / webinar 报名页 | `project/suyen2027conference/skills/suyen-landing/SKILL.md` |
| WhatsApp 预热 / 提醒讯息 | `project/suyen2027conference/skills/suyen-whatsapp/SKILL.md` |
| 奇门解盘 1对1 上下格访谈片（4 个版本） | skill `qimen-jiepan-1on1`（`project/suyen2027conference/skills/qimen-jiepan-1on1/`） |
| 竖版片尾 CTA（留言「正能量」，不带 BGM） | skill `suyen-cta`（`project/suyen2027conference/skills/suyen-cta/`） |
| 通用的 skill：钩子、剧本、lead magnet、落地页、WhatsApp、找爆款、画布、剪辑、排程、看数据、AI IP 剧组 | `skills/<名字>/SKILL.md`（27 个，会自动载入） |
| 这支片缺什么档案 | `python3 tools/missing.py <project> <片种>`（清单在 `project/<name>/素材清单.md`） |
| **爆款的核心逻辑**：拆一条片、定结构、写剧情、写到有画面、赛马（含 webinar、长片） | skill `selling-video-craft`，做任何新片先读 |
| 要写给模型的指令（口播、分镜、AI 生成画面） | skill `ai-prompt-formula`（六要素公式、七大专家、Seedance 提示词） |
| Suyen 的素材 / 原片 / 品牌档在哪个 Drive | `project/suyen2027conference/DRIVE.md`（链接总表，新链接也贴这里） |
| 哪一支原片是什么（C0001…） | `project/suyen2027conference/原片目录.md`（写法 `[题目] (C0001)`） |
| 这一支内容片用什么 style | `project/suyen2027conference/pipeline/内容片-style.md`（开工前先定，版式库插件 `reagansaw/jingjian`） |
| 这个 project 该用哪组导演／专家、素材在哪个 Drive | `project/<name>/EXPERTS.md`（索引 `project/INDEX.md`） |
| 开新 project / 新客户 / 没有 EXPERTS.md | 先问清楚卖什么、卖给谁、看完要他做什么、素材在哪里，写进 `project/<名字>/EXPERTS.md` 再动手 |

有冲突时：**Reagan 在对话里的最新指示 > HANDOFF.md > 这份文件**。

## 目录

```
skills/<名字>/          通用 skill：任何 project 都能用
project/<名字>/         一个客户／系列一个资料夹：EXPERTS.md、素材清单.md、文案、手册
  skills/               只有这个 project 用的 skill（舒苑 8 个）
.claude/skills/         捷径，指去上面两个地方，Claude 靠它自动载入。不要在这里放真的档案
.agents/skills          指去 .claude/skills，给 Codex 用；AGENTS.md 指去这份 CLAUDE.md，只改这一份
remotion/  tools/  studio/  bgm/    做片的程式：合成、抠像追踪、建画布、音效索引
```

- 新的通用 skill 放 `skills/`；只给一个 project 用的放 `project/<名字>/skills/`。放好后在 repo 根目录补捷径：`ln -s ../../skills/<名字> .claude/skills/<名字>`（project 的是 `../../project/<名字>/skills/<skill>`）。
- 同一个 skill 只留一份，不要复制到两个地方。

## GitHub 只放文字

- **只进 GitHub 的**：skill、文案、剧本、分镜、JSON、程式。
- **不进 GitHub 的**：照片、影片、声音、字体、PDF、做好的成片、画布的产出。`.gitignore` 已经挡掉，不要用 `git add -f` 硬加。
- **开工前先查缺什么**：`python3 tools/missing.py <project> <片种>`。把「缺」和「要给」的一次列给用户，讲明每样是什么；没有的不要自己编，也不要拿别的档顶替。用户给了才放进清单写的位置，开始做。
- 用户给的档和做出来的东西（图、片、PDF、从 studio 下载的结果），放 `~/Downloads/<project>/<这一支的名字>/`，**不存进 repo**。skill 里写「当前文件夹」「输出文件夹」「结果/」的，都用这个位置。完成版交去哪里，照该 project 的手册。
- Remotion 出的片和检查图写 `out/…` 就好：`remotion/out` 是捷径，真的位置是 `~/Downloads/marketing-mastermind-出片/`，第一次出片会自动建。
- 新的片种用到固定的档案，就在 `project/<名字>/素材清单.md` 加一行。

## 常用指令

都在 `remotion/` 里跑。这是 8GB Mac，重指令一律 `nice -n 19`，ffmpeg 加 `-threads 2`，一次只跑一样。

```bash
npm run dev                                                   # Remotion Studio（预览）
nice -n 19 node scripts/stills.mjs '[["SuyenEp2","sb_00.30",0.3]]'   # 抽检查图 → out/stills/（在 Downloads）
CONCURRENCY=2 nice -n 19 node scripts/render.mjs SuyenEp2 out/ep2-raw.mp4   # 渲整支；FRAMES=起-止 只渲一段
```

母带、手机版、交片前的检查（响度 / 冷场 / 黑帧）照 `HANDOFF.md` 4.5 节。

第一次装：`cd remotion && npm install`；`cd tools && swiftc -O subjectmatte.swift -o subjectmatte && swiftc -O facetrack.swift -o facetrack`；字体和原片资料夹（`SUYEN_RAW`）见 `HANDOFF.md` 第 3 节。

## 几条红线（细节都在 HANDOFF.md 第 2、6 节）

- **字绝对不盖脸**：大字放人后层（`behind`），加护脸层 `FaceGuard`，`front` 只放离脸远的东西。每次出图逐格检查。
- **先给分镜检查图，Reagan 点头才渲染。**
- **studio.aigoal.ai 只建画布，绝不按 Run**（Run 花 Reagan 的点数，他自己按）。
- 名字一律「**林舒苑**」（whisper 会听成林苏妍／薛老师），头衔「奇门遁甲战略导师」。
- 横版只用 C0001–C0048，竖版内容片才用 C0049–C0060。
- 不要卡通动效、不要阴影光晕代替立体厚度、不要压暗横版背景、不要用 jy21 旧音效。
- 删档前看清楚，**只删自己产生的**；只杀自己开的 PID，不要按名字 pkill。

## 钥匙

`studio/studio_api.py` 的钥匙从环境变量 `AIGOAL_STUDIO_KEY` 或 repo 根目录 `.env` 读。**绝不印出来、不写进代码。**
