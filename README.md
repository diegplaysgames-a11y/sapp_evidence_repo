# SAPP — Alpha-Stage Deterministic Control & Subcortical Test-Time Plasticity Evidence Bundle (`v0.1.2.9` – `v0.1.5.5`)

> **Technical Due-Diligence & Reproducibility Repository (`Alpha` Systems-Engineering Prototype)**  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB` CPU L3 Subcortical State)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates**) · **Cloud/API Spend**: **`$0.00`**

---

## Architectural Foundation & Project Inflection Point

**SAPP (Subcortical Autonomic Plasticity & Percolation, `v0.1.2.9` – `v0.1.5.5`) is a solo-engineered native Rust deterministic control and non-gradient test-time plasticity runtime built and validated on self-supplied consumer hardware (`1x AMD Radeon RX 9060 XT` `16 GiB`, `$0.00` cloud/API spend).** Across `618+` closed-loop benchmark episodes (`500 / 500` `SWE-bench Verified` across all `12` repositories + `118` `SWE-bench Lite` + controlled single-binary `20 + 20` Hermetic `Slice 3` `A/B` experiments), this repository documents an end-to-end operational software foundation combining volatile in-RAM Copy-on-Write pre-commit verification (`ShadowCrucible`), `< 80 µs` zero-copy VRAM KV/GDN state probes (`SharedKVReflex`), `< 500 ns` `256`-bit grammar-masked action bounding (`ReceptorMask256`), and a `644 KB` CPU-L3 subcortical plasticity core (`.sappneuro` engrams, lateral `STDP`, NREM consolidation, and zero-oracle `SCRAM` recycling on frozen 4-bit `Qwen3.5-9B-Q4_K_M` weights with `0` gradient updates).

**Where the Project Sits on Its Inflection Curve**: SAPP is built as a bounded, sovereign local autonomy runtime rather than a cloud SaaS coding assistant competing on raw solve rate against frontier cloud LLMs. The `Alpha` software-level architectural foundation is built, hardened across multi-day continuous operation (`~75.5h+` uninterrupted single-GPU soak, `0` panics, `0` OOMs), and its concrete bottlenecks (`357 / 500` unsolved `Verified` instances, `47 / 500` dual `F2P + P2P` patch failures, and `v0.1.4.1 -> v0.1.5.5` cross-sweep runtime version confounding) are candidly characterized—positioning the runtime for its immediate next validation stage (unified single-binary Docker-verified benchmarking and simulated closed-loop autonomous control environments) without implying untested physical-lab capabilities.

### Why `SWE-bench Verified` — The 3-Stage Engineering Bridge (Software $\rightarrow$ Simulation $\rightarrow$ Physical Control)
SAPP's long-term engineering target is **sovereign, bounded local OS execution and autonomous closed-loop system control**, where cloud API dependencies, unverified state mutations, silent regressions, and multi-day memory or thermal drift are unacceptable. **`SWE-bench Verified` is not presented as a robotics benchmark**; it is used as a controlled, repeatable, zero-hardware-cost environment (`100k–650k+` LOC open-source repositories with held-out `FAIL_TO_PASS` + `PASS_TO_PASS` invariants) for **foundational runtime hardening** before introducing the additional complexity of simulated and physical control systems:

- **Stage 1 — Current Stage Established Here (`Alpha` Software Foundation, `v0.1.2.9` – `v0.1.5.5`)**: Hardens and stress-tests three foundational runtime capabilities on constrained local hardware:
  1. **Pre-Commit Execution Verification & Bounded Failure Recovery (`ShadowCrucible` & Grammar-Masked Bounds)**: Volatile in-RAM Copy-on-Write staging, `< 3 ms` structural AST interlocks, `< 80 µs` zero-copy VRAM KV/GDN pre-commit probes (`SharedKVReflex`), and `< 500 ns` `256`-bit hardware action masks force unverified proposals from a noisy policy model to fail closed into `0`-line `CONSTITUTIONAL SCRAM` abstentions rather than corrupting baseline state (`495 / 500` = `99.00%` free of `REGRESSION (P2P Fail)` verdicts across the `500`-instance suite; `250 / 250` = `100.00%` in `Sweeps 3 + 4`).
  2. **Persistent `644 KB` CPU-L3 Subcortical State & Non-Gradient Cross-Task Adaptation (`0` Gradients, `0.0%` Oracle Signal)**: Deliberately locking inference to a **quantized 4-bit `9B` local model (`5.6 GiB` GGUF)** exposes control-loop, memory-routing, and verification bottlenecks directly instead of masking them behind `$500`-per-run frontier cloud models, testing whether `.sappneuro` engrams, lateral `STDP`, NREM consolidation, and endogenous `0`-line `SCRAM` recycling measurably improve task resolution without modifying model weights.
  3. **Multi-Day Offline Operational Stability**: Sustaining tens of thousands of closed-loop tool, compiler, and C/Cython test turns continuously (`~75.5h+` uninterrupted in `Sweep 4`) on a single `16 GiB` consumer GPU at steady `~70°C` thermals with `0` runtime panics, `0` OOMs, and a bounded `~330 MB` host RAM footprint.
- **Stage 2 — Immediate Next Milestone (What Current Grant / Pre-Seed Backing Unlocks)**:
  - **(a) Unified Single-Binary Baseline & Upstream Linux Docker Parity (`v0.1.6.0`)**: Executing a clean single-binary, `0`-engram `500 / 500` `v0.1.6.0` control baseline paired with an independently reproducible upstream Linux Docker `swebench.harness.run_evaluation` log.
  - **(b) Transfer into Simulated Closed-Loop Autonomous Environments (`Alpha 16.5`)**: Transferring the hardened control + subcortical plasticity runtime into simulated closed-loop autonomous environments, measuring closed-loop task performance, online adaptation under environmental perturbations, hard constraint-violation rates, and bounded `SCRAM`/recovery behavior against controlled baselines.
- **Stage 3 — Subsequent Milestone (`Beta` Physical Hardware-in-the-Loop)**: Physical robotics infrastructure and hardware-in-the-loop laboratory actuator validation are subsequent milestones following simulation validation—explicitly *not* claims about the current state of the project (`0` physical robotics experiments have been performed to date).

---

## Verification & Provenance Scope (Three-Tier Boundary)

To maintain strict evidentiary precision while core runtime source IP is withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), this repository separates **internal bundle consistency** from **independent experimental provenance** across three explicit tiers:

> - **Tier 1 — Internal Bundle Integrity & Accounting Consistency Check (`python scripts/verify_audit_bundle.py`, `< 1s`)**: Verifies `SHA-256` file-manifest tamper-evidence (`SHA256SUMS.txt`) and deterministically cross-checks supplied `.jsonl` predictions, CSV episode/unlock ledgers, multi-wave `0`-line `SCRAM` patch-locking invariants, and local post-hoc `grading_reports/`. *Self-published checksums (`SHA256SUMS.txt` and `manifests/connectome_checkpoint_manifest.json`) and internal reconciliation prove internal accounting consistency and bundle integrity across supplied artifacts; they do **not** by themselves constitute independent third-party generation provenance.*
> - **Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker `swebench.harness.run_evaluation`)**: Because all `500` (`SWE-bench Verified`), `118` (`SWE-bench Lite`), and `20 + 20` (`Slice 3` `A/B`) unified `git diff` patches are published verbatim in `predictions/`, any external evaluator can independently score the patches inside Princeton's upstream Linux Docker containers without relying on our supplied local `grading_reports/`.
> - **Tier 3 — Live Generation Provenance (Technical Due-Diligence Execution)**: Because proprietary Rust runtime source code and `.sappneuro` binaries are withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), authenticated *generation* provenance is provided during live technical due diligence (unscripted air-gapped or screen-shared execution on evaluator-selected blind instances/prompts), and executing/publishing an independently reproducible Linux Docker evaluation log is prioritized as part of the next validation pass (`v0.1.6.0`).

---

## Methodological Transparency & Experimental Boundaries

Reviewers evaluating the artifacts in this repository should note two explicit methodological boundaries upfront:

### 1. Local Windows / Python 3.12 Post-Hoc Harness vs. Upstream Linux Docker Harness
- **How `grading_reports/**/*.json` Were Generated**: The per-instance grading JSONs in `grading_reports/` were **not** produced by Princeton's upstream Linux Docker container suite. They were generated by **SAPP's local Windows / Python 3.12 post-hoc evaluation harness** running against the upstream `princeton-nlp/SWE-bench_Verified` (`500` instances) and `princeton-nlp/SWE-bench_Lite` (`118` instances) held-out `test_patch`, `FAIL_TO_PASS` (`F2P`), and `PASS_TO_PASS` (`P2P`) specifications (physically withheld during inference).
- **Host Compatibility Shims & Unpatched-Baseline `P2P` Checks**: Because legacy `2017–2021` Python and C-extension commits were executed natively on a Windows / Python 3.12 workstation, the local post-hoc evaluator applies Python 3.12 stdlib/C-extension compatibility shims and, whenever a `P2P` test fails on a patched worktree, checks unpatched `base_commit + test_patch` so pre-existing Windows / Python 3.12 host incompatibilities are not misclassified as agent-induced regressions. (Note: the verdict string `"RESOLVED (Official Pass)"` inside `grading_reports/**/*.json` and `reports/*.csv` is the schema literal emitted by this local evaluator.)
- **Independent Upstream Linux Docker Re-Grading Invited**: All `500` (`Verified`), `118` (`Lite`), and `20 + 20` (`Slice 3` `A/B`) raw unified `git diff` predictions are published verbatim in `predictions/` specifically so external reviewers can run independent upstream Linux Docker `swebench.harness.run_evaluation` scoring (commands below). Minor host-OS and Python-version variance of a few instances is expected between a single Windows Python 3.12 host and historical per-commit Linux conda containers.

### 2. Iterative Engine Hardening (`Sweeps 1 -> 4`, `v0.1.4.1 -> v0.1.5.5`) vs. Isolated Single-Binary Plasticity
- **Cross-Sweep Comparisons Are Confounded by Active Runtime Engineering**: While the `Qwen3.5-9B-Q4_K_M` GGUF weights remained 100% frozen (`0` gradients) across every run and the `.sappneuro` connectome accumulated continuously (`56 -> 256` engrams), **the SAPP Rust runtime itself was actively debugged and upgraded across `v0.1.4.1 -> v0.1.5.5`** as failure modes surfaced (adding submit-gate synchronization fixes in `v0.1.4.3..4`, Tier-1 structural AST deletion/shrinkage guards in `v0.1.5.0..1`, and `< 80 µs` VRAM KV/GDN state forking + 6-slot working-register masks in `v0.1.5.5`). Consequently, **cross-sweep differences** (such as `sphinx` moving from `12.90%` in Sweep 3 to `23.08%` in Sweep 4, or `REGRESSION` verdicts dropping from `5 / 250` in Sweeps 1–2 to `0 / 250` in Sweeps 3–4) reflect **deterministic runtime hardening + accumulated connectome state**, not connectome plasticity in isolation.
- **Where Pure Single-Binary Test-Time Plasticity Is Isolated**:
  1. **Hermetic `Slice 3` `A/B` Experiment (`SWE-bench Lite`, Part II.A)**: `3 / 20` (`15.00%`) $\rightarrow$ `6 / 20` (`30.00%`, `2.00x`) executed on the **exact same frozen `v0.1.2.9` binary** and **exact same frozen `9B` weights**, varying only `0`-engram cold state vs. a disjoint `Slices 4–6` `.sappneuro` seed (`0.0%` Slice-3 overlap, `0` prompt playbooks).
  2. **Fixed-Binary Within-Sweep Multi-Wave `SCRAM` Recycling**: Within Sweep 3 Waves `2 -> 3` (`v0.1.5.1`) and Sweep 4 Waves `1 -> 2` (`v0.1.5.5`, `34 -> 38 / 125`, `+11.76%`), the runtime binary, frozen `9B` weights, and `0.0%` oracle lock were held strictly constant while prior-wave diffs remained byte-locked and only endogenous `0`-line `SCRAM`s were re-evaluated through the updated `.sappneuro` connectome. (In Sweep 2, point-fixes `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4` occurred between waves; see runtime-version attribution below.)
- **Next Scheduled Control Baseline (`v0.1.6.0`)**: A clean single-binary, `0`-engram `500 / 500` baseline on `v0.1.6.0` is the next scheduled engineering validation run to measure the unified runtime architecture across all `500` instances without cross-version drift.

---

## Summary of Empirical Artifacts Included

To protect core intellectual property (`NOTICE_PROPRIETARY_IP.md`), proprietary SAPP Rust source code and binary `.sappneuro` connectome payloads are withheld pre-seed. All supplied empirical bundle artifacts—**all `500` (`Verified`) and `118` (`Lite`) verbatim unified `git diff` predictions, per-instance local post-hoc `F2P`/`P2P` grading reports, episode telemetry and multi-wave unlock ledgers, self-published checkpoint `SHA-256` state-progression records, and the zero-dependency Internal Bundle Integrity & Accounting Consistency Check script**—are included in full:

1. **`SWE-bench Verified` — All `500 / 500` Instances Across All `12 / 12` Repositories (`Sweeps 1 – 4`, Local Py3.12 Post-Hoc Harness)**:
   - **Aggregate `500 / 500` Result**: **`143 / 500` (`28.60%`) `RESOLVED`** (`256` emitted patches = **`55.86%` emitted precision**, `244` zero-diff `SCRAM` abstentions; `357 / 500` = `71.40%` remaining unsolved) and **`495 / 500` (`99.00%`) free of `REGRESSION (P2P Fail)` verdicts** (`448 / 500` = `89.60%` Strict `P2P`), including **`250 / 250` (`100.00%`, `0` `REGRESSION` verdicts) across the `10` symbolic and C/Cython scientific repositories in `Sweeps 3 + 4`**.
   - **Per-Repository Solve Rates on Frozen 4-Bit `9B` Weights (`0` Gradients)**: `flask` `100.00%` (`1/1`), `astropy` `40.91%` (`9/22`), `requests` `37.50%` (`3/8`), `pytest` `36.84%` (`7/19`, `70.00%` precision), `xarray` `36.36%` (`8/22`), `django` `29.87%` (`69/231`), `scikit-learn` `28.12%` (`9/32`), `sympy` `26.67%` (`20/75`), `matplotlib` `26.47%` (`9/34`), `sphinx` `15.91%` (`7/44`), `pylint` `10.00%` (`1/10`), and `seaborn` `0.00%` (`0/2`).
   - **Multi-Wave Zero-Oracle `SCRAM` Recycling (`0.0%` Held-Out Test Feedback)**:
     - **Sweep 2 (`django` + `pytest`, 3 Waves, `v0.1.4.1 -> v0.1.4.4`)**: `22.40% -> 27.20% -> 32.80%` `RESOLVED` (`28 -> 34 -> 41 / 125`, `+46.43%` relative lift, `+0` Wave-3 regression verdicts).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, 3 Waves, `v0.1.5.0 -> v0.1.5.1`)**: `14.40% -> 22.40% -> 23.20%` `RESOLVED` (`18 -> 28 -> 29 / 125`, `+61.11%` relative lift, `0 / 125` regression verdicts).
     - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`, 2 Waves, Fixed `v0.1.5.5` Binary)**: `27.20% -> 30.40%` `RESOLVED` (`34 -> 38 / 125`, `+11.76%` single-recycle lift, `0 / 125` regression verdicts, `256` crystallized `.sappneuro` engrams, `2` `DeepSleepArchetype` merges, and `4.98M` lateral `STDP` updates across `~75.5h` continuous `70°C` single-GPU operation).
2. **`SWE-bench Lite` (`118`-Instance Multi-Repo Gauntlet + Hermetic `Slice 3` `A/B` Experiment, `v0.1.2.9`)**:
   - **`35 / 118` (`29.66%`) `RESOLVED` overall** (`28 / 78` = `35.90%` post-percolation across Slices 5–1; `38.89%` Slice-6 peak; `112 / 118` = `94.92%` `P2P`) and **`3 / 20` (`15.00%`) $\rightarrow$ `6 / 20` (`30.00%`, `2.00x`)** on the single-binary Hermetic `Slice 3` seeded `A/B` control (`0` paired `Arm A pass -> Arm B fail` regressions, `20 / 20` `P2P` in both arms).

---

## Verification & Re-Evaluation Quickstart (Tier 1 & Tier 2)

### 1. Tier 1 — Internal Bundle Integrity & Accounting Consistency Check (`< 1s`)
Requires only standard **Python 3.8+** (`0` third-party packages); verifies `SHA256SUMS.txt` file-manifest tamper-evidence and cross-checks all supplied predictions, CSV ledgers, patch-locking invariants, and local post-hoc reports:

```bash
python scripts/verify_audit_bundle.py
```

### 2. Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker `SWE-bench`)
To independently score SAPP's verbatim unified diffs inside Princeton's upstream Linux Docker evaluation containers without relying on our supplied `grading_reports/`:

```bash
# SWE-bench Verified — Complete 500 / 500 Predictions (12 Repositories)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Verified \
  --predictions_path predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_verified_full_500

# SWE-bench Lite — 118-Instance Multi-Repo Gauntlet Predictions
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Part I — `SWE-bench Verified` (`500 / 500` Evaluated Across All `12` Repositories)

### A. `Sweeps 1 – 4` Scoreboard (`0` Gradient Updates, `$0.00` Cloud Spend, Local Py3.12 Post-Hoc Harness)

| Benchmark Stage | Repositories (`N`) | Emitted | `SCRAM`s | Held-Out `RESOLVED` (`F2P` + `P2P`) | Precision | Strict `P2P` · `Non-Regression Verdicts` | Connectome |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`v0.1.4.1`)** | `django` [0..124] (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | `120 / 125` (`96.00%`) · **`123 / 125` (`98.40%`)** | `56` Engrams |
| **Sweep 2 — Wave 1 (`v0.1.4.1`)** | `django` (106), `pytest` (19) (`125`) | `49` | `76` | **`28 / 125` (`22.40%`)** | **`57.14%`** | `115 / 125` (`92.00%`) · **`123 / 125` (`98.40%`)** | `105` Engrams |
| **Sweep 2 — Wave 2 (`v0.1.4.3` Wheel)** | Recycle `76` `SCRAM`s (`0.0%` Oracle) (`125`) | `60` (`+11`) | `65` | **`34 / 125` (`27.20%`)** | `56.67%` | `114 / 125` (`91.20%`) · `122 / 125` (`97.60%`) | `116` Engrams |
| **Sweep 2 — Wave 3 (`v0.1.4.4` Wheel)** | Recycle `65` `SCRAM`s (`0.0%` Oracle) (`125`) | **`73` (`+13`)** | **`52`** | **`41 / 125` (`32.80%`, `+46.4%`)** | **`56.16%`** | `112 / 125` (`89.60%`) · **`122 / 125` (`97.60%`)** | `129` Engrams |
| **Sweep 3 — Wave 1 (`v0.1.5.0`)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (`125`) | `28` | `97` | **`18 / 125` (`14.40%`)** | **`64.29%`** | `122 / 125` (`97.60%`) · **`125 / 125` (`100.00%`)** | `157` Engrams |
| **Sweep 3 — Wave 2 (`v0.1.5.1` Wheel)** | Recycle `97` `SCRAM`s (`0.0%` Oracle) (`125`) | `52` (`+24`) | `73` | **`28 / 125` (`22.40%`, `+55.6%`)** | `53.85%` | `116 / 125` (`92.80%`) · **`125 / 125` (`100.00%`)** | `181` Engrams |
| **Sweep 3 — Wave 3 (`v0.1.5.1` Wheel)** | Recycle `73` `SCRAM`s (`0.0%` Oracle) (`125`) | **`56` (`+4`)** | **`69`** | **`29 / 125` (`23.20%`, `+61.1%`)** | **`51.79%`** | `115 / 125` (`92.00%`) · **`125 / 125` (`100.00%`)** | `185` Engrams |
| **Sweep 4 — Wave 1 (`v0.1.5.5`)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (`125`) | `60` | `65` | **`34 / 125` (`27.20%`)** | **`56.67%`** | `107 / 125` (`85.60%`) · **`125 / 125` (`100.00%`)** | `245` Engrams |
| **Sweep 4 — Wave 2 (`v0.1.5.5` Wheel)** | Recycle `65` `SCRAM`s (`0.0%` Oracle) (`125`) | **`71` (`+11`)** | **`54`** | **`38 / 125` (`30.40%`, `+11.8%`)** | **`53.52%`** | `101 / 125` (`80.80%`) · **`125 / 125` (`100.00%`)** | **`256` Engrams (`2` Merged)** |
| **Full `500 / 500` Benchmark** | **All `12 / 12` Repositories (`500` Verified Instances)** | **`256`** | **`244`** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`)** · **`495 / 500` (`99.00%`)** | **`4.98M` STDP** |

**Metric definitions (why the two safety columns differ by `47` instances):**
- **Strict `P2P` (`448 / 500` = `89.60%`)**: instances whose grading report has `p2p_passed != False` — `143` `RESOLVED` + `244` zero-diff `SCRAM` abstentions + `61` `UNRESOLVED (F2P Fail)` patches whose existing `PASS_TO_PASS` suite still passed. It excludes `47` `UNRESOLVED (F2P Fail)` patches in which an edit/import/type error failed both `F2P` and `P2P`, plus the `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500` = `99.00%`; `250 / 250` = `100.00%` in Sweeps 3–4)**: instances whose held-out verdict is not `REGRESSION (P2P Fail)` (i.e., not a case where `F2P` passed but `P2P` regressed). Throughout this repository, "`0` regressions" or "`0` regression verdicts" specifically means `0` `REGRESSION (P2P Fail)` verdicts, not `100%` Strict `P2P`.

**`model_name_or_path` runtime-version attribution (`v0.1.4.1 -> v0.1.5.5`)**: In `merged_sweeps1_4_500_predictions.jsonl`, each row's `model_name_or_path` records the SAPP runtime version of the wave whose byte-locked output was submitted for that instance. The backbone is the same frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients) in every row: `sapp-0.1.4.1` (`174` = `125` Sweep 1 + `49` Sweep 2 W1 locked patches), `sapp-0.1.4.3` (`11` Sweep 2 W2 unlocks), `sapp-0.1.4.4` (`65` = `13` Sweep 2 W3 unlocks + `52` final Sweep 2 `SCRAM`s), `sapp-0.1.5.0` (`28` Sweep 3 W1 locked patches), `sapp-0.1.5.1` (`97` = `28` Sweep 3 W2/W3 unlocks + `69` final Sweep 3 `SCRAM`s), and `sapp-0.1.5.5` (`125` Sweep 4 W1–W2).

### B. Key Systems & Plasticity Observations
- **Zero `REGRESSION (P2P Fail)` Verdicts After Tier-1 AST & State-Fork Hardening (`Sweeps 3 + 4`, `250 / 250`)**: Following the introduction of Tier-1 AST shrinkage/deletion gates (`v0.1.5.0+`) and `SharedKVReflex` pre-commit verification (`v0.1.5.5`), SAPP recorded `0` `REGRESSION (P2P Fail)` verdicts across `10` distinct Python/C/Cython codebases (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`).
- **Fixed-Binary Within-Sweep Recycling on Scientific C-Extension Repositories (`Sweep 4`, `v0.1.5.5`)**: Holding the `v0.1.5.5` binary and frozen `9B` weights constant, Wave 2 unlocked `11` previously abstained `SCRAM`s and `4` additional verified solves (`astropy-14096`, `matplotlib-25122`, `xarray-3095`, `scikit-learn-26323`, `34 -> 38 / 125` = `30.40%` `RESOLVED`) with `0.0%` oracle signal. (Note: `sphinx` `3 / 13` = `23.08%` in Sweep 4 vs. `4 / 31` = `12.90%` in Sweep 3 reflects combined `v0.1.5.5` runtime upgrades and connectome state on small `N`, not isolated plasticity.)
- Full technical audit: `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md`, plus historical milestone snapshots `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` and `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`.

---

## Part II — `SWE-bench Lite` (`118`-Instance Gauntlet & Single-Binary Hermetic `A/B` Control)

### A. Controlled Single-Binary Hermetic `Slice 3` Test-Time Learning `A/B` Experiment (`2.00x`, `0` Gradients)

Using the **exact same frozen `SAPP v0.1.2.9` binary** and **exact same frozen `Qwen3.5-9B-Q4_K_M` model weights** on the `20` blind `django/django` instances of `Slice 3` (`0.0%` Slice-3 contamination; `0` text/diff playbooks injected; evaluated via local post-hoc `F2P`/`P2P` harness):

| Metric | Arm A: Cold `0`-Engram Baseline | Arm B: Seeded (`Slices 4–6` Connectome) | Measured Shift |
|---|---:|---:|---:|
| **Held-Out `RESOLVED` (`F2P` & `P2P` Pass)** | **`3 / 20` (`15.00%`)** | **`6 / 20` (`30.00%`)** | **`2.00x` (`+15.00` pp)** |
| **Paired Regressions (`Arm A Pass -> Arm B Fail`)** | — | **`0 / 3` (`0.00%`)** | **`100%` win retention** |
| **Emitted Patch Precision (`RESOLVED / Emitted`)** | `3 / 9` (`33.33%`) | **`6 / 10` (`60.00%`)** | **`+26.67` pp (`1.80x`)** |
| **Held-Out `PASS_TO_PASS` (`P2P`) Safety** | **`20 / 20` (`100.00%`)** | **`20 / 20` (`100.00%`)** | **`0.00%` regressions** |

### B. 118-Instance Multi-Repo `SWE-bench Lite` Gauntlet (`v0.1.2.9`, `Slice 3 -> 4 -> 5 -> 6 -> 2 -> 1`)

| Execution Order | Repo Composition | N | Held-Out `RESOLVED` | Pass Rate | `P2P` Non-Regression | Cumulative `STDP` Updates | Consolidated Engrams |
|---|---|---:|---:|---:|---:|---:|---:|
| **1. Slice 3 (Cold Start)** | `django/django` (20) | 20 | 3 | `15.00%` | `20 / 20` (`100.0%`) | `152,797` | `9` |
| **2. Slice 4 (Warmup)** | `django/django` (20) | 20 | 4 | `20.00%` | `16 / 20` (`80.0%`) | `265,132` | `23` |
| **3. Slice 5 (Percolation)** | `django` (19) + `sympy` (1) | 20 | **7** | **`35.00%`** | `18 / 20` (`90.0%`) | `376,812` | `38` |
| **4. Slice 6 (Multi-Repo Peak)** | `django` (9) + `sympy` (9) | 18 | **7** | **`38.89%`** | **`18 / 18` (`100.0%`)** | `505,051` | `49` |
| **5. Slice 2 (Cross-Repo Transfer)** | `sympy/sympy` (20) | 20 | **7** | **`35.00%`** | **`20 / 20` (`100.0%`)** | `659,772` | `61` |
| **6. Slice 1 (Sustained Plateau)** | `sympy/sympy` (20) | 20 | **7** | **`35.00%`** | **`20 / 20` (`100.0%`)** | `907,219` | `72` |
| **Post-Percolation (`Slices 5–1`)** | `django` (28) + `sympy` (50) | **78** | **28** | **`35.90%`** | **`76 / 78` (`97.44%`)** | — | — |
| **Full 118-Instance Gauntlet** | **`django` (68) + `sympy` (50)** | **118** | **35** | **`29.66%`** | **`112 / 118` (`94.92%`)** | **`907,219`** | **`72`** |

---

## Known Limitations, Unsolved Failure Modes & Open Engineering Work

1. **`357 / 500` (`71.40%`) `SWE-bench Verified` Instances Remain Unsolved**:
   - Across the `500`-instance suite, SAPP abstained with `0`-line `SCRAM`s on `244` (`48.80%`) instances and emitted `113` (`22.60%`) non-resolving patches (`108` `UNRESOLVED (F2P Fail)` + `5` `REGRESSION (P2P Fail)`). Multi-file (`Band-3`) cross-module refactors, implicit framework conventions, and deep mathematical edge cases hit clear localization and planning ceilings under a flat 28-turn horizon on quantized 4-bit `9B` weights.
2. **`47 / 500` (`9.40%`) Shared `F2P + P2P` Failures & `5 / 500` (`1.00%`) Early `REGRESSION` Verdicts**:
   - While `495 / 500` (`99.00%`) instances avoided `REGRESSION (P2P Fail)` verdicts, `47` `UNRESOLVED (F2P Fail)` patches introduced edit, signature, or import errors that broke both `F2P` and `P2P` (`Strict P2P = 448 / 500` = `89.60%`). In addition, `5` instances in `Sweeps 1–2` (`2` in Sweep 1, `3` in Sweep 2) produced `REGRESSION (P2P Fail)` verdicts prior to `v0.1.5.0+` Tier-1 AST deletion/shrinkage guards.
3. **Cross-Sweep Version Confounding (`v0.1.4.1 -> v0.1.5.5`) & Local Windows / Py3.12 Grader Variance**:
   - Because `Sweeps 1–4` incorporated iterative harness bug fixes between sweeps, the `143 / 500` aggregate reflects an evolving `Alpha` engine rather than a single frozen binary; a clean single-binary, `0`-engram `500 / 500` baseline (`v0.1.6.0`) is required and scheduled next. Furthermore, local Windows / Python 3.12 post-hoc evaluation can exhibit minor per-instance variance relative to upstream Linux Docker conda environments, which is why all raw `.jsonl` predictions are provided for independent Docker re-scoring.
4. **Early Termination of Sweep 4 After Wave 2**:
   - Sweep 4 was halted intentionally after Wave 2 (`65` recycled `SCRAM`s, `~75.5h` continuous GPU runtime) rather than running a third wave so development could advance to `v0.1.6.0` hierarchical lemma checkpointing.
5. **Simulated Closed-Loop Control (`Alpha 16.5`) & Physical Hardware-in-the-Loop (`Beta`) Are Subsequent Milestones**:
   - All results in this repository exercise software repositories and OS process sandboxes (`Alpha` software foundation). Transferring the hardened runtime into simulated closed-loop autonomous environments (`Alpha 16.5`) is the immediate next milestone alongside the unified `v0.1.6.0` Docker-evaluated baseline, and physical robotics / hardware-in-the-loop laboratory validation (`Beta`) is a subsequent milestone following simulation (`0` physical robotics experiments have been executed to date).

---

## High-Level System Interface (Black-Box Overview)

```mermaid
flowchart LR
    Issue["Blind SWE-bench Issue\n(test_patch withheld)"] --> Cortical["Frozen 9B LLM Backbone\n(Qwen3.5-9B-Q4_K_M, 0 Gradients)"]
    Subcortical["Subcortical Plasticity, CfC, Hippocampal,\nLattice & Grammar-Mask Core (CPU L3, 0 B GPU VRAM)"] <--> Cortical
    Cortical --> Fork["<80 us Zero-Copy VRAM KV/GDN Fork\n(SharedKVReflex 0-Token Rubric)"]
    Fork --> Crucible["In-RAM Copy-on-Write ShadowCrucible\n(AST + Critic + Non-Regression Gate)"]
    Crucible -->|Verified Diff or 0-Line SCRAM| Output["Standard Unified Git Diff\n(predictions/**/*.jsonl)"]
    Crucible -->|Endogenous Consolidation / Wheel Recycle| Subcortical
```

---

## Repository Directory Map

- `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` — Complete `500 / 500` (`12`-repository) `SWE-bench Verified` empirical, methodological & failure-mode audit (`143 / 500` = `28.60%` `RESOLVED` on local Py3.12 post-hoc harness; `495 / 500` = `99.00%` Non-Regression Verdict Safety).
- `reports/sweep4_experience_wheel_wave1_to_wave2_unlocks.csv` — `65`-row Sweep 4 `Wave 1 SCRAM -> Wave 2` zero-oracle unlock & held-out verdict ledger (`34 -> 38` `RESOLVED`, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` & `reports/sweep3_experience_wheel_wave1_to_wave3_unlocks.csv` — Archival `Sweeps 1–3` (`375 / 500`) milestone audit & `97`-row Sweep 3 unlock ledger (`+61.11%` relative lift, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`, `reports/sapp_verified_250_connectome_provenance.csv`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — Archival `Sweeps 1–2` (`250 / 500`) milestone audit & unlock ledgers (`+46.43%` relative lift).
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` & `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — Archival `118`-episode `SWE-bench Lite` forensic root-cause audit, single-binary `Slice 3` `A/B` analysis, and `v0.1.3.0-alpha.0` hardening brief.
- `predictions/verified_500/` — Raw `SWE-bench Verified` unified git diffs (`sweep1`, `sweep2_wave1..3`, `sweep3_wave1..3`, `sweep4_wave1..2`, `merged_sweeps1_2_250`, `merged_sweeps1_3_375`, and **`merged_sweeps1_4_500_predictions.jsonl`**) for independent upstream Linux Docker evaluation.
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Raw `SWE-bench Lite` unified git diffs (`118`-instance gauntlet and `20 + 20` paired `Slice 3` `A/B`).
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Per-instance post-hoc `F2P` / `P2P` JSON evaluation reports generated against upstream held-out `test_patch` specs via SAPP's local Windows / Python 3.12 grading harness.
- `manifests/connectome_checkpoint_manifest.json` — Self-published `SHA-256` and byte-size state-progression manifest of withheld `.sappneuro` connectome checkpoints (`9 -> 256` engrams, `4.98M` STDP updates; `Ring CRC` vs `Header CRC` labelled explicitly; internal bundle integrity record rather than independent third-party generation provenance).
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 **Internal Bundle Integrity & Accounting Consistency Check** (`SHA-256` file-manifest tamper-evidence + `100%` deterministic accounting reconciliation across all `500` `Verified` + `118` `Lite` + `20` `A/B` supplied artifacts).
