#!/usr/bin/env python3
"""
render_scene.py — Portable Blender 4.5+ / 5.x headless PBR studio render template & preview gate.

Supports:
  1. Host CLI via $BLENDER_BIN (fallback: `blender` on PATH):
     blender --background --python scripts/render_scene.py -- --preview --out preview.png
  2. Standalone Python CI via `pip install bpy` (Blender 5.x):
     python -B scripts/render_scene.py --preview --out preview.png
  3. Dry self-test without Blender installed:
     python -B scripts/render_scene.py --self-test

Blender 5.0+ Compatibility Note:
  Use `obj.keyframe_insert(data_path="location", frame=f)` rather than legacy `action.fcurves`
  (removed in Blender 5.0 layered actions API).
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys


def resolve_blender_bin() -> str | None:
    env_bin = os.environ.get("BLENDER_BIN", "").strip()
    if env_bin and os.path.isfile(env_bin):
        return env_bin
    return shutil.which("blender")


def parse_args(argv: list[str]) -> argparse.Namespace:
    if "--" in argv:
        argv = argv[argv.index("--") + 1 :]
    parser = argparse.ArgumentParser(description="Headless Blender 4.5+/5.x studio render template")
    parser.add_argument("--self-test", action="store_true", help="Verify CLI argument parsing and BLENDER_BIN resolution")
    parser.add_argument("--preview", action="store_true", help="Fast QA gate: samples=32, resolution_percentage=50")
    parser.add_argument("--samples", type=int, default=128)
    parser.add_argument("--res-x", type=int, default=1920)
    parser.add_argument("--res-y", type=int, default=1080)
    parser.add_argument("--out", default="render_preview.png")
    return parser.parse_args(argv)


def render_with_bpy(args: argparse.Namespace) -> int:
    import bpy  # type: ignore

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32 if args.preview else args.samples
    scene.render.resolution_x = args.res_x
    scene.render.resolution_y = args.res_y
    scene.render.resolution_percentage = 50 if args.preview else 100
    scene.render.filepath = os.path.abspath(args.out)

    # Studio softbox + hero cube placeholder
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.5))
    hero = bpy.context.active_object
    hero.keyframe_insert(data_path="location", frame=1)

    bpy.ops.object.light_add(type="AREA", location=(2.5, -2.5, 4.0))
    light = bpy.context.active_object
    light.data.energy = 300.0
    light.data.size = 2.0

    bpy.ops.object.camera_add(location=(3.5, -3.5, 2.2), rotation=(1.1, 0.0, 0.785))
    scene.camera = bpy.context.active_object
    bpy.ops.render.render(write_still=True)
    print(f"Rendered: {scene.render.filepath} (samples={scene.cycles.samples}, pct={scene.render.resolution_percentage}%)")
    return 0


def main() -> int:
    args = parse_args(sys.argv[1:])
    if args.self_test:
        print(f"BLENDER_BIN={resolve_blender_bin() or 'not-found'} | preview={args.preview} | ok=True")
        return 0
    return render_with_bpy(args)


if __name__ == "__main__":
    raise SystemExit(main())
