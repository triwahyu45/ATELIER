"""Blender 5.x-safe headless softbox PBR studio starter (ATELIER).

Run:
    blender --background --python templates/softbox_pbr_starter.py -- --preview --out preview.png
"""
import argparse
import math
import sys
import bpy


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true", help="Fast low-sample framing preview")
    ap.add_argument("--out", default="preview.png", help="Output image path")
    ap.add_argument("--frames", type=int, default=1, help="Number of frames to animate")
    return ap.parse_args(argv)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_pbr_material(name, color, metallic=0.0, roughness=0.35):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    return mat


def add_area_light(name, location, rotation_deg, energy, size, color=(1.0, 1.0, 1.0)):
    bpy.ops.object.light_add(type="AREA", location=location)
    light = bpy.context.active_object
    light.name = name
    light.rotation_euler = tuple(math.radians(a) for a in rotation_deg)
    light.data.energy = energy
    light.data.size = size
    light.data.color = color
    return light


def setup_compositor_bloom(scene):
    """Blender 5.x compositor API using scene.compositing_node_group + Title Case sockets."""
    tree = bpy.data.node_groups.new("StudioComp", "CompositorNodeTree")
    scene.compositing_node_group = tree
    rl = tree.nodes.new("CompositorNodeRLayers")
    glare = tree.nodes.new("CompositorNodeGlare")
    glare.inputs["Type"].default_value = "Bloom"
    glare.inputs["Quality"].default_value = "High"
    glare.inputs["Threshold"].default_value = 1.25
    glare.inputs["Mix"].default_value = -0.35
    out = tree.nodes.new("NodeGroupOutput")
    tree.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    tree.links.new(rl.outputs["Image"], glare.inputs["Image"])
    tree.links.new(glare.outputs["Image"], out.inputs["Image"])


def build_scene(args):
    clear_scene()
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.use_denoising = True
    scene.cycles.samples = 24 if args.preview else 96
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 50 if args.preview else 100
    scene.frame_start = 1
    scene.frame_end = max(1, args.frames)
    scene.view_settings.view_transform = "AgX"

    world = bpy.data.worlds.new("StudioWorld")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.025, 0.028, 0.036, 1.0)
    bg.inputs["Strength"].default_value = 0.6

    bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 0, 0))
    floor = bpy.context.active_object
    floor.name = "StudioFloor"
    floor.data.materials.append(make_pbr_material("FloorMat", (0.06, 0.065, 0.08), 0.0, 0.65))

    bpy.ops.mesh.primitive_cylinder_add(radius=0.55, depth=0.9, vertices=64, location=(0, 0, 0.45))
    hero = bpy.context.active_object
    hero.name = "HeroProp"
    hero.data.materials.append(make_pbr_material("BrushedMetal", (0.76, 0.79, 0.85), 1.0, 0.24))

    # Blender 5.0+ safe animation via keyframe_insert (never legacy action.fcurves)
    hero.rotation_euler = (0.0, 0.0, 0.0)
    hero.keyframe_insert(data_path="rotation_euler", frame=1)
    if args.frames > 1:
        hero.rotation_euler = (0.0, 0.0, math.radians(360.0))
        hero.keyframe_insert(data_path="rotation_euler", frame=args.frames)

    add_area_light("TopSoftbox", (0.0, -0.6, 2.8), (12, 0, 0), 220, 1.8, (1.0, 0.98, 0.95))
    add_area_light("CoolRim", (2.1, 1.8, 1.5), (58, 0, 130), 110, 1.2, (0.72, 0.86, 1.0))

    bpy.ops.object.camera_add(location=(2.8, -3.2, 1.6), rotation=(math.radians(68), 0, math.radians(41)))
    cam = bpy.context.active_object
    cam.name = "StudioCamera"
    cam.data.lens = 50
    cam.data.dof.use_dof = True
    cam.data.dof.focus_object = hero
    cam.data.dof.aperture_fstop = 2.8
    scene.camera = cam

    setup_compositor_bloom(scene)
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = args.out
    bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    build_scene(parse_args())
