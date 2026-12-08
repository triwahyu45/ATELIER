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
