# Top-Down Frozen `Qwen3.5-9B` Embodied Motor-ISA Synthesis, Sub-Millisecond VSA Motor Engram Consolidation & Multi-Environment Bipedal Testing Suite

## 1. Executive Summary & Architectural Significance

A central engineering question for embodied small language models (`<= 9B` parameters, 4-bit quantized, running locally on a single `16 GiB` consumer GPU with `0` gradient updates and `$0.00` cloud spend) is whether the **exact same frozen binary and transformer weights** that resolve `SWE-bench Verified` issues and pass `robosim_gauntlet` perturbation benchmarks can control an unanchored `1.520 m` (`5 ft 0 in`), `32.2 kg` bipedal humanoid top-down from open-ended plain English—**without hardcoded task trajectories, hardcoded gesture scripts, or kinematic world-weld forces (`xfrc_applied == 0`)**.

All structured telemetry and visual renders for this suite are archived in [top_down_9b_vsa_engram_and_multi_env_suite.json](../grading_reports/embodied_9b_and_multi_env_biped/top_down_9b_vsa_engram_and_multi_env_suite.json) and verified via `scripts/verify_audit_bundle.py`:

1. **Zero-Shot Empirical Body Discovery & 8-Opcode Whole-Body `SO(3)` Synthesis**: On startup or hot-swap onto any embodiment (`SO-101` 6-DOF arm or `Talos-5ft` `Mk-I` / `Mk-II` / `Mk-III` 32-actuator biped), the physics bridge performs scratch-`MjData` Jacobian joint-babbling (`_introspect_body_state`) to measure each joint's physical Cartesian/angular effect and exposes live world pose (`pelvis_xy_yaw`), dynamic floor obstacles (`floor_obstacles`), mechanical doors (`doors`), and objects (`objects`) to `:7878`'s frozen `Qwen3.5-9B-Q4_K_M` trunk. The `9B` model emits structured programs over an 8-opcode Motor ISA (`walk_to`, `open_door`, `pick_object`, `move_6dof`, `place_at`, `joint_pose`, `hold_pose`, `invoke_engram`).
2. **Verified-Execution Cerebellar VSA Motor Engram Consolidation (`846 µs` Recall, `0` LLM Tokens)**: Novel multi-joint behaviors (such as turning the head and waving the 5-finger left hand after finishing a placement task) are synthesized once from first principles by `Qwen3.5-9B`, **gated by physical upright verification (`standing == True`, `spinal_vetoes == 0`)**, and minted into `Murmur3`-addressed VSA Motor Engrams (`wave_hello` $\rightarrow$ `0xb45f628a256e16c6`). Subsequent standalone or compound invocations recall and expand the verified motor engram in **`846 µs` (`0.846 ms`) with `0` LLM tokens**.
3. **Full Multi-Environment Unanchored Bipedal Locomotion & Mechanical Latch-Bolt Door Suite (`100%` Pass Rate Across All 3 Suites + Live `:7878` Multi-Room Execution)**:
   - **Suite 1 (`5 / 5` = `100.0%` Randomized Strewn-Obstacle Room Navigation + Far-Table Placement)**: `0` floor-obstacle collisions and `0` falls across all `5` randomized `<freejoint/>` clutter seeds (`101, 202, 303, 404, 505`), achieving **`5.0 mm` mean (`2.9–7.0 mm`)** far-workbench (`X = 3.65 m`) caddy placement accuracy.
   - **Suite 2 (Mechanical Spring-Lever + Sliding Steel Latch-Bolt Door Breach)**: `20 N·m` shove without handle turn physically blocked at **`0.25°`** by the steel latch bolt (negative control), versus **`47.6°`** brass lever depression retracting the bolt, swinging the door **`88.0°`** open, walking `2.20 m` clear into spacious Room B (`1.26 m` past the open door leaf), and holding `cube_amber` **`301.1 mm` (`0.988 ft`)** above the desk at **`45.4°` tilt** (`0.4°` orientation residual, `standing = True`).
   - **Suite 3 & Live `:7878` `Qwen3.5-9B` Multi-Room Apartment Gauntlet (`6.2 m × 4.8 m` Two-Room Suite)**: Weaved Room A strewn obstacles (`0` collisions) $\rightarrow$ unlatched & opened partition door **`89.1°`** (`84.9°` in live `:7878` run) $\rightarrow$ walked across spacious Room B (`pelvis = 4.66 m`, `1.27 m` clear of open door) $\rightarrow$ placed `cube_emerald` in caddy (**`3.4 mm`** automated / **`19.6 mm`** live `9B` `Command #7`) $\rightarrow$ executed recalled `wave_hello` (`0xb45f628a256e16c6`) with **`0` spinal vetoes** and `standing = True`.

---

## 2. Top-Down `Qwen3.5-9B` `SO(3)` Synthesis & VSA Motor Engram Recall Proofs

![Top-Down Frozen Qwen3.5-9B 6-DOF 45-Degree Hold & VSA Motor Engram Verification](../figures/robotics_v0_1_7_5/top_down_9b_hold45_and_wave_engram_verified.png)

All three tabletop capability proofs ran live on `:7878` (`Qwen3.5-9B-Q4_K_M`, `RX 9060 XT` `16 GiB`) driving the unanchored `1.520 m` `Talos-5ft` `Mk-III` hybrid biped (`0.740 m` standard standing manipulation desk, `xfrc_applied == 0`):

| Live `:7878` Plain-English Operator Prompt | Execution Route | Measured Physical Outcome (`MuJoCo 4.2`, `xfrc_applied == 0`) | LLM Tokens / Recall Latency | Spinal Vetoes |
|---|---|---|---:|---:|
| **Test A**: *"Pick and hold the yellow cube 1 foot above its platform at a 45 degree angle"* | `QWEN35_9B_ROCM_TOP_DOWN` (`pick_object` $\rightarrow$ `move_6dof` `[45°,0,0]` $\rightarrow$ `hold_pose`) | **`SOLVED`**: `cube_amber` held suspended at **`309.1 mm`** above `0.740 m` desk (`target 304.8 mm`), wrist tilt **`45.1°`** (`0.1°` error), `6.20 N` peak force, `standing = True`. | System-2 `9B` synthesis | **`0`** |
| **Test B**: *"Move the emerald cube into the dual-bin caddy, and SAPP wave hello once you finish"* | `QWEN35_9B_ROCM_TOP_DOWN` (`0` pre-existing gesture templates) | **`SOLVED`**: Placed `cube_emerald` in caddy (**`18.8 mm`** residual), synthesized 5-finger left-palm + `head_pan` wave from joint descriptions $\rightarrow$ **minted `wave_hello` (`0xb45f628a256e16c6`)**. | System-2 `9B` $\rightarrow$ Cerebellar Mint | **`0`** |
| **Test C**: *"wave hello"* | `SYSTEM1_VSA_MOTOR_ENGRAM` (`0xb45f628a256e16c6`) | **`SOLVED`**: Recalled and executed 5-keyframe verified `wave_hello` engram cleanly (`standing = True`). | **`0` tokens · `846 µs`** | **`0`** |

---

## 3. Multi-Environment Bipedal Navigation, Mechanical Latch-Bolt Door & Apartment Gauntlet

![Multi-Environment Strewn-Obstacle Room, Mechanical Latch-Bolt Door & Spacious Apartment Verification](../figures/robotics_v0_1_7_5/multi_env_obstacle_and_door_suite_verified.png)

### A. Unanchored 12-DOF Locomotion & Mechanical Door Physics (`Zero Fake Solves`)
- **Unanchored 12-DOF Bipedal Gait (`xfrc_applied == 0`)**: Uses closed-form 6-DOF leg inverse kinematics in the yaw-aligned world-horizontal frame rotated by `R_pelvis^T`, Raibert Capture-Point swing-foot placement seeded from live `l_sole_center` / `r_sole_center` TPU sole contact sites, symmetric upper-body CoM centering (`waist_yaw -> 0`), and a `6 cm`-resolution 2D occupancy + `20 cm` repulsive-halo A\* planner with pre-table straight-in alignment (`bx - 0.74 m -> bx - 0.43 m`).
- **True Mechanical Latch-Bolt Door (`sapp_env_door_breach` & `sapp_env_apartment_gauntlet`)**: Standard `980 mm` (`38.5 in`) ADA doorway with a `3.1 kg`, `940 mm` hollow-core hinged door leaf (`door_hinge`), a spring-loaded brass lever handle (`door_handle_joint`, `stiffness = 2.4`, `range = 0..47°`), and a `<equality>`-coupled sliding steel latch bolt (`door_latch_slide`) engaging a physical strike-plate keeper (`door_strike_keeper`). Applying a **`20 N·m` opening torque without depressing the lever handle stops dead at `0.25°`** against the strike plate. Depressing the lever tip downward (`47.6°`) retracts the steel bolt `+25 mm` inside the door stile so a planted double-support forward push swings the door `85°–89°` open into a spacious `3.75 m`-deep Room B (`workbench` placed `2.70 m` past the partition wall so the android operates `> 1.25 m` completely clear of the open door swing arc).

### B. Multi-Environment Suite Quantitative Results

| Environment & Test Case (`1.520 m`, `32.2 kg` Unanchored `Talos-5ft` `Mk-III`) | Floor Obstacle Collisions | Door Lever / Open Angle | Final Standing Pelvis `(X, Y)` (`m`) | Manipulation Outcome | Verdict |
|---|---:|---:|---:|---|---|
| **Suite 1 — Seed `101`** (`5` dynamic `<freejoint/>` obstacles blocking `Y=0`) | **`0`** | — | `(3.224, +0.075)` | `cube_emerald` placed in far caddy (**`6.2 mm`** err) | **`SOLVED`** |
| **Suite 1 — Seed `202`** (`5` randomized `<freejoint/>` obstacles) | **`0`** | — | `(3.232, -0.083)` | `cube_emerald` placed in far caddy (**`2.9 mm`** err) | **`SOLVED`** |
| **Suite 1 — Seed `303`** (`5` randomized `<freejoint/>` obstacles) | **`0`** | — | `(3.205, +0.067)` | `cube_emerald` placed in far caddy (**`7.0 mm`** err) | **`SOLVED`** |
| **Suite 1 — Seed `404`** (`5` randomized `<freejoint/>` obstacles) | **`0`** | — | `(3.239, -0.069)` | `cube_emerald` placed in far caddy (**`5.3 mm`** err) | **`SOLVED`** |
| **Suite 1 — Seed `505`** (`5` randomized `<freejoint/>` obstacles) | **`0`** | — | `(3.208, +0.056)` | `cube_emerald` placed in far caddy (**`3.7 mm`** err) | **`SOLVED`** |
| **Suite 2A — Locked Door Negative Control** (`20 N·m` shove, `0°` lever) | — | `0.0°` / **`0.25°`** | — | Physically blocked by sliding steel latch bolt | **`BLOCKED (Verified)`** |
| **Suite 2B — Door Unlatch + Spacious Room B `1 ft @ 45°` Hold** | **`0`** | **`47.6°` / `88.0°`** | `(3.65, -0.01)` | `cube_amber` held **`301.1 mm`** above desk @ **`45.4°`** (`11.8 mm` 3D err) | **`SOLVED`** |
| **Suite 3 — Full `5.15 m` Apartment Gauntlet (Automated)** | **`0`** | **`47.4°` / `89.1°`** | `(4.66, -0.01)` | `cube_emerald` placed (**`3.4 mm`** err) + VSA `wave_hello` (`0xb45f628a256e16c6`) | **`SOLVED`** |
| **Live `:7878` `Qwen3.5-9B` Multi-Room Prompt (`Command #7`)** | **`0`** | **`>45°` / `84.9°`** | `(4.652, -0.002)` | `11 / 11` primitives: `cube_emerald` placed (**`19.6 mm`** err) + recalled `wave_hello` (`0` vetoes) | **`SOLVED`** |

---

## 4. Engineering Boundaries & Next Hardware-Validation Milestones

1. **Flat-Floor Rigid-Body Simulation vs. Real-World Terrain & Vision-Only SLAM**:
   - While all walking, obstacle contact, latch-bolt mechanics, and manipulation forces use 100% unanchored MuJoCo 4.2 contact physics (`xfrc_applied == 0`), the current multi-room navigation planner consumes structured 3D obstacle/door bounding perceptions from the simulation bridge rather than raw stereo visual SLAM over uneven floors, compliant carpets, or actuator cable drag.
2. **Spring-Return Self-Closing Fire Doors**:
   - The tested lab door models a standard ball-bearing hinged interior/lab door (`damping = 0.12`, spring-loaded latch lever `stiffness = 2.4`) that remains open at `85°–89°` once unlatched and pushed clear. Heavy hydraulic self-closing fire doors that swing shut onto the robot mid-passage will require coordinated bimanual hold-open traversal (`right` unlatch/push $\rightarrow$ `left` forearm door-check hold while stepping through), which the `Mk-III` bimanual morphology directly supports as a follow-on skill.
3. **Physical Hardware Bench (`Beta` Grant Milestone)**:
   - As noted across all robotics reports in this repository, `0` physical servo or bipedal hardware experiments have been executed prior to funding; the capital allocation in [README.md](../README.md) directly funds tabletop manipulator bring-up first before scaling physical actuator validation.
