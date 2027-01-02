# Blender 白模预演参考手册（JSON Spec、Python API 与即梦对接）

> 面向 Antigravity / Codex / Claude Code / Cursor 等 Coding Agent 的程序化 Blender 预演速查手册。内置脚本位于 `../scripts/blocky_rig.py` 与 `../scripts/render_previz.py`。

---

## 零、依赖安装与最佳实践速查

### 1. 必选依赖：Blender（零额外 Python 包依赖）
`blocky_rig.py` 与 `render_previz.py` 仅使用 Python 标准库与 Blender 内置 `bpy`，安装 Blender（3.x / 4.x / 5.x）后即可开箱运行：
- **macOS**：`brew install --cask blender`（或从 https://www.blender.org/download/ 下载 `.dmg`）
- **Windows**：`winget install BlenderFoundation.Blender`（或官网安装包）
- **Linux**：`sudo snap install blender --classic`（或发行版包管理器 / 官网 tar.xz）

### 2. 推荐进阶依赖：官方 Blender Lab MCP
- **获取地址**：https://www.blender.org/lab/mcp-server/
- **安装与启用**：在 Blender 的 `Preferences → Add-ons` 安装并启用官方 **Blender Lab MCP** 插件并点击启动；Antigravity 用户安装官方 **Blender** 插件即可自动完成配置，Claude Code / Codex / Cursor 用户按官方文档填入 MCP 配置。
- **最佳实践工作流（无头脚本 + 实时 GUI 联动）**：
  1. 用 `render_previz.py --previews-only --save-blend previz.blend` 快速出首/中/尾三帧预览图并生成带摄像机视角预设的 `.blend`；
  2. 若 Blender GUI 已打开该 `previz.blend` 且已连上 MCP，Agent 会自动核对 `is_dirty`（有未保存改动时跳过提醒）、安全 `open_mainfile(..., load_ui=False)` 并切入摄像机视角，方便你所见即所得微调；
  3. 构图与走位确认无误后，去掉 `--previews-only` 输出最终 H.264 `.mp4`，并搭配 `sd-director` 生成即梦 `R2V` 提示词。

---

## 一、坐标系与人体朝向约定（严防反方向与反关节）

- **世界坐标**：`+Y` 为角色默认正面朝向，`+X` 为角色右侧，`+Z` 竖直向上，地面在 `Z = 0.0`。
- **`facing_deg`（绕 Z 轴朝向角）**：
  - `0`：面朝 `+Y`（远离默认 `-Y` 侧相机，向右前/远景走）
  - `90`：面朝 `-X`（向左）
  - `-90`：面朝 `+X`（向右）
  - `180`：面朝 `-Y`（正对 `-Y` 侧相机）
- **`pose_character()` 直观角度符号（已封装镜像，写左右手不会写反）**：
  - `torso_pitch`：`+` 前倾，`-` 后仰；`torso_yaw`：`+` 左转，`-` 右转
  - `head_pitch`：`+` 低头，`-` 抬头；`head_yaw`：`+` 左看，`-` 右看
  - `shoulder_L_pitch` / `shoulder_R_pitch`：`+` 手臂前摆，`+90` 平举向前，`+130` 高举挥手；`-` 后摆
  - `shoulder_L_roll` / `shoulder_R_roll`：`+` 手臂向身体外侧抬起（左右已自动镜像）
  - `elbow_L_bend` / `elbow_R_bend`：`+` 手肘自然向前弯曲（`0` 伸直，`90` 直角）
  - `hip_L_pitch` / `hip_R_pitch`：`+` 抬腿向前迈步，`-` 向后蹬腿
  - `knee_L_bend` / `knee_R_bend`：`+` 膝盖自然向后弯曲（`0` 伸直，`90` 坐姿）
  - `ankle_L_pitch` / `ankle_R_pitch`：`+` 勾脚尖，`-` 绷脚背

---

## 二、JSON Scene Spec 完整字段速查（供 `render_previz.py` 使用）

```json
{
  "render": {
    "preset": "balanced",      // 预设档位："balanced"(默认，EEVEE 540p/24fps 画质速度均衡) | "fast"(Workbench 480p/16fps ~1秒草稿) | "quality"(EEVEE 720p/24fps 高清) | "cpu-fast"(Cycles CPU 480p/16fps 快渲)
    "aspect": "16:9",          // 支持 "16:9" / "9:16" / "1:1" / "4:3" / "3:4" / "21:9"，自动匹配对应 preset 分辨率档位
    "duration_sec": 5.0,       // 时长（秒），默认 5.0
    "resolution": [960, 540],  // 可选：显式覆盖宽高（省略时由 preset + aspect 自动决定）
    "fps": 24,                 // 可选：显式覆盖帧率（如改 16 可再提速 ~33%）
    "engine": "EEVEE",         // 可选：显式覆盖引擎 "EEVEE" | "WORKBENCH" | "CYCLES"（macOS 沙盒无 Metal 时自动安全回退 CYCLES CPU）
    "samples": 6,              // 可选：显式覆盖采样数（EEVEE 4~8、CYCLES CPU 4~12）
    "denoise": true,           // 可选：仅 CYCLES 生效，false 可在纯 CPU 下大幅提速（有轻度噪点）
    "ffmpeg_preset": "REALTIME" // 可选：H.264 编码速度 "REALTIME"(最快) | "GOOD"(体积更小) | "BEST"
  },
  "environment": {
    "style": "grid",           // "grid"(1米方格地面，运镜和步速最直观) | "studio"(纯灰白地面) | "podium"(图1同款白台座)
    "bg_color": "#DCE1EA",     // 可选背景色
    "floor_color": "#E6E9F0",  // 可选地面色
    "grid_color": "#B4BDCB",   // 可选网格线色
    "podium_size": [2.2, 2.2, 0.25] // 仅 style="podium" 生效，台面顶面自动对齐 Z=0
  },
  "props": [
    {
      "kind": "box",           // "box" | "cylinder" | "sphere" | "table" | "chair" | "doorway" | "car"
      "name": "Desk",
      "location": [0.0, 1.5, 0.0],
      "rotation_z_deg": 0,
      "size": [1.4, 0.7, 0.75],
      "color": "#DCE0E8"
    }
  ],
  "characters": [
    {
      "name": "ActorA",
      "height_m": 1.80,        // 身高（米），脚底到头顶精确等于 height_m
      "color": "red",          // 预设名: white/clay/grey/red/blue/cobalt/yellow/green/orange/purple/pink/cyan/charcoal 或 "#RRGGBB"
      "accent_color": "#0F2458", // 可选：正面眼带与胸条颜色（不填自动根据身体颜色选高对比色）
      "location": [0.0, 0.0, 0.0],
      "facing_deg": 0,
      "motion": {
        "type": "walk",        // "walk" | "run" | "idle" | "wave" | "point" | "turn" | "sit"
        "start_frame": 1,
        "end_frame": 120,
        "step_hz": 1.65,       // walk/run 专用：步频
        "speed_mps": 1.2,      // walk/run 专用：省略时按身高自动匹配防滑步速度
        "in_place": false,     // true 时原地踏步（如台座展示）
        "hand": "R",           // wave/point 专用："L" 或 "R"
        "turn_deg": 90,        // turn 专用：正值左转，负值右转
        "seat_height_m": 0.45  // sit 专用：坐垫高度
      },
      "keyframes": [           // 可选：叠加或完全自定义任意帧姿态
        { "frame": 1, "head_yaw": 0, "shoulder_R_pitch": 0 },
        { "frame": 60, "head_yaw": -20, "shoulder_R_pitch": 90, "elbow_R_bend": 20 }
      ]
    }
  ],
  "camera": {
    "start_pos": [3.0, -3.5, 1.6],
    "start_target": [0.0, 0.5, 0.95],
    "end_pos": [2.2, -2.2, 1.5],     // 省略时为固定机位
    "end_target": [0.0, 1.0, 0.95],  // 省略时锁定 start_target
    "lens_mm": 45,
    "orbit_deg": 0                   // 非 0 时绕 target 做平滑圆弧环绕（度）
  }
}
```

---

## 三、从参考图片反推 Blender 场景的实用技巧

当用户发来一张参考图（照片、分镜草图或概念图），要求做成简单白模视频时，按以下经验值快速估算坐标：
1. **构图与机位距离**：
   - **全身中全景（含脚与头顶留白）**：`50mm` 镜头距主体约 `3.8–4.8m`；`35mm` 约 `2.8–3.5m`；相机高度 `Z ≈ 0.55–0.85 * H`（约 `1.0–1.5m`）。
   - **半身中景**：`50mm` 距主体约 `2.0–2.5m`，`target.z ≈ 0.72 * H`（胸口到颈部高度）。
   - **低角度仰拍**：相机 `Z ≈ 0.35–0.60m`，`target.z ≈ 0.65 * H`。
   - **高角度微俯拍**：相机 `Z ≈ 2.2–3.2m`，`target.z ≈ 0.50 * H`。
2. **身高参考默认值**：
   - 成年男性默认 `1.78–1.82m`；成年女性默认 `1.63–1.68m`；青少年 `1.55–1.70m`；儿童 `1.10–1.30m`；如用户指定具体身高（如 `1.72m`、`1.90m`），严格按指定值写入 `height_m`。
3. **颜色分配铁律（多人严禁同色，防即梦识别为同一人分身）**：
   - **单人纯白模预演**：默认 `color: "white"`（或按用户要求指定 `red` / `grey` 等）。
   - **双人及多人预演（硬性禁止同色/近色）**：**绝对不能让两名及以上人物模型使用相同或相近颜色**（例如两个白人或两个灰人），否则即梦 AI 极易把 `@视频1` 中的多人误判为“同一个人的多个分身”。必须按高对比度分配互不相同的纯色（内置推荐序列：`red` → `blue` → `yellow` → `green` → `purple` → `orange` → `cyan` → `pink` → `white` → `charcoal`），在即梦 `R2V` 提示词里直接按颜色精准映射身份（例如：`@视频1 中的红色人偶动作与走位映射到 @图片1 男主，蓝色人偶映射到 @图片2 女主`）。
   - **内置程序护栏**：`render_previz.py` 在建人前会自动调用 `br.ensure_distinct_character_colors()` 校验所有人物的 sRGB 色差距离；一旦发现重复或过于接近的颜色，会自动改派下一个高对比度未用色并在终端输出 `COLOR_GUARDRAIL` 提示。自定义 Python 脚本可直接调用 `br.pick_distinct_color(used_colors)` 或 `br.ensure_distinct_character_colors(char_list)`。

---

## 四、沙盒运行与渲染加速建议

1. **通用命令模板（支持 `--preset` 与单项 CLI 覆盖）**：
   - **macOS Metal GPU 优先（非沙盒单条直调，便于前缀 Always Allow）**：
     ```bash
     /Applications/Blender.app/Contents/MacOS/Blender \
       --background --factory-startup \
       --python skills/sd-white-model/scripts/render_previz.py -- \
       --spec scene.json \
       --output previz.mp4 \
       --preset balanced \
       --preview-dir ./previews
     ```
   - **沙盒 / 无 GPU 降级模板**（用户拒绝非沙盒或显式选用 `--preset cpu-fast` 时，前缀加 `BLENDER_USER_RESOURCES=/tmp/blender_user`）：
     ```bash
     BLENDER_USER_RESOURCES=/tmp/blender_user \
       /Applications/Blender.app/Contents/MacOS/Blender \
       --background --factory-startup \
       --python skills/sd-white-model/scripts/render_previz.py -- \
       --spec scene.json \
       --output previz.mp4 \
       --preset balanced \
       --preview-dir ./previews
     ```
   - 优先级：**CLI 命令行参数 > JSON 显式字段 > `preset` 默认值**。当显式传入 `--preset` 时，会整体覆盖 JSON 中的画质/速度字段（同时保留 `aspect` 与 `duration_sec`，并自动按新帧率换算动作/关键帧帧号），方便同一份 `scene.json` 先 `--preset fast` 1 秒看动线、定稿后 `--preset balanced` 或 `--preset quality` 出片。
   - 支持的单项覆盖参数：`--engine EEVEE|WORKBENCH|CYCLES`、`--resolution 854x480`、`--fps 16`、`--samples 6`、`--denoise` / `--no-denoise`、`--ffmpeg-preset REALTIME|GOOD|BEST`。
2. **4 套内置预设实测参考（5 秒双人交互场景，Apple M1 Pro + Blender 5.3）**：
   | 预设 (`preset`) | 引擎 | 分辨率 (16:9) · 帧率 | 核心优化 | 实测 5s 耗时 | 适用场景 |
   | :--- | :--- | :--- | :--- | :--- | :--- |
   | **`fast`** | `WORKBENCH` | `854×480` · 16fps | `FXAA` + 几何网格线 + 明亮 Studio 光 + `REALTIME` | **约 1 秒** | 极速看走位/运镜草稿、批量生成 |
   | **`balanced`（默认）** | `EEVEE` | `960×540` · 24fps | `6spp` + 关光追 + 辅光关阴影 + `REALTIME` | **约 15–19 秒**（改 `--fps 16` 约 9 秒） | **日常主力推荐**：画质、网格与速度均衡 |
   | **`quality`** | `EEVEE` | `1280×720` · 24fps | `16spp` + 720p + 全光阴影 + `GOOD` | **约 50 秒** | 高清成片展示 |
   | **`cpu-fast`** | `CYCLES` CPU | `854×480` · 16fps | `4spp` + 直射光 + 快速降噪 + 持久化缓存 | **约 55–80 秒**（加 `--no-denoise` 约 35 秒） | 无 GPU / 受限沙盒环境兜底 |
   - **沙盒自动兜底**：若在禁用 Metal 的 macOS 沙盒内调用 `balanced`/`fast`/`quality`，脚本会无崩溃探测 GPU 不可用并自动回退到优化版 `CYCLES CPU`；首次校验构图也可先加 `--previews-only` 在几秒内出首/中/尾 3 张图。

---

## 五、建模完成后自动 Revert 与进入摄像机视角（MCP 联动规范）

1. **脚本保存 `.blend` 前写入摄像机视角（所有环境通用）**：
   - `render_previz.py --save-blend` 与自定义脚本中的 `br.save_blend(path, camera_view=True)` 都会在写出 `.blend` 前调用 `br.set_viewport_camera_view()`，确保无论是双击打开还是手动 `File → Revert` 均直接落位主摄像机视角。
2. **当 Agent 已连接 Blender MCP（`blender_blender`）且目标 `.blend` 已在 Blender GUI 中打开时**，按以下 3 步安全执行：
   - **第 1 步（检测路径与未保存状态）**：先用 `get_blendfile_summary_path_info` 或下方代码核对是否为同一文件以及是否存在未保存修改：
     ```python
     import os, bpy
     target = os.path.realpath("<保存的.blend绝对路径>")
     current = os.path.realpath(bpy.data.filepath) if bpy.data.filepath else ""
     result = {
         "same_file": bool(current) and current == target,
         "is_dirty": bool(bpy.data.is_dirty),
         "current": current,
     }
     ```
     - 若 `same_file == False`：直接跳过，不打断用户当前工程。
     - 若 `same_file == True` 且 `is_dirty == True`：**跳过自动 Revert**，提醒用户该 `.blend` 存在未保存的手动改动，请用户确认是否放弃改动后再 Revert。
   - **第 2 步（安全重载，仅当 `same_file == True` 且 `is_dirty == False` 或用户已确认覆盖）**：
     ```python
     import bpy
     bpy.ops.wm.open_mainfile(filepath="<保存的.blend绝对路径>", load_ui=False)
     result = {"reloaded": True}
     ```
     > 注意：使用 `load_ui=False` 可在完整重载场景数据的同时保留用户现有窗口布局；**严禁**调用 `read_factory_settings()`，以免卸载 MCP 插件断连。
   - **第 3 步（独立一次 `execute_blender_code` 切入摄像机视角，防止重载后上下文句柄失效）**：
     ```python
     import bpy
     scene = bpy.context.scene
     if scene.camera is None:
         for obj in scene.objects:
             if obj.type == "CAMERA":
                 scene.camera = obj
                 break
     updated = 0
     for window in bpy.context.window_manager.windows:
         for area in window.screen.areas:
             if area.type == "VIEW_3D":
                 for space in area.spaces:
                     if space.type == "VIEW_3D" and space.region_3d is not None:
                         if getattr(space, "use_local_camera", False) and scene.camera is not None:
                             space.camera = scene.camera
                         space.region_3d.view_perspective = "CAMERA"
                         updated += 1
     result = {"camera": scene.camera.name if scene.camera else None, "viewports_switched": updated}
     ```

---

## 六、对话交付【视频分镜表】与即梦 AI（Seedance 2.0 / 2.5 / 2.6）配套写法

### 1. 标准【视频分镜表】交付模板（供用户对照 MP4 与 Blender 时间轴微调）

| 镜号 / 节拍（时段） | 帧范围 | 景别与机位运镜（起点→终点） | 角色（颜色/身高）与走位动作 | 道具环境与尾帧状态 |
| :--- | :--- | :--- | :--- | :--- |
| **节拍 1（0–2.5s）** | `1–60` | 45mm 侧前中全景，机位匀速前推 | 蓝人偶（1.82m 男主）沿 +Y 稳步走近；白人偶（1.63m 女主）右前方站立招手 | 网格地面 + 门洞背墙；蓝人偶行至中景位 |
| **节拍 2（2.5–5.0s）** | `61–120` | 持续缓推落位至双人中景 | 蓝人偶停步面向白人偶；白人偶放下右手保持对视 | 两人面对面停稳，尾帧留足头顶与脚底余量 |

> 注：视频分镜表仅用于对话交付审校与 Blender 帧位核对；下方即梦 Prompt 代码块正文依然严格遵守「正文禁写绝对时间戳」与「`@素材` 仅在首行 `【参考映射】` 出现一次」铁律。

> **白模与提示词层的手持分工建议**：Blender 白模 `@视频1` 应保持平滑可控，只负责人物调度、步速节奏与主运镜起点→终点（**不要**在白模里叠加高频手持噪声或虚焦，以免干扰即梦识别关节与动作）；若成片需要真实手持呼吸、重型肩扛微颤、手动变焦微过冲或前景先吃焦，统一放到 `sd-director` 的文字 Prompt 层叠加（详见 [pov-handheld.md](../../sd-director/references/pov-handheld.md)）。

### 2. 将 Blender 白模 `.mp4` 接入即梦 AI 配套写法

把渲染出的 `.mp4` 上传至即梦作为 `@视频1`，搭配真实人物/场景参考图 `@图片1` 使用 **R2V（全能参考）** 时，务必在首行 `【参考映射】` 一次性指定好素材名与**禁止迁移方块人偶材质与颜色**的边界，后文一律直接用素材名指代（不再重复写 `@图片1`/`@视频1`）：

```text
【参考映射】@图片1 = 真实主角（锁定完整外貌、发型与穿搭，不继承原图背景）；@视频1 = 白模预演参考（红色方块人偶对应真实主角，仅复刻走位路径、转身朝向、肢体动作节奏与相机运镜轨迹，严禁迁移方块低模造型、红色色块、深色眼带与网格地面）
【主体】真实主角立于场景之中，写实自然
【动作】真实主角严格复刻白模预演参考中红色人偶的走位路径、步伐速度、停步节奏与抬手手势变化，动作自然真实流畅
【场景】<替换为真实目标场景，如：雨后黄昏的城市街角咖啡馆外>
【镜头】完全复刻白模预演参考的机位高度、焦段透视与缓慢推进运镜轨迹
【光影】<替换为真实目标光影，如：柔和黄昏自然侧逆光>
【声音】<替换为真实目标声景>
【约束】彻底消除白模预演参考中的三维白模方块质感、深色眼带条纹与网格参考线，画面呈真实电影实拍质感，真实主角五官与手指结构自然，无闪烁无重影
```
