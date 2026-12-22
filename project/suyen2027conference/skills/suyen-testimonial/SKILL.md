---
name: suyen-testimonial
description: 林舒苑（Suyen）奇门遁甲「学员见证」一条龙：横版见证片 → 1:1 上下 banner 版（60 秒内）→ Email＋IG/FB Reels＋WhatsApp community 文案 → 用 aigoal 排程自动发。学员见证、testimonial、见证影片、学员分享、见证文案、1比1 见证 时用。
---

# Suyen 学员见证 → 1:1 成片 → 文案 → 排程（2026-12-11～12 定稿，第一支：Lara）

一支见证＝三关，每关都先给 Reagan 看，他点头才进下一关：

| 关卡 | 给他看什么 | 他说 OK 之后 |
|---|---|---|
| ① 影片 | 重点＋标题方案＋分镜表 | 渲染 1:1 成片 |
| ② 文案 | Email（标题＋内文）＋IG/FB caption＋WhatsApp 文字＋封面图，**全文贴在回复里** | 排程 |
| ③ 排程 | 发布日期和时间（他会指定，问清楚上午还是下午） | 真的排（会公开发布、会寄信，收不回来） |

## 一、影片

### 成品规格（照做，别自己改）

1080×1080，**最长 59.5 秒**（要在 1 分钟内）。

| 区块 | 高度 | 内容 |
|---|---|---|
| 上 banner | 220 | 去云底图（只留左罗盘、右上卫星、右下地球），**只有两行**：左上金色小胶囊「学员见证」＋ 放大的金色大字。**没有**第三行红胶囊 |
| 中间影片 | 608 | 横版原片缩到 1080×608，**完全不裁边**（原片自己的字幕留着） |
| 下 banner | 252 | 2027 战略大会原图（`banner_bottom_v3.webp`），裁掉上下的空红色，不切到 2027 火焰和 ZOOM WEBINAR |

- 超过 59.5 秒：**从片尾剪**（通常剪掉最后的 SUYEN 标志动画），留一点「您的成功是我的荣耀」结尾卡，最后 0.7 秒画面和声音一起淡出。学员讲的话**不剪**。如果学员讲话本身就超过 59 秒，先停下来问人要剪哪一句。
- **原片没有字幕**就照 Lara 的样子补：白字、底部置中、细阴影（1920×1080 里 58px、top 896）。**原片讲到旧年份的大会**（例「2022 年大会见」）要剪掉，跟下 banner 的 2027 会打架，分镜时跟 Reagan 讲明白。范例脚本：`~/Downloads/rachel_testimonial/w/subs.py`（先剪成横版再进 render.sh）。
- 声音不调整（原片已经混好），只重新编码成 AAC。

### 字体和颜色（上 banner 两行字）

- **字体：兰亭黑-简 特黑**（英文名 Lantinghei SC Heavy，PostScript 名 FZLTTHK--GBK1-0，方正 Founder 出品，© 2010）
  - 档案：`remotion/public/ivyga/fonts/LantingheiSC-Heavy.ttf`（`marketing-v2/public/ivyga/fonts/` 也有一份）
  - 程式里叫 `LTH`。「学员见证」胶囊和金色大字都用这个字体。
  - Canva、PS、剪映里要配同一个字：选「兰亭黑-简 特黑」或「Lantinghei SC Heavy」。
- **金色大字**：字面是由上到下的渐层 `#FFF6DA → #FFE08A → #F2B640 → #C9821E`，后面一层是深红 `#7A0F1C` 粗描边加投影 `#5A0812`，整行往右斜 8°。
- **「学员见证」胶囊**：底色是渐层 `#FFF3D0 → #F6D489 → #E2AE55`，字是深红 `#8E1424`，也是斜 8°。
- **banner 底色**：`#CD3751`。

### 流程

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

## 二、文案（Email ＋ IG/FB Reels ＋ WhatsApp community）

范本：`project/suyen2027conference/docs/学员见证-文案-Lara.md`（Reagan 12-12 点头的版本）。每一支写成 `学员见证-文案-<学员名>.md`，格式照抄（三个 code block 的顺序：Email 内文、IG/FB caption、WhatsApp），排程脚本会从这个档读。

**共同规则**
- **只用学员在影片里讲的话**。引一句原话当主角（例：「老师就像是在黑暗中的一盏明灯，照亮了当时的我。」），不加日期、名额、价格。
- 开头先讲痛点（「你是不是也这样：…」），痛点要对得上学员遇到的状况。
- 「林舒苑」永远这样写，**不署名**，**不要长破折号「——」**。
- `{link}` = 那支 IG Reel 的网址（aigoal 发出 Reel 后自动换）。

**Email**
- 标题：`{name} 你是不是……，其实是因为……`
- 内文：`亲爱的{name}，` → 痛点 → 「今天想跟你分享一位学员 X 的真心话。」→ 她的状况＋老师给了什么 → 原话引句 → 学了以后的改变 → `👉 1 分钟，听听 X 怎么说：{link}` → 留言 CTA。

**IG / FB Reels（同一份 caption）**
- 一句痛点钩子＋1 个表情 → 「学员 X 说：」→ 原话引句 → 「上完奇门遁甲课程，她说：」三行改变（📚 😄 🧭 这类）→ 一句问句 → 留言 CTA。
- FB 标题：`学员见证｜<上 banner 那句大字>`
- Hashtag **只用**：`#学员见证 #林舒苑 #奇门遁甲 #好运到`（caption 一定要有「学员见证」，排程脚本靠它找）。

**WhatsApp community**（2027 Master Suyen 奇门战略大会，附封面照片）
```
你是不是也这样：
（2–4 行痛点）

（2–3 行：痛点再推一步）

不是你不够拼，
（2 行）

学员见证｜X：
「原话引句，
拆两行。」

🧭 （改变，一行）
跟着林舒苑老师，
（一句收）。

👇 点这里，听听 X 怎么说
{link}
```
- 一句一行（约 18 字内），表情只用 🧭 👇，只叫人做一件事（点链接）。

**WhatsApp 封面**（Reagan 2026-12-12 定稿，Lara D 版，以后每一支都照这个版式）
- 2000×2000，红色渐层底 `#E2586A → #CF4257 → #B42238`，**背景干净，不要罗盘／轮盘**。**不放老师**，学员一个人当主角，放大在右边。不写 2027 战略大会、不写 0 元。
- 选学员**看着镜头、笑得最开心**的一格。只调光和肤色，**不改五官、不换脸**（真人见证）。
- 字（全部兰亭黑-简 特黑，金色渐层 `#FFF6DA → #F7DFA6 → #EBC27A`）：
  - 左上胶囊「学员见证」
  - 两行痛点大字，每行约 5 个字（例：事业卡住了／越想越乱？）。痛点要对得上学员讲的状况
  - 学员原话三行，白字，第三行金色放大（例：「老师就像是／在黑暗中的／**一盏明灯**」）
  - 名字胶囊「学员 X」压在胸口，顺便挡住原片字幕
  - 底部深红条＋胶囊「1 分钟，听听 X 怎么说」
- 做法（封面跟文案一起给 Reagan 看，关卡 ②）：
  ```bash
  S=.claude/skills/suyen-testimonial/scripts/wa-cover.sh; D=~/Downloads/<学员名>_testimonial
  zsh $S cands "<原片>" $D 1.5 34.5 48 57      # 抽候选，看 wa/cand.jpg 挑一格
  zsh $S cut "<原片>" $D 57                    # 抠人
  NAME=Lara H1=事业卡住了 H2=越想越乱？ Q1=老师就像是 Q2=在黑暗中的 Q3=一盏明灯 zsh $S make $D
  ```
  片长不到 35 秒的，`CTA="30 秒，听听 X 怎么说"`。底部字太长会自动缩小。
  最好看的笑脸如果是跟老师拿证书那格：把老师那边推到画面外（调大 `X`），证书上的全名要糊掉。手挥得糊的不要用。
  人的位置不对就调 `X / Y / W`（左、上、宽），名字胶囊调 `TAGX`。出图后看：字没碰到脸和头发、原片字幕没露出来、边缘没有残留。

**IG 封面图**：成片第 2 秒（学员笑着讲话那一格，含上下 banner）：
`ffmpeg -v error -y -ss 2 -i <成片> -frames:v 1 -q:v 2 ~/Downloads/<学员名>_testimonial/cover-1比1.jpg`

## 三、排程（aigoal）

- Reagan 在 aigoal 按 refresh 会贴 `BASE / TOKEN / TENANT`（约 40–60 分钟失效）。存进 scratchpad 的 `ag.env`（chmod 600），**绝不印出来、不写进 repo**，用完删掉。
- 工具：`.claude/skills/suyen-testimonial/scripts/aigoal.py`（从 qimen-chongdian 抄来，多了 `time`、`w/h`、`tag`）。spec 格式在脚本开头。
- 对象：FB 专页「Master Suyen Lim - 奇门战略大会」＋IG `2027suyenlimconference`，IG 发 `reel`，**FB 发一般影片 `video`**（见证是 1:1，FB Reels 只收直式；Reagan 12-12 定），不发 story。Email 寄全部名单，WhatsApp 发到 community，两个都跟在 IG Reel 后面发。

```bash
export AG_ENV=<scratchpad>/ag.env; S=.claude/skills/suyen-testimonial/scripts/aigoal.py
python3 -I $S list 学员见证                         # 先看有没有重复的
python3 -I $S upload <成片.mp4> <cover-1比1.jpg>    # → video_url / cover_url
python3 -I $S upload-img <WhatsApp封面-X.jpg>       # → wa_cover_url
# 写 ~/Downloads/<学员名>_testimonial/<key>-spec.json：key, date, time（马来西亚时间，如 "14:00"）, w/h 1080, tag "学员见证",
#   video_url, cover_url, wa_cover_url, title, caption, email_subject, email_body, wa_text（从文案 md 的三个 code block 来）
python3 -I $S draft  <spec.json>                    # 存草稿＋email 预览 html
python3 -I $S schedule <spec.json>                  # 真的排：IG reel、FB 一般影片、email、WhatsApp
python3 -I $S list 学员见证                         # 要看到 facebook / instagram / whatsapp / email 四行 scheduled，时间对
```
- **没有连线资料时，直接用内建浏览器排**（12-13 Rachel 用过，浏览器已登入）：aigoal → Social Media → 新增一帖，排两帖：
  ① Instagram＋WhatsApp 社群＋Email，种类 Reel，WhatsApp 的图换成 WhatsApp 封面；② 只勾 Facebook，种类「影片」。
  每帖都要看：时间预设是下一个整刻，要自己改；放完图再填 WhatsApp 文字（不然会变回 IG 文案）；「评论自动化」可能预设勾了不相关的，要拿掉。
  画面会写今天的 email 额度够寄几封，不够的隔天自动接着寄。
- 时间换算：马来西亚 = UTC+8，下午 2 点 = `06:00Z`。
- 看 `email_balance.paused`：`true` 就提醒 Reagan 到 aigoal 的 email 设定打开，不然 email 寄不出去。
- FB 一般影片不能自己放封面，FB 会自己选一格。
- 已排好的要换：FB 用 `fb-video <旧 id> <spec>`，WhatsApp 封面或文字用 `wa-swap <旧 cq_ id> <IG id> <spec>`，换完一定再 `list`，确认没有重复。
- 改或取消：照 qimen-chongdian skill「要改已排好的」那一节（`/api/social/schedule/update`、`cancel`、`/api/email/scheduled/cancel`）。

## 依赖

- `remotion/src/TopBanner.tsx`：`sub` 传空字串就会走 `TwoLine` 版式（胶囊靠左、大字放大）。12-11 加的，提交 `7b4edd7`。
- 底图：`~/Downloads/marketing-v2/public/suyenc/banner_top_v3_clean.png`、`banner_bottom_v3.webp`。
- 胶囊要换别的字：`PILL="…" zsh render.sh …`。
- 三行版（MV2 广告）的做法另外看 `project/suyen2027conference/docs/1比1-上下banner.md`，跟这个不一样。
