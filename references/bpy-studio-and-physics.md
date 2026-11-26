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
