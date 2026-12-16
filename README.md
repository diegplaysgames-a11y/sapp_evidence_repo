# SAPP — Offline Rust Runtime for Zero-Retraining Error Adaptation & Fail-Closed Execution (v0.1.2.9 – v0.1.5.5)

**Technical Due-Diligence & Reproducibility Evidence Bundle (Alpha Systems Prototype)**
- **Controlled Single-Binary A/B Lift:** Doubled blind issue solve rate from **15.00% to 30.00%** (`3 / 20` to `6 / 20`, `0` paired regressions) on **one 16 GB consumer GPU at $0.00 API spend**, holding the runtime binary (`v0.1.2.9`) and frozen 4-bit 9B weights constant.
- **Full-Suite Endurance & Safety:** **143 / 500 (28.60%)** resolved across all 12 `SWE-bench Verified` repositories (`55.86%` emitted patch precision) and **35 / 118 (29.66%)** on `SWE-bench Lite`, with **495 / 500 (99.00%)** free of regression verdicts (**250 / 250 = 100.00%** across Sweeps 3–4) and **~75.5 hours** of uninterrupted single-GPU soak (`0` panics, `0` OOMs, steady `~70°C`).
- **Hardware & Memory Budget:** `1x AMD Radeon RX 9060 XT` (`16 GiB` VRAM · `~7.4–8.7 GiB` peak usage) · `~330 MB` host RAM · `644 KB` CPU L3 cache adaptation state (`0 B` extra GPU VRAM) · Frozen `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF, `0` gradient updates).

## What SAPP Solves & How It Works

SAPP (`v0.1.2.9 – v0.1.5.5`) is an offline Rust AI runtime that adapts from runtime mistakes without retraining. Every benchmark in this repository ran locally on one consumer 16 GB GPU with frozen 4-bit model weights, zero gradient updates, and `$0.00` in cloud or API spend.

Instead of scaling parameter count or paying for cloud retries, the runtime enforces four tight hardware and latency constraints around a small frozen model:

- **In-RAM Copy-on-Write sandbox (`< 3 ms` validation before touching disk):** Stages candidate code edits in volatile memory, runs structural AST checks in `< 3 ms`, and verifies differential test execution before writing any change to the working tree.
- **Zero-copy GPU memory branching (`< 80 µs` action scoring, `0 B` duplicated VRAM):** Branches live recurrent and attention state in place inside GPU memory (`0` PCIe bytes copied, `0` output tokens generated) to score candidate actions before commit.
- **Deterministic kill-switch (`< 5 µs` zero-change abort) & `< 500 ns` action bitmask:** Applies a 256-bit hardware-aligned grammar mask to block invalid or destructive tool calls in `< 500 ns`. If pre-commit checks remain uncertain or fail, a `< 5 µs` deterministic kill-switch aborts the attempt with a zero-line diff rather than risking silent corruption.
- **644 KB CPU-cache learning loop (`~38 µs/step`, `0 B` extra GPU memory):** Stores runtime failure and routing state inside a fixed `644 KB` footprint that stays resident in CPU L3 cache. Keeping adaptation off the GPU leaves VRAM dedicated to frozen model inference. Internally, this cache table updates compact `int16` routing weights via neuro-inspired local rules (spike-timing-dependent updates, continuous-time homeostatic scaling, and offline rule merging into `.sappneuro` state files) as a cache-optimization mechanism rather than backpropagation.

**Current Engineering Position:** SAPP is built as a local, fail-closed execution runtime rather than a cloud coding SaaS competing on raw solve rate against frontier models. Across `618+` closed-loop benchmark episodes (`500` `SWE-bench Verified` + `118` `SWE-bench Lite` + `20 + 20` paired single-binary A/B runs), the Alpha software runtime is hardened over multi-day continuous operation, and its open bottlenecks (`357 / 500` unsolved `Verified` instances, `47 / 500` shared F2P + P2P patch failures, and `v0.1.4.1 -> v0.1.5.5` cross-sweep version changes) are documented directly below.

## Why SWE-bench Verified — The 3-Stage Engineering Roadmap

SAPP's target deployment architecture is an air-gapped multi-GPU runtime running reasoning on a 16 GB card and vision/voice I/O on a secondary 8 GB card for bounded local OS and closed-loop system control, where cloud latency, unverified state mutations, silent regressions, and multi-day memory leaks are unacceptable. `SWE-bench Verified` is not a robotics benchmark. It serves as a repeatable, `$0`-hardware-cost stress test with held-out `FAIL_TO_PASS` and `PASS_TO_PASS` invariants before moving into simulated and physical control loops. Every benchmark in this repository ran exclusively on the single 16 GB reasoning card.

1. **Stage 1 — Completed Here (Alpha Software Runtime, `v0.1.2.9 – v0.1.5.5`):**
   - **Pre-commit verification & zero-change aborts:** `< 3 ms` in-RAM Copy-on-Write AST/sandbox checks, `< 80 µs` zero-copy GPU memory branching, `< 500 ns` 256-bit action masks, and the `< 5 µs` deterministic kill-switch force uncertain edits from a noisy 4-bit 9B model into zero-line aborts (`495 / 500 = 99.00%` free of `REGRESSION (P2P Fail)` verdicts overall; `250 / 250 = 100.00%` across Sweeps 3 and 4).
   - **644 KB CPU-L3 learning without weight updates (`0` gradients, `0.0%` oracle leakage):** Fixing inference to a quantized 4-bit 9B model (`5.6 GiB` GGUF) exposes routing and verification bottlenecks instead of hiding them behind `$500`-per-run cloud frontier models. Re-evaluating prior zero-change aborts through the updated `644 KB` `.sappneuro` cache state measurably lifts task resolution without modifying model weights or reading held-out tests.
   - **Multi-day bare-metal endurance:** Sustains tens of thousands of closed-loop compiler, tool, and C/Cython test turns (`~75.5h+` uninterrupted in Sweep 4) on one `16 GiB` GPU at steady `~70°C` thermals, `~330 MB` host RAM, `0` panics, and `0` OOMs.
2. **Stage 2 — Immediate Next Milestone (Target of Current Grant / Pre-Seed Scope):**
   - **(a) Single-Binary 500-Instance Control & Upstream Linux Docker Parity (`v0.1.6.0`):** Run a clean single-binary, zero-prior-state `500 / 500` `v0.1.6.0` baseline paired with an independently reproducible upstream Linux Docker `swebench.harness.run_evaluation` log.
   - **(b) Simulated Closed-Loop Control (`Alpha 16.5`) & Dual-GPU Host Validation:** Move the hardened control and `644 KB` CPU-cache adaptation loop into simulated closed-loop environments and exercise the air-gapped dual-GPU layout (`16 GB` reasoning card + `8 GB` vision/voice I/O card), measuring online recovery under perturbations, constraint-violation rates, and deterministic kill-switch behavior against fixed baselines.
3. **Stage 3 — Subsequent Milestone (Beta Hardware-in-the-Loop):**
   - Physical actuator and laboratory hardware-in-the-loop testing follow simulation validation. Zero physical robotics experiments have been run to date.

## Verification & Provenance Scope (Three-Tier Boundary)

Because core Rust runtime source code and `.sappneuro` binaries are withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), this repository separates internal bundle consistency from independent experimental provenance across three tiers:

- **Tier 1 — Internal Bundle Integrity & Accounting Check (`python scripts/verify_audit_bundle.py`, `< 1s`):** Checks `SHA256SUMS.txt` file-manifest integrity and deterministically cross-checks all supplied `.jsonl` predictions, CSV episode/unlock ledgers, multi-wave patch-locking invariants, and local post-hoc `grading_reports/`. Self-published checksums prove internal accounting consistency across supplied files; they do not by themselves prove third-party generation provenance.
- **Tier 2 — Independent Third-Party Patch Scoring (Upstream Linux Docker `swebench.harness.run_evaluation`):** All `500` (`SWE-bench Verified`), `118` (`SWE-bench Lite`), and `20 + 20` (Slice 3 A/B) unified git diffs are published verbatim in `predictions/`. Any reviewer can score these patches directly inside Princeton's upstream Linux Docker containers without trusting our local `grading_reports/`.
- **Tier 3 — Live Air-Gapped Generation Provenance (Technical Due Diligence):** Authenticated generation provenance is demonstrated live during technical due diligence via unscripted air-gapped or screen-shared runs on reviewer-selected blind prompts/instances, alongside publishing an upstream Linux Docker evaluation log in `v0.1.6.0`.

## Methodological Transparency & Experimental Boundaries

Reviewers should note two explicit experimental boundaries up front:

### 1. Local Windows / Python 3.12 Post-Hoc Harness vs. Upstream Linux Docker Harness

- **How `grading_reports/**/*.json` were generated:** Per-instance JSON reports in `grading_reports/` were scored by SAPP's local Windows / Python 3.12 post-hoc harness against the upstream `princeton-nlp/SWE-bench_Verified` (`500` instances) and `princeton-nlp/SWE-bench_Lite` (`118` instances) held-out `test_patch`, `FAIL_TO_PASS` (F2P), and `PASS_TO_PASS` (P2P) specs (physically stripped during inference). They were not generated by Princeton's Linux Docker runner.
- **Host compatibility shims & unpatched P2P checks:** Running legacy 2017–2021 Python and C-extension commits natively on Windows / Python 3.12 requires stdlib/C-extension compatibility shims. Whenever a P2P test fails on a patched worktree, the evaluator tests unpatched `base_commit + test_patch` so pre-existing Windows / Python 3.12 host failures are not miscounted as agent regressions. (The string `"RESOLVED (Official Pass)"` inside `grading_reports/**/*.json` and `reports/*.csv` is the schema literal emitted by this local evaluator.)
- **Upstream Linux Docker re-grading invited:** All raw unified diffs sit in `predictions/` so reviewers can run `swebench.harness.run_evaluation` directly on Linux Docker (commands below). Minor variance of a few instances is expected between a single Windows Python 3.12 workstation and historical per-commit Linux conda containers.

### 2. Iterative Runtime Hardening (`v0.1.4.1 -> v0.1.5.5`) vs. Isolated Single-Binary Learning

- **Cross-sweep comparisons include engine bug fixes:** Frozen `Qwen3.5-9B-Q4_K_M` weights (`0` gradients) never changed, and the `644 KB` `.sappneuro` state accumulated across runs (`56 -> 256` learned rules/engrams). However, the Rust runtime was actively upgraded between sweeps (`v0.1.4.1 -> v0.1.5.5`), adding submit-gate synchronization fixes (`v0.1.4.3..4`), `< 3 ms` AST method/key deletion guards (`v0.1.5.0..1`), and `< 80 µs` zero-copy GPU memory branching + 6-slot working-memory masks (`v0.1.5.5`). Cross-sweep gains (such as `sphinx` rising from `12.90%` in Sweep 3 to `23.08%` in Sweep 4, or regression verdicts dropping from `5 / 250` in Sweeps 1–2 to `0 / 250` in Sweeps 3–4) therefore reflect combined Rust runtime hardening and accumulated `.sappneuro` cache state, not learning in isolation.
- **Where pure single-binary adaptation is isolated:**
  1. **Hermetic Slice 3 A/B Experiment (`SWE-bench Lite`, Part I.A):** **3 / 20 (15.00%) -> 6 / 20 (30.00%, 2.00x)** on the exact same `v0.1.2.9` binary and exact same frozen 9B weights, comparing cold empty cache state against a disjoint Slices 4–6 `.sappneuro` seed (`0.0%` Slice-3 overlap, `0` text playbooks).
  2. **Fixed-Binary Within-Sweep Zero-Change Abort Recycling:** Within Sweep 3 Waves `2 -> 3` (`v0.1.5.1`) and Sweep 4 Waves `1 -> 2` (`v0.1.5.5`, **34 -> 38 / 125, +11.76%**), the runtime binary, frozen 9B weights, and `0.0%` oracle lock stayed strictly fixed. Prior-wave non-empty patches remained byte-locked; only zero-line kill-switch aborts were re-run against the updated `644 KB` `.sappneuro` state. (In Sweep 2, point-fixes `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4` occurred between waves; see version attribution below.)
- **Scheduled unified baseline (`v0.1.6.0`):** A single-binary, zero-state `500 / 500` run on `v0.1.6.0` is scheduled next to measure the full suite without version changes.

## Summary of Empirical Results Included

*(Schema note: In CSV ledgers, JSON grading reports, and `verify_audit_bundle.py`, zero-line kill-switch aborts are recorded under the literal label `SCRAM`, learned CPU-cache rules are recorded as `engrams`, and local `int16` spike-timing weight updates are recorded as `lat_stdp`.)*

- **Controlled Single-Binary A/B Test & 118-Instance `SWE-bench Lite` Gauntlet (`v0.1.2.9`):**
  - **2.00x A/B Solve-Rate Lift:** `3 / 20 (15.00%) -> 6 / 20 (30.00%)` on blind `django/django` Slice 3 with `0` paired regressions, `60.00%` vs. `33.33%` emitted patch precision, and `20 / 20 (100.00%)` P2P pass in both arms.
  - **118-Instance Multi-Repo Gauntlet:** `35 / 118 (29.66%)` resolved overall (`28 / 78 = 35.90%` across Slices 5–1 after the first 40 warmup episodes; `38.89%` Slice-6 peak; `112 / 118 = 94.92%` P2P pass).
- **Complete `SWE-bench Verified` — All 500 / 500 Instances Across All 12 Repositories (`v0.1.4.1 – v0.1.5.5`):**
  - **Aggregate Result:** `143 / 500 (28.60%)` resolved (`256` emitted patches = `55.86%` precision; `244` zero-line aborts; `357 / 500 = 71.40%` unsolved) and `495 / 500 (99.00%)` free of `REGRESSION (P2P Fail)` verdicts (`448 / 500 = 89.60%` Strict P2P), including `250 / 250 (100.00%, 0 regression verdicts)` across all 10 symbolic and C/Cython scientific codebases in Sweeps 3 and 4.
  - **Per-Repository Solve Rates (Frozen 4-Bit 9B, 0 Gradients):** `flask` `100.00%` (`1/1`), `astropy` `40.91%` (`9/22`), `requests` `37.50%` (`3/8`), `pytest` `36.84%` (`7/19`, `70.00%` precision), `xarray` `36.36%` (`8/22`), `django` `29.87%` (`69/231`), `scikit-learn` `28.12%` (`9/32`), `sympy` `26.67%` (`20/75`), `matplotlib` `26.47%` (`9/34`), `sphinx` `15.91%` (`7/44`), `pylint` `10.00%` (`1/10`), and `seaborn` `0.00%` (`0/2`).
  - **Multi-Wave Zero-Oracle Abort Recycling (`0.0%` Held-Out Test Feedback):**
    - *Sweep 2 (`django` + `pytest`, 3 Waves, `v0.1.4.1 -> v0.1.4.4`):* `22.40% -> 27.20% -> 32.80%` resolved (`28 -> 34 -> 41 / 125`, `+46.43%` relative lift, `+0` Wave-3 regression verdicts).
    - *Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, 3 Waves, `v0.1.5.0 -> v0.1.5.1`):* `14.40% -> 22.40% -> 23.20%` resolved (`18 -> 28 -> 29 / 125`, `+61.11%` relative lift, `0 / 125` regression verdicts).
    - *Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`, 2 Waves, Fixed `v0.1.5.5` Binary):* `27.20% -> 30.40%` resolved (`34 -> 38 / 125`, `+11.76%` single-recycle lift, `0 / 125` regression verdicts, `256` cached rules, `2` merged rule archetypes, and `4.98M` integer weight updates across `~75.5h` continuous `70°C` single-GPU operation).

## Verification & Re-Evaluation Quickstart (Tier 1 & Tier 2)

### 1. Tier 1 — Internal Bundle Integrity & Accounting Check (`< 1s`)

Requires only standard Python 3.8+ (`0` third-party packages). Verifies `SHA256SUMS.txt` tamper-evidence and reconciles all predictions, CSV ledgers, byte-locked multi-wave patches, and local post-hoc reports:

```bash
python scripts/verify_audit_bundle.py
```

### 2. Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker SWE-bench)

Score SAPP's verbatim unified diffs directly inside Princeton's upstream Linux Docker evaluation containers without using our local `grading_reports/`:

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

## Part I — Single-Binary A/B Control & 118-Instance SWE-bench Lite Gauntlet

### A. Controlled Single-Binary Slice 3 A/B Experiment (2.00x Solve Lift, 0 Gradients)

Both arms ran the exact same frozen `v0.1.2.9` Rust binary and frozen `Qwen3.5-9B-Q4_K_M` weights across the 20 blind `django/django` issues of Slice 3 (`0.0%` Slice-3 overlap in the seed state; `0` prompt/diff playbooks injected; scored via local post-hoc F2P/P2P harness):

| Metric | Arm A: Cold Empty Cache (0 Rules) | Arm B: Pre-Seeded 644 KB Cache (Slices 4–6) | Measured Shift |
| :--- | :---: | :---: | :---: |
| Held-Out RESOLVED (F2P & P2P Pass) | `3 / 20` (`15.00%`) | `6 / 20` (`30.00%`) | **`2.00x` (`+15.00 pp`)** |
| Paired Regressions (Arm A Pass -> Arm B Fail) | — | `0 / 3` (`0.00%`) | **`100%` win retention** |
| Emitted Patch Precision (RESOLVED / Emitted) | `3 / 9` (`33.33%`) | `6 / 10` (`60.00%`) | **`+26.67 pp` (`1.80x`)** |
| Held-Out `PASS_TO_PASS` (P2P) Safety | `20 / 20` (`100.00%`) | `20 / 20` (`100.00%`) | **`0.00%` regressions** |

### B. 118-Instance Multi-Repo SWE-bench Lite Gauntlet (`v0.1.2.9`, Slice `3 -> 4 -> 5 -> 6 -> 2 -> 1`)

| Execution Order | Repo Composition | N | Held-Out RESOLVED | Pass Rate | P2P Non-Regression | Cumulative `lat_stdp` Updates | Cached Rules (`engrams`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. Slice 3 (Cold Start) | `django/django` (20) | 20 | 3 | `15.00%` | `20 / 20` (`100.0%`) | 152,797 | 9 |
| 2. Slice 4 (Warmup) | `django/django` (20) | 20 | 4 | `20.00%` | `16 / 20` (`80.0%`) | 265,132 | 23 |
| 3. Slice 5 (Post-Warmup) | `django` (19) + `sympy` (1) | 20 | 7 | `35.00%` | `18 / 20` (`90.0%`) | 376,812 | 38 |
| 4. Slice 6 (Multi-Repo Peak) | `django` (9) + `sympy` (9) | 18 | 7 | `38.89%` | `18 / 18` (`100.0%`) | 505,051 | 49 |
| 5. Slice 2 (Cross-Repo Transfer) | `sympy/sympy` (20) | 20 | 7 | `35.00%` | `20 / 20` (`100.0%`) | 659,772 | 61 |
| 6. Slice 1 (Sustained Plateau) | `sympy/sympy` (20) | 20 | 7 | `35.00%` | `20 / 20` (`100.0%`) | 907,219 | 72 |
| **Post-Warmup (Slices 5–1)** | **`django` (28) + `sympy` (50)** | **78** | **28** | **`35.90%`** | **`76 / 78` (`97.44%`)** | — | — |
| **Full 118-Instance Gauntlet** | **`django` (68) + `sympy` (50)** | **118** | **35** | **`29.66%`** | **`112 / 118` (`94.92%`)** | **907,219** | **72** |

## Part II — SWE-bench Verified (500 / 500 Evaluated Across All 12 Repositories)

### A. Sweeps 1 – 4 Scoreboard (0 Gradient Updates, $0.00 Cloud Spend, Local Py3.12 Post-Hoc Harness)

| Benchmark Stage | Repositories (N) | Emitted | Zero-Change Aborts (`SCRAM`) | Held-Out RESOLVED (F2P + P2P) | Precision | Strict P2P · Non-Regression Verdicts | 644 KB Cache State |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Sweep 1 (`v0.1.4.1`) | `django [0..124]` (125) | 56 | 69 | `35 / 125` (`28.00%`) | `62.50%` | `120 / 125` (`96.00%`) · `123 / 125` (`98.40%`) | 56 Rules |
| Sweep 2 — Wave 1 (`v0.1.4.1`) | `django` (106), `pytest` (19) (125) | 49 | 76 | `28 / 125` (`22.40%`) | `57.14%` | `115 / 125` (`92.00%`) · `123 / 125` (`98.40%`) | 105 Rules |
| Sweep 2 — Wave 2 (`v0.1.4.3`) | Recycle 76 Aborts (`0.0%` Oracle) (125) | 60 (+11) | 65 | `34 / 125` (`27.20%`) | `56.67%` | `114 / 125` (`91.20%`) · `122 / 125` (`97.60%`) | 116 Rules |
| Sweep 2 — Wave 3 (`v0.1.4.4`) | Recycle 65 Aborts (`0.0%` Oracle) (125) | 73 (+13) | 52 | `41 / 125` (`32.80%`, `+46.4%`) | `56.16%` | `112 / 125` (`89.60%`) · `122 / 125` (`97.60%`) | 129 Rules |
| Sweep 3 — Wave 1 (`v0.1.5.0`) | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (125) | 28 | 97 | `18 / 125` (`14.40%`) | `64.29%` | `122 / 125` (`97.60%`) · `125 / 125` (`100.00%`) | 157 Rules |
| Sweep 3 — Wave 2 (`v0.1.5.1`) | Recycle 97 Aborts (`0.0%` Oracle) (125) | 52 (+24) | 73 | `28 / 125` (`22.40%`, `+55.6%`) | `53.85%` | `116 / 125` (`92.80%`) · `125 / 125` (`100.00%`) | 181 Rules |
| Sweep 3 — Wave 3 (`v0.1.5.1`) | Recycle 73 Aborts (`0.0%` Oracle) (125) | 56 (+4) | 69 | `29 / 125` (`23.20%`, `+61.1%`) | `51.79%` | `115 / 125` (`92.00%`) · `125 / 125` (`100.00%`) | 185 Rules |
| Sweep 4 — Wave 1 (`v0.1.5.5`) | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (125) | 60 | 65 | `34 / 125` (`27.20%`) | `56.67%` | `107 / 125` (`85.60%`) · `125 / 125` (`100.00%`) | 245 Rules |
| Sweep 4 — Wave 2 (`v0.1.5.5`) | Recycle 65 Aborts (`0.0%` Oracle) (125) | 71 (+11) | 54 | `38 / 125` (`30.40%`, `+11.8%`) | `53.52%` | `101 / 125` (`80.80%`) · `125 / 125` (`100.00%`) | 256 Rules (2 Merged) |
| **Full 500 / 500 Benchmark** | **All 12 / 12 Repositories (500 Verified Instances)** | **256** | **244** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`) · `495 / 500` (`99.00%`)** | **4.98M `lat_stdp`** |

**Safety metric definitions (why the two safety columns differ by 47 instances):**
- **Strict P2P (`448 / 500 = 89.60%`):** Instances where `p2p_passed != False` (`143` RESOLVED + `244` zero-line aborts + `61` UNRESOLVED patches whose existing `PASS_TO_PASS` suite still passed). Excludes `47` UNRESOLVED patches where an edit, import, or type error broke both F2P and P2P, plus `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500 = 99.00%`; `250 / 250 = 100.00%` in Sweeps 3–4):** Instances whose held-out verdict is not `REGRESSION (P2P Fail)` (where F2P passed but existing P2P regressed). Throughout this repository, `"0 regression verdicts"` refers specifically to `0` `REGRESSION (P2P Fail)` verdicts, not `100%` Strict P2P.

**`model_name_or_path` runtime-version attribution (`v0.1.4.1 -> v0.1.5.5`):** Each row in `merged_sweeps1_4_500_predictions.jsonl` records the SAPP runtime version of the wave whose byte-locked patch was submitted, all running on the same frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients): `sapp-0.1.4.1` (`174` = `125` Sweep 1 + `49` Sweep 2 W1 locked patches), `sapp-0.1.4.3` (`11` Sweep 2 W2 unlocks), `sapp-0.1.4.4` (`65` = `13` Sweep 2 W3 unlocks + `52` final Sweep 2 aborts), `sapp-0.1.5.0` (`28` Sweep 3 W1 locked patches), `sapp-0.1.5.1` (`97` = `28` Sweep 3 W2/W3 unlocks + `69` final Sweep 3 aborts), and `sapp-0.1.5.5` (`125` Sweep 4 W1–W2).

### B. Key Systems & Cache-Learning Observations

- **Zero `REGRESSION (P2P Fail)` Verdicts After `< 3 ms` AST & `< 80 µs` GPU Branching Gates (Sweeps 3 + 4, `250 / 250`):** After adding `< 3 ms` in-RAM AST method/key deletion checks (`v0.1.5.0+`) and `< 80 µs` zero-copy GPU memory branching (`v0.1.5.5`), SAPP logged `0` `REGRESSION (P2P Fail)` verdicts across 10 Python, C, and Cython codebases (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`).
- **Fixed-Binary Recycling on Compiled C/Cython Repositories (Sweep 4, `v0.1.5.5`):** Holding the `v0.1.5.5` binary and frozen 9B weights fixed, re-running Wave 1's `65` zero-line aborts against the updated `644 KB` CPU-L3 state unlocked `11` new verified commits and `4` held-out solves (`astropy-14096`, `matplotlib-25122`, `xarray-3095`, `scikit-learn-26323`, lifting total resolves from `34` to `38 / 125 = 30.40%`) with `0.0%` oracle feedback. (`sphinx` `3 / 13 = 23.08%` in Sweep 4 vs. `4 / 31 = 12.90%` in Sweep 3 reflects combined `v0.1.5.5` runtime upgrades and cache state on small `N`, not isolated learning.)
- **Detailed audit reports:** `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md`, plus archival milestone snapshots `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` and `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`.

## Known Limitations, Unsolved Failure Modes & Open Work

1. **357 / 500 (`71.40%`) `SWE-bench Verified` Instances Remain Unsolved:**
   SAPP aborted with zero-line diffs on `244` (`48.80%`) instances and emitted `113` (`22.60%`) non-resolving patches (`108` `UNRESOLVED (F2P Fail)` + `5` `REGRESSION (P2P Fail)`). Multi-file cross-module refactors, implicit framework conventions, and deep symbolic math edge cases hit clear localization and planning limits under a flat 28-turn horizon on quantized 4-bit 9B weights.
2. **47 / 500 (`9.40%`) Shared F2P + P2P Failures & 5 / 500 (`1.00%`) Early Regression Verdicts:**
   While `495 / 500` (`99.00%`) instances avoided `REGRESSION (P2P Fail)` verdicts, `47` `UNRESOLVED` patches introduced edit, signature, or import failures that broke both F2P and P2P (`Strict P2P = 448 / 500 = 89.60%`). Five instances in Sweeps 1–2 (`2` in Sweep 1, `3` in Sweep 2) produced `REGRESSION (P2P Fail)` verdicts before `v0.1.5.0+` AST deletion guards were added.
3. **Cross-Sweep Version Confounding (`v0.1.4.1 -> v0.1.5.5`) & Local Windows / Py3.12 Grader Variance:**
   Because Sweeps 1–4 included iterative engine fixes between sweeps, the `143 / 500` total reflects an evolving Alpha runtime rather than one frozen binary; a single-binary, zero-state `500 / 500` control (`v0.1.6.0`) is scheduled next. Local Windows / Python 3.12 evaluation can also vary by a few instances from upstream Linux Docker conda containers, which is why all raw `.jsonl` diffs are published for independent Docker scoring.
4. **Sweep 4 Halted After Wave 2:**
   Sweep 4 stopped intentionally after Wave 2 (`65` recycled aborts, `~75.5h` continuous GPU runtime) rather than running Wave 3 so engineering work could move directly to `v0.1.6.0` hierarchical multi-step checkpointing.
5. **Simulated Control (`Alpha 16.5`) & Physical Hardware-in-the-Loop (`Beta`) Are Future Milestones:**
   Every result in this repository exercises software repositories and OS process sandboxes on one `16 GB` GPU. Simulated closed-loop environments and dual-GPU (`16 GB` + `8 GB`) runtime validation (`Alpha 16.5`) are the immediate next milestone alongside the `v0.1.6.0` Docker-scored baseline. Physical robotics testing (`Beta`) follows simulation (`0` physical robotics experiments conducted to date).

## High-Level System Interface (Black-Box Overview)

```mermaid
flowchart LR
    Issue["Blind SWE-bench Issue (test_patch withheld)"] --> LLM["Frozen 9B Model (Qwen3.5-9B-Q4_K_M, 0 Gradients)"]
    CacheLoop["644 KB CPU-L3 Learning Loop (~38 us/step, 0 B Extra VRAM)"] <--> LLM
    LLM --> Branch["<80 us Zero-Copy GPU Memory Branching (0-Token Action Scoring)"]
    Branch --> Sandbox["<3 ms In-RAM Copy-on-Write Sandbox (AST + Differential Test Gate)"]
    Sandbox -->|"Verified Patch or <5 us Zero-Change Abort"| Output["Unified Git Diff (predictions/**/*.jsonl)"]
    Sandbox -->|"Zero-Oracle Outcome Update"| CacheLoop
```

## Repository Directory Map

- `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` — Complete `500 / 500` (12-repository) `SWE-bench Verified` empirical, methodological, and failure-mode audit (`143 / 500 = 28.60%` resolved on local Py3.12 post-hoc harness; `495 / 500 = 99.00%` Non-Regression Verdict Safety).
- `reports/sweep4_experience_wheel_wave1_to_wave2_unlocks.csv` — 65-row Sweep 4 Wave 1 zero-line abort -> Wave 2 zero-oracle unlock ledger (`34 -> 38` resolved, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` & `reports/sweep3_experience_wheel_wave1_to_wave3_unlocks.csv` — Archival Sweeps 1–3 (`375 / 500`) milestone audit and 97-row Sweep 3 unlock ledger (`+61.11%` relative lift, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`, `reports/sapp_verified_250_connectome_provenance.csv`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — Archival Sweeps 1–2 (`250 / 500`) milestone audit and unlock ledgers (`+46.43%` relative lift).
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` & `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — Archival 118-episode `SWE-bench Lite` forensic root-cause audit, single-binary Slice 3 A/B analysis (`15.00% -> 30.00%`), and `v0.1.3.0-alpha.0` hardening brief.
- `predictions/verified_500/` — Verbatim `SWE-bench Verified` unified git diffs (`sweep1`, `sweep2_wave1..3`, `sweep3_wave1..3`, `sweep4_wave1..2`, `merged_sweeps1_2_250`, `merged_sweeps1_3_375`, and `merged_sweeps1_4_500_predictions.jsonl`) for independent upstream Linux Docker scoring.
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Verbatim `SWE-bench Lite` unified git diffs (118-instance gauntlet and `20 + 20` paired Slice 3 A/B).
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Per-instance post-hoc F2P / P2P JSON reports scored against upstream held-out `test_patch` specs via SAPP's local Windows / Python 3.12 harness.
- `manifests/connectome_checkpoint_manifest.json` — Self-published SHA-256 and byte-size progression manifest of withheld `.sappneuro` 644 KB cache checkpoints (`9 -> 256` rules, `4.98M` `lat_stdp` updates; internal bundle integrity record rather than independent third-party generation provenance).
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 Internal Bundle Integrity & Accounting Consistency Check (`SHA256SUMS.txt` tamper-evidence + deterministic reconciliation across all `500` Verified + `118` Lite + `20` A/B artifacts in `< 1s`).
