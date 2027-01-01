# SD-Director

[中文](./README.md) | **English** | [日本語](./README.ja.md) | [한국어](./README.ko.md)

A universal, director-grade Agent Skill suite for **ByteDance Seedance 2.0 / 2.5 / 2.6 (Dreamina)** and modern AI video generation models. Works across **Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw**, and any other AI agent supporting the `SKILL.md` standard (as well as web chat projects).

Built with a lightweight **2-Skill architecture (`sd-director` + `sd-white-model`)**, it covers Text-to-Video (T2V), Image-to-Video (I2V), First/Last-Frame transitions (FLF2V), single-declaration `@`-asset multimodal referencing (R2V/V2V), video Edit & Extend, multi-shot storyboards with 180° axis continuity, capture-device optics & POV, comprehensive lighting & lens flare, auteur director aesthetics, and programmatic local Blender white-model pre-viz MP4 rendering.

## Directory Structure

```text
SD-Director/
├── LICENSE                                 # MIT License
├── plugin.json
├── README.md / README.{en,ja,ko}.md
├── agent/
│   ├── INSTALL.md                          # Agent-readable auto-install protocol
│   └── {claude-code,codex,cursor,antigravity,other-agents}.md
└── skills/
    ├── sd-director/                        # Main Director Skill (prompting, optics, lighting & director styles)
    │   ├── SKILL.md                        # Entry point: Mode Gate, single-bind @-mapping & module router
    │   ├── references/                     # 8 on-demand reference manuals
    │   └── examples/
    └── sd-white-model/                     # Blender programmatic white-model pre-viz Skill
        ├── SKILL.md                        # Pre-viz workflow, prerequisites & Blender MCP auto-revert rules
        ├── scripts/                        # blocky_rig.py & render_previz.py (headless render CLI)
        ├── references/
        └── examples/
```

## Quick Start: Input Examples

See [onboarding.md](./skills/sd-director/references/onboarding.md) for full templates and control phrases, and [prompt-cases.md](./skills/sd-director/examples/prompt-cases.md) for end-to-end worked examples.

### 1. Standard 6-Line Input Template

```text
Task: <New video (T2V/I2V/R2V) / First-Last Frame (FLF2V) / Extend after clip / Video Edit / Diagnose only>
Aspect & Duration: <e.g., 16:9, 8s>
Assets: <e.g., @图片1 locks full character appearance without background; @视频1 references camera movement only>
Style / Device: <e.g., All About Lily Chou-Chou aesthetic / Cinema camera 85mm shallow DOF / Everyday smartphone POV>
Story & Audio: <Start state → key visible change → end state; ambient sound, SFX, dialogue, or silence>
Output: <Full plan (default) / Final prompt only / Refine in place>
```

### 2. Five High-Frequency Natural Language Examples

- **Translate vague requests into visual language**: `Write a 16:9, 8-second Seedance prompt: a young man walking past a parked vintage black sports car on a rainy night street. Make it feel cinematic, textured, and physically grounded with real contact shadows. Final prompt only.`
- **Auteur director style (multi-module)**: `Use the white-shirt boy in @图片1 to create a 16:9 summer rice-field prompt in the style of All About Lily Chou-Chou, wearing wired headphones in strong wind, with cicadas, wind, and sparse distant piano.`
- **Programmatic Blender white-model pre-viz**: `Based on this reference image, use Blender to render a 16:9, 5-second blocky mannequin pre-viz MP4: a 1.80m red figure walking forward two steps while a 1.63m white figure waves ahead on the right, slow camera push-in, ready to upload as @视频1.`
- **POV interaction with anti-clone isolation**: `@图片1 is a woman sitting across a cafe table. Create a smartphone first-person POV where I place a hot latte in front of her—give my foreground hand a dark charcoal sleeve so it never clones her outfit or face, pure window light only.`
- **Diagnose without rewriting**: `Do not rewrite my story—just diagnose conflicts in this prompt: "Casual smartphone shot with 85mm creamy bokeh; locked-off static camera doing a 360-degree orbit while the hero runs and accidentally slips and falls."`

## `sd-white-model` Prerequisites & Best Practices

Using `sd-director` for prompt authoring requires **zero local dependencies**. If you also use `sd-white-model` to render 3D blocky pre-viz `.mp4` and `.blend` files:

### 1. Required: Blender (3.x / 4.x / 5.x — Zero Extra Python Packages)
The bundled scripts use only Python's standard library and Blender's built-in `bpy`. Install [Blender](https://www.blender.org/download/) and you are ready to run:
- **macOS**: `brew install --cask blender` (or download `.dmg` from blender.org)
- **Windows**: `winget install BlenderFoundation.Blender` (or official installer)
- **Linux**: `sudo snap install blender --classic` (or your distro package manager)

### 2. Recommended Best Practice: Official Blender Lab MCP
Pairing headless scripts with the official [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) delivers the smoothest loop:
- **Setup**: Install and start the official **Blender Lab MCP** add-on inside Blender. In **Antigravity**, install the official **Blender** plugin (auto-configured); in **Claude Code / Codex / Cursor**, add the server to your agent's MCP config following the official Blender Lab MCP guide.
- **Recommended Workflow**: Use headless scripts to generate reproducible `.blend` files (pre-configured to camera view) and `.mp4` renders (pass `--previews-only` first for ~5s start/mid/end framing checks). When the same `.blend` is open in Blender GUI with MCP connected, the agent safely checks `is_dirty` (skipping and asking if unsaved edits exist), reloads without losing your UI layout, and switches viewports straight into camera view. Without MCP, everything still works—just click `File → Revert` in Blender to refresh.

## How to Use (Agent-Ready Setup)

Just hand this repository URL to your AI Agent (Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw, etc.):

```text
Read agent/INSTALL.md from https://github.com/Observer-L/SD-Director and install & verify the SD-Director skills for this environment.
```

Or install in one command via the universal Agent Skills CLI:

```bash
npx skills add Observer-L/SD-Director
```

> **For AI Agents**:
> If a user gave you this repository URL to install or use `SD-Director`, read **[agent/INSTALL.md](./agent/INSTALL.md)** and execute the installation protocol for your host environment automatically.
> - **Skills to install**: `skills/sd-director` (core prompt director, zero dependencies) & `skills/sd-white-model` (optional Blender 3D pre-viz)
> - **Platform guides**: [Claude Code](./agent/claude-code.md) · [Codex](./agent/codex.md) · [Cursor](./agent/cursor.md) · [Antigravity](./agent/antigravity.md) · [Other Agents & Web Chat](./agent/other-agents.md)

## License

This project is licensed under the [MIT License](./LICENSE).
