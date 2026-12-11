# cogniark-daily-card

认知方舟脑科学 · 每日家庭教育图文 Skill（v1.1.1）

## 能力范围
- 覆盖小学1—6年级、初中7—9年级，按发展阶段调整情境、策略和家长角色。
- 研究问题拆解、多来源检索、论文/政策核验、证据边界与科学合规审核。
- 默认先给3个差异化选题；用户要求直接生产时可自动完成研究、写作与排版。
- HTML/CSS主排版、SVG矢量组件、PNG发布图、PDF打印/留档。
- 优先使用当前环境可访问的来源和工具，不依赖Gemini、VPN或特定境外服务。

## 安装（其他电脑可复用）

### 前置环境
- 操作系统：macOS / Windows / Linux，终端可用 `git`、`python3`（Python 3.10+）。
- 无头浏览器：安装 Google Chrome 或 Chromium。渲染脚本优先使用 Playwright，未安装时自动回退到本机 Chrome/Chromium。

### 方式一：git 克隆（推荐）
```bash
# macOS / Linux
mkdir -p ~/.agents/skills
cd ~/.agents/skills
git clone https://github.com/RicardoNightVide/cogniark-daily-card.git
```
```powershell
# Windows PowerShell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
cd "$HOME\.agents\skills"
git clone https://github.com/RicardoNightVide/cogniark-daily-card.git
```

### 方式二：下载 ZIP
仓库页面 → `Code` → `Download ZIP`，解压到 Skill 目录（`~/.agents/skills/cogniark-daily-card`）。

### 安装 Python 依赖
```bash
cd ~/.agents/skills/cogniark-daily-card
python3 -m pip install -r requirements.txt
```

### 验证渲染
```bash
python3 scripts/render_card.py examples/card.example.json \
  --out output/card.png --pdf output/card.pdf
```
能在 `output/` 看到 `card.png`（1080 宽）和 `card.pdf` 即安装成功。

> 注意：`templates/ schemas/ research/ curriculum/ scripts/ assets/` 必须与 `SKILL.md` 保留在同一目录；只复制 `SKILL.md` 会丢失模板、结构校验和研究协议。环境无法安装浏览器时，先保留 HTML/JSON 源文件，不得伪称 PNG/PDF 已生成。

## 豆包推荐指令
“请读取本Skill及其目录文件。默认先给我3个适合认知方舟的家庭教育/学习科学科普选题；我指定主题或说直接做时，再完成研究核验、分学段写作、科学与合规审核，并按HTML模板输出可编辑文件和图片。只使用当前环境可访问的检索工具，不依赖Gemini或VPN。”

## 本地渲染（可选）
脚本入口：`scripts/render_card.py`。优先 Playwright，缺失时回退本机 Chrome/Chromium。
```bash
# 可选：安装 Playwright（不装也能走 Chrome 回退）
python3 -m pip install playwright
python3 -m playwright install chromium

# 渲染 PNG，可选 PDF
python3 scripts/render_card.py examples/card.example.json --out output/card.png
python3 scripts/render_card.py examples/card.example.json --out output/card.png --pdf output/card.pdf
```

如果运行环境无法安装 Chromium/Chrome，先保留 HTML 和 JSON 源文件，不得伪称 PNG 已成功生成。

## 排版策略
HTML/CSS是内容型长图的主排版源，便于中文字体、自动换行、组件复用和尺寸适配。SVG用于图标、流程图和精细矢量示意；PNG用于平台发布；PDF用于打印/归档。PPTX适合人工逐页编辑的课程课件，不作为单张每日卡片的默认格式。

## 目录
- SKILL.md：核心工作流
- research/RESEARCH_PROTOCOL.md：检索、证据与引用协议
- research/SOURCE_MAP.md：数据库和来源地图
- curriculum/AGE_BANDS.md：学段适配矩阵
- templates/card.html：品牌卡片模板（场景—核心认知—三步方法—话术对照—今日行动—分学段建议）
- templates/card.legacy-v1.1.0.html：v1.1.0 旧版模板备份
- assets/logo.png：品牌标识
- assets/brain.png：刊头半透明低多边形网格大脑水印图
- schemas/card.schema.json：内容数据结构
- examples/card.example.json：示例内容
- scripts/render_card.py：本地渲染脚本
- requirements.txt：Python 依赖清单
- CHANGELOG.md：版本记录
