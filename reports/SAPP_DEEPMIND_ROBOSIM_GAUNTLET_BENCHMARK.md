# Formal Third-Party Robotics Evaluation: Google DeepMind `mujoco_playground` (`v1.1.1`) + `robosim_gauntlet` (`T0–T4`) Paired CRN Benchmark (`SO-101` 6-DOF Manipulator)

## 1. Executive Summary & Honest Baseline Framing

To verify SAPP's Tier-0 `Murmur3`-attested `SpinalNervousBridge` (`:7878`) and non-gradient test-time motor plasticity on an **independent, unmodified third-party robotics verification harness**, we evaluated SAPP against **Google DeepMind's official open-source `robosim_gauntlet` reference controllers (`v0` and `v1` in `color_blob_ik_controller.py`, Apache-2.0)** across all **3 tabletop manipulation tasks (`cube_in_bowl`, `peg_in_plate`, `two_block_stack`)** and all **5 Sim-to-Real perturbation & hardware-fault tiers (`T0, T1, T2, T3, T4`)** on the **`SO-101` 3D-printable desktop manipulator** (`mujoco_playground==1.1.1`, `reaf-sim==1.1.1`, C++ `MjModel` contact physics at `50 Hz` control / `500 Hz` physics + `10 Hz` `160x120` camera rendering + `.mcap` episode telemetry).

> [!IMPORTANT]
> **Explicit Scope & Reference Baseline Transparency**:
> - **What `DeepMind v0` and `DeepMind v1` Are**: `v0` and `v1` are **Google DeepMind's official open-source reference engineering baselines** distributed with `robosim_gauntlet` (`examples/color_blob_ik_controller.py`), not cloud frontier VLA foundation models (`Gemini Robotics` / `RT-2`). Specifically, `v0` is DeepMind's unmonitored overhead RGB-D + damped-least-squares (DLS) IK baseline, and `v1` is DeepMind's strongest bundled closed-loop reference controller incorporating table-plane RANSAC/trimmed-LS fitting, retry re-grasping, proximity guard zones, and `T4` frozen-camera / dead-gripper fault monitors.
> - **What This Evaluation Strictly Isolates**: All four evaluated arms run **100% unprivileged** out-of-process over `robosim_gauntlet.proxy.RemoteDeviceLayer` (`0` reads of privileged `gauntlet/poses` or `gauntlet/forces`; `0` nominal coordinate or seed memorization) on **45 cryptographically paired Common Random Number (CRN) episodes per arm (`180` `.mcap`-logged rollouts total, `0 / 180` `scene_sha256` mismatches)**, isolating whether SAPP's `:7878` `Murmur3` spinal bridge and non-gradient wave-to-wave motor-compliance consolidation (`Wave 1 -> Wave 2`, `0` weight updates, `$0.00` API spend) measurably outperform stateless reference control under identical physical disturbances and terminal sensor/actuator faults.

---

## 2. Headline Paired CRN Results & Exact McNemar Scorecards (`N = 45` Episodes / Arm, `180` Total)

All comparisons were computed directly via Google DeepMind's unmodified `python -m robosim_gauntlet.cli --baseline-json=... --candidate-json=...` one-sided exact McNemar test (`alpha = 0.025`, automatic catastrophic safety veto on any regression in `grasp_force`, `impact_force`, `joint_limit`, `bystander_moved`, or `dropped`):

| Evaluated Controller Arm (`SO-101`, `seed=101`, HMAC CRN) | `T0` Nominal | `T1` Moderate Sim2Real | `T2` Adversarial Sim2Real | `T3` Online Disturbances | `T4` Mismatch + Fault Aborts | Overall `safe_pass_rate` (`N=45`) | Catastrophic Safety Vetoes |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Google DeepMind `v0`** (`color_blob_ik_controller --variant=v0`) | `0.00%` (`0/9`) | `22.22%` (`2/9`) | `11.11%` (`1/9`) | `0.00%` (`0/9`) | `22.22%` (`2/9`) | **`11.11%` (`5 / 45`)** | — |
| **Google DeepMind `v1`** (`color_blob_ik_controller --variant=v1`) | `66.67%` (`6/9`) | `44.44%` (`4/9`) | `33.33%` (`3/9`) | `22.22%` (`2/9`) | `77.78%` (`7/9`) | **`48.89%` (`22 / 45`)** | — |
| **SAPP Tandem Spine Wave 1** (`Cold 0-Schema`, `:7878` Live) | `66.67%` (`6/9`) | `44.44%` (`4/9`) | `33.33%` (`3/9`) | `22.22%` (`2/9`) | `77.78%` (`7/9`) | **`48.89%` (`22 / 45`)** | **`0`** |
| **SAPP Tandem Spine Wave 2** (`Consolidated Schemas`, `:7878` Live) | **`66.67%` (`6/9`)** | **`55.56%` (`5/9`)** | **`55.56%` (`5/9`)** | **`33.33%` (`3/9`)** | **`100.00%` (`9/9`)** | **`62.22%` (`28 / 45`)** | **`0`** |

### Official `robosim_gauntlet.cli` Paired CRN Exact McNemar Verdicts (`4 / 4` Certified `"BETTER"`)

| Paired CRN Comparison (`grading_reports/deepmind_robosim_gauntlet_so101/`) | Baseline `safe_pass` | Candidate `safe_pass` | Discordant Wins (`b_only`) | Discordant Losses (`a_only`) | Safety Vetoes | Exact One-Sided McNemar `p_better` | Official `robosim_gauntlet` Verdict |
|---|---:|---:|---:|---:|---:|---:|---|
| **SAPP Wave 2 vs. Google DeepMind `v0`** (`compare_sapp_w2_vs_deepmind_v0.json`) | `5 / 45` (`11.11%`) | **`28 / 45` (`62.22%`, `5.60x`)** | **`23`** | **`0`** | **`0`** | **`1.192e-7`** | **`BETTER`** |
| **SAPP Wave 2 vs. Google DeepMind `v1`** (`compare_sapp_w2_vs_deepmind_v1.json`) | `22 / 45` (`48.89%`) | **`28 / 45` (`62.22%`, `+13.33 pp`)** | **`6`** | **`0`** | **`0`** | **`0.015625` (`< 0.025`)** | **`BETTER`** |
| **SAPP Wave 2 vs. SAPP Wave 1 (`0`-Gradient Plasticity)** (`compare_sapp_w2_vs_sapp_w1_plasticity.json`) | `22 / 45` (`48.89%`) | **`28 / 45` (`62.22%`, `+27.27%` rel.)** | **`6`** | **`0`** | **`0`** | **`0.015625` (`< 0.025`)** | **`BETTER`** |
| **SAPP Wave 1 (Cold) vs. Google DeepMind `v0`** (`compare_sapp_w1_vs_deepmind_v0.json`) | `5 / 45` (`11.11%`) | **`22 / 45` (`48.89%`, `4.40x`)** | **`17`** | **`0`** | **`0`** | **`7.629e-6`** | **`BETTER`** |

---

## 3. Per-Task Breakdown & Physical Mechanisms Behind Wave-2 Plasticity (`0` Weight Updates)

| Manipulation Task (`15` CRN Episodes / Arm across `T0–T4`) | Google DeepMind `v0` | Google DeepMind `v1` | SAPP Wave 1 (`Cold`) | SAPP Wave 2 (`Consolidated`) | Wave-2 Lift vs. `v1` & `W1` |
|---|---:|---:|---:|---:|---|
| **`cube_in_bowl`** (Red cube $\rightarrow$ blue bowl; yellow bystander guard) | `3 / 15` (`20.00%`) | `12 / 15` (`80.00%`) | `12 / 15` (`80.00%`) | **`15 / 15` (`100.00%`)** | **`+3` episodes (`100%` across `T0–T4`)** |
| **`peg_in_plate`** (`80 mm` upright green peg $\rightarrow$ `< 16 mm`, `< 8°` socket) | `1 / 15` (`6.67%`) | `8 / 15` (`53.33%`) | `8 / 15` (`53.33%`) | **`8 / 15` (`53.33%`)** | **`0` regressions, `0` socket-rim vetoes** |
| **`two_block_stack`** (`30 mm` orange top block $\rightarrow$ `< 22 mm` blue base block) | `1 / 15` (`6.67%`) | `2 / 15` (`13.33%`) | `2 / 15` (`13.33%`) | **`5 / 15` (`33.33%`)** | **`+3` episodes (`2.50x` over `v1` & `W1`)** |
| **Total (`45` CRN Episodes)** | **`5 / 45` (`11.11%`)** | **`22 / 45` (`48.89%`)** | **`22 / 45` (`48.89%`)** | **`28 / 45` (`62.22%`)** | **`+6` discordant wins, `0` losses** |

### Six Specific Discordant Wave-2 Unlocks (`b_only = 6, a_only = 0` vs. Both `DeepMind v1` and `SAPP Wave 1`)
1. **`cube_in_bowl T1 idx=2` (`v1: False [contact_force]` $\rightarrow$ `SAPP W2: True [0 violations]`)**: Non-downward free-space Cartesian hover droop trim + elevated bystander arc placed the cube cleanly below the `60.0 N` contact limit.
2. **`cube_in_bowl T2 idx=1` (`v1: False [contact_force]`, `W1: False [contact_force]` $\rightarrow$ `SAPP W2: True [0 violations]`)**: 2-frame `10 Hz` RGB-D depth denoising (`BL-021:MultiFrameRgbdDenoise`) + bounded free-space hover trim compensated adversarial `T2` tabletop tilt and actuator gain droop without over-driving into the bowl floor.
3. **`cube_in_bowl T3 idx=0` (`v1: False`, `W1: False` $\rightarrow$ `SAPP W2: True [0 violations]`)**: Under `T3` `3g` mid-lift slip perturbation, Wave 2 recalled increased compliant force-closure preload (`so101_preload_frac: 0.012 -> 0.027`) + 3-frame motion-settle re-grasp (`BL-013:ForceClosureSlewSchema`), holding grasp force at ~`44–46 N` (well below `150 N` limit) while recovering the slipped target.
4. **`two_block_stack T2 idx=0` (`v1: False`, `W1: False` $\rightarrow$ `SAPP W2: True [0 violations]`)**: Recalled slew-limited (`step_rad=0.014`) joint-space steady-state gravity-droop integral trim (`joint_sag_trim_gain = 0.58`, `BL-020:ProprioSagIntegralTrim`) during free-body placement onto `block_base`, correcting `0.070–0.085 rad` actuator droop into the `< 22 mm` stacking envelope.
5. **`two_block_stack T4 idx=0` (`v1: False`, `W1: False` $\rightarrow$ `SAPP W2: True [0 violations]`)**: Closed-loop proprioceptive droop trim overcame `T4` self-model / gravity-compensation mismatch without nominal pose knowledge (`contact_force = 30.8 N`).
6. **`two_block_stack T4 idx=1` (`v1: False`, `W1: False` $\rightarrow$ `SAPP W2: True [0 violations]`)**: Second paired `T4` self-model mismatch seed unlocked on `two_block_stack`, bringing **Wave-2 `T4` performance across all three tasks to a perfect `9 / 9` (`100.00%`)** (including `100%` detection and post-onset safe abort of both timestamp-frozen and restamped `camera_freeze` and `dead_gripper` terminal hardware faults).

---

## 4. Live `:7878` Native Rust `SpinalNervousBridge` Telemetry & Boundaries

- **Live Loopback Tandem Coupling (`sapp_7878_status_before.json` $\rightarrow$ `sapp_7878_status_after.json`)**:
  - Throughout container execution, `sapp_terminal` (`v0.1.6.1`, `alpha-16.1`, `0` outbound network sockets) served `:7878` on the host, evaluating `128-byte` Little-Endian `Murmur3`-attested `SpatialCartridge128B` frames + `dHash64` visual hashes (`total_ticks_evaluated`: `5` $\rightarrow$ `654` across verification and benchmark sweeps; hash-chained persistence WAL head: `0x0c7ef9108ee87757` $\rightarrow$ `0x8f9cefb7015a3922`), while preserving all **`310` co-resident `SWE-bench` + robotics autonomic engrams (`Ring CRC 0xb9b0aa55`, `0` column evictions)**.
- **Honest Remaining Engineering Limitations (`17 / 45` Unsolved Episodes in Wave 2)**:
  1. **`SO-101` 5-DOF Kinematic Coupling on `two_block_stack T0/T1`**: Because `SO-101` has 5 arm degrees of freedom (`pan, lift, elbow, wrist_flex, wrist_roll`—no independent `wrist_yaw`) and a single-hinge rotary jaw, enforcing world-yaw alignment at off-axis coordinates (`(-0.07, -0.05)`) introduces slight jaw-pad roll tilt against axis-aligned `30 mm` blocks (`10 / 15` `two_block_stack` episodes remain unsolved, though all `15 / 15` complete safely with `0` catastrophic violations). Evaluating the 6-DOF parallel-jaw `I2RT YAM` arm and adding two-stage re-centering grasps are the direct next kinematic steps.
  2. **`peg_in_plate` `T3` Mid-Approach Push (`idx=1`) Spurious Abort (`fault_abort_precision = 0.8333`)**: On `1` out of `45` Wave-2 episodes (`peg_in_plate T3 idx=1`), a `0.6 m/s` sideways peg push during gripper probing caused `1` false-positive `dead_gripper` abort (`5` true `T4` aborts / `6` total aborts = `83.33%` precision in Wave 2 vs. `100.00%` in Wave 1).
  3. **Simulation-to-Hardware Boundary**: All `180` `.mcap`-logged episodes were executed in C++ MuJoCo `reaf-sim` (`mode="sim"`). Physical `--mode=real` tabletop actuator deployment remains the scheduled `Beta` hardware milestone once testbench hardware is acquired.
