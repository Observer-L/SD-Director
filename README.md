# SD-Director

**中文** | [English](./README.en.md) | [日本語](./README.ja.md) | [한국어](./README.ko.md)

面向 **Seedance 2.0 / 2.5 / 2.6（即梦）** 及主流 AI 视频模型的通用导演级 Agent Skill 套件，适用于 **Claude Code、OpenAI Codex、Cursor、Antigravity、OpenClaw** 等所有支持 `SKILL.md` 规范的 AI Agent 工具（也可直接用于网页端大模型对话）。

套件采用 **「主导演 `sd-director` + 白模预演 `sd-white-model`」轻量双 Skill 架构**，高效覆盖文生视频（T2V）、图生视频（I2V）、首尾帧（FLF2V）、`@` 多模态单次映射（R2V/V2V）、原片局改/续写（Edit/Extend）、多镜头分镜防跳轴、设备光学与 POV、全能布光、导演美学配方，以及本地 Blender 程序化白模预演 MP4 生成。

## 目录结构

```text
seedance-prompt-skill/
├── .gitignore
├── LICENSE                                 # MIT 开源协议
├── plugin.json                             # "name": "sd-director"
├── README.md                               # 中文说明（默认）
├── README.en.md                            # English README
├── README.ja.md                            # 日本語 README
├── README.ko.md                            # 한국어 README
└── skills/
    ├── sd-director/                        # 主导演 Skill（统一整合提示词/摄影/光影/导演风格，按需渐进加载）
    │   ├── SKILL.md                        # 核心入口：模式门控、七要素/分镜/Edit、@素材单次映射铁律与模块路由
    │   ├── references/                     # 按需加载参考手册
    │   │   ├── omni-reference.md           # @图片/@视频/@音频 单次映射、I2V/V2V/R2V/FLF2V/Edit/Extend
    │   │   ├── pitfalls.md                 # 防崩坏稳定词、四大物理铁律、模糊口语→施工词速查与复盘表
    │   │   ├── storyboard.md               # 多人站位连戏表、180° 防跳轴与拆镜负荷评估
    │   │   ├── camera-optics.md            # 景别/运镜起点→终点、设备光学预设（电影机/手机/DV/运动相机）与焦段景深
    │   │   ├── pov-handheld.md             # 第一人称 POV、手持纪实、Selfie 自拍、情绪交互与防克隆双轨规则
    │   │   ├── lighting.md                 # 自然光、电影棚拍、动态曝光过渡、镜头眩光与纪实反人工打光规范
    │   │   ├── director-styles.md          # 8 大导演/电影美学五维配方库（莉莉周/岩井俊二/是枝裕和/王家卫/新海诚/韦斯·安德森/维伦纽瓦/大卫·芬奇）
    │   │   └── onboarding.md               # 使用指南、3 套输入模板与控制短语速查（按需加载）
    │   └── examples/                       # 去重后的高出片率范例库
    │       ├── prompt-cases.md             # 电商/运镜复刻/多镜叙事/导演风/FLF2V/Edit/Extend/诊断精选案例
    │       └── pov-templates.md            # 8 套 POV 实战模板（含手持纪实、自拍与防克隆）
    └── sd-white-model/                     # 独立 Blender 程序化白模预演 Skill（需本地 Blender 环境）
        ├── SKILL.md                        # Coding Agent 驱动 Blender 图/文生白模 MP4 工作流
        ├── scripts/
        │   ├── blocky_rig.py               # 参数化方块关节低模人偶库（自定义颜色/身高/正面朝向标识/动作/场景）
        │   └── render_previz.py            # JSON 驱动一键无头渲染 CLI（输出 H.264 MP4 + 三帧预览 + .blend）
        ├── references/
        │   └── blender-previz-guide.md     # JSON Spec 字段、坐标系、参考图转坐标技巧与即梦 @视频1 对接写法
        └── examples/
            └── scene-specs.md              # 4 套可直接运行的白模场景 Spec 与自定义 Python 脚本范例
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

## 如何在各类 Agent 中使用（How to Use）

首先将仓库克隆到本地（或使用下方通用 CLI 一键安装）：

```bash
git clone https://github.com/Observer-L/seedance-prompt-skill.git ~/sd-director
```

### 方式 1：Agent Skills 通用 CLI 一键安装（支持 Claude Code / Codex / Cursor / Windsurf 等）

```bash
npx skills add Observer-L/seedance-prompt-skill
```

### 方式 2：Claude Code

将技能软链接（或复制）到全局 `~/.claude/skills/` 或当前项目的 `.claude/skills/`：

```bash
mkdir -p ~/.claude/skills
ln -s ~/sd-director/skills/sd-director ~/.claude/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.claude/skills/sd-white-model
```

重开 Claude Code 会话后，直接用自然语言提出视频提示词需求，或输入 `/sd-director` 显式调用。

### 方式 3：OpenAI Codex CLI

Codex 自动发现 `~/.codex/skills/`（全局）与 `<项目根目录>/.agents/skills/`（项目级）：

```bash
mkdir -p ~/.codex/skills
ln -s ~/sd-director/skills/sd-director ~/.codex/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.codex/skills/sd-white-model
```

### 方式 4：Cursor

Cursor 支持全局 `~/.cursor/skills/` 与项目级 `.cursor/skills/`（或 `.agents/skills/`）：

```bash
mkdir -p ~/.cursor/skills
ln -s ~/sd-director/skills/sd-director ~/.cursor/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.cursor/skills/sd-white-model
```

### 方式 5：Antigravity

推荐在 `~/.gemini/config/skills.json` 注册父目录 `skills`，无需复制文件即可自动发现两个 Skill：

```json
{
  "entries": [
    {
      "path": "~/sd-director/skills"
    }
  ]
}
```

或使用软链接挂载到 `~/.gemini/config/skills/`：

```bash
mkdir -p ~/.gemini/config/skills
ln -s ~/sd-director/skills/sd-director ~/.gemini/config/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.gemini/config/skills/sd-white-model
```

### 方式 6：其他 Agent（OpenClaw / Windsurf / Cline / Copilot）与网页端对话

- **支持标准 Agent Skills 规范的工具**：将 `skills/sd-director` 与 `skills/sd-white-model` 复制或软链接到对应工具的技能目录（通常为 `.agents/skills/` 或工具自带的 `skills/` 目录）。
- **网页端大模型（ChatGPT Projects / Claude Projects / Gemini Gems）**：将 [skills/sd-director/SKILL.md](./skills/sd-director/SKILL.md) 设为系统指令，并按需上传 `skills/sd-director/references/` 中的手册作为项目知识文件即可使用。

> **白模预演依赖说明**：仅使用 `sd-director` 编写提示词无需任何本地依赖；如需使用 `sd-white-model` 程序化渲染方块白模预演 `.mp4`，请先在本机安装 [Blender](https://www.blender.org/)（兼容 3.x / 4.x / 5.x）。

## 开源协议（License）

本项目基于 [MIT License](./LICENSE) 开源。
