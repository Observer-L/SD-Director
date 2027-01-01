# Antigravity Setup (`SD-Director`)

> Agent-readable installation instructions for **Antigravity**.

## Option A: Register Parent `skills/` in `skills.json` (Recommended)

Clone the repository once:
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
```

Add `~/SD-Director/skills` to `~/.gemini/config/skills.json` (merge into existing `entries` array if the file already exists; **never overwrite other existing entries**):
```json
{
  "entries": [
    {
      "path": "~/SD-Director/skills"
    }
  ]
}
```
Both `sd-director` and `sd-white-model` are discovered automatically in new sessions.

## Option B: Symlink Individual Skills
```bash
mkdir -p ~/.gemini/config/skills
ln -sfn ~/SD-Director/skills/sd-director ~/.gemini/config/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model ~/.gemini/config/skills/sd-white-model
```

## Verify
Confirm both `~/SD-Director/skills/sd-director/SKILL.md` (`name: sd-director`) and `~/SD-Director/skills/sd-white-model/SKILL.md` (`name: sd-white-model`) exist, and `~/.gemini/config/skills.json` parses as valid JSON.

## Optional Blender MCP (Best Practice for `sd-white-model`)
1. Install Blender 3.x–5.x and enable the official [Blender Lab MCP](https://www.blender.org/lab/mcp-server/) add-on inside Blender.
2. In Antigravity **Plugins Manager**, install the official **Blender** plugin (client MCP wiring is automatic).
