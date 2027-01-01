# Agent Auto-Install Runbook (`SD-Director`)

> **Target Audience**: AI Coding Agents (Claude Code, OpenAI Codex, Cursor, Antigravity, OpenClaw, Windsurf, Cline, etc.) that were handed `https://github.com/Observer-L/SD-Director` by a user.

## 1. Repository Manifest (Machine-Readable)

- **Repository**: `https://github.com/Observer-L/SD-Director`
- **Skills Provided**:
  1. `skills/sd-director` (`name: sd-director`) — **Core / Required**. Seedance 2.0 / 2.5 / 2.6 (Dreamina / 即梦) & AI video prompt director (prompting, camera/POV optics, lighting, director aesthetics). **Zero local dependencies.**
  2. `skills/sd-white-model` (`name: sd-white-model`) — **Optional**. Headless Blender Python 3D blocky mannequin pre-viz MP4 generator. **Requires local Blender 3.x–5.x; optional official Blender Lab MCP for live GUI auto-revert.**
- **Universal CLI Installer**: `npx skills add Observer-L/SD-Director`

## 2. Deterministic Agent Installation Protocol

Follow these steps in order when a user asks you to install or set up this repository:

### Step 1: Identify Your Host Agent & Platform Guide
Match your current runtime environment and follow the corresponding guide:
- **Claude Code** (`~/.claude/` or `.claude/`): read [claude-code.md](./claude-code.md)
- **OpenAI Codex CLI** (`~/.codex/` or `.agents/skills/`): read [codex.md](./codex.md)
- **Cursor** (`~/.cursor/` or `.cursor/skills/`): read [cursor.md](./cursor.md)
- **Antigravity** (`~/.gemini/config/skills.json` or `~/.gemini/config/skills/`): read [antigravity.md](./antigravity.md)
- **Other Agents (OpenClaw / Windsurf / Cline / Copilot / Web Chat)**: read [other-agents.md](./other-agents.md)

### Step 2: Determine Scope & Skill Selection
- **Default scope**: Global user skills directory (unless the user asked for project-only installation).
- **Default skills**: Install **both** `sd-director` and `sd-white-model` (both are lightweight; `sd-white-model` only activates when Blender pre-viz is requested).
- If your runtime supports `npx skills`, you may run `npx skills add Observer-L/SD-Director` directly; otherwise clone once to `~/SD-Director` and symlink (or copy on Windows without symlink privileges) both skill directories into your host's skill path.

### Step 3: Clone & Link (Fallback-Safe Pattern)
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
# If ~/SD-Director already exists, run: git -C ~/SD-Director pull --ff-only
```
Then symlink `~/SD-Director/skills/sd-director` and `~/SD-Director/skills/sd-white-model` into the target path specified in your platform guide.

### Step 4: Verify Installation
Verify that both `SKILL.md` files resolve cleanly at the installed location:
- `<SKILLS_DIR>/sd-director/SKILL.md` contains `name: sd-director`
- `<SKILLS_DIR>/sd-white-model/SKILL.md` contains `name: sd-white-model`

Tell the user whether a new session / reload is needed for the skills to appear, and confirm that they can immediately invoke `sd-director` (or ask naturally for Seedance / Dreamina video prompts).

### Step 5: Optional `sd-white-model` Environment Check
Only check Blender if the user plans to use `sd-white-model`:
1. Check `blender --version` (or `/Applications/Blender.app/Contents/MacOS/Blender --version` on macOS).
2. **Do not** download or install Blender silently. If missing, give the user the install command for their OS:
   - macOS: `brew install --cask blender`
   - Windows: `winget install BlenderFoundation.Blender`
   - Linux: `sudo snap install blender --classic`
   - Download: https://www.blender.org/download/
3. **Best practice (optional)**: Recommend installing the official **Blender Lab MCP** add-on (https://www.blender.org/lab/mcp-server/) so `sd-white-model` can auto-revert open `.blend` files and switch Blender GUI straight into camera view.
