# marketing-mastermind

做 marketing 的做法、文案和做片程式。**只放文字，照片和影片都不在这里。**

| 资料夹 | 里面是什么 |
|---|---|
| `skills/` | 通用 skill，任何 project 都能用 |
| `project/suyen2027conference/` | 舒苑：手册、文案、专用 skill |
| `project/遁甲龟丞相/` | 遁甲龟丞相 AI 短剧 |
| `remotion/` `tools/` `studio/` `bgm/` | 做片的程式 |
| `skills-总览.html` | marketing 四步流程和全部 skill 的总览，用浏览器打开 |

## 换一台电脑

```bash
git clone --depth 1 https://github.com/reagansaw/marketing-mastermind.git
```

`--depth 1` 只拿最新版，不拉以前的大影片。然后看这支片缺什么档案：

```bash
python3 tools/missing.py suyen2027conference 横版广告
```

把缺的档案放进它写的位置就能做。要出片的话，再跑 `cd remotion && npm install`。规矩看 [CLAUDE.md](CLAUDE.md)。
