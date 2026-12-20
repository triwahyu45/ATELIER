---
name: atelier
description: Headless Blender 4.5+/5.x 3D PBR & bpy Python cinema studio for virtual softbox sets, CAD-to-Blender cutaway/exploded shading, and 60fps NumPy trajectories. Use when rendering photorealistic PBR 3D scenes or CAD animations in Blender. Do NOT use for parametric CAD modeling (use forge) or real-time browser Three.js apps (use prism).
license: MIT
compatibility: Windows/Linux/macOS with Blender 4.5+ / 5.x (BLENDER_BIN) or Python bpy
---

# Atelier — Headless Blender 4.5+ PBR & `bpy` Studio

Code-driven photorealistic 3D rendering studio using Blender `bpy` in headless CLI mode — bridging **FORGE** (parametric CAD) and **STUDIO** / **DIRECTOR** (compositing & motion graphics).

---

## Verified Local CLI Path & Blender 4.5 / 5.x Portability

- **Portable Headless CLI** (set `$BLENDER_BIN` or `blender` on `PATH`, or use `pip install bpy` in CI):
  ```powershell
  & ($env:BLENDER_BIN ?? "blender") --background --python scripts/render_scene.py -- --preview --out preview.png
  ```
- **Blender 5.0+ API Guardrail**: Always animate via `obj.keyframe_insert(...)` — avoid legacy `action.fcurves` (removed in Blender 5.0 layered actions).
- **3D Production Triangle**:
  1. **`FORGE`** (FreeCAD): Author exact mechanical/cutaway parts & export watertight `.obj` / `.glb` / `.stl`.
  2. **`ATELIER`** (Blender `bpy`): Pick/fetch CC0 `.glb`/HDRIs via `kura` MCP (`KURA`), load into **1 Persistent Virtual Studio Set**, apply PBR materials (anisotropic copper, matte rubber, glass/water), rig `f/2.8` shallow DoF + top softbox lighting, import `Python/NumPy` 60fps JSON trajectories, render Cycles/EEVEE frames, and register any newly exported `.glb` props back into `KURA` (`save_asset` / `revise_asset`).
  3. **`STUDIO` + `SONIC`**: Composite 2D HUD callout pins, LaTeX equations, charts, subtitles, and `-14 LUFS` audio.

---

## Core Workflows (`references/bpy-studio-and-physics.md`)

- **Persistent Virtual Studio Workbench**: Build once, swap only the hero prop collection per episode (`STUDIO-BENCH` moody studio or workshop pegboard).
- **8-Stage Pure-Code World-Building (`01_model` -> `08_rain`)**: Zero-download procedural architecture, `Pillow` baked decals, layered dusk/practical lighting, `Principled Volume` god-rays, glossy simulated puddle sheets, hybrid `bpy` hero acting, & 24fps breakdown wipes.
- **Physics-First `NumPy -> bpy` Keyframing**: Drive object transforms, joint rotations, and shader emissions from `Python/NumPy` simulation JSON at `24/30/60 fps`.
- **Transparent / Pass Handoff**: Render `RGBA` PNG sequences (`film_transparent = True`) or clean MP4 plates for 2D HUD overlay in Remotion/FFmpeg.

---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before running any full multi-frame animation render:
1. Render **1–2 low-sample preview frames** (`samples=32`, `resolution_percentage=50`) and inspect them visually via `read_file` for framing, DoF focus, clipped geometry, and lighting contrast.
2. Fix any defect in the `bpy` script before launching the full production render.

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

