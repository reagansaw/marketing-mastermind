---
name: qimen-chongdian
description: 林舒苑「奇门充电」每日 Reels 一条龙：原片 → 封面（第 1 帧）＋上 banner（换第N天标题）＋下 banner → 1080×1920 成品 → 存 iCloud → 写 Email＋IG/FB＋WhatsApp community 文案 → 用 aigoal 排程 FB＋IG Reels、email、WhatsApp community（附封面照片）。做「奇门充电」「第N天」「DayN_xxxx_Master Suyenlim」、跨年充电、每日充电影片时用。
---

# 奇门充电 · 每日 Reels（影片 → 文案 → 排程）

Reagan 2026-12-09～12 一集一集定下来的标准，第 1–7 天都照这个做过。**第 8 天起每一集照这份走，不要改设计。**

一集＝一个 set：**做影片 → 写文案 → 排程**。每一段做完都先给 Reagan 看，他点头才进下一段：

| 关卡 | 给他看什么 | 他说「可以」之后 |
|---|---|---|
| ① 试版 | 封面＋版面拼图 `v2/try-dayN.jpg` | 渲染、检查、存 iCloud |
| ② 文案 | Email（标题＋内文）＋IG/FB 文案＋WhatsApp community 文案（附封面照片），**全文贴在回覆里**，不要只给档名 | 排程 |
| ③ 排程 | 草稿内容、时间、收件人数 | 真的排程（会公开发布、会寄信，收不回来） |

---

## 一、影片

### 1. 认片、定标题
- 原片通常是 Reagan 丢在 `~/Downloads/DayN_DDMMYY_Master Suyenlim.mov`（4K 横版），旧的在 iCloud `Master Suyen/奇门充电/`。**档名不等于第几天**，以片头标题为准。
- 抽片头几帧看：`ffmpeg -ss 0.3 / 1 / 3 / 20 …`。片头横版封面写着 **第N天＋标题＋英文一句**，左上角也有「第N天：xxx」。
  - 标题、英文**照片头封面抄**，不要自己改；两处不一样就问。
  - 原片如果已经是做好的竖版（上下 banner 烧进去了），先确认它是不是真的那一天的片。

### 2. 加两个 composition（`remotion/src/Root.tsx`，照 Day7 抄）
- `IgThumbDay<N>`（`IgThumb`，1080×1920）：`day`「第N天」，`line1`（带逗号）／`line2` 标题拆两行，`en` 英文拆两行（`\n`）。
- `QimenTopV2Day<N>`（`QimenTopV2`，1736×576）：`title`「第N天，xxx，xxx。」
- 字级自动：每行 ≤3 字 196、4 字 150、5 字 124、6 字以上 104（`IgThumb.tsx` 的 `headSize`）。出图后**一定看字有没有碰到老师的头发／脸**，碰到就再缩。

### 3. 出图（在 `remotion/`，两个 PUBLIC_DIR 不同，分开跑）
```bash
STILLS_DIR=~/Downloads/奇门充电-IG/thumb PUBLIC_DIR=~/Downloads/奇门充电-IG/thumb nice -n 19 node scripts/stills.mjs '[["IgThumbDayN","thumb-dayN",0]]'
STILLS_DIR=~/Downloads/奇门充电-IG/v2 PUBLIC_DIR=~/Downloads/奇门充电-IG/v2 nice -n 19 node scripts/stills.mjs '[["QimenTopV2DayN","top-dayN",0]]'
```

### 4. 试版图（关卡 ①）
```bash
cd ~/Downloads/奇门充电-IG && nice -n 19 ffmpeg -v error -y -ss 20 -i "<原片>" -i v2/top-dayN.jpg -i v2/bottom.png -i thumb/thumb-dayN.jpg -filter_complex "color=c=0x24164f:s=1080x1920[bg];[1:v]scale=1080:358:flags=lanczos[t];[0:v]scale=1080:608:flags=lanczos,crop=1080:604,setsar=1[v];[2:v]scale=1080:358:flags=lanczos[b];[bg][t]overlay=0:300[a];[a][v]overlay=0:658[c];[c][b]overlay=0:1262[lay];[3:v]scale=1080:1920[th];[th][lay]hstack,scale=1080:-1" -frames:v 1 -threads 2 v2/try-dayN.jpg
```
用 SendUserFile 发给他，说明标题、英文从哪里抄的。

### 5. 渲染 → 检查 → 交片
```bash
SRC_CROP="scale=1080:608,crop=1080:604" project/suyen2027conference/pipeline/qimen_reel.sh "<原片完整路径>" thumb/thumb-dayN.jpg v2/top-dayN.jpg DayN-第N天-Reels.mp4
```
- 16:9 原片（4K 或 1080p）都加上面那个 `SRC_CROP`（等比缩再裁 4px，不压扁）。原片是做好的竖版就改 `SRC_CROP=crop=1080:604:0:658`。
- 4 分钟片约 5 分钟渲完，用 `run_in_background`。8GB Mac，一次只跑一支。
- 检查：抽第 0、1、中间、结尾帧拼成一排看（第 0 帧＝封面，之后上 banner＋影片＋下 banner）。
- 交片：复制到 iCloud **`Master Suyen/奇门充电/DayN-第N天-Reels.mp4`**（`cp -c`）。

### 版面（不要改）
| 段落 | 内容 |
|---|---|
| 第 1 帧 | 该集封面 |
| 之后整支 | 上 banner 1080×358 @y300 ＋ 原片 1080×604 @y658 ＋ 下 banner 1080×358 @y1262，底色 `#24164f`；声音延后 1 帧 |

- **下 banner 永远不变**：`v2/bottom.png`（2027 战略大会）。
- **上 banner**：只换中间那行「第N天，xxx，xxx。」（思源宋体 Heavy 白字＋淡阴影，`QimenTopV2.tsx` 叠在 `v2/qimen-top-plate.png` 上）；奇门充电胶囊、「不再靠感觉做决定」不动。第一天用原图 `v2/top-day1.png`。
- **封面**（定稿 v6）：极简深色夜空、老师身后**一个**罗盘圆环、右上角 SUYEN logo（透明底）、左上「奇门充电／从丙午到丁未｜随机发布｜7 Dec 2026 – 31 Jan 2027」、「第N天」logo 色渐层胶囊、标题纯白大字左对齐、英文一句、左下「关注我 YouTube Facebook Telegram」。字体全部思源黑体 Heavy。人像 `thumb/person-cut.png`（影片 1920 宽封面帧抠的，不要用糊的那张）。**不要**星空光晕、霓虹、文字阴影这种很 AI 的东西。

### 素材位置（工作夹 `~/Downloads/奇门充电-IG/`，大档不进 repo）
- `thumb/`：person-cut.png、suyen-logo-clean.png、SourceHanSansSC-Heavy.otf、thumb-dayN.jpg
- `v2/`：top-day1.png、qimen-top-plate.png、bottom.png、SourceHanSerifSC-Heavy.otf、top-dayN.jpg、try-dayN.jpg
- 程式：`remotion/src/IgThumb.tsx`、`remotion/src/QimenTopV2.tsx`、`project/suyen2027conference/pipeline/qimen_reel.sh`

---

## 二、文案（Email ＋ IG/FB ＋ WhatsApp community）

### 先听她讲什么
用 skill `whisper` 转逐字稿（音源用成品 `DayN-第N天-Reels.mp4` 也可以，原片可能已经被移走）。抓：主题、痛点句、方向（背向／面向）、观想画面、借助的八神／九星／八门、要跟着念的那句、留言 CTA（「正能量满满」「好运到」…）。
- 「林舒苑」永远这样写。听不清的奇门名词（例：天星星→天辅星？）不确定就**不写进文案**，并跟 Reagan 说。
- 只用她在影片里讲的内容，不加日期、名额、价格这类承诺。

### 写法（Reagan 2026-12-12 定）
- **开头先打痛点、留钩子**，让人想往下看（「你是不是也这样：…」）。
- 下面这几段**照影片原话保留**：「奇门充电第N天：标题」、🧭 方向、观想、借助（八神／九星／八门）。
- **不要长破折号「——」**，用逗号、冒号代替。
- Email：
  - 标题：`{name} 你是不是……，其实是因为……`
  - 开头 `亲爱的{name}，`
  - 链接一律写 `{link}`（排程后 aigoal 会换成那支 IG Reel 的网址）：`👉 现在就开始今天的奇门充电：{link}`
  - 结尾留言 CTA，**不署名**（不要「林舒苑／奇门遁甲战略导师」）。
- IG/FB（同一份 caption）：痛点钩子 → 第N天标题 → 🧭方向／观想／✨借助三行 → 一句收尾 → 留言 CTA → hashtag **只用** `#奇门充电 #林舒苑 #奇门遁甲 #好运到`。
- FB 标题：`奇门充电 Day N｜标题`。
- WhatsApp community（Reagan 2026-12-12 定，第六天为范本）：发到「2027 Master Suyen 奇门战略大会」community，**照片＝该集封面** `thumb/thumb-dayN.jpg`。骨架：
  ```
  你是不是也这样：
  （2–4 行痛点）

  （2–3 行：痛点再推一步）

  不是你不够努力，
  （是…，2 行）

  奇门充电第N天：
  标题。

  🧭 背向X方，面向Y方
  跟着林舒苑老师，
  3 分钟，（一句收）。

  👇 点这里，现在就开始
  {link}

  明天第N+1天，
  （明天的钩子；还不知道主题就写「我们继续一起充电。」）
  ```
  - 一句一行（约 18 字内），表情只用 🧭 👇 两个，只叫他做一件事（点链接），不署名、不要「——」。`{link}` 排程后换成当天 IG Reel 网址。
- 范本：`project/suyen2027conference/docs/奇门充电-文案-第6-7天.md`（第六天 email 是 Reagan 亲手改的版本，以它为准；WhatsApp 两天都在最后）。每一集写进同一类档案（`奇门充电-文案-第N天.md`）。

---

## 三、排程（aigoal）

### 连线
- Reagan 在 aigoal 按 refresh 会贴一段 `BASE / TOKEN / TENANT`（约 60 分钟失效）。**存进 scratchpad 的 `ag.env`（chmod 600），绝不印出来、不写进 repo**；用完就删。失效了就请他再给。
- 每个请求要两个 header：`Authorization: Bearer $TOKEN`、`x-impersonate-tenant: $TENANT`。
- 用 `.claude/skills/qimen-chongdian/scripts/aigoal.py`，前面加 `AG_ENV=<ag.env 路径>`。

### 时间、对象
- 发布时间：Reagan 指定的日期 **早上 9:00 马来西亚时间**（= 当天 `01:00:00.000Z`）。第 6 天 12/13、第 7 天 12/14，之后通常一天一集，问清楚再排。
- FB 专页「Master Suyen Lim - 奇门战略大会」`page_id 1313035621900548`＋IG `2027suyenlimconference`，type `reel`，**不发 story**。
- Email 寄全部名单（tags 空），寄件人 Master Suyenlim <no-reply@suyenlim.com>，跟在 IG Reel 后面寄（`after_row_id`）。
- WhatsApp community：group `120363433044249977@g.us`（2027 Master Suyen 奇门战略大会），附封面照片，也跟在 IG Reel 后面发（`after_row_id`）。

### 步骤
1. `AG_ENV=<scratchpad>/ag.env python3 -I .claude/skills/qimen-chongdian/scripts/aigoal.py upload <成品mp4> <封面jpg>` → 拿到 video / cover 的网址。
2. `AG_ENV=<scratchpad>/ag.env python3 -I .claude/skills/qimen-chongdian/scripts/aigoal.py draft <spec.json>`：存成 aigoal 草稿（不公开），用 `email/preview` 产生 email 预览 html 发给他看（关卡 ③）。
3. 他说「可以，排程」→ `AG_ENV=<scratchpad>/ag.env python3 -I .claude/skills/qimen-chongdian/scripts/aigoal.py schedule <spec.json>`：建 FB＋IG reel，再排 email 和 WhatsApp community（spec 有 `wa_text` 才排），删掉草稿。
4. `AG_ENV=<scratchpad>/ag.env python3 -I .claude/skills/qimen-chongdian/scripts/aigoal.py list` 确认 4 行 `scheduled`＋email 已排；回报给他（时间、收件人数）。
5. 看 `email_balance.paused`：如果是 `true`，**提醒他到 aigoal email 设定打开**，不然 email 寄不出去。

spec.json 格式见 `scripts/aigoal.py` 开头的说明（每集存 `~/Downloads/奇门充电-IG/dayN-spec.json`）。script 会挡掉有「——」、缺 `{name}`／`{link}` 的文案。
- **别人可能同时在 aigoal 后台改**（12-12 第六天 Reagan 自己在后台重建过）：排程、改动前后都 `list`，看到重复的、被取消的，先停下来跟他确认，只动自己这次建的。

### 要改已排好的
- 改 caption：`POST /api/social/schedule/update`；取消：`POST /api/social/schedule/cancel`；取消 email：`POST /api/email/scheduled/cancel {id}`。body：update `{id, caption}` 或 `{id, publish_at}`（只有 status=scheduled 能改）；cancel `{group_id}` 或 `{id}`；email 一旦进发送队列就取消不了。
- 改之前先 `list` 找 id，改完再 `list` 确认，不要留重复的。
