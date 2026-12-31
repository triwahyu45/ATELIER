# Blender 5.x Liquid, Water Droplet, Volumetric Flow & Seamless Loop Recipes

Reusable production notes verified locally on **Blender 5.3.1 (RTX 3050 Laptop GPU)** — isolated optical lookdev comparing photoreal glass refraction, EEVEE raytracing, Geometry Nodes volumetric flow, and dark-mirror ripple pools.

---

## 1. Verified Blender 5.3.1 API & Shader Gotchas

- **Render engines:** `scene.render.engine` accepts `"CYCLES"` (OptiX denoised) and `"BLENDER_EEVEE"`.
- **EEVEE 5.3 refraction flags:**
  - Enable `scene.eevee.use_raytracing = True`.
  - On the material: set `material.use_raytrace_refraction = True` and `material.refraction_depth` (e.g. `0.65`). **Do NOT look for `raytrace_transmission`** — that attribute does not exist on Blender 5.3.1 materials.
- **Volume flow sockets (`GeometryNodePointsToVolume`):**
  - `Resolution Mode` enum accepts `"Size"` or `"Amount"`.
  - Socket name is `"Voxel Size"` (float, e.g. `0.014`).
  - **C4D / Houdini mapping:** `Points to Volume` (density fog) → `Volume to Mesh` (`Threshold=0.4`) → `Set Shade Smooth` → `SMOOTH` modifier (`factor=1.0`, `6` iterations) mirrors Cinema 4D **Volume Builder + Volume Mesher + Smooth**. For strict signed-distance offset control, convert to SDF before meshing.
- **Tutorial comparison (`Glass BSDF` vs `Metallic + Alpha`):**
  - **Physical water (`Glass BSDF`, `Roughness=0.0`, `IOR=1.333`, or non-metallic `Principled BSDF` with `Transmission Weight=1.0`):** produces true inverted background refraction and thick meniscus edges.
  - **Fast metallic-alpha raindrop trick (`Principled BSDF`, `Metallic=1.0`, `Roughness=0.0`, high dielectric `IOR`, `Alpha≈0.29`):** dielectric IOR has no refraction effect under full metallic; `Alpha` simply cuts coverage so the backdrop shows through, yielding double-line specular edges — fine only for tiny distant droplets, **never** hero macros.

---

## 2. RTX 3050 Benchmark (`640 × 640`, Single Frame incl. PNG Write)

| Method | Time | Visual Read | Recommended Use |
|---|---:|---|---|
| **Cycles OptiX** (`24 spp`, denoise, `12` total / `10` transmission bounces) | `2.62 s` | True warped strip refraction, rich dark base, optical meniscus depth | Hero macro droplets & close-up liquid |
| **EEVEE 5.3 RT** (`use_raytrace_refraction=True`) | `1.94 s` | Clean silhouette, flatter inner gradient, shifted strip bands | Blocking, previews, wide fast transitions |
| **EEVEE no-RT** (`Metallic=1`, `Alpha=0.29`) | `0.32 s` | Double white edge lines, flat interior, subtle rim speckling | Small background mist/rain particles |

---

## 3. Core Recipes

### A. Crystal Water Droplet on Dark Studio
- **Geometry:** Closed high-res UV sphere (`128 × 96`). For normalized `(x, y, z)`, scale `(x, y)` by `0.51 * (1 - 0.37 * z)` and remap `z` to `0.71 + 0.52 * z + 0.57 * max(z, 0)^4`. Seat neck slightly inside a dark machined bevel tip (`0.018` bevel); `Shade Smooth`.
- **Shader:** `ShaderNodeBsdfGlass` (`Color=white`, `Roughness=0.0`, `IOR=1.333`) → `Material Output.Surface`, plus `ShaderNodeVolumeAbsorption` (`Color=(0.02, 0.48, 1.0)` linear, `Density=0.55` at unit scale; **halve density if doubling droplet size**) → `Material Output.Volume`.
- **Why dark-void water reads:** Dark world `(0.003, 0.005, 0.011)` with **tall rectangular white strip lights / emission cards** wrapping around curved normals, plus a subtle `Is Transmission Ray` blue gradient in the world shader so the refracted interior gleams sapphire instead of vanishing into black.

### B. Fused Organic Liquid Flow (Geometry Nodes)
- Drive `360` spine positions along a curve/spiral with `3` radial points per step, varying `POINT` float attribute `width` into `Points to Volume.Radius`, then `Volume to Mesh (Threshold=0.4)` → `Set Shade Smooth` → `SMOOTH` modifier.
- Taper leading/trailing tips sharply and vary cross-section width along the path so the stream reads like living liquid rather than a uniform hose.
- Choose **Metaballs** for a handful of merging blobs, **Geometry Nodes volume flow** for deterministic parametric ribbons/loops, and **Mantaflow FLIP** only when real gravity/collision splash physics are required (bake cache, not inherently periodic).

### C. Dark-Mirror Water Pool & Concentric Ripples
- Polar mesh (`350 rings × 384 segs`, `Δr = 0.018`).
- Damped radial wave locked to an integer cycle count `n` (`n = 3`):
  `h(r, p) = 0.048 * sin(16*r - n*2π*p) * exp(-0.8*r) * (1 - exp(-8*r))`
- Optional center rebound bump `0.22 * sin²(π*p) * exp(-19*r²)` + modulated crown rim + ballistic `Glass` micro-droplets on `4*v*(1-v)` arcs.
- **Pool shader:** `Principled BSDF` (`Metallic=0.0`, `IOR=1.333`, `Roughness=0.045`, dark base, **no base transmission needed** over dark floor). Balance rear strip intensity so foreground reflections don't overpower the splash crown.

### D. Mathematically Seamless Loop Formulas
- Define normalized phase `p = (t / T) mod 1`, `a = 2πp`; render `j / N` for `j = 0..N-1` (render `p = 1.0` solely for QA seam check).
- **Periodic 4D noise:** Sample `Noise4D(x, y, R cos a, R sin a)` so both value and derivative wrap smoothly (`t = 0 === t = 1`).
- **Continuous droplet recycling on open paths:** Stagger phases `u_i = (u_0 + p) mod 1` across overlapping droplets and taper radius by `sin²(π * u)` so spawn/despawn vanish smoothly below visibility. Keep minimum voxel-relative radius carefully tuned so droplets don't pop at the `Volume to Mesh` threshold.
- **Tolerance note:** Periodic inputs yield near-zero PNG seam error (`MAD ≈ 0.00002 / 255`, occasional 1-LSB raster difference on a handful of pixels). Always verify full-motion smoothness, not just endpoint stills.

---

## 4. Dark-Mirror Lookdev Targets (Measured From Real Hardware Reels)
- **Exposure & contrast discipline:** Target dark luxury cinema (`YAVG ≈ 20–22 / 255`, `~65–68%` pixels near-black `Y <= 16`, narrow specular glints `Y >= 240` under `0.2%`) — avoid flat bright studio lighting that makes anodized metals and polymers read like plastic toys.
- Keep liquid crisp, clean, and optically refractive; skip unmotivated bumpy dark-blob/stick gimmicks and oversized flat white headers that steal frame focus from the hardware.
