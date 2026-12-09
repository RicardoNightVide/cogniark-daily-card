# cogniark-daily-card

认知方舟脑科学 · 每日家庭教育图文 Skill（v1.0.0）

## 能力范围
- 小学1—6年级、初中7—9年级分学段选题与表达。
- 多来源检索、论文/政策核验、证据分级、科学性与合规性审核。
- 默认先给3个选题，用户确认后再撰稿和排版。
- HTML/CSS 主排版，SVG 矢量组件，PNG 发布图，PDF 留档。
- 适用于豆包等支持自定义 Skill/智能体指令的环境；具体工具能力由宿主决定。

## 安装
将本仓库下载为 ZIP，解压后把 SKILL.md 导入支持 Skill 的客户端；若不支持文件式 Skill，则将其内容作为智能体长期指令。将 templates/、schemas/、scripts/ 一并放在 Skill 工作目录中。

## 推荐使用方式
1. “今天给我三个小学低段/初中阶段的家庭教育科普选题。”
2. “选择第2题，先核验研究证据，再写成一张手机长图。”
3. “按认知方舟蓝色品牌模板输出可编辑 HTML 和 PNG；如果不能渲染，明确说明。”

## 排版技术建议
HTML/CSS 是内容型长图的默认主模板：中文字体、自动换行、组件复用和多尺寸适配更容易维护。SVG 用于图标、流程图和精细矢量插画；PNG 用于平台发布；PDF 用于打印/归档。PPTX 适合需要人工逐页编辑的课程课件，不作为单张每日卡片的默认格式。

## 本地渲染（可选）
需要 Python 3.10+ 与 Playwright：
```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/render_card.py examples/card.example.json --out output/card.png
```
如果运行环境无法安装 Chromium，先保留 HTML 源文件，不得伪称 PNG 已成功生成。

## 目录
- SKILL.md：核心工作流
- research/RESEARCH_PROTOCOL.md：检索、证据与引用协议
- research/SOURCE_MAP.md：建议数据库和来源地图
- curriculum/AGE_BANDS.md：学段适配矩阵
- templates/card.html：品牌卡片模板
- schemas/card.schema.json：内容数据结构
- examples/card.example.json：示例内容
- scripts/render_card.py：本地渲染脚本
- CHANGELOG.md：版本记录

## 版本原则
在独立分支开发、保留主分支历史；每次升级更新 CHANGELOG。不要把“工具调用成功”当作“研究结论正确”或“图片渲染成功”。
