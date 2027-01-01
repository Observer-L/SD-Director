# Claude Code Setup (`SD-Director`)

> Agent-readable installation instructions for **Claude Code**.

## Option A: One-Line CLI
```bash
npx skills add Observer-L/SD-Director
```

## Option B: Git Clone + Symlink (Recommended for Easy `git pull` Updates)

### Global Install (All Projects)
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
mkdir -p ~/.claude/skills
ln -sfn ~/SD-Director/skills/sd-director ~/.claude/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model ~/.claude/skills/sd-white-model
```

### Project-Local Install
```bash
mkdir -p .claude/skills
ln -sfn ~/SD-Director/skills/sd-director .claude/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model .claude/skills/sd-white-model
```

## Verify
```bash
head -n 3 ~/.claude/skills/sd-director/SKILL.md ~/.claude/skills/sd-white-model/SKILL.md
```
Expected: `name: sd-director` and `name: sd-white-model`.

## Usage & Optional Blender MCP
- Start a new Claude Code session; describe your Seedance / Dreamina video prompt naturally or run `/sd-director`.
- For `sd-white-model` best practice (live auto-revert + camera view in Blender GUI), install Blender 3.x–5.x and configure the official [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) in Claude Code's MCP settings.
