# Headless `bpy` Studio Rig, PBR Shaders & `NumPy -> bpy` Drivers

Production patterns for deterministic Blender 4.5+ CLI rendering (`blender --background --python script.py`).

---

## 1. Persistent Virtual Studio Workbench (`STUDIO-BENCH` Rig)

Create **one** reusable studio `.blend` (dark `#11151C` concrete/walnut desk, optional pegboard wall, practical desk lamp, wall monitor) and swap only the `HeroProp` collection per episode:

```python
import bpy

def setup_moody_studio(scene, focus_obj, fstop=2.8):
    scene.render.engine = "CYCLES"  # or "BLENDER_EEVEE_NEXT" for fast 60fps
    scene.cycles.use_denoising = True
    scene.cycles.samples = 64

    # Top softbox area light + subtle cool rim light
    bpy.ops.object.light_add(type="AREA", location=(0.0, -0.5, 2.2))
    key = bpy.context.active_object
    key.data.energy = 180
    key.data.size = 1.4

    bpy.ops.object.light_add(type="AREA", location=(1.6, 1.4, 1.2))
    rim = bpy.context.active_object
    rim.data.energy = 90
    rim.data.color = (0.75, 0.88, 1.0)

    # Shallow DoF camera locked onto hero prop
    cam = scene.camera
    cam.data.lens = 50
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = focus_obj
    cam.data.dof.aperture_fstop = fstop
```

---

## 2. High-Contrast Engineering PBR Materials

- **Anisotropic Brushed Copper / Aluminum**: `Metallic = 1.0`, `Roughness = 0.22`, `Anisotropic = 0.65`, subtle procedural `Noise Texture` -> `Bump` (`Strength = 0.03`).
- **Matte Rubber / Tire**: `Metallic = 0.0`, `Roughness = 0.85`, dark `#181A1E` albedo.
- **Technical Cutaway Glass / Acrylic**: `Transmission Weight = 0.92`, `Roughness = 0.06`, `IOR = 1.49`.

---

## 3. `Python/NumPy -> JSON -> bpy` 60fps Trajectory Driver

Never hand-animate physics. Run your `Python/NumPy` solver (`500 Hz` RK4, kinematic loop, A* path) first, export `60 fps` JSON snapshots, then insert keyframes cleanly in `bpy`:

```python
import json, bpy

frames = json.load(open("sim_60fps.json"))
obj = bpy.data.objects["RobotBody"]
bpy.context.scene.render.fps = 60

for i, state in enumerate(frames, start=1):
    obj.location = (state["x"], state["y"], state["z"])
    obj.rotation_euler = (state["rx"], state["ry"], state["rz"])
    obj.keyframe_insert(data_path="location", frame=i)
    obj.keyframe_insert(data_path="rotation_euler", frame=i)
```

---

## 4. Transparent Render Handoff to `STUDIO`

To composite 2D HUD callout pins, LaTeX math, or charts cleanly in Remotion/FFmpeg:
```python
scene.render.film_transparent = True
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
```

---

## 5. 8-Stage Modular Pure-Code World-Building Pipeline (Zero-Download Environments)

Build complex architectural/street environments purely in `bpy` Python with zero downloaded textures or photogrammetry scans, structured into 8 progressive modules so every pass can be validated independently or composited as a same-camera breakdown wipe:

1. **`01_model.py` — Full Geometry & Catenary Detail:** Author one-point perspective streets/alleys, facades, curbs, drainage grates, signage frames, utility poles with crossarms, and sagging overhead cables (`z_sag = -4 * sag * t * (1 - t)`). Verify silhouettes first in flat clay/cavity shading before adding color or lights.
2. **`02_color.py` — Unlit Albedo Blocking:** Assign distinct flat base colors across all material slots to lock down value hierarchy and figure-ground separation.
3. **`03_texture.py` — Procedural 2D Decals (`Pillow` -> Packed Images):** Draw weathered road markings, kanji/typography shop signs, crate stencils, and decals programmatically with `PIL.ImageDraw` + procedural alpha erosion, then load into `bpy.data.images` (`pack()`). Zero external image downloads.
4. **`04_materials.py` — Multi-Scale PBR Node Graphs:** Expand materials into `Principled BSDF` networks combining multi-scale `Noise`/`Voronoi` bump, `Ambient Occlusion` crevice grime, chipped paint roughness masks, metallic specular contrast, and glass refraction.
5. **`05_sky.py` — Procedural Twilight World Shader:** Build a procedural dusk/ray-marched sky dome (cool violet-indigo zenith grading into warm coral-peach horizon glow) to cast realistic blue-hour ambient fill and sharp overhead silhouettes.
6. **`06_lights.py` — Layered Practical Diegetic Lighting:** Activate contrast-balanced practicals (warm amber streetlamps, glowing paper lanterns, warm window interiors vs localized cool fluorescent storefronts, vehicle head/taillights, and 1 saturated signal accent) instead of a single flat key light.
7. **`07_air.py` — Volumetric God-Rays, Haze & Compositor Halation:** Wrap the street in a bounding-box `Principled Volume` (`Density ~0.004–0.012`, forward `Anisotropy ~0.65–0.78`) lit by a strong angled warm `SUN` for diagonal crepuscular shafts + distance mist, paired with Compositor `Glare (FOG_GLOW)` around bright practicals.
8. **`08_rain.py` — Wet Asphalt, Puddle Mesh & Rain Streaks:** Darken wet surfaces (`albedo * 0.45`, `roughness * 0.25`), layer a separate thin high-resolution glossy water sheet (`IOR 1.333`, `Roughness ~0.02`, noise-masked into curbs and wheel ruts) for elongated mirror reflections, and add backlit falling rain streaks.

### Hybrid Hero-Acting & 24fps Cinematic Breakdown Rules
- **Hybrid Asset Boundary:** Keep 95%+ of architecture, props, signage, and water pure procedural code; import external rigged assets strictly for complex organic hero acting (e.g., birds/characters) and drive takeoff timing, pose blending, and Bezier flight curves in `bpy` (`obj.keyframe_insert(...)`, Blender 5.0+ safe).
- **24fps Camera & Breakdown Wipes:** Use an eye-level moderate telephoto lens (`50–85mm`) for straight verticals and a slow forward dolly push-in, cutting cleanly via rapid motion-blurred whip-zooms (`135–200mm+` telephoto compression) to hero action and back. Render identical-camera stage passes (`01/08`..`08/08`) and reveal them with thin glowing diagonal wipe masks plus stage/node/light telemetry pills.

---

## 6. VRoid / glTF Hand-Prop Rigging & Collision-Free Grip

Verified workflow for reusing local rigged `.glb` hands/sleeves holding props (phones, tools, compasses) without broken joints or clipping:

1. **Weld Seams Before Subsurf (Never `SMOOTH`):**
   - Run `bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0008)` before adding `SUBSURF (levels=1)`.
   - **Never** add a `SMOOTH` modifier to unmerged glTF UV islands (cracks wrists/thumbs/sleeves open). Avoid `recalc_face_normals` if it pinches fingernail topology under Subsurf.
2. **Center Pivot BEFORE Scaling/Rotating:**
   - Multiply `Matrix.Translation(-hand_pivot)` on the right of `arm.matrix_local` so shoulder-height vertices (`z ≈ 1.4m`) stay centered at the prop instead of flying `±20m` off-camera after scaling:
     `arm.matrix_local = Matrix.Translation(off) @ tilt @ rot_m @ Matrix.Scale(sc, 4) @ Matrix.Translation(-hand_pivot)`
3. **Probe Bone Axes & Measure Evaluated Vertices (Never Guess):**
   - Run a 2-second probe rotating 1 bone (`+30°` on `rx`/`ry`/`rz`) to confirm exact curl vs fan axes under your basis matrix.
   - Check collision against the prop's exact local bounding box using **evaluated mesh vertices** (`obj.evaluated_get(depsgraph).to_mesh()`), grouped via `vertex_groups` (`weight > 0.35`), **not** `bone.tail` alone.
   - Target **`penetrating_verts == 0`**, then render **front + left 3/4 + right 3/4** debug cameras (~10s total) to verify every fingertip pad and thumb clearance honestly via `read_file`.
4. **Low-Sample EEVEE Skin Shading:**
   - Keep `Subsurface Weight` low (`0.0–0.12`) at `8–16` samples to avoid speckled terminator noise on thin wrists; prefer wide soft `AREA` key/fill lights over hard `SPOT` rim lights.

---

## 7. Blender 5.x Compositor, Image Sequences & Selective Bloom

- **2-View-Layer Selective Bloom:** Put realistic PBR environments/props in `PropsVL` (75mm shallow DoF, **zero bloom**) and solid beveled 3D typography or emissive tubes in `TextVL` (subtle Bloom via `CompositorNodeGlare` with Title Case `Type="Bloom"`, `Quality="High"`). Combine via `CompositorNodeAlphaOver` sockets `"Background"`, `"Foreground"`, `"Factor"` inside `scene.compositing_node_group`.
- **Frame-Exact UI Image Sequences:** Always set `image_user.frame_offset = start_frame - 1` (alongside `frame_start` and `frame_duration`) so Blender maps scene frame `f` to `tex_<f>.png` without shifted/missing frame errors.
- **Mesh Cut Fill:** Replace removed `bmesh.ops.bisect_plane(..., use_fill=True)` with `bmesh.ops.edgeloop_fill(bm, edges=[e for e in res["geom_cut"] if isinstance(e, bmesh.types.BMEdge)])`.
- **Clean Long-Render Logging:** Redirect per-frame Blender CLI stdout to a project-local log (`*> debug/render.log`) so background task logs stay small, then inspect the final encoded MP4 contact sheet + `ffprobe`/loudness/blackdetect.

---

## 8. 10-Keyword Progressive Realism Ladder (Low-Poly -> Cinematic `bpy`)

Distilled from `@jtmotion3d10` (`DhV598CD0CA`): use these 10 ordered keywords as both a prompting checklist and modular `bpy` pass order to upgrade any flat low-poly outdoor/architectural scene (e.g. a castle or landmark) into a cinematic render without missing a layer:

1. **`NOISE DISPLACEMENT` (Terrain):** Replace flat ground planes with displaced hills/terraces (`Displace` + procedural `Noise`/fBm) and conform retaining walls/props to the sloped terrain.
2. **`PROCEDURAL MODELING` (Hero Architecture):** Build hero structures piece-by-piece in `bpy` (battered masonry bases, multi-tier walls/mullions, curved layered roofs, trim/ornaments) instead of stacked primitive boxes.
3. **`INSTANCED FOLIAGE` (Trees & Bushes):** Replace icosphere blobs with branching trunks + Geometry Nodes / shared-mesh instanced leaf/blossom clusters across multiple color species + low ground bushes along ledges.
4. **`PBR MATERIALS` (Surface Realism):** Swap flat albedos for weathered `Principled BSDF` shaders (verdigris copper patina + roughness maps, metallic gold trims, dark lacquered wood, aged plaster, rough stone).
5. **`SHADOW MAPPING` (Weight & Grounding):** Introduce directional sunlight casting crisp shadows and contact occlusion under eaves, canopies, and masonry before styling water/sky.
6. **`WATER SHADER` (Reflective Moat/Pond):** Replace solid blue planes with a rippled reflective water shader (`IOR 1.333`, low roughness, subtle horizontal wave bump) mirroring walls, foliage, and sky.
7. **`VOLUMETRIC LIGHT` (Mist & God Rays):** Add bounding `Principled Volume` haze (`Anisotropy ~0.65–0.78`) lit by an angled sun for diagonal crepuscular shafts and soft mid-ground mist.
8. **`SKY LIGHTING` (Color Mood & Bounce):** Shift world sky/Nishita lighting from flat blue to golden-hour/pastel peach-pink sunset so global bounce light warms walls, foliage, and water reflections together.
9. **`PARTICLE SYSTEMS` (Living Motion):** Scatter hundreds of drifting airborne particles (petals, snow, embers, dust) plus floating surface particles across water.
10. **`BLOOM + COLOR GRADING` (Film Finish):** Apply `AgX`/Filmic view transform + Blender 5.x `CompositorNodeGlare` (`Type="Bloom"`) on highlights/gold ornaments and subtle color balance grading; optionally composite same-camera passes with vertical golden wipes for breakdown reels.

### 12 Precision Realism Terms (Replace `"Make It Realistic"`, `@jdle.ai`)
When authoring `bpy` shaders or directing prompts, name the exact pass instead of saying *"make it realistic"*:
`Procedural Noise` (break flat surfaces) · `Normal Mapping` (fake cracks/relief via Bump/Normal) · `Roughness Map` (glossy paint vs matte dust) · `Ambient Occlusion` (darken wheel wells/crevices via AO node) · `Soft Shadows` (large Sun angle/Area light grounding) · `Subsurface Scattering` (warm backlight through flags/leaves/fabric) · `Planar Reflection` (mirror water/wet roads) · `Water Caustics` (animated Voronoi light patterns on shallow riverbeds) · `Fresnel Rim Light` (`Layer Weight -> Facing/Fresnel` silhouette glow) · `Volumetric Fog` (`Principled Volume` aerial depth) · `Emissive Bloom` (HDR glow on exhaust/lamps via `CompositorNodeGlare`) · `Filmic Tone Mapping` (`AgX` / Filmic view transform to rescue blown sunset skies).

*(Real-world urban game/scene extras — `Skeletal Animation`, `Camera Projection` onto low-poly proxy boxes, `Light Baking` lightmaps, `Alpha Cutout` foliage, and 3-frame `Sprite Animation` crowds — are cataloged in `PRISM` `references/procedural-3d-nature-and-wipe.md` §3.)*

---

## 9. Ready-Made 3D Robot Assets (OpenUSD & glTF -> Blender Video/Reels)

Reuse verified external robot/environment assets for product explainers, cutaway reels, and sim-to-video showcases instead of modeling industrial arms/racks from scratch:

- **[NVIDIA SimReady Central](https://huggingface.co/blog/nvidia/simready-central-assets-robotics-ai-factories)** (2,000+ free ungated OpenUSD assets — robot arms, grippers, warehouse racks, cooling gear with physical/collision metadata) and **[Isaac Sim 6.3.0 USD Assets](https://docs.isaacsim.omniverse.nvidia.com/6.3.0/assets/usd_assets_overview.html)** -> import in Blender 4.5+/5.x via `bpy.ops.wm.usd_import(filepath="robot.usd")`, check stage `metersPerUnit`/`upAxis` alignment, and swap/tune PBR roughness & rim lights for `STUDIO-BENCH` renders.
- **[Sloyd Free 3D Robot Models](https://www.sloyd.ai/free-3d-models/tag/robot)** (lightweight visual robot meshes, `.glb`/`.gltf`) -> import via `bpy.ops.import_scene.gltf(filepath="robot.glb")`; **visual-only** (check license per asset, and hand off to `FORGE`/`TITAN` to author collision/mass/inertia before physics simulation).
