# Other Agents & Web Chat Setup (`SD-Director`)

> Agent-readable installation instructions for **OpenClaw, Windsurf, Cline, GitHub Copilot**, generic `SKILL.md` agents, and **Web LLMs** (ChatGPT / Claude / Gemini).

## 1. Generic Agent Skills Compatible Tools (`.agents/skills/`)
Most modern coding agents discover skills under `.agents/skills/` (project-local) or their native global `skills/` folder:
```bash
git clone https://github.com/Observer-L/SD-Director.git ~/SD-Director
mkdir -p .agents/skills
ln -sfn ~/SD-Director/skills/sd-director .agents/skills/sd-director
ln -sfn ~/SD-Director/skills/sd-white-model .agents/skills/sd-white-model
```
Or install via the universal CLI:
```bash
npx skills add Observer-L/SD-Director
```

## 2. Windows Without Symlink Privileges
If `ln -s` / `mklink` is unavailable, copy both directories instead:
```powershell
git clone https://github.com/Observer-L/SD-Director.git $HOME\SD-Director
Copy-Item -Recurse -Force $HOME\SD-Director\skills\sd-director <TARGET_SKILLS_DIR>\sd-director
Copy-Item -Recurse -Force $HOME\SD-Director\skills\sd-white-model <TARGET_SKILLS_DIR>\sd-white-model
```

## 3. Web Chat LLMs (ChatGPT Projects / Claude Projects / Gemini Gems)
1. Paste `skills/sd-director/SKILL.md` into your Project / Gem **System Instructions**.
2. Upload the manuals from `skills/sd-director/references/` (and optionally `skills/sd-director/examples/`) as Project Knowledge files.
3. Describe your video scene naturally—the model will follow the structured tag format and `@`-asset single-binding rules automatically.

> Note: `sd-white-model` requires a local coding agent with shell access and Blender 3.x–5.x; it is not applicable to browser-only web chat.
