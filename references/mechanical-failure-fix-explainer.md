# 3D Mechanical Explainer Studio: Failure → Fix Storytelling (`bpy`)

Clean-room workflow for turning mechanical engineering concepts (steering, differentials, gearboxes, suspension, linkages, robot drivetrains) into viral, crystal-clear **3D Blender explainers** that anyone understands instantly — even on mute.

*(Pairs with `FORGE` for STEP/CAD geometry, `TITAN` for robotics kinematics, and `DIRECTOR` for pacing.)*

---

## 1. The "Naive Build → Break It → Fix One Part" Arc

Never dump a finished complex CAD assembly in frame 1. Build comprehension **one failure at a time**:

1. **Hook With Stakes:** Show the simplest naive machine carrying a recognizable real-world stake (e.g., stacked cans on a wagon, a fragile payload, a ball on a rail).
2. **Strip to Skeleton:** Fade/remove the outer shell to expose raw structural rails, pivots, and wheels on a clean studio grid.
3. **Break It Physically On Camera:** Animate the naive flaw visibly — tire scrub skid marks, colliding teeth, slipping belts, or tipping payload — instead of explaining it with paragraphs.
4. **Tactile Part Swap:** Prop the chassis on wooden blocks/stands during upgrades when swapping a bracket, clevis, or knuckle — tiny physical storytelling beats earn retention.
5. **Geometric Proof Rig:** Overlay physical math directly in 3D space:
   - **Taut string rays** connecting each wheel axle normal to a **floor pivot cone** (`Instantaneous Center of Rotation / ICR`), plus rear-axle-midpoint lines showing why angled arms produce unequal inner/outer wheel angles.
   - **Bold 3D force/error arrows** (red = scrub/slip/conflict, blue/cyan = corrected alignment/self-centering).
   - **Name-After-Pain Rule:** introduce every engineering term (*knuckle*, *tie rod*, *Ackermann steering*) **only after** the viewer watches the failure that forces it — end with *"Congratulations, you just invented X."*
6. **Color-Coded Payoff:** Flip tire/part accent color AND floor trace color simultaneously once solved (e.g., black rubber + smeared skid marks → crisp blue tires + clean concentric parallel arcs around the pivot cone).
7. **Callback Ending:** Re-mount the original shell and stakes from frame 1 — now it glides smoothly with zero spill.

---

## 2. Bright White Tiled Lab Look (Anti Dark-Slop)

Dark neon voids hide linkage joints and cast muddy reflections. For mechanical clarity:
- **Floor:** large light-grey/off-white satin tile grid (subtle bevel seams give instant camera speed & scale cues) — never featureless white void.
- **Backdrop:** gentle pale-blue sky gradient / bright studio HDRI horizon.
- **Key light:** crisp directional sun (`angle ~1.5°–3°`) casting clean readable shadows on the floor tiles so floating vs grounded parts read unambiguously.
- **Fill:** subtle sky bounce hemisphere keeping shadowed undersides legible.

---

## 3. Color Semantic Lock (One Color = One Meaning)

Keep material assignment strictly disciplined across the entire video:

| Visual Role | Recommended Material / Color | Meaning |
| :--- | :--- | :--- |
| Frame / Rails / Brackets | Brushed neutral aluminum / silver | Static structure |
| Active Mechanism / Linkages | Warm machined brass / gold | The hero moving part being studied |
| Naive / Failing State | Matte black rubber + black floor skid marks | Scrubbing, binding, or wrong geometry |
| Corrected / Optimal State | Crisp blue/cyan tires + smooth blue arcs | Concentric, zero-scrub, solved geometry |
| Error / Slip Vector | Sharp red 3D arrow / wedge | Force fighting the motion |
| Geometry Proof Lines | Taut orange string + floor pivot cone | Axis intersection / ICR proof |

---

## 4. Caption & Framing Hygiene

- **Single-word bold white uppercase pop captions** with crisp dark outline placed in the lower-third center (`WHOLE`, `BOLT`, `SWAP`, `TURN`, `STRAIGHT`) — never cover the hero joint with multi-line paragraphs.
- **Camera rule:** alternate tight macro shots on the active pivot (`50–85 mm`) with high 3/4 establishing shots showing the full floor arc trace (`28–35 mm`).
- **Trajectory helper:** generate exact Ackermann inner/outer steering angles, ICR points, and parallel-steering scrub error JSON via [`templates/ackermann_kinematics_check.py`](../templates/ackermann_kinematics_check.py) before keyframing Blender `bpy` rigs.

---

## 5. Dark-Mat Exploded Assembly Variant (Precision Hardware Showcase)
For zero-dialogue precision mechanism reels (e.g. capstan drives, cycloidal reducers, swerve pods):
- **Stage & Palette:** matte charcoal drafting grid floor (`#141517`) with soft top key light; color-code roles cleanly — dark slate housing plates, matte sage/olive drum/rotor, anodized orange moving pinion sleeve/tensioner, brushed steel motor & bearings.
- **Assembly Beat Sequence:** hold assembled hero → vertical Z-explode with aligned fastener/bearing stack → macro hero of pinion/cable wraps → bottom-up assembly cuts (motor + pinion sleeve → lower bearing plate → drum + cable wrap → exposed top tensioner pocket → upper clamp plate + corner bolts) → final turntable lock.
