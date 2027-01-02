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
- **Blender 5.x Verified Gotchas**:
  - Use `scene.compositing_node_group`; `CompositorNodeGlare` menu inputs use **Title Case** (`Type="Bloom"`, `Quality="High"`); `CompositorNodeAlphaOver` uses named sockets (`"Background"`, `"Foreground"`, `"Factor"`).
  - For image sequences, always set `image_user.frame_offset = start_frame - 1` so scene frame `f` maps 1:1 to `<prefix>_<f>.png`.
  - Replace removed `bmesh.ops.bisect_plane(..., use_fill=True)` with `bmesh.ops.edgeloop_fill` on `res["geom_cut"]`.
  - Split **2 View Layers** (`PropsVL` realistic PBR + shallow DoF, zero bloom; `TextVL` solid beveled 3D typography / emissive accents with selective Bloom) so realistic props stay crisp instead of hazy.
  - Never generate unrequested AI photos when pure 3D/typography is requested; keep animated UI readouts (ECG, clock, compass) physically faithful (continuous/monotonic values, no spoiler cues).
- **3D Production Triangle**:
  1. **`FORGE`** (FreeCAD): Author exact mechanical/cutaway parts & export watertight `.obj` / `.glb` / `.stl`.
  2. **`ATELIER`** (Blender `bpy`): Pick/fetch CC0 `.glb`/HDRIs via `kura` MCP (`KURA`), load into **1 Persistent Virtual Studio Set**, apply PBR materials (anisotropic copper, matte rubber, glass/water), rig `f/2.8` shallow DoF + top softbox lighting, import `Python/NumPy` 60fps JSON trajectories, render Cycles/EEVEE frames, and register any newly exported `.glb` props back into `KURA` (`save_asset` / `revise_asset`).
  3. **`STUDIO` + `SONIC`**: Composite 2D HUD callout pins, LaTeX equations, charts, subtitles, and `-14 LUFS` audio.

---

## Core Workflows (`references/bpy-studio-and-physics.md`)
- **Golden Starter**: [`templates/softbox_pbr_starter.py`](templates/softbox_pbr_starter.py) (Blender 5.x-safe softbox PBR + Bloom compositor starter).

- **Persistent Virtual Studio Workbench**: Build once, swap only the hero prop collection per episode (`STUDIO-BENCH` moody studio or workshop pegboard).
- **8-Stage Pure-Code World-Building (`01_model` -> `08_rain`)**: Zero-download procedural architecture, `Pillow` baked decals, layered dusk/practical lighting, `Principled Volume` god-rays, glossy simulated puddle sheets, hybrid `bpy` hero acting, & 24fps breakdown wipes.
- **10-Keyword Progressive Realism Ladder** (`references/bpy-studio-and-physics.md` §8): Escalate flat low-poly scenes step-by-step (`NOISE DISPLACEMENT` -> `PROCEDURAL MODELING` -> `INSTANCED FOLIAGE` -> `PBR MATERIALS` -> `SHADOW MAPPING` -> `WATER SHADER` -> `VOLUMETRIC LIGHT` -> `SKY LIGHTING` -> `PARTICLE SYSTEMS` -> `BLOOM + COLOR GRADING`) for photoreal outdoor worlds and breakdown reels.
- Use [TITAN Lagrangian RK4 trajectories](https://github.com/triwahyu45/TITAN/blob/main/references/lagrangian-hamiltonian-control.md) with verified energy drift to drive physically grounded `NumPy -> bpy` robot joint animation.
- **Physics-First `NumPy -> bpy` Keyframing**: Drive object transforms, joint rotations, and shader emissions from `Python/NumPy` simulation JSON at `24/30/60 fps`.
- **Note-Synced 3D Instrument Visualizer** ([`references/note-synced-3d-instrument-visualizer.md`](references/note-synced-3d-instrument-visualizer.md)): Audio/MIDI note JSON → automated bow/string/key lighting, acoustic stop-length markers, 3-cam macro sweeps, & scrolling notation overlay (zero manual keyframes).
- **Real-City OSM + Overture Maps → Blender Pipeline** ([`references/real-city-osm-overture-pipeline.md`](references/real-city-osm-overture-pipeline.md), [`templates/osm_city_height_helper.py`](templates/osm_city_height_helper.py)): `v01` OSM base → `v02` Overture blank-block fill (dedup + ODbL attribution) → `v03` photo-referenced procedural `bpy` landmarks + `9:16` corkboard split-strip presentation.
- **Mechanical Failure → Fix 3D Explainers** ([`references/mechanical-failure-fix-explainer.md`](references/mechanical-failure-fix-explainer.md), [`templates/ackermann_kinematics_check.py`](templates/ackermann_kinematics_check.py)): naive build → physical failure trace → wooden-block swap → ICR/vector proof rig → color-coded payoff on a bright tiled lab studio (pairs with `FORGE` & `TITAN`).
- **3D Robotics & Hardware Reveal Cinema Pipeline** ([`references/hardware-reveal-cinema-pipeline.md`](references/hardware-reveal-cinema-pipeline.md)): Blender 5.x `AgX` + `CompositorNodeTree` + `anim_utils` channelbags, near-black studio (`visible_glossy=False` + floor bounce + dual rim spots), occlusion-aware DAG explode + 9:16 `visible_fov` auto-framing, `log(dist)` one-take spline + `settle()`, **live-action-to-Blender showroom match-cut + neon digit morph infinite loop**, and atomic resumable 16-bit PNG 5-stage preview ladder.
- **Liquid, Water Droplet & Seamless Loop Recipes** ([`references/liquid-water-fluid-loop-recipes.md`](references/liquid-water-fluid-loop-recipes.md)): Blender 5.3.1 verified `Glass BSDF` (`IOR=1.333`) + thin `Volume Absorption`, Cycles OptiX vs EEVEE `use_raytrace_refraction` benchmarks, C4D-equivalent GeoNodes `Points to Volume -> Volume to Mesh`, dark-mirror concentric ripples, and periodic 4D/`sin²(πu)` seamless loop math.
- **Transparent / Pass Handoff**: Render `RGBA` PNG sequences (`film_transparent = True`) or clean MP4 plates for 2D HUD overlay in Remotion/FFmpeg.

---

## Example Prompt → Output

- *Prompt:* "Render a 3-second softbox PBR turntable of `housing.glb` in Blender 5.0."
- *Output:* Copied `templates/softbox_pbr_starter.py` scene script, inspected 2 preview PNGs (`--preview`), full render log in `debug/render.log`, and contact-sheet-verified MP4.

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before running any full multi-frame animation render:
1. Render **1–2 low-sample preview frames** (`samples=16..32`, `resolution_percentage=50..60`) and inspect them visually via `read_file` for framing, DoF focus, clipped geometry, and lighting contrast.
2. For **hand-prop or close-contact rigged shots**, render **front + 2 opposing 3/4 debug angles** AND print evaluated mesh penetration count (`== 0` inside prop bounds) — never declare contact clean from front-only or bone-tail checks alone (see `references/bpy-studio-and-physics.md` §6).
3. Fix any defect in the `bpy` script before launching the full production render.
4. Redirect verbose full-animation stdout to a task-local log file (`*> debug/render.log`), delete temporary debug scripts/angles after QA, and re-verify a contact sheet extracted **directly from the final MP4**.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. shading look (`Softbox Studio / Cutaway / Exploded / Toon`), camera rig, and Cycles vs EEVEE) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: ATELIER` (or `Skill: ATELIER (Updated)` if improved); explain details only when asked.

## Auto-Git (Mandatory for Code Projects)
- Auto `git init` + binary-safe `.gitignore` (`.blend1`, frames, `.mp4`/`.exr`, logs, `.env*`) if missing, and create structured `git commit` (`feat:`/`fix:`/`chore:`) after every verified scene/shader/script iteration.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill ATELIER --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).