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
