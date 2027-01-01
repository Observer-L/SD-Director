# OpenAI Codex CLI Setup (`SD-Director`)

> Agent-readable installation instructions for **OpenAI Codex CLI**.

## Option A: One-Line CLI
```bash
npx skills add Observer-L/SD-Director
```

## Option B: Git Clone + Symlink

### Global Install (`~/.codex/skills/`)
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
mkdir -p ~/.codex/skills
ln -sfn ~/SD-Director/skills/sd-director ~/.codex/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model ~/.codex/skills/sd-white-model
```

### Project-Local Install (`.agents/skills/`)
```bash
mkdir -p .agents/skills
ln -sfn ~/SD-Director/skills/sd-director .agents/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model .agents/skills/sd-white-model
```

## Verify
```bash
head -n 3 ~/.codex/skills/sd-director/SKILL.md ~/.codex/skills/sd-white-model/SKILL.md
```
Expected: `name: sd-director` and `name: sd-white-model`.

## Usage & Optional Blender MCP
- Open a new Codex session and request video prompts or Blender white-model pre-viz naturally.
- For `sd-white-model` live GUI auto-revert + camera view, install Blender 3.x–5.x and connect the official [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) in Codex's MCP config.
