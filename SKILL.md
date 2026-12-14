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

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill ATELIER --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[ATELIER] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
