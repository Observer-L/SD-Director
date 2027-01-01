# SD-Director

[中文](./README.md) | **English** | [日本語](./README.ja.md) | [한국어](./README.ko.md)

A universal, director-grade Agent Skill suite for **ByteDance Seedance 2.0 / 2.5 / 2.6 (Dreamina)** and modern AI video generation models. Works across **Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw**, and any other AI agent supporting the `SKILL.md` standard (as well as web chat projects).

Built with a lightweight **2-Skill architecture (`sd-director` + `sd-white-model`)**, it covers Text-to-Video (T2V), Image-to-Video (I2V), First/Last-Frame transitions (FLF2V), single-declaration `@`-asset multimodal referencing (R2V/V2V), video Edit & Extend, multi-shot storyboards with 180° axis continuity, capture-device optics & POV, comprehensive lighting & lens flare, auteur director aesthetics, and programmatic local Blender white-model pre-viz MP4 rendering.

## Directory Structure

```text
seedance-prompt-skill/
├── .gitignore
├── LICENSE                                 # MIT License
├── plugin.json                             # "name": "sd-director"
├── README.md                               # Chinese README (default)
├── README.en.md                            # English README
├── README.ja.md                            # Japanese README
├── README.ko.md                            # Korean README
└── skills/
    ├── sd-director/                        # Main Director Skill (prompting, camera, lighting & director styles via progressive disclosure)
    │   ├── SKILL.md                        # Entry point: Mode Gate, 7-element/Storyboard/Edit, single-bind @-mapping & module router
    │   ├── references/                     # On-demand reference manuals
    │   │   ├── omni-reference.md           # Single-bind @-asset mapping, I2V/V2V/R2V/FLF2V/Edit/Extend
    │   │   ├── pitfalls.md                 # Anti-collapse stability tokens, 4 physics laws & vague-to-visual lookup table
    │   │   ├── storyboard.md               # Multi-character floor plan, 180° continuity table & shot-load guide
    │   │   ├── camera-optics.md            # Shot sizes, start→end camera paths, device optical profiles & focal length/DOF
    │   │   ├── pov-handheld.md             # First-person POV, handheld documentary, Selfie POV & anti-clone dual-track rules
    │   │   ├── lighting.md                 # Natural/studio/cinematic lighting, exposure transitions, lens flare & documentary rules
    │   │   ├── director-styles.md          # 8 auteur aesthetic recipes (Lily Chou-Chou, Iwai, Kore-eda, Wong Kar-wai, Shinkai, Wes Anderson, Villeneuve, Fincher)
    │   │   └── onboarding.md               # Usage guide, 3 input templates & quick control phrases
    │   └── examples/                       # Deduplicated high-yield example library
    │       ├── prompt-cases.md             # Curated cases: e-commerce, motion transfer, multi-shot, director styles, FLF2V, Edit/Extend & diagnostics
    │       └── pov-templates.md            # 8 practical POV templates (handheld documentary, selfie & anti-clone)
    └── sd-white-model/                     # Standalone Blender programmatic white-model pre-viz Skill (requires local Blender)
        ├── SKILL.md                        # Coding Agent workflow for generating blocky mannequin pre-viz MP4s from image/text
        ├── scripts/
        │   ├── blocky_rig.py               # Parametric articulated blocky mannequin rig (custom height/color/orientation markers/props)
        │   └── render_previz.py            # JSON-driven headless render CLI (outputs H.264 MP4 + 3 preview frames + .blend)
        ├── references/
        │   └── blender-previz-guide.md     # JSON Spec fields, coordinate rules, image-to-3D tips & Seedance @视频1 handoff
        └── examples/
            └── scene-specs.md              # 4 ready-to-run scene JSON specs & custom Python script example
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

## How to Use (Multi-Agent Setup)

First, clone the repository locally (or install directly via the universal CLI below):

```bash
git clone https://github.com/Observer-L/seedance-prompt-skill.git ~/sd-director
```

### Option 1: Universal Agent Skills CLI (Claude Code / Codex / Cursor / Windsurf, etc.)

```bash
npx skills add Observer-L/seedance-prompt-skill
```

### Option 2: Claude Code

Symlink (or copy) both skills into global `~/.claude/skills/` or project-local `.claude/skills/`:

```bash
mkdir -p ~/.claude/skills
ln -s ~/sd-director/skills/sd-director ~/.claude/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.claude/skills/sd-white-model
```

Start a new Claude Code session and ask naturally for video prompts, or invoke `/sd-director` explicitly.

### Option 3: OpenAI Codex CLI

Codex discovers skills from global `~/.codex/skills/` or project-local `.agents/skills/`:

```bash
mkdir -p ~/.codex/skills
ln -s ~/sd-director/skills/sd-director ~/.codex/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.codex/skills/sd-white-model
```

### Option 4: Cursor

Cursor supports global `~/.cursor/skills/` and project-local `.cursor/skills/` (or `.agents/skills/`):

```bash
mkdir -p ~/.cursor/skills
ln -s ~/sd-director/skills/sd-director ~/.cursor/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.cursor/skills/sd-white-model
```

### Option 5: Antigravity

Register the parent `skills` directory in `~/.gemini/config/skills.json` so both skills are discovered automatically:

```json
{
  "entries": [
    {
      "path": "~/sd-director/skills"
    }
  ]
}
```

Or symlink them individually into `~/.gemini/config/skills/`:

```bash
mkdir -p ~/.gemini/config/skills
ln -s ~/sd-director/skills/sd-director ~/.gemini/config/skills/sd-director
ln -s ~/sd-director/skills/sd-white-model ~/.gemini/config/skills/sd-white-model
```

### Option 6: Other Agents (OpenClaw / Windsurf / Cline / Copilot) & Web Chat

- **Any Agent Skills-compatible tool**: Copy or symlink `skills/sd-director` and `skills/sd-white-model` into the tool's skills folder (typically `.agents/skills/` or its native `skills/` directory).
- **Web LLMs (ChatGPT Projects / Claude Projects / Gemini Gems)**: Paste [skills/sd-director/SKILL.md](./skills/sd-director/SKILL.md) as custom instructions and attach the relevant manuals from `skills/sd-director/references/` as project knowledge files.

> **Blender Requirement**: Using `sd-director` for prompt creation requires zero local dependencies. If you also want to render programmatic 3D white-model pre-viz MP4s with `sd-white-model`, install [Blender](https://www.blender.org/) locally (supports Blender 3.x / 4.x / 5.x).

## License

This project is licensed under the [MIT License](./LICENSE).
