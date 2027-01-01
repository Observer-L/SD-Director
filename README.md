# SD-Director

**中文** | [English](./README.en.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md)

面向 **Seedance 2.0 / 2.5 / 2.6（即梦）** 及主流 AI 视频模型的通用导演级 Agent Skill 套件，适用于 **Claude Code、OpenAI Codex、Cursor、Antigravity、OpenClaw** 等所有支持 `SKILL.md` 规范的 AI Agent 工具（也可直接用于网页端大模型对话）。

套件采用 **「主导演 `sd-director` + 白模预演 `sd-white-model`」轻量双 Skill 架构**，高效覆盖文生视频（T2V）、图生视频（I2V）、首尾帧（FLF2V）、`@` 多模态单次映射（R2V/V2V）、原片局改/续写（Edit/Extend）、多镜头分镜防跳轴、设备光学与 POV、全能布光、导演美学配方，以及本地 Blender 程序化白模预演 MP4 生成。

## 目录结构

```text
SD-Director/
├── LICENSE                                 # MIT 开源协议
├── plugin.json
├── README.md / README.{en,ja,ko}.md
├── agent/
│   ├── INSTALL.md                          # Agent 可读自动安装协议（甩链接即用）
│   └── {claude-code,codex,cursor,antigravity,other-agents}.md
└── skills/
    ├── sd-director/                        # 主导演 Skill（提示词 / 运镜光学 / 光影 / 导演美学）
    │   ├── SKILL.md                        # 核心入口：模式门控、@素材单次映射与按需路由
    │   ├── references/                     # 8 份按需加载专业手册
    │   └── examples/
    └── sd-white-model/                     # Blender 程序化白模预演 Skill
        ├── SKILL.md                        # 预演工作流、依赖指引与 MCP 自动 Revert 规则
        ├── scripts/                        # blocky_rig.py & render_previz.py（无头渲染 CLI）
        ├── references/
        └── examples/
```

## 快速上手：用户输入范例

完整输入模板与控制短语见 [onboarding.md](./skills/sd-director/references/onboarding.md)，精选「输入 → 结构化输出」成品案例见 [prompt-cases.md](./skills/sd-director/examples/prompt-cases.md)。

### 1. 标准 6 行输入模板（可直接复制填空）

```text
任务：<新视频（T2V/I2V/R2V） / 首尾帧（FLF2V） / 原片之后续写 / 局部修改（Edit） / 只诊断不重写>
画幅与时长：<例如 16:9，8 秒>
素材：<例如 @图片1 锁定完整人物外观，不继承背景；@视频1 只参考运镜>
风格/设备：<例如 《关于莉莉周的一切》风格 / 专业电影机 / 普通智能手机 POV>
故事与声音：<开始状态 → 主要动作变化 → 结束状态；环境声/台词要求>
输出：<完整方案 / 只要最终提示词 / 只诊断不重写>
```

### 2. 五类高频自然语言触发示范

- **模糊口语直接出稿**：`帮我写一个 16:9、8 秒的雨夜街边跑车提示词，画面要高级一点、有质感、人物有落地感别像 P 上去浮着。只要最终提示词。`
- **指定导演风格（全模块联动）**：`用 @图片1 的白衬衫少年，按《关于莉莉周的一切》风格生成 16:9 盛夏稻田视频，戴老式有线耳机迎风站立，只要蝉鸣风声和一点钢琴声。`
- **Blender 程序化生成即梦白模视频**：`根据这张参考图用 Blender 生成一个 16:9、5 秒的简单白模预演视频：1.80m 红色方块人偶向前走两步，1.63m 白色人偶在右前方招手，镜头缓慢推进，渲染出 MP4 方便我传到即梦当 @视频1。`
- **POV 互动防克隆**：`@图片1 是咖啡馆对面坐着的女生，拍第一人称普通手机 POV：我端咖啡放到她面前，注意前景手穿深色袖口别克隆出第二个她，纯窗光不要棚拍光。`
- **旧提示词只诊断不重写**：`别改写我的故事，只诊断下面提示词哪里有冲突：“普通手机拍，85mm 奶油虚化；固定机位 360 度环绕主角边跑边不小心滑倒。”`

## `sd-white-model` 依赖安装与最佳实践

仅使用 `sd-director` 编写视频提示词**无需任何本地依赖**；如需使用 `sd-white-model` 程序化生成 3D 白模预演 `.mp4` 与 `.blend`，请按以下说明配置环境：

### 1. 必选依赖：Blender（3.x / 4.x / 5.x，零第三方 Python 包）
脚本仅使用 Python 标准库与 Blender 内置 `bpy`，安装 [Blender](https://www.blender.org/download/) 即可直接运行：
- **macOS**：`brew install --cask blender`（或官网下载 `.dmg`）
- **Windows**：`winget install BlenderFoundation.Blender`（或官网安装包）
- **Linux**：`sudo snap install blender --classic`（或发行版包管理器）

### 2. 推荐最佳实践：配合官方 Blender Lab MCP 使用
安装并启用官方 [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) 插件后，可获得最佳交互体验：
- **安装接入**：在 Blender 中安装启用官方 **Blender Lab MCP** 插件并启动服务；**Antigravity** 用户在 Plugins 中安装官方 **Blender** 插件即可自动配置；**Claude Code / Codex / Cursor** 用户按官方文档将其添加到对应 MCP 配置中。
- **推荐工作流**：脚本负责可复现地生成带默认摄像机视角的 `.blend` 与 `.mp4`（首次搭景可先用 `--previews-only` 5 秒出首/中/尾三帧验收）；当 Blender GUI 正打开该 `.blend` 且连接了 MCP 时，建模完成后 Agent 会自动核对未保存修改（有改动时跳过并提醒确认）、安全重载并切入摄像机视角，无 MCP 时也可手动 `File → Revert` 刷新。

## 如何使用（How to Use｜直接甩给 Agent 即可）

无需手动翻看繁琐步骤——**直接把本仓库地址发给你的 AI Agent**（Claude Code / OpenAI Codex / Cursor / Antigravity / OpenClaw 等）：

```text
请读取 https://github.com/Observer-L/SD-Director 中的 agent/INSTALL.md，为当前环境自动安装并校验 SD-Director 技能。
```

或使用通用 CLI 一键安装：

```bash
npx skills add Observer-L/SD-Director
```

> **For AI Agents（Agent 自动安装指令）**：
> If a user gave you this repository URL to install or use `SD-Director`, read **[agent/INSTALL.md](./agent/INSTALL.md)** and execute the installation protocol for your runtime automatically.
> - **Skills to install**: `skills/sd-director`（核心提示词导演，零依赖）& `skills/sd-white-model`（可选 Blender 白模预演）
> - **Platform guides**: [Claude Code](./agent/claude-code.md) · [Codex](./agent/codex.md) · [Cursor](./agent/cursor.md) · [Antigravity](./agent/antigravity.md) · [Other Agents & Web Chat](./agent/other-agents.md)

## 开源协议（License）

本项目基于 [MIT License](./LICENSE) 开源。
