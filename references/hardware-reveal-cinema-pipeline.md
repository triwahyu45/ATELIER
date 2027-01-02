# 3D Robotics & Hardware Reveal Cinema Pipeline (Blender 5.x `bpy`)

Reusable production reference synthesized for 30 fps 9:16 / 16:9 hard-surface hardware reveals in Blender 5.x (`EEVEE` Raytracing & `Cycles` OptiX/CUDA).

## 1. Blender 5.x Core APIs (Zero Deprecated Calls)
- **Compositor (`CompositorNodeTree`):** Create via `ng = bpy.data.node_groups.new("Look", "CompositorNodeTree")`, add color output socket `ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")`, bind `sc.compositing_node_group = ng`, output to `NodeGroupOutput`. Use Title Case socket inputs (`Glare.inputs["Type"].default_value = "Bloom"` / `"Fog Glow"`).
- **Slotted/Layered F-Curves:** Read/modify curves via `from bpy_extras import anim_utils; anim_utils.action_get_channelbag_for_slot(action, ad.action_slot).fcurves` (never bare `action.fcurves`).
- **Color, Motion Blur & Depth:** `view_transform = "AgX"`, `look = "AgX - Medium High Contrast"`, `use_motion_blur = True`, `motion_blur_shutter = 0.5` (180° shutter), 16-bit PNG (`color_depth = "16"`).

## 2. Studio CGI Lighting & Surface Imperfections
- **Near-Black World + HDRI Split:** Keep camera background near black (`(0.01, 0.012, 0.018)`, `strength = 0.15`), or mix 2 `Background` nodes via `LightPath.Is Camera Ray` (lighting `2.2` vs camera sky `0.15`).
- **Hero Rig (Zero White Card Glare):**
  - 1 large motivated overhead key `AREA` (`visible_camera = False`, **`visible_glossy = False`** so flat white cards never mirror into motor barrels!).
  - 1 upward warm floor/bench bounce `AREA` (`2600–3200 K`, subtle) instead of flat front fill.
  - 2 rear L/R rim `SPOT` lights (`8500–9000 K` cool + subtle warm accent) to separate hard-surface bevels.
  - Optional thin `Volume Scatter` box (`density = 0.004..0.008`, `anisotropy = 0.55`, `visible_shadow = False`, `volume_step_rate = 2.0`, `dither_intensity = 2.0`).
- **EEVEE 5.x Anti-Flicker:** Enable `use_raytracing = True`, `use_fast_gi = True`, `shadow_pool_size = "1024"`, and disable `use_shadow` on small accent/fill lights (`min_power = 300 W`). For translucent X-Ray/glass housings, use `surface_render_method = "DITHERED"` + `visible_shadow = False`.
- **Calibrated Hard-Surface PBR:** Never pure `0` or `1` albedo; aluminum `(0.91,0.92,0.93) R=0.35`, chrome `(0.88) R=0.06`, rubber `(0.025) R=0.80`. Add `Object`-coord `Noise` → `ColorRamp` driving **both** `Roughness` + `Bump`, `ShaderNodeBevel` for edge speculars, and inverted `Ambient Occlusion` raising roughness in crevices. Wet floor puddles: `Noise` → `MapRange(0.56..0.60)` dropping `Roughness` to `0.02`, darkening albedo slightly, and flattening `Normal` to `Geometry.Normal`.

## 3. Occlusion-Aware Exploded Assembly & 9:16 Auto-Framing
- **Lossless Transform & DAG Explode:**
  - Store assembled local `matrix_basis` or animate non-destructive `delta_location`.
  - Compute 2D footprint overlap perpendicular to explode axis (`overlap_perp`); assign `rank(p) = 1 + max(rank(q) for outer(q) < outer(p) - eps and overlap_perp(p, q))` so inner parts never pass through outer shells.
  - Regex `(screw|bolt|nut|rivet|fastener|washer)` forces fasteners to `max_rank + 1` (extract first with helical `6π` spin, seat last).
  - Dead-band `AXIS_SPLIT` (`|proj| <= radius * 0.02` stays pinned as anchor PCB).
- **9:16 Portrait-Safe Auto-Framing (Zero Clipping):**
  - Narrow horizontal FOV to the **short side**: `ratio = min(W, H) / max(W, H)`, `theta_vis = 2 * atan(tan(theta_x / 2) * ratio)`.
  - Compute bounding sphere radius `r` across all 8 AABB corners of **assembled + exploded** poses: `d = (r * margin) / sin(theta_vis / 2)` (`margin = 1.25..1.55`).
  - Keep lifted occluders (`BaseDeck`, caps) completely outside frustum via linear plane solve (`dot(n, p_cam + s * d_cam) < -r * margin`) and reject entry sides facing the lens (`dot(side, to_cam) > 0.35`).

## 4. One-Take Camera (`log(dist)` Spline) & Tactile Motion
- **Perceptually Constant Macro Dives:** Interpolate camera `log(distance)` and `log(fstop)` with non-uniform Catmull-Rom splines; lock `dof.focus_distance = dist` and scale `fstop` cleanly (`f/2.2–2.8` macro, `f/4.0` hero, `f/5.6–8.0` exploded).
- **Snap-and-Hold + Mechanical Settle:** Pair `hit(frame, dur=3..4)` fast snaps (real 180° motion blur) with subtle `NOISE` micro-drift (`strength = 0.02`) so holds never freeze dead. On magnetic/panel closure, add a `0.25 s` damped sine settle (`0.35 * sin(u * pi) * (1 - u)`).

## 5. Resumable Multi-Worker Render & 5-Stage Preview Ladder
1. **Stage 1:** 1 style frame (50% res, verify lighting/materials/AgX).
2. **Stage 2:** 12–16 blocking keyframes (`-f ...`) + `look_gate` + visual QA.
3. **Stage 3:** 2–4 s hardest motion/macro clip test.
4. **Stage 4:** 50% scale low-sample full timing draft with muxed audio.
5. **Stage 5:** Full 16-bit PNG sequence via atomic `.lock` (`O_CREAT | O_EXCL`) + `.part.png` → `os.replace()`, then non-destructive FFmpeg 16-bit finishing (`finish.py`).
- **Cycles Fast Settings (RTX OptiX / Kaggle CUDA):** `use_persistent_data = True`, `adaptive_threshold = 0.02..0.03`, `96–144` samples, `RGB_ALBEDO_NORMAL` + `ACCURATE` denoiser, `max_bounces = 6..8` (`diffuse=2..3, glossy=3..4, volume=1`), `sample_clamp_indirect = 6..8`.

## 6. Forensic CGI Studio Lessons (`@itsrobocon` Visual & Audio DNA)
- **Physical Matte-White 3D Titles (Never Neon Stickers):** Keep hardware callout 3D text matte-satin architectural white (`Base Color #ECF1F7`, `Metallic <= 0.10`, `Roughness ~0.54`, `Emission <= 0.08`) so letters catch real cool/warm studio rim lights, reflect on the wet floor, and pick up genuine soft optical DoF bokeh behind macro components.
- **Infinite Wet Floor Without Horizon Cutoff or Lamp-Balls:** Blend `WetSlateFloor` radially into exact `bg_cam` via `MixShader` (`SMOOTHERSTEP` `3.2–11.0m`), keep puddle min `Roughness >= 0.12` + `Coat <= 0.18`, use `DISK` / `visible_glossy=False` overhead lights (zero rectangular reflection seams!), and pair with subtle matte-steel distant hangar roof trusses + distant vertical rim tubes (`visible_shadow=False`) for genuine 3D camera parallax.
- **True 180° Shutter Motion Blur in Procedural Scripts:** Mutating transforms directly at frame `f` produces ZERO velocity blur. Always insert a 3-frame bracket (`f-1, f, f+1`) via `keyframe_insert` on `cam_obj`, `chassis_pivot`, and active wheel/ring pivots before `sc.frame_set(f)` whenever `--motion-blur` is active, paired with tight speed-ramp keyframe brackets around beat switches (`0.5–0.7s` whip-snap → slow hero drift).
- **Contact-Anchored VFX & Velvety Beat-Locked Foley:** Anchor electric plasma arcs strictly to real CAD coordinates (gear teeth, worm tangent, vertical exploded axes — never floating in sky or crossing text/logo). Match `@itsrobocon` velvety spectral DNA (`~60% sub / ~35% mid / <4% hi`, zero screech) with underwater LPF build/close, pre-drop `200ms` vacuum breath, organic wet symbiote slither, warm `<4.8kHz` electric snaps, exact sensor-alignment Hall ping, and mechanical gear-ratchet lock at the brand outro.
- **Continuous cameras still need clearance checks:** Evaluate the saved camera at each integer frame and between frames. Map the angular step as well as the position step. When opposite views put the look vector across the tracking pole, route the move around the subject with a horizontal arc. Then inspect every rendered frame for dark runs and short blackouts. A mathematically continuous camera can still pass inside the CAD. Raise or offset the whip through a smooth local pulse, render the affected shutter neighborhood, and inspect the original failure frame again.

## 7. Kaggle `2×T4` Cloud Cycles Speed, Cache & Glossy Hardware Rules (Verified Blender 5.3.1)
- **Measured Startup Breakdown (`406 MB` Blender 5.3.1 Linux x64):**
  - `curl` download + `tar -xf` `.tar.xz`: `~33.5 s`. Cached `.tar.xz` Kaggle Dataset extract: `~34.6 s` (single-thread `xz`). To hit **`~0 s` extract**, upload an **already-extracted folder** via `kaggle datasets create --dir-mode zip` so `/kaggle/input/<slug>/blender` mounts ready-to-run with `enable_internet: false`.
  - **Real Bottleneck:** First-time **NVIDIA OptiX shader compile** takes **`~211 s` (`3m 31s`) per fresh container**. Keep `<=2` concurrent GPU notebooks (`a`/`b` chunks) on free Kaggle to avoid redundant compiles; extract Blender strictly into `/tmp/blender53` (never `/kaggle/working/`, so error downloads never pull `1.1 GB`).
- **Pure `OPTIX` + Fast Denoising Benchmarks (`2× Tesla T4`):**
  - Select **only `dev.type == "OPTIX"`** (never `("OPTIX", "CUDA")`, which registers duplicate handles for the same 2 GPUs).
  - Set `ShaderNodeAmbientOcclusion.samples = 2` + `denoiser = "OPENIMAGEDENOISE"` (`RGB_ALBEDO_NORMAL`, `denoising_use_gpu = True`, `FAST`, `BALANCED`) → **`3.6×` speedup** over `AO=8` CPU OIDN (`480×854 @ 28 spp` = `2.39–2.77 s/f`, `1080×1920 @ 48 spp` = `10.4–11.8 s/f`).
  - Always encode each chunk's PNG sequence directly into a crisp **`crf=14` `bt709` MP4** inside Kaggle and delete raw PNGs before exit (`2–15 MB` download vs hundreds of PNGs).
- **Glossy Real-Hardware PBR (Avoid Chalky "Doff" Look):**
  - Real 3D-printed **PETG** is satin-glossy (`Roughness = 0.16–0.24`, `Coat Weight = 0.70–0.90`, `Coat Roughness = 0.08`, `IOR = 1.57`); epoxy PCBs use `Coat Weight = 1.0`, `Roughness = 0.10`; brushed CNC metals use `Anisotropic = 0.42`, `Roughness = 0.10–0.17`; keep AO `MULTIPLY` factor `<=0.28` so filaments stay vivid.
  - On single-studio hardware showcases, keep **ONE persistent environment** (e.g. Dark Hexagon LED Garage) across hero, explode, macro, and finale shots instead of jumping abruptly to a flat bright cyclorama; lower wall LED intensity during macros while keeping clean ceiling/rim speculars alive.
  - **Clean Cutaway & Macro Lighting:** Remove obstructing shells/rings physically (`hide_render = True`) rather than thick refractive orange glass (`Alpha = 0.11` still causes multi-bounce brown blur). Keep macro fill lights diffused (`visible_glossy = False`, low energy) and cap emissive indicator sparks (`Emission <= 3.0` + small tinted `POINT` light) so `AgX` preserves vivid color instead of blowing out to white.
- **Blender 5.3.1 Compositor & SVG Overlay Gotchas:**
  - `scene.use_nodes` / `scene.node_tree` throws `AttributeError` in Blender 5.3.1 — always use `scene.compositing_node_group` (or apply subtle bloom/contrast in FFmpeg post).
  - For animated metallic sheen sweeps in SVG logo overlays (`render_logo_alpha.py`), **never put `transform` on the element carrying `clip-path`** (the clip mask drags across the entire canvas as a ghost stripe). Put `clip-path` on a **fixed parent `<g>`** and animate only the inner `<rect>`, rendered to transparent `libvpx-vp9` (`yuva420p`) so the logo lives naturally inside the studio garage and dissolves back to `Frame 1` (`LOOP_SEAM_MAD < 0.1/255`).
  - Keep SFX strictly hardware-mechanical (`Klick`, camera shutter crunch, `Gun Clock`, `gate_slam`, `impact_boom`, low-pass underwater sweeps) — avoid cheesy UI notification chimes (`chime_ok`).

## 8. Live-Action-to-Blender Showroom Match-Cut & Infinite Loop (`@cameron_robotics` DNA)
Distilled from `@cameron_robotics` (`DhqjWisADGx`, 2027-01-01, `22.3s` `1080×1920` `30fps`). Anti-hyper-edit alternative to HUD/glitch reveals: **zero white beat flashes, zero HUD overlays, zero halftone/glitch clutter** — relies purely on a raw tactile retention hook, physical-to-CGI match-cut, luxury architectural showroom lighting, clean beat hard-cuts, and an infinite loop.

### 4-Stage Structure (`22s` 9:16 Reels)
1. **Lo-Fi Tactile Hook (`0.0–14.8s`):** Raw handheld top-down live-action clip (e.g., plain printed checklist + chisel marker in crisp diagonal sunlight) building irony/tension via selective strikethroughs before checking the final robotics goal intact.
2. **Physical-to-CGI Match-Cut (`14.77–15.00s`):** Capture/scan the finished sheet as the `Base Color` UV texture on a `0.216 × 0.279 m` 3D plane (`Roughness = 0.85`, `Specular = 0.25`) with matched diagonal sunlight shadow. Bridge the live-action tail to Blender's motion-blurred pull-back opening (`~28–35mm` vertical FOV, `motion_blur_shutter = 0.5`) via a `0.18s` FFmpeg `xfade=transition=fade`.
3. **Luxury Architectural Showroom + Clean Beat Hard-Cuts (`14.8–20.9s`, `~0.8s/shot`):**
   - **Set Materials & Mood:** Piano-black mirror desk (`Base Color = (0.008, 0.008, 0.008)`, `Roughness = 0.03`, `Coat Weight = 1.0`), arrayed walnut vertical wood-slat wall with warm `3000K` recessed `AREA` strips, cool blue-indigo night skyline window + additive fireworks video plate, and red-orange neon wall sign (`#FF3310`, `Emission = 18.0`, Compositor `FOG_GLOW`).
   - **6 Clean Beat Hard-Cuts (Continuous Camera Motion):** (1) wide establishing reveal → (2) team-plate close-up with **out-of-focus foreground prop drop** (`bmesh` ball passing near lens for bokeh parallax) → (3) low front intake/roller orbit → (4) `90°` overhead top-down spinning turret → (5) shallow-DoF (`f/2.8`) CNC gear/flywheel macro → (6) 3/4 hero chassis shot.
4. **Neon Digit Morph & Infinite Loop Dive (`21.0–22.3s`):** Return to exact wide establishing shot; cross-fade overlapping 4th neon digit `Emission` (`18.0 → 0` and `0 → 18.0` over `4` frames, e.g., `2026 → 2027`). Rapidly pitch camera downward into the 3D paper plane with heavy motion blur and blend `0.20–0.25s` straight into Frame `0` of the live-action clip so Reels auto-loop seals seamlessly.

### Minimal Overlay & Safe-Zone Discipline
- Keep hero robot, neon sign, and paper prop inside `y = 20%–82%` on `1080×1920`.
- Allow at most **1** subtle low-opacity bottom credit (`~18px`, `white@0.45` at `y ≈ 86%` via FFmpeg `drawtext`) — zero HUD clutter.
