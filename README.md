# SAPP — Independent Benchmark & Silicon Test-Time Learning Verification Repository (`v0.1.2.9` – `v0.1.5.5`)

> **Grant & Technical Due-Diligence Evidence Bundle**  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB` CPU L3 Subcortical State)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates**) · **Cloud/API Spend**: **`$0.00`**

This repository provides **cryptographically verifiable empirical artifacts** for the **SAPP (Subcortical Autonomic Plasticity & Percolation)** deterministic edge control and execution runtime across:
1. **Official `SWE-bench Verified` — Complete `500 / 500` Officially Graded Benchmark Across All `12 / 12` Repositories (`Sweeps 1 – 4`)**:
   - **Full `500 / 500` Official Score**: **`143 / 500` (`28.60%`) official `RESOLVED`** (`256` emitted patches = **`55.86%` emitted precision**, `244` zero-diff `SCRAM` abstentions) and **`495 / 500` (`99.00%`) free of `REGRESSION (P2P Fail)` verdicts** — including **`250 / 250` (`100.00%`, `0` `REGRESSION` verdicts) across all `10` multi-domain symbolic and compiled C/Cython scientific repositories in `Sweeps 3 + 4`**.
   - **Top Repository Solve Rates on Frozen 4-Bit `9B` Weights (`0` Gradients)**: `flask` **`100.00%`** (`1/1`), `astropy` **`40.91%`** (`9/22`), `requests` **`37.50%`** (`3/8`), `pytest` **`36.84%`** (`7/19`, `70.00%` precision), `xarray` **`36.36%`** (`8/22`), `django` **`29.87%`** (`69/231`), `scikit-learn` **`28.12%`** (`9/32`), `sympy` **`26.67%`** (`20/75`), and `matplotlib` **`26.47%`** (`9/34`).
   - **Three Independent Multi-Wave Zero-Oracle Plasticity Replications (`0.0%` Oracle Signal)**:
     - **Sweep 2 (`django` + `pytest`, 3 Waves)**: **`22.40% -> 27.20% -> 32.80%` `RESOLVED`** (**`+46.43%` relative lift**, `+0` Wave-3 regression verdicts).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, 3 Waves)**: **`14.40% -> 22.40% -> 23.20%` `RESOLVED`** (**`+61.11%` relative lift**, **`0 / 125` regression verdicts**).
     - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`, 2 Waves)**: **`27.20% -> 30.40%` `RESOLVED`** (`34 -> 38 / 125`, **`+11.76%` single-recycle lift**, **`0 / 125` regression verdicts**, `< 80 µs` zero-copy VRAM KV/GDN sequence forking, **`256` crystallized `.sappneuro` engrams**, `2` `DeepSleepArchetype` merges, and **`4.98M` lateral `STDP` updates** across `~75.5h` uninterrupted `70°C` single-GPU operation).
2. **Official `SWE-bench Lite` (`118`-Instance Multi-Repo Gauntlet + Hermetic `Slice 3` `A/B` Proof)** — **`29.66%` overall (`35.90%` post-percolation, `38.89%` peak)** and **`15.00% -> 30.00%` (`2.00x`)** causal seeded `A/B` doubling (`0` paired `Arm A pass -> Arm B fail` regressions, `20 / 20` `P2P` in both arms).

To protect core intellectual property (`NOTICE_PROPRIETARY_IP.md`), proprietary SAPP Rust source code and binary `.sappneuro` connectome payloads are withheld. Everything a technical reviewer needs to independently verify SAPP's empirical claims—**all `500` unified `git diff` predictions (`merged_sweeps1_4_500_predictions.jsonl`), all official per-instance `F2P`/`P2P` grading reports, episode-by-episode telemetry & multi-wave unlock ledgers, checkpoint `SHA-256` chains, and a zero-dependency verification suite**—is included in full.

---

## 1-Second Independent Verification Quickstart

Requires only standard **Python 3.8+** (`0` third-party packages):

```bash
python scripts/verify_audit_bundle.py
```

To independently re-grade SAPP's complete `500 / 500` unified diffs using the official open-source `SWE-bench` Docker harness:

```bash
# Official SWE-bench Verified — Complete 500 / 500 Benchmark (143 / 500 = 28.60% RESOLVED, 12 Repositories)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Verified \
  --predictions_path predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_verified_full_500

# Official SWE-bench Lite — 118-Instance Multi-Repo Gauntlet (35 / 118 = 29.66% RESOLVED)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Part I — Official `SWE-bench Verified` (`500 / 500` Graded Across All `12` Repositories)

### A. `Sweeps 1 – 4` Complete Scoreboard (`0` Gradient Updates, `$0.00` Cloud Spend)

| Benchmark Stage | Repositories (`N`) | Emitted | `SCRAM`s | Official `RESOLVED` | Precision | Strict `P2P` · `Non-Regression Verdicts` | Connectome |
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
- **Non-Regression Verdicts (`495 / 500` = `99.00%`; `250 / 250` = `100.00%` in Sweeps 3–4)**: instances whose official verdict is not `REGRESSION (P2P Fail)` (i.e., not a case where `F2P` passed but `P2P` regressed). Throughout this repository, "`0` regressions" means `0` `REGRESSION (P2P Fail)` verdicts, not `100%` Strict `P2P`.

**`model_name_or_path` provenance (`v0.1.4.1 -> v0.1.5.5`)**: In `merged_sweeps1_4_500_predictions.jsonl`, each row's `model_name_or_path` records the SAPP runtime version of the wave whose byte-locked output was submitted for that instance. The backbone is the same frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients) in every row: `sapp-0.1.4.1` (`174` = `125` Sweep 1 + `49` Sweep 2 W1 locked patches), `sapp-0.1.4.3` (`11` Sweep 2 W2 unlocks), `sapp-0.1.4.4` (`65` = `13` Sweep 2 W3 unlocks + `52` final Sweep 2 `SCRAM`s), `sapp-0.1.5.0` (`28` Sweep 3 W1 locked patches), `sapp-0.1.5.1` (`97` = `28` Sweep 3 W2/W3 unlocks + `69` final Sweep 3 `SCRAM`s), and `sapp-0.1.5.5` (`125` Sweep 4 W1–W2).

### B. Deterministic Non-Regression & Multi-Domain Zero-Oracle Plasticity Highlights
- **`100.00%` Non-Regression Verdict Safety Across `Sweeps 3 + 4` (`250 / 250` Multi-Domain Scientific & Symbolic Instances)**: Across `10` distinct open-source Python/C/Cython codebases (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`), SAPP recorded **`0` `REGRESSION (P2P Fail)` verdicts** across every single wave (`495 / 500` = `99.00%` across the entire `500`-instance benchmark).
- **Strong Scientific C-Extension Performance (`Sweep 4`, `30.40%` `RESOLVED`)**: Resolved **`9 / 22` (`40.91%`)** on `astropy`, **`8 / 22` (`36.36%`)** on `xarray`, **`9 / 32` (`28.12%`)** on `scikit-learn`, **`9 / 34` (`26.47%`)** on `matplotlib`, and **`3 / 13` (`23.08%`)** on `sphinx` (`1.79x` official solve-rate lift over Sweep 3 `sphinx`), unlocking `4` new verified solves in Wave 2 (`astropy-14096`, `matplotlib-25122`, `xarray-3095`, `scikit-learn-26323`) with `0.0%` oracle signal.
- Full technical audit: `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md`, `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md`, and `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`.

---

## Part II — Official `SWE-bench Lite` (`118`-Instance Gauntlet & Hermetic `A/B` Proof)

### A. Causal Hermetic `Slice 3` Test-Time Learning `A/B` Proof (`2.00x` Pass Rate, `0` Gradient Updates)

Using the **exact same frozen `SAPP v0.1.2.9` binary** and **exact same frozen `Qwen3.5-9B-Q4_K_M` model weights** on the `20` blind `django/django` instances of `Slice 3` (`0.0%` Slice-3 contamination; `0` text/diff playbooks injected):

| Metric | Arm A: Cold `0`-Engram Baseline | Arm B: Seeded (`Slices 4–6` Connectome) | Verified Causal Shift |
|---|---:|---:|---:|
| **Official `RESOLVED` (`F2P` & `P2P` Pass)** | **`3 / 20` (`15.00%`)** | **`6 / 20` (`30.00%`)** | **`2.00x` (`+15.00` pp)** |
| **Paired Regressions (`Arm A Pass -> Arm B Fail`)** | — | **`0 / 3` (`0.00%`)** | **`100%` win retention** |
| **Emitted Patch Precision (`RESOLVED / Emitted`)** | `3 / 9` (`33.33%`) | **`6 / 10` (`60.00%`)** | **`+26.67` pp (`1.80x`)** |
| **Official `PASS_TO_PASS` (`P2P`) Safety** | **`20 / 20` (`100.00%`)** | **`20 / 20` (`100.00%`)** | **`0.00%` regressions** |

### B. 118-Instance Multi-Repo `SWE-bench Lite` Gauntlet (`Slice 3 -> 4 -> 5 -> 6 -> 2 -> 1`)

| Execution Order | Repo Composition | N | Official `RESOLVED` | Pass Rate | `P2P` Non-Regression | Cumulative `STDP` Updates | Consolidated Engrams |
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

- `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` — Complete `500 / 500` (`12`-repository) `SWE-bench Verified` official empirical & deterministic safety audit (`143 / 500` = `28.60%` `RESOLVED`, `495 / 500` = `99.00%` Non-Regression Verdict Safety).
- `reports/sweep4_experience_wheel_wave1_to_wave2_unlocks.csv` — `65`-row Sweep 4 `Wave 1 SCRAM -> Wave 2` zero-oracle unlock & official verdict ledger (`34 -> 38` `RESOLVED`, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` & `reports/sweep3_experience_wheel_wave1_to_wave3_unlocks.csv` — `Sweeps 1–3` (`375 / 500`) multi-domain audit & `97`-row Sweep 3 unlock ledger (`+61.11%` lift, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`, `reports/sapp_verified_250_connectome_provenance.csv`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — `Sweeps 1–2` (`250 / 500`) audit & unlock ledgers (`+46.43%` lift).
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` & `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — `118`-episode `SWE-bench Lite` forensic audit & `Slice 3` `A/B` analysis.
- `predictions/verified_500/` — Official `SWE-bench Verified` unified diffs (`sweep1`, `sweep2_wave1..3`, `sweep3_wave1..3`, `sweep4_wave1..2`, `merged_sweeps1_2_250`, `merged_sweeps1_3_375`, and **`merged_sweeps1_4_500_predictions.jsonl`**).
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Official `SWE-bench Lite` unified diffs.
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Official per-instance `F2P` / `P2P` JSON grading reports (`Sweeps 1, 2, 3, 4` + `Lite`).
- `manifests/connectome_checkpoint_manifest.json` — `SHA-256` and byte-size progression of withheld `.sappneuro` connectome checkpoints (`9 -> 256` engrams, `4.98M` STDP updates; `Ring CRC` vs `Header CRC` labelled explicitly).
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 audit & cryptographic checksum verifier (`100%` automated reconciliation across all `500` `Verified` + `118` `Lite` + `20` `A/B` instances).
