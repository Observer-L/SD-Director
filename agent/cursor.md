# Cursor Setup (`SD-Director`)

> Agent-readable installation instructions for **Cursor**.

## Option A: One-Line CLI
```bash
npx skills add Observer-L/SD-Director
```

## Option B: Git Clone + Symlink

### Global Install (`~/.cursor/skills/`)
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
mkdir -p ~/.cursor/skills
ln -sfn ~/SD-Director/skills/sd-director ~/.cursor/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model ~/.cursor/skills/sd-white-model
```

### Project-Local Install (`.cursor/skills/` or `.agents/skills/`)
```bash
mkdir -p .cursor/skills
ln -sfn ~/SD-Director/skills/sd-director .cursor/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model .cursor/skills/sd-white-model
```

## Verify
```bash
head -n 3 ~/.cursor/skills/sd-director/SKILL.md ~/.cursor/skills/sd-white-model/SKILL.md
```
Expected: `name: sd-director` and `name: sd-white-model`.

## Usage & Optional Blender MCP
- Start a new Cursor Agent chat and ask for Seedance / Dreamina prompts or Blender white-model pre-viz.
- For `sd-white-model` live GUI auto-revert + camera view, install Blender 3.x–5.x and register the official [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) in Cursor MCP settings.
