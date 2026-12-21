# ATELIER — Headless Blender 4.5+ PBR & `bpy` Studio

![ATELIER preview](social-preview.jpg)

AI Agent Skill for **Antigravity**, **Claude Code**, and **OpenAI Codex**. Automates Blender 4.5+ via headless `--background --python` (`bpy`) for Persistent Virtual Studio sets, CAD-to-Blender PBR cutaway renders, and `Python/NumPy`-driven 60fps physics animations.

---

## Quick Install (Claude Code / Codex / Antigravity)

Clone this skill into your agent's global or project skills directory:

| Agent | Global Install Path | Project-Local Path |
| :--- | :--- | :--- |
| **Antigravity** | Global Antigravity skills dir | `.agents/skills/ATELIER` |
| **Claude Code** | `~/.claude/skills/ATELIER` | `.claude/skills/ATELIER` |
| **OpenAI Codex** | `~/.codex/skills/ATELIER` | `.agents/skills/ATELIER` |

```bash
# Example (Antigravity / Claude Code / Codex — pick your path):
git clone https://github.com/triwahyu45/ATELIER.git ~/.claude/skills/ATELIER
```

---

## Requirements & Dependencies (For Agents)

- **Runtime / Tools**: **Blender 4.5+** (`blender.exe` / `blender`), **Python 3.10+**
- **MCP Servers**: None required (runs directly via Blender headless CLI `--background --python`)
- **Related Skills**: Pairs with [`FORGE`](https://github.com/triwahyu45/FORGE) (CAD parts), [`STUDIO`](https://github.com/triwahyu45/STUDIO) (2D HUD compositing), [`DIRECTOR`](https://github.com/triwahyu45/DIRECTOR), [`SONIC`](https://github.com/triwahyu45/SONIC) (audio), & [`TITAN`](https://github.com/triwahyu45/TITAN) (robotics sims)
- **API Keys / Secrets**: None

---

## Included Files

- `SKILL.md` — Headless Blender CLI, 3D Production Triangle, & Preview Self-Audit Gate
- `references/bpy-studio-and-physics.md` — Persistent studio rig, PBR shaders, `NumPy -> bpy` keyframing, & RGBA compositing export

## When to Trigger / Search Keywords

`atelier`, `blender`, `bpy`, `cycles`, `eevee`, `pbr`, `3d studio`, `cutaway`, `numpy to blender`, `shallow dof`

## Optional support

ARSENAL skills are free and open source under the MIT License. If you'd like to support maintenance, use [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).
