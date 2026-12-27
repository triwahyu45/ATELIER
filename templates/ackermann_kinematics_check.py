#!/usr/bin/env python3
"""ackermann_kinematics_check.py — Zero-dependency Ackermann steering geometry
and scrub-error calculator for Blender bpy rigs (ATELIER) and robotics (TITAN).

Usage:
  python -B ackermann_kinematics_check.py --self-test
  python -B ackermann_kinematics_check.py --wheelbase 0.6 --track 0.4 --turn-radius 1.2
  python -B ackermann_kinematics_check.py --wheelbase 0.6 --track 0.4 --sweep-out steer_anim.json
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path


def ackermann_angles_deg(wheelbase: float, track: float, radius_center: float) -> dict[str, float]:
    """Compute exact inner/outer front wheel angles (deg) for a left turn of radius R."""
    if wheelbase <= 0 or track <= 0 or abs(radius_center) <= track * 0.5:
        raise ValueError("Invalid geometry: require wheelbase>0, track>0, |R|>track/2")
    r_abs = abs(radius_center)
    inner_rad = math.atan2(wheelbase, r_abs - track * 0.5)
    outer_rad = math.atan2(wheelbase, r_abs + track * 0.5)
    avg_rad = math.atan2(wheelbase, r_abs)
    # Parallel steering uses avg_rad on both wheels -> scrub mismatch vs true Ackermann
    inner_err = math.degrees(inner_rad - avg_rad)
    outer_err = math.degrees(avg_rad - outer_rad)
    sign = 1.0 if radius_center > 0 else -1.0
    # Verify exact Ackermann identity: cot(outer) - cot(inner) == track / wheelbase
    cot_diff = (1.0 / math.tan(outer_rad)) - (1.0 / math.tan(inner_rad))
    return {
        "turn_radius_m": round(radius_center, 4),
        "icr_x_m": round(sign * r_abs, 4),
        "icr_y_m": 0.0,  # rear axle centerline
        "inner_deg": round(sign * math.degrees(inner_rad), 3),
        "outer_deg": round(sign * math.degrees(outer_rad), 3),
        "parallel_deg": round(sign * math.degrees(avg_rad), 3),
        "parallel_scrub_inner_deg": round(inner_err, 3),
        "parallel_scrub_outer_deg": round(outer_err, 3),
        "cot_diff_err": round(abs(cot_diff - (track / wheelbase)), 9),
    }


def self_test() -> None:
    res = ackermann_angles_deg(wheelbase=0.60, track=0.40, radius_center=1.20)
    assert res["cot_diff_err"] < 1e-6, res
    assert abs(res["inner_deg"]) > abs(res["outer_deg"]), res
    assert res["parallel_scrub_inner_deg"] > 1.0, res
    print(json.dumps({"self_test": "PASS", "sample": res}, indent=2))


def main() -> None:
    ap = argparse.ArgumentParser(description="Ackermann steering geometry & scrub-error helper")
    ap.add_argument("--wheelbase", type=float, default=0.60, help="Wheelbase L in meters")
    ap.add_argument("--track", type=float, default=0.40, help="Track width W in meters")
    ap.add_argument("--turn-radius", type=float, default=1.20, help="Center turn radius R in meters")
    ap.add_argument("--sweep-out", type=Path, default=None, help="Optional JSON path for 60-frame sweep")
    ap.add_argument("--frames", type=int, default=60, help="Sweep frame count")
    ap.add_argument("--self-test", action="store_true", help="Run built-in verification test")
    args = ap.parse_args()

    if args.self_test:
        self_test()
        return

    if args.sweep_out:
        frames = []
        for f in range(args.frames):
            phase = f / max(1, args.frames - 1)
            # Smooth straight -> left -> straight -> right sweep via curvature
            kappa = math.sin(phase * 2.0 * math.pi) / max(args.turn_radius, args.track * 0.75)
            if abs(kappa) < 1e-4:
                entry = {"frame": f + 1, "inner_deg": 0.0, "outer_deg": 0.0, "parallel_deg": 0.0, "icr_x_m": None}
            else:
                r = 1.0 / kappa
                ang = ackermann_angles_deg(args.wheelbase, args.track, r)
                entry = {"frame": f + 1, **ang}
            frames.append(entry)
        args.sweep_out.write_text(json.dumps({"wheelbase_m": args.wheelbase, "track_m": args.track, "frames": frames}, indent=2), encoding="utf-8")
        print(f"WROTE {len(frames)} frames -> {args.sweep_out}")
    else:
        print(json.dumps(ackermann_angles_deg(args.wheelbase, args.track, args.turn_radius), indent=2))


if __name__ == "__main__":
    main()
