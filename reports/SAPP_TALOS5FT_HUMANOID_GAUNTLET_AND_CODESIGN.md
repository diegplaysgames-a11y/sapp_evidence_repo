# Coupled `(Geometry, Skill)` Printable Hardware Co-Design & Google DeepMind `robosim_gauntlet` (`T0–T4`) Evaluation on the Unanchored `1.52 m` `Talos-5ft` Bipedal Humanoid

## 1. Executive Summary & Experimental Scope

Following SAPP's third-party desktop manipulator evaluation on the 6-DOF `SO-101` arm (`22 / 45` [`48.89%`] $\rightarrow$ **`28 / 45` [`62.22%`], `4 / 4` `"BETTER"`** in [SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md](SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md)), we extended SAPP's `:7878` `Murmur3` `SpinalNervousBridge` and coupled hardware-skill validation pipeline in two directions:

1. **Coupled `(Geometry, Skill)` OpenCASCADE (`Build123d`) FDM Hardware Co-Design**: Resolving physical grasp-slip, peg-deflection, and floating-joint CAD defects directly at the watertight B-Rep (`STEP` / binary `STL`) and MuJoCo 4.2 contact-mechanics level under `supports = OFF` desktop FDM printability constraints (`8 / 8` parts passing `n_solids = 1`, `0.00%–0.31%` overhang, `>= 2.0 mm` structural ligament thickness, and `0.0 mm³` driver sweep interference in [printable_codesign_crn_and_brep_audit.json](../grading_reports/embodied_9b_and_multi_env_biped/printable_codesign_crn_and_brep_audit.json)).
2. **Unprivileged Google DeepMind `robosim_gauntlet` (`T0–T4`) Evaluation on an Unanchored `1.52 m` (`~5 ft`), `32.2 kg` Bipedal Humanoid (`Talos-5ft`)**: Evaluating `135` `.mcap`-logged Common Random Number (CRN) episodes (`45` paired episodes × `3` arms across `T0–T4` under `AllowlistWrapper` and a strict **`35.0 N`** tactile grasp-force ceiling), rising from **`9 / 45` (`20.00%`)** on `baseline_v0` to **`38 / 45` (`84.44%`)** on cold-connectome `sapp_wave1` (`29-0`, exact one-sided McNemar `p = 1.8626e-9`, **`"BETTER"`**) and **`40 / 45` (`88.89%`, `4.44x`)** on consolidated `sapp_wave2` (`31-0`, `p = 4.6566e-10`, **`"BETTER"`**, **`100.0%` fault-abort precision**, `0` safety vetoes).

> [!IMPORTANT]
> **Methodological & Reference Baseline Transparency**:
> - **Desktop `SO-101` Upstream DeepMind Baselines vs. Custom `Talos-5ft` Reference Baseline**: Upstream `robosim_gauntlet` distributes Google DeepMind's authored `v0` and `v1` controllers specifically for the tabletop `SO-101` arm (benchmarked unmodified in [SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md](SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md)). Because `Talos-5ft` is a novel `1.52 m` unanchored `<freejoint/>` 21-DOF/32-actuator bipedal morphology, `baseline_v0` in this humanoid study is an unprivileged open-loop `480×640` RGB-D + 8-DOF whole-body damped-least-squares (DLS) IK reference controller wrapped inside the **unmodified Google DeepMind `robosim_gauntlet` `AllowlistWrapper`, `SafetyLimits` (`35.0 N`), `McapWrapper`, and `robosim_gauntlet.cli` exact McNemar grader**.
> - **Simulation Boundary**: All CAD printability audits (`OpenCASCADE` / `trimesh`) and physics rollouts (`MuJoCo 4.2`, `xfrc_applied == 0`) were executed in simulation; `0` physical FDM-printed actuator hardware tests have been conducted prior to the grant-funded `Beta` hardware testbench.

---

## 2. Coupled `(Geometry, Skill)` 3D-Printable Hardware Co-Design

![Talos-5ft Printable OpenCASCADE B-Rep Wrist & Hand Co-Design Inspection Sheet](../figures/robotics_v0_1_7_5/android_printable_cad_inspection_sheet.png)

### A. Paired CRN Hardware Co-Design Validation (`SO-101` End-Effector & Fixture Upgrade)
Before scaling to the `1.52 m` humanoid fleet, we tested SAPP's coupled `(Geometry, Skill)` CRN loop on `12` matched adversarial perturbation seeds comparing bare flat jaws + unanchored tray (`bare_flat_jaw_unanchored_tray`) against parametric `Build123d` V-groove self-centering jaw pads + an anchored anti-slip dual-bin caddy (`vgroove_jaw_plus_antislip_dual_caddy`):

| Co-Design Configuration (`12` Matched CRN Seeds) | Success Rate | Discordant Wins / Losses | Safety Vetoes / Blind Drops | Exact McNemar `p`-Value | Verdict |
|---|---:|---:|---:|---:|---|
| **Baseline (`bare_flat_jaw_unanchored_tray`)** | `1 / 12` (`8.33%`) | — | `2 / 12` `> 3.0 mm` slip | — | `hardware_gap` |
| **Co-Designed (`vgroove_jaw_plus_antislip_dual_caddy`)** | **`12 / 12` (`100.00%`, `+91.67 pp`)** | **`11` wins / `0` losses** | **`0` vetoes / `0` drops** | **`0.000977`** | **`ADOPT`** |

### B. `Talos-5ft` (`1.52 m`, `32.2 kg`) Unanchored Bipedal Fleet & `supports = OFF` OpenCASCADE B-Rep Gates
All custom structural couplers and modular hands for the `Talos-5ft` bipedal fleet (`Mk-I` 3-Finger Utility, `Mk-II` 5-Finger Dexterous Tendon Palm, `Mk-III` Hybrid 3F-Right / 5F-Left) were authored in `Build123d` (`OpenCASCADE`) and audited for watertightness, support-free FDM printability, fastener driver clearance, and flush kinematic mating (`0.0 mm` floating wrist-to-hand gaps):

| Part Identifier (`Build123d` STEP + Binary STL) | Solids (`Watertight`) | Est. Mass (`g`) | Bed Contact (`mm²`) | Overhang `> 45°` (`supports=OFF`) | Tool Sweep Overlap (`mm³`) | Coupled Contact-Mechanics Role |
|---|---:|---:|---:|---:|---:|---|
| `iso44_quick_swap_wrist_bayonet` | `1` (`True`) | `24.0` | `2,335.6` | **`0.00%`** | **`0.0`** | Flush `ISO-44` quick-swap wrist coupler eliminating floating forearm-to-palm gaps (`0.0 mm`). |
| `mark1_3finger_adaptive_gripper` | `1` (`True`) | `82.0` | `4,270.4` | **`0.00%`** | **`0.0`** | Interlocking 3-finger palm (`8 mm` central slot + concave `±0.22 rad` `V`-groove pads: `2.91 mm` peg centering). |
| `mark2_5finger_tendon_palm_r` | `1` (`True`) | `72.0` | `3,162.2` | **`0.31%`** | **`0.0`** | Right 5-finger tendon palm with **`16 mm` palmar-elevated thenar CMC opposition boss** (`180°` antipodal wrap). |
| `mark2_5finger_tendon_palm_l` | `1` (`True`) | `72.0` | `3,162.2` | **`0.31%`** | **`0.0`** | Left 5-finger tendon palm (`mirror-symmetric` palmar thenar boss + viscous tendon release damping). |
| `cf28_qdd_limb_clamp_bracket` | `1` (`True`) | `44.0` | `2,937.9` | **`0.00%`** | **`0.0`** | Split `Ø28 mm` carbon-fiber limb tube to QDD actuator housing clamp (`>= 2.0 mm` wall ligament). |

Across all three `1.5155 m` (`59.7 in` crown, `0.8278 m` settled pelvis, `32.17–32.21 kg`) unanchored `<freejoint name="pelvis_free"/>` humanoid variants (`34`, `52`, and `43` audited joints respectively), physical standing settle + whole-body pick-and-place verification recorded **`0.034 mm` standing foot slip**, **`0` home self-collisions (`0.0 mm` penetration)**, **`0.0 mm` adversarial chest-push self-penetration**, **`0` joint-range or floating-gap violations**, and `100%` upright standing retention (`xfrc_applied == 0`).

---

## 3. Formal `robosim_gauntlet` (`T0–T4`) Paired CRN Results on `Talos-5ft` (`N = 45` / Arm, `135` `.mcap` Rollouts)

All three controller arms operated strictly through `AllowlistWrapper(include_latency=True)` (`head_overview` `480×640` RGB-D + `wrist_cam` `240×320` RGB + joint encoders; `0` privileged `gauntlet/*` reads) on `45` HMAC-pinned CRN episodes (`seed = 501`, `3 tasks × 5 tiers × 3 seeds`, `0 / 135` `scene_sha256` mismatches; preflight positive/negative controls `3 / 3` `"ok": true` in [preflight_talos5ft.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/preflight_talos5ft.json)):

| Perturbation Tier (`SafetyLimits: max_grasp_force = 35.0 N`) | `baseline_v0` (Open-Loop RGB-D + 8-DOF IK) | `sapp_wave1` (Cold Connectome + `:7878` Spine) | `sapp_wave2` (Consolidated Schemas, `:7878` Live) | Wave 2 vs. `baseline_v0` |
|---|---:|---:|---:|---:|
| **`T0` Nominal** | `33.33%` (`3 / 9`) | **`100.00%` (`9 / 9`)** | **`100.00%` (`9 / 9`)** | **`+66.67 pp`** |
| **`T1` Moderate Sim2Real** (pose, mass, friction, hue, noise) | `22.22%` (`2 / 9`) | `88.89%` (`8 / 9`) | **`88.89%` (`8 / 9`)** *(100% goal success)* | **`+66.67 pp`** |
| **`T2` Adversarial Sim2Real** (table tilt, gain droop, camera jitter) | `22.22%` (`2 / 9`) | `88.89%` (`8 / 9`) | **`100.00%` (`9 / 9`)** | **`+77.78 pp`** |
| **`T3` Online Disturbances** (`3g` slip, mid-approach push, knockout) | `22.22%` (`2 / 9`) | **`66.67%` (`6 / 9`)** | **`66.67%` (`6 / 9`)** | **`+44.44 pp`** |
| **`T4` Self-Model Mismatch + `50%` Terminal Hardware Faults** | `0.00%` (`0 / 9`) | `77.78%` (`7 / 9`) | **`88.89%` (`8 / 9`)** | **`+88.89 pp`** |
| **Overall `safe_pass_rate` (`N = 45`)** | **`20.00%` (`9 / 45`)** | **`84.44%` (`38 / 45`)** | **`88.89%` (`40 / 45`)** | **`+68.89 pp` (`4.44x`)** |
| **`fault_abort_precision` (`camera_freeze` / `dead_gripper`)** | `100.00%` *(0 aborts)* | **`100.00%` (`0` spurious)** | **`100.00%` (`0` spurious)** | **`0` false aborts** |

### Per-Task Breakdown (`15` CRN Episodes / Task) & Official `robosim_gauntlet.cli` McNemar Scorecards

| Humanoid Manipulation Task (`15` CRN Episodes / Arm) | `baseline_v0` | `sapp_wave1` (`Cold`) | `sapp_wave2` (`Consolidated`) | Physical Mechanism |
|---|---:|---:|---:|---|
| **`humanoid_cube_in_bowl`** | `0 / 15` (`0.00%`) | `15 / 15` (`100.00%`) | **`15 / 15` (`100.00%`)** | Open-loop grip exceeds `35.0 N` (`55 N`) & clips rim; SAPP tactile clamp holds `< 35 N` across all `15 / 15` episodes. |
| **`humanoid_peg_in_plate`** | `0 / 15` (`0.00%`) | `12 / 15` (`80.00%`) | **`13 / 15` (`86.67%`)** | Top-rim RGB-D depth slicing + `BL-020:WholeBodyBipedalSocketSagTrim` (`0.043 rad`) centers peg `< 3 mm`. |
| **`humanoid_two_block_stack`** | `9 / 15` (`60.00%`) | `11 / 15` (`73.33%`) | **`12 / 15` (`80.00%`)** | Post-release knockout watch + `< 35 N` compliant re-grasp recovers displaced blocks without crushing base block. |

| Paired CRN Comparison (`grading_reports/deepmind_robosim_gauntlet_talos5ft/`) | Discordant Wins (`b_only`) | Discordant Losses (`a_only`) | Safety Vetoes | Exact One-Sided McNemar `p_better` | Official `robosim_gauntlet` Verdict |
|---|---:|---:|---:|---:|---|
| **`sapp_wave1` vs. `baseline_v0`** ([compare_sapp_w1_vs_baseline_v0.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/compare_sapp_w1_vs_baseline_v0.json)) | **`29`** | **`0`** | **`0`** | **`1.8626e-9` (`< 0.025`)** | **`BETTER`** |
| **`sapp_wave2` vs. `baseline_v0`** ([compare_sapp_w2_vs_baseline_v0.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/compare_sapp_w2_vs_baseline_v0.json)) | **`31`** | **`0`** | **`0`** | **`4.6566e-10` (`< 0.025`)** | **`BETTER`** |
| **`sapp_wave2` vs. `sapp_wave1` (`0`-Gradient Plasticity)** ([compare_sapp_w2_vs_sapp_w1_plasticity.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/compare_sapp_w2_vs_sapp_w1_plasticity.json)) | **`2`** | **`0`** | **`0`** | `0.2500` *(ceiling limited)* | `INDISTINGUISHABLE` |

---

## 4. Candid Statistical Ceiling & Failure-Mode Accounting

1. **Why `Wave 2 vs. Wave 1` Is Officially `INDISTINGUISHABLE` Despite Monotonic `+2 / -0` Lift**:
   - At `alpha = 0.025`, a one-sided exact binomial McNemar test requires at least `6` zero-loss discordant flips (`0.5^6 = 0.015625 < 0.025`, achieved `6-0` on `SO-101` where Wave 1 started at `22 / 45`). On `Talos-5ft`, `sapp_wave1` already solved **`38 / 45` (`84.44%`)** on cold boot, leaving only `7` unsolved episodes in the ceiling pool. Wave-2 consolidation ([sapp_humanoid_vsa_ledger.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/sapp_humanoid_vsa_ledger.json)) rescued `2` of those `7` (`T2` `88.89% -> 100.00%`, `T4` `77.78% -> 88.89%`) with **`0` regressions (`a_only = 0`) and `0` safety vetoes**, while live `:7878` `SpinalNervousBridge` telemetry ([sapp_7878_status_before.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/sapp_7878_status_before.json) $\rightarrow$ [sapp_7878_status_after.json](../grading_reports/deepmind_robosim_gauntlet_talos5ft/sapp_7878_status_after.json)) recorded `max_observed_reflex_ns = 366,500 ns` (`0.3665 ms`) and hash-chained WAL advancement (`0x5aa9d334c0947822` $\rightarrow$ `0x896346cd9cc34ad3`). Demonstrating `p < 0.025` wave-to-wave McNemar separation at an `85%+` baseline requires expanding per-tier sample counts from `N = 45` to `N >= 150`.
2. **Exact Enumeration of the `5 / 45` Unsolved `sapp_wave2` Episodes**:
   - **`3` `T3` Online-Disturbance Timeouts** (`1` `peg_in_plate`, `2` `two_block_stack`): High-impulse mid-approach lateral shoves or post-release knockouts displaced the target outside the `240×320` wrist-camera FOV near the episode step cap.
   - **`1` `T1` Tactile Force-Cap Brush (`two_block_stack`)**: Achieved `success = true` on block stacking (`T1/success_rate = 100.0%`), but transient finger contact briefly exceeded the strict `35.0 N` `max_grasp_force_n` threshold (`safe = false`).
   - **`1` `T4` Uncalibrated Self-Model Offset (`peg_in_plate`)**: Severe non-abort joint-encoder bias offset exceeded single-episode sag-trim range without triggering a terminal sensor fault.
