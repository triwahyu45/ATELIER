---
name: ATELIER
description: Headless Blender 4.5+ 3D PBR, bpy Python scripting, and physics-driven cinema studio combining Persistent Virtual Studio .blend sets (moody softbox + shallow DoF), CAD-to-Blender PBR cutaway shading (from FORGE STEP/OBJ/glTF), Python/NumPy-to-bpy 60fps trajectory animation, and transparent render handoff to STUDIO/DIRECTOR.
---

# Atelier — Headless Blender 4.5+ PBR & `bpy` Studio

Code-driven photorealistic 3D rendering studio using Blender `bpy` in headless CLI mode — bridging **FORGE** (parametric CAD) and **STUDIO** / **DIRECTOR** (compositing & motion graphics).

---

## Verified Local CLI Path & 3D Triangle

- **Blender 4.5+ Headless CLI**:
  ```powershell
  & "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" --background --python render_scene.py
  ```
- **3D Production Triangle**:
  1. **`FORGE`** (FreeCAD): Author exact mechanical/cutaway parts & export watertight `.obj` / `.glb` / `.stl`.
  2. **`ATELIER`** (Blender `bpy`): Pick/fetch CC0 `.glb`/HDRIs via `kura` MCP (`KURA`), load into **1 Persistent Virtual Studio Set**, apply PBR materials (anisotropic copper, matte rubber, glass/water), rig `f/2.8` shallow DoF + top softbox lighting, import `Python/NumPy` 60fps JSON trajectories, render Cycles/EEVEE frames, and register any newly exported `.glb` props back into `KURA` (`save_asset` / `revise_asset`).
  3. **`STUDIO` + `SONIC`**: Composite 2D HUD callout pins, LaTeX equations, charts, subtitles, and `-14 LUFS` audio.

---

## Core Workflows (`references/bpy-studio-and-physics.md`)

- **Persistent Virtual Studio Workbench**: Build once, swap only the hero prop collection per episode (`STUDIO-BENCH` moody studio or workshop pegboard).
- **Physics-First `NumPy -> bpy` Keyframing**: Drive object transforms, joint rotations, and shader emissions from `Python/NumPy` simulation JSON at `24/30/60 fps`.
- **Transparent / Pass Handoff**: Render `RGBA` PNG sequences (`film_transparent = True`) or clean MP4 plates for 2D HUD overlay in Remotion/FFmpeg.

---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before running any full multi-frame animation render:
1. Render **1–2 low-sample preview frames** (`samples=32`, `resolution_percentage=50`) and inspect them visually via `read_file` for framing, DoF focus, clipped geometry, and lighting contrast.
2. Fix any defect in the `bpy` script before launching the full production render.
