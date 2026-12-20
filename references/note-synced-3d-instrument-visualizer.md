# Note-Synced 3D Instrument Visualizer (Blender `bpy` / Three.js, Zero Manual Keyframes)

Free local-first workflow for producing **macro 3D instrument performance videos** (violin, cello, guitar, piano, erhu, kalimba, drums) where **every string light, bow stroke, finger position, and scrolling notation marker** locks automatically to the real audio recording or MIDI score — zero manual keyframes, zero paid editors.

---

## 1. End-to-End 4-Stage Pipeline

1. **Audio / MIDI → Note-Event JSON**
   - Best accuracy: start from **MIDI / `song.json`** (`music-production` or score export).
   - From real audio recordings (e.g., solo violin/piano): isolate instrument stem if mixed, then run `librosa.pyin` + `onset_detect` (monophonic) or `basic-pitch` (polyphonic) to emit:
     ```json
     {"bpm": 120, "duration_s": 32.0, "notes": [
       {"t": 0.50, "dur": 0.25, "midi": 76, "string": "E5", "stop_pos": 0.0, "bow_dir": "down", "vel": 0.85}
     ]}
     ```
2. **Instrument 3D Asset (Pick First via `KURA`)**
   - Use a clean CC0 / CC-BY 4.0 PBR instrument GLB/OBJ (remember attribution if CC-BY!) or build procedurally in Blender.
   - Separate named meshes/pivots: `Body`, `Fingerboard`, `Bridge`, `String_1..N`, `Bow` (or `Key_21..108` for piano), and empty markers for `Nut` and `Bridge`.
3. **Zero-Keyframe `bpy` Driving (Blender 4.5+ / 5.x Safe)**
   - **String/Key Glow:** Insert keyframes on `Principled BSDF` `Emission Strength` (`0.0` idle → `4.0–8.0` warm amber/gold on note onset, decaying cleanly at `t + dur`). Use `obj.keyframe_insert(...)` / `socket.keyframe_insert("default_value")` — **never legacy `action.fcurves`** (removed in Blender 5.0 layered actions).
   - **Fingerboard / Stop-Point Marker:** Interpolate glowing note marker spheres (`E`, `G#`, etc.) along the `Nut → Bridge` vector using exact acoustic stop length:
     `pos_from_nut = L_string * (1 - 2 ** (-(midi - open_midi) / 12))`
   - **Bow Kinematics:** Alternate `down` / `up` strokes along the bow's local X axis near the bridge/fingerboard gap, and tilt bow roll angle (`atan2`/lookup per string plane) so the bow hair always meets the active string.
4. **Cinematic Studio Look & Scrolling Notation Strip**
   - Dark matte charcoal cyclorama backdrop (`#121216`) + warm softbox key light + grazing rim light to catch varnished wood grain, metallic strings, and f-hole bevels.
   - Cycle **3 elevated cameras** across musical phrases: (a) diagonal full-body hero 3/4, (b) tight macro sweep across bridge/bow/f-holes, (c) scroll-down neck view emphasizing glowing fingerboard markers.
   - Composite a crisp minimalist **SVG/Canvas scrolling treble-clef notation strip** at the top with a vertical gold playhead marker in **`STUDIO` / FFmpeg** (`-14 LUFS`, exact sample sync).

---

## 2. Pre-Render Self-Audit Gate
- Render **3 preview stills** (hero, bridge macro, fingerboard close-up) at `samples=32`, `50%` resolution on peak active notes; inspect bow-to-string contact, marker alignment, and bloom intensity (avoid clipped white glow) before running the full frame sequence.
