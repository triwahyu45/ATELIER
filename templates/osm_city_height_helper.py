"""Stdlib helper for OSM + Overture Maps building height estimation & footprint deduplication.

Outputs a compact JSON list of Blender-ready extruded building specs without external GIS installs.

Usage:
    python -B osm_city_height_helper.py --self-test
"""
import argparse
import json
import re

NUM_RE = re.compile(r"([0-9]+(?:\.[0-9]+)?)")

TYPE_DEFAULTS_M = {
    "apartments": 18.0,
    "commercial": 14.0,
    "office": 18.0,
    "hotel": 21.0,
    "hospital": 16.0,
    "school": 10.5,
    "mosque": 11.0,
    "industrial": 8.0,
    "warehouse": 8.0,
    "retail": 7.5,
    "house": 6.0,
    "residential": 7.0,
}


def parse_number(value):
    if value is None:
        return None
    m = NUM_RE.search(str(value).replace(",", "."))
    return float(m.group(1)) if m else None


def estimate_building_height(tags: dict, area_m2: float = 0.0, level_h: float = 3.2, plinth_m: float = 1.0):
    """Return (height_m, source_reason) following explicit -> levels -> type -> area order."""
    explicit_h = parse_number(tags.get("height"))
    if explicit_h and explicit_h >= 2.0:
        return round(min(explicit_h, 350.0), 2), "osm_height"

    levels = parse_number(tags.get("building:levels"))
    if levels and levels >= 1.0:
        return round(min(levels * level_h + plinth_m, 350.0), 2), "osm_levels"

    btype = str(tags.get("building", "")).lower().strip()
    if btype in TYPE_DEFAULTS_M:
        return TYPE_DEFAULTS_M[btype], f"type:{btype}"

    if area_m2 >= 1200:
        return 14.0, "area_large"
    if area_m2 >= 300:
        return 9.0, "area_medium"
    return 6.2, "default_small"


def centroid_xy(ring):
    xs = [p[0] for p in ring]
    ys = [p[1] for p in ring]
    return sum(xs) / len(xs), sum(ys) / len(ys)


def merge_osm_and_filler(osm_features: list, filler_features: list, min_sep_m: float = 4.0):
    """Keep all OSM buildings; append filler (e.g. Overture) footprints whose centroids clear OSM."""
    kept = []
    osm_centers = []
    for feat in osm_features:
        h, src = estimate_building_height(feat.get("tags", {}), feat.get("area_m2", 0.0))
        kept.append({**feat, "height_m": h, "height_source": src, "origin": "osm"})
        osm_centers.append(centroid_xy(feat["ring"]))

    sep2 = min_sep_m * min_sep_m
    added = 0
    for feat in filler_features:
        cx, cy = centroid_xy(feat["ring"])
        if any((cx - ox) ** 2 + (cy - oy) ** 2 < sep2 for ox, oy in osm_centers):
            continue
        h, src = estimate_building_height(feat.get("tags", {}), feat.get("area_m2", 0.0))
        kept.append({**feat, "height_m": h, "height_source": src, "origin": "filler"})
        added += 1

    return kept, added


def self_test():
    osm = [
        {"id": "w1", "ring": [(0, 0), (10, 0), (10, 10), (0, 10)], "area_m2": 100, "tags": {"building:levels": "4"}},
        {"id": "w2", "ring": [(40, 0), (50, 0), (50, 10), (40, 10)], "area_m2": 100, "tags": {"height": "22.5 m"}},
        {"id": "w3", "ring": [(80, 0), (95, 0), (95, 15), (80, 15)], "area_m2": 225, "tags": {"building": "mosque"}},
    ]
    filler = [
        {"id": "o_dup", "ring": [(1, 1), (9, 1), (9, 9), (1, 9)], "area_m2": 64, "tags": {}},
        {"id": "o_new", "ring": [(140, 0), (170, 0), (170, 20), (140, 20)], "area_m2": 600, "tags": {}},
    ]
    merged, added = merge_osm_and_filler(osm, filler)
    assert len(merged) == 4 and added == 1
    assert merged[0]["height_m"] == 13.8 and merged[0]["height_source"] == "osm_levels"
    assert merged[1]["height_m"] == 22.5 and merged[1]["height_source"] == "osm_height"
    assert merged[2]["height_m"] == 11.0
    assert merged[3]["origin"] == "filler" and merged[3]["height_m"] == 9.0
    print(json.dumps({"ok": True, "osm": len(osm), "filler_added": added, "total": len(merged)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
