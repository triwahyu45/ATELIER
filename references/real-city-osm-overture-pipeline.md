# Real-City 3D Pipeline: OSM + Overture Maps → Blender (`bpy`)

Clean-room workflow for reconstructing real cities and iconic landmarks in Blender without manual sculpting or paid GIS suites.

*(Inspired by public Indonesian 3D city-build case-study workflows; all guidance below is original and reusable.)*

---

## 1. Three-Stage City Geometry Ladder (`v01` → `v02` → `v03`)

1. **`v01` — OpenStreetMap (OSM) Skeleton:**
   - Extract roads, water bodies, parks, and mapped building footprints (`Overpass API` or regional `.osm.pbf`).
   - Estimate building heights cleanly (see [`templates/osm_city_height_helper.py`](../templates/osm_city_height_helper.py)):
     1. Explicit `height` tag (meters)
     2. `building:levels * level_height + plinth_m` (default `3.2–3.5 m/floor + 1.0 m`)
     3. Area/type fallback (`house`, `apartments`, `commercial`, `industrial`, `mosque`)
   - Render an instant white/clay massing check to confirm scale, road alignment, and empty blocks.
2. **`v02` — Fill Blank Blocks With Overture Maps:**
   - OSM often leaves residential/suburban blocks blank. Merge **Overture Maps Foundation** building footprints into gaps using simple centroid/IoU deduplication against existing OSM footprints.
   - Keep filler buildings lightweight (instanced/merged low-poly prisms, varied pitched/flat roofs) so scene density jumps dramatically without choking memory or render time.
3. **`v03` — Dedicated Procedural Hero Landmarks:**
   - Never leave signature city landmarks as grey boxes (`v01`). Replace top 4–8 landmarks with dedicated `bpy` builders guided by real photo references (distinct roofs, domes, lattice facades, monuments, fountains, flags, instanced palms/cars).
   - Pair hero landmarks with `Pillow`-baked signage decals and grounded street props (curbs, railings, lamp posts).

---

## 2. Mandatory Open-Data Attribution

When publishing renders or videos built from open GIS datasets, credit sources cleanly on-screen or in captions:
- `© OpenStreetMap contributors` (ODbL)
- `Overture Maps Foundation` (check current per-theme license, e.g., ODbL / CDLA-Permissive-2.0)

---

## 3. Case-Board & 9:16 Split-Strip Presentation Pattern

For showcasing wide `16:9` 3D city renders on vertical `9:16` Reels/TikTok without cropping off landmark silhouettes:
- **Center process strip:** warm corkboard / Polaroid storytelling strip showing the prompt → `v01` massing → `v02` filler count → `v03` photo-to-3D hero comparison with pinned arrows.
- **Top/bottom cinematic bands:** frame the full uncropped `16:9` rendered landmark shot cleanly above/below (or switch to full landscape `16:9` at the climax after a look-proof pause).
- **Checkpoint rule:** approve 1 landscape look-proof frame per landmark before launching full multi-frame animation renders.
