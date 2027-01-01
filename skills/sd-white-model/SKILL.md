---
name: sd-white-model
description: >-
  Programmatically generate simple 3D blocky white-model / color-coded
  mannequin pre-viz videos (MP4) using headless Blender Python (bpy) for
  ByteDance Seedance 2.0 / 2.5 / 2.6 (即梦AI) @视频1 motion, blocking, and camera transfer.
  Designed for coding agents (Antigravity, Codex, Claude Code) to turn a
  reference image or text description into an articulated low-poly blocky
  mannequin video with customizable height, color, orientation visor/chest
  markers, simple geometric props, and smooth camera paths. Use when the user
  asks to create a Blender white-model/pre-viz video (Blender白模视频/方块人偶预演/
  用Blender生成白模/参考图或文字生成即梦白模视频/制作@视频1动作运镜参考视频).
---

# Seedance Blender White-Model Pre-Viz Generator（Blender 程序化白模视频生成）

由 **Antigravity / Codex / Claude Code** 直接驱动 **本地 Blender（无头 Python 渲染）**，把用户的**参考图片**或**文字/分镜描述**快速生成干净、可控、物理准确的 **3D 方块关节低模预演视频（H.264 MP4）**，直接上传至 **即梦 AI（Seedance 2.0 / 2.5 / 2.6）** 作为 **`@视频1`**（运镜/走位/动作复刻母版）。

> **核心定位**：不是让即梦靠文字猜白模，而是由 Coding Agent 在本地用 Blender 精准建出**带正面朝向标识的方块关节人偶**（支持任意自定义**身高**与**颜色**，多人可分色防串人）+ 极简几何占位场景 + 精准关键帧动作与运镜，渲染出即梦可直接消费的标准 `.mp4`，并按需附带配套的即梦 `R2V` 提示词。

## 0. 前置依赖与最佳实践（Prerequisites & Best Practices）

### 必选依赖（本地渲染必需）
- **Blender 3.x / 4.x / 5.x**（内置 Python 与 `bpy`，**无需 `pip install` 任何第三方 Python 包**）：
  - **官网下载**：https://www.blender.org/download/
  - **macOS**：`brew install --cask blender`（默认路径 `/Applications/Blender.app/Contents/MacOS/Blender`）
  - **Windows**：`winget install BlenderFoundation.Blender`（默认路径 `C:\Program Files\Blender Foundation\Blender *\blender.exe`）
  - **Linux**：`sudo snap install blender --classic` 或使用发行版包管理器 / 官网压缩包
  - **验证安装**：运行 `<BLENDER_BIN> --version` 确认可正常输出版本号。
- 若本机未安装 Blender，**直接指引用户按上述方式安装后重试**，不要擅自替用户下载安装包。

### 推荐配置：官方 Blender Lab MCP（最佳体验）
- **为什么推荐**：无头脚本负责可复现地生成白模 `.blend` 与 `.mp4`；接入官方 **Blender Lab MCP**（https://www.blender.org/lab/mcp-server/）后，建模完毕时若 Blender GUI 正打开该 `.blend`，Agent 可**自动检测未保存修改、安全 Revert 重载并切入摄像机视角**，还能直接截视口图与微调场景，形成「脚本出初稿 → GUI 实时看摄像机视角 → 快速微调 → 渲染 MP4」的闭环。
- **安装步骤**：
  1. 在 Blender 中安装并启用官方 **Blender Lab MCP** 插件并启动服务（详见 https://www.blender.org/lab/mcp-server/）。
  2. 在你的 Agent 中接入该 MCP Server：
     - **Antigravity**：在 **Plugins** 中安装官方 **Blender** 插件即可自动完成客户端配置；
     - **Claude Code / OpenAI Codex / Cursor 等支持 MCP 的 Agent**：按官方 Blender Lab MCP 文档将 server 配置写入对应客户端的 MCP 配置中。
- **无 MCP 也能完整使用**：未安装 Blender MCP 时，所有白模建模、三帧预览、MP4 渲染与 `.blend` 摄像机视角预设仍可 100% 独立运行，仅需在 Blender 中手动点击 `File → Revert` 刷新。

### 渲染与工作流最佳实践
1. **先三帧验收、再出全片**：首次搭景或大改动时先加 `--previews-only`（约 5 秒出首/中/尾三帧 PNG）检查脚底贴地、构图与朝向，无误后再渲染完整 `.mp4`。
2. **始终附带 `--save-blend`**：保留可二次手调的 `.blend` 工程，且脚本保存前会自动切至起始帧与摄像机视角。
3. **按需选择渲染档位（默认画质与速度均衡）**：内置 4 套渲染预设 `preset`（均支持 CLI `--preset` 一键覆盖与 JSON `render.preset` 配置，按 `CLI > JSON 显式字段 > preset` 生效）：
   - **`balanced`（默认，画质与速度均衡）**：`EEVEE` 关光追/辅光阴影、`540p`、`24fps`、`6spp`、`REALTIME` 编码；有 GPU 时 5 秒成片约 **10–19 秒**，保留完整网格地面与三点柔光；在无 GPU/macOS 沙盒环境下自动安全降级至优化版 `CYCLES CPU` 零崩溃。
   - **`fast`（极速草稿）**：`WORKBENCH` + 自动叠加轻量几何网格线、`480p`、`16fps`、`FXAA`、`REALTIME` 编码；有 GPU 时 5 秒成片约 **1 秒**。
   - **`quality`（高清成片）**：`EEVEE`、`720p`、`24fps`、`16spp`、`GOOD` 编码（5 秒约 50 秒）。
   - **`cpu-fast`（纯 CPU / 沙盒专用）**：`CYCLES CPU`、`480p`、`16fps`、`4spp`、直射光（`max_bounces=1`, `diffuse_bounces=0`）、快速降噪与持久化缓存（加 `--no-denoise` 可再压低约 70% 耗时）。
4. **多人必分色**：2 人及以上同框严格分配高对比度不同颜色（内置色差护栏自动兜底），杜绝即梦识别为同一人分身。

## 1. 标准人偶造型与参数约定

内置可复用建模与动画库 [scripts/blocky_rig.py](./scripts/blocky_rig.py) 复刻标准方块关节低模人偶结构：
- **低模多面体球头 + 正面贴面深色眼带**：平直着色（Flat Shading）12×8 低模球头，正面眼部多边形直接着色为高对比深色眼带，确保正/侧/背朝向在即梦参考中 100% 不混淆。
- **方块躯干 + 正面胸腹朝向条**：矩形体块躯干配正面深色横条，即使转头也能精准识别身体正面朝向。
- **全关节分节四肢 + L 形方靴**：肩/肘/腕/髋/膝/踝均带独立枢轴与深色关节缝；双脚为 L 形靴体（带前伸脚尖）且默认稳落地面 `Z = 0`。
- **可自定义身高与颜色**：
  - `height_m`：单位米（默认 `1.75`，如 `1.62` / `1.85` / `1.20`），全身关节与体块严格按身高比例归一化，脚底始终精准贴地 `Z = 0`。
  - `color`：单人默认哑光白模 `white`，也支持任意颜色预设（`red`、`blue`、`yellow`、`green`、`orange`、`purple`、`cyan`、`pink`、`grey`、`clay` 等）或任意 `#RRGGBB` 十六进制色值。
- **硬性铁律——多人同框严禁同色（防即梦分身/串人）**：
  - 只要场景中出现 **≥ 2 名人物模型**，**严禁任意两名人物使用相同颜色或极相近色系**（如多人都是白色/灰白色、或同为近似红色），以免即梦 AI 将 `@视频1` 中的多个人物误识别为**同一个人的多个分身**。
  - 必须按高对比度逐一分配独立纯色（推荐顺序：`red`、`blue`、`yellow`、`green`、`purple`、`orange`、`cyan`、`pink`、`white`、`charcoal`）；内置脚本 `render_previz.py` 亦已内置强制色差护栏 `ensure_distinct_character_colors()`，检测到重复或过近颜色会自动改派并提示；编写自定义 Python 脚本时同样必须严格遵守该铁律。
- **坐标系约定**：`+Y` 为人物正面朝向，`+X` 为人物右侧，`+Z` 朝上，地面 `Z = 0`。

## 2. 端到端执行工作流（5 步闭环）

接到用户“用参考图片或文字生成白模视频”的请求时，严格按以下 5 步执行：

### 步骤 1：解析输入 → 拆解场景规格（Scene Spec）
- **若用户提供参考图片**：
  1. 提取画幅比例（`16:9` / `9:16` / `1:1`）、机位高度与焦段感（广角 `24–35mm` / 标准 `50mm` / 中长焦 `85mm`）。
  2. 统计主体数量，估算各自站位 `(x, y, 0)`、朝向角度 `facing_deg`、大致身高 `height_m` 与动作意图；若未指定颜色，单人默认 `white`（或参考图主色，如 `red`），**多人场景必须强制为每名人物分配互不相同的高对比纯色（绝不重色）**。
  3. 仅提取支撑构图与交互的**极简几何占位体**（桌子 `table`、椅子 `chair`、墙与门洞 `doorway`、台座 `podium`、箱体 `box`、简模汽车 `car` 等），剥离一切非必要装饰。
- **若用户提供文字或分镜**：
  1. 确定时长（默认 `5s` @ `24fps`，即梦常用 `5s–8s`）、画幅与单镜头核心变化（遵守一镜一主动作 + 一镜一平滑运镜）。
  2. 信息不足时按合理默认值补齐（身高 `1.75m`、网格地面 `grid`、中性柔和三点光），仅在画幅或动作方向存在严重歧义时追问最多 1–2 个问题。

### 步骤 2：探测本地 Blender 与兼容配置
按顺序查找 Blender 可执行文件：
- macOS：`/Applications/Blender.app/Contents/MacOS/Blender` 或 `which blender`
- Linux：`which blender`
- Windows：`blender.exe` 或 `C:\Program Files\Blender Foundation\Blender *\blender.exe`

**跨沙盒与 Blender 3.x / 4.x / 5.x 铁律**：
- **macOS 本机 Metal GPU 优先策略（仅提权单条渲染命令）**：在 macOS 上使用 GPU 档位（`balanced` / `fast` / `quality`，非显式 `cpu-fast`）执行本地 Blender 渲染时，**优先单独对 Blender 渲染命令申请非沙盒执行**以直连 Metal GPU，并采用便于前缀自动放行（Always Allow）的直调形态（不拼接 `&&`/`;`，不混入前置变量与文件操作）：
  ```bash
  <BLENDER_BIN> --background --factory-startup --python ...
  ```
  文件编辑、预览验收与清理等其余步骤仍留在沙盒内执行。
- **沙盒降级与环境变量兜底**：若用户拒绝非沙盒权限、处于无审批通道的纯沙盒环境，或用户显式指定 `--preset cpu-fast` 时，回退至标准沙盒并加 `BLENDER_USER_RESOURCES=/tmp/blender_user` 运行：
  ```bash
  BLENDER_USER_RESOURCES=/tmp/blender_user <BLENDER_BIN> --background --factory-startup --python ...
  ```
  防止 Blender 读取受限的用户配置目录报错；`configure_render()` 会无崩溃探测 Metal 不可用并自动回退至优化版 `CYCLES CPU`（`GPU_FALLBACK`），不会触发闪退。
- **渲染档位与引擎选择（支持用户指定导出方式）**：
  - 默认使用 **`"preset": "balanced"`**（`EEVEE`、`540p`、`24fps`、`6spp`，自动关闭 EEVEE Next 光追与补光/轮廓光阴影，开启 `use_persistent_data` 与 `REALTIME` H.264 编码；跨 3.x/5.x `BLENDER_EEVEE` 与 4.2–4.5 `BLENDER_EEVEE_NEXT` 自动兼容）。
  - 若用户指定“极速/1秒草稿”→ 用 `--preset fast`（`WORKBENCH` + 几何网格线）；指定“高清”→ `--preset quality`；指定“纯 CPU 快渲”→ `--preset cpu-fast`（还可叠加 `--engine`、`--resolution`、`--fps`、`--samples`、`--no-denoise`、`--ffmpeg-preset` 单项覆盖，切换帧率时脚本自动按比例换算关键帧）。

### 步骤 3：生成场景配置或定制 Python 脚本
- **标准场景（推荐，零样板代码）**：将场景写为简洁的 JSON Spec 文件，直接调用内置一键渲染器 [scripts/render_previz.py](./scripts/render_previz.py)（完整字段见 [references/blender-previz-guide.md](./references/blender-previz-guide.md) 与 [examples/scene-specs.md](./examples/scene-specs.md)）。
- **复杂自定义动作/多道具交互**：新建短小的 Python 脚本，`sys.path.insert(0, ".../scripts")` 后直接 `import blocky_rig as br`，组合 `create_blocky_character()`、`pose_character()`、`animate_walk()`、`add_prop()`、`setup_camera()` 与 `render_mp4()`。

### 步骤 4：无头渲染 + 视觉自检（必做）
1. 先输出 `--preview-dir` 首/中/尾 3 张校验帧与 `.mp4`（或大时长时先 `--previews-only` 快速出 3 张图验收构图后再出完整 `.mp4`）：
   ```bash
   BLENDER_USER_RESOURCES=/tmp/blender_user <BLENDER_BIN> \
     --background --factory-startup \
     --python <SKILL_DIR>/scripts/render_previz.py -- \
     --spec scene.json \
     --output previz.mp4 \
     --preset balanced \
     --preview-dir ./previews \
     --save-blend previz.blend
   ```
   > 用户要求切档位时直接替换 `--preset fast|balanced|quality|cpu-fast`（或附加 `--engine` / `--fps` / `--resolution` / `--no-denoise`），无需修改 `scene.json`。
2. **校验清单**（通过查看首/中/尾帧确认）：
   - 角色脚底是否稳落地面 `Z = 0`、无悬空或穿地？
   - 头顶与主体是否完整在画幅内、无裁切出框？
   - 正面眼带与胸条朝向是否与用户描述的朝向/对视关系一致？
   - **多人场景下，是否每名人物都拥有肉眼清晰可区分的不同颜色（绝对无同色/近色撞车）？**
   - 镜头移动是否平滑克制、无穿墙遮挡？
   发现构图或姿态问题时，微调 JSON 坐标/角度后重渲，直到无误再交付。

3. **建模完成后的 `.blend` 摄像机视角与自动 Revert 联动规则（必做检查）**：
   - **脚本层默认预设（全环境生效）**：保存 `.blend` 时必须使用 `br.save_blend(path, camera_view=True)`（`render_previz.py --save-blend` 已内置），在写出文件前自动将 `VIEW_3D` 视口切入 `CAMERA` 视角并定位至起始帧。
   - **已连接 Blender MCP（如 `blender_blender`）且产出了 `.blend` 时**：
     1. **同文件路径比对 + 脏状态检查**：先调用 `get_blendfile_summary_path_info`（或 `execute_blender_code` 读取 `bpy.data.filepath` 与 `bpy.data.is_dirty`），用 `os.path.realpath()` 比对当前 Blender GUI 打开的文件是否就是刚保存的目标 `.blend`；若打开的是其他工程或未打开文件，**直接跳过**，绝不打断用户当前工程。
     2. **未保存改动保护（铁律）**：若路径一致但 `bpy.data.is_dirty == True`，**必须跳过自动 Revert**，在回复中明确提醒用户该文件存在未保存的手动改动，询问是否放弃未保存改动后再执行 Revert。
     3. **两步安全重载并进入摄像机视角**（当路径一致且 `is_dirty == False`，或用户已明确确认覆盖时）：
        - 第 1 步：通过 `execute_blender_code` 执行 `bpy.ops.wm.open_mainfile(filepath=target_blend, load_ui=False)` 重载磁盘最新模型（保留用户现有 UI 布局；**严禁**调用 `read_factory_settings()`，防止卸载 MCP 插件断连）；
        - 第 2 步：在**独立的一条** `execute_blender_code` 调用中遍历当前窗口内所有 `VIEW_3D` 视口，将 `space.region_3d.view_perspective = 'CAMERA'`（分两步避免重载后上下文句柄失效；标准代码见 [references/blender-previz-guide.md](./references/blender-previz-guide.md)）。
   - **未连接 Blender MCP 时（如纯命令行 Codex / 未开插件）**：静默跳过自动 Revert，并在交付摘要中附注一句「已在 `.blend` 中预设摄像机视角；如 Blender 已打开该文件，点击 `File → Revert` 即可刷新」。

### 步骤 5：交付成果与可选即梦配套提示词
向用户交付以下内容：
1. **成品路径**：生成的 `.mp4` 白模视频路径、可二次微调的 `.json` / `.py` 脚本路径及 `.blend` 工程路径（如已保存；无 MCP 时附一句提示手动 `File → Revert` 刷新）。
2. **关键参数摘要**：画幅、分辨率、帧率时长、角色身高与颜色映射表（例如 `红色人偶 = 1.80m 主角甲`、`白色人偶 = 1.62m 主角乙`）。
3. **视频分镜表（必给）**：用紧凑 Markdown 表格列出本次白模视频的节奏拆分（单镜头按动作节拍拆行，多镜头按镜号分行），便于用户对照 MP4 审校与在 Blender 中按帧微调（**注意**：分镜表仅供审校与预演对齐，不写入即梦 Prompt 代码块正文）：
   | 镜号 / 节拍（时段） | 帧范围 | 景别与机位运镜（起点→终点） | 角色（颜色/身高）与走位动作 | 道具环境与尾帧状态 |
   | :--- | :--- | :--- | :--- | :--- |
   | 示例：Shot 1-A（0–2.5s） | `1–60` | 45mm 侧前中全景，缓慢推进 | 蓝人偶（1.82m 男主）向前迈步；白人偶（1.63m 女主）右前方挥手 | 网格地面 + 门墙；尾帧两人相距约 1.2m |
4. **可选即梦 AI（Seedance 2.0 / 2.5 / 2.6）配套 `R2V` 提示词**（若用户准备直接喂给即梦使用）：协同调用 `sd-director`（[../sd-director/SKILL.md](../sd-director/SKILL.md)），严格按标准结构化标签格式输出——在首行 `【参考映射】` 一次性绑定 `@视频1 = 白模预演参考`（写明**禁止迁移方块低模外观、颜色、眼带与网格地面**，仅复用走位、动作节奏与运镜轨迹）及各 `@图片` 角色名，后文一律直接用素材名指代，绝不重复写 `@素材`！

## 3. 按需查阅参考文档与协同 Skill

- **使用指南、输入模板、4 套导出档位速查与常用控制短语**（仅在用户主动索要白模使用说明/帮助/输入模板时查阅并展示，绝不自动弹出）：[references/onboarding.md](./references/onboarding.md)
- **JSON Spec 完整字段、Python `blocky_rig` API、坐标与旋转符号规范、参考图转坐标指南**：[references/blender-previz-guide.md](./references/blender-previz-guide.md)
- **4 套可直接运行的场景 Spec / 脚本范例 + 配套即梦 `R2V` 提示词**：[examples/scene-specs.md](./examples/scene-specs.md)
- **跨 Skill 协同**：
  - 需要把渲染好的白模 `.mp4` 写成即梦 `@视频1` 完整 `R2V / V2V` 成片提示词，或参考专业运镜起点→终点与焦段透视时，协同调用 `sd-director`（[../sd-director/SKILL.md](../sd-director/SKILL.md) / [camera-optics.md](../sd-director/references/camera-optics.md)）
