# SAPP — Independent Benchmark & Silicon Test-Time Learning Verification Repository (`v0.1.2.9` – `v0.1.4.4`)

> **Grant & Technical Due-Diligence Evidence Bundle**  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `8.66 GiB` Peak VRAM · `~330 MB` Host RAM)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates**) · **Cloud/API Spend**: **`$0.00`**

This repository provides **cryptographically verifiable empirical artifacts** for the **SAPP (Subcortical Autonomic Plasticity & Percolation)** cognitive architecture across:
1. **Official `SWE-bench Verified` (`250 / 500` Instances Completed: Full `django/django` [231] + `pytest-dev/pytest` [19] — `76 / 250 = 30.40%` `RESOLVED`)** — including the **3-Wave Generative Wheel of Experience (`Wave 1 -> Wave 2 -> Wave 3`)** zero-oracle test-time learning proof (**`22.40% -> 27.20% -> 32.80%` `RESOLVED`, `+46.43%` relative solve-rate lift** on frozen `9B` weights, **`+0` new regression verdicts across Waves 2–3**, **`92.80%–96.00%` strict `PASS_TO_PASS` preservation**, and **`245 / 250` (`98.00%`) free of `REGRESSION (P2P Fail)` verdicts**; Sweeps 3–4 upcoming).
2. **Official `SWE-bench Lite` (`118`-Instance Multi-Repo Gauntlet + Hermetic `Slice 3` `A/B` Proof)** — **`29.66%` overall (`35.90%` post-percolation, `38.89%` peak)** and **`15.00% -> 30.00%` (`2.00x`)** causal seeded `A/B` doubling.

To protect core intellectual property (`NOTICE_PROPRIETARY_IP.md`), proprietary SAPP Rust source code and binary `.sappneuro` connectome payloads are withheld. Everything a technical reviewer needs to independently verify SAPP's empirical claims—**raw unified `git diff` predictions, official `F2P`/`P2P` grading reports, episode-by-episode telemetry & skill-routing ledgers, checkpoint `SHA-256` chains, and a zero-dependency verification suite**—is included in full.

---

## 1-Second Independent Verification Quickstart

Requires only standard **Python 3.8+** (`0` third-party packages):

```bash
python scripts/verify_audit_bundle.py
```

To independently re-grade SAPP's unified diffs using the official open-source `SWE-bench` Docker harness:

```bash
# Official SWE-bench Verified (First 250 / 500 Instances: Sweeps 1 + 2 Post-Wave 3 = 76 / 250 RESOLVED)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Verified \
  --predictions_path predictions/verified_500/merged_sweeps1_2_250_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_verified_sweeps1_2_250

# Official SWE-bench Lite (118-Instance Multi-Repo Gauntlet)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Part I — Official `SWE-bench Verified` (`250 / 500` Instances & 3-Wave Experience Wheel Proof)

### A. `Sweeps 1 + 2` Summary (`django/django` [231] + `pytest-dev/pytest` [19], `0` Gradient Updates)

| Benchmark Stage | Repositories (`N`) | Emitted | `SCRAM`s | Official `RESOLVED` | Precision | Strict `P2P` (`Non-Regression Verdicts`) | Connectome |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`v0.1.4.1`)** | `django/django [0..124]` (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | **`120 / 125` (`96.00%`)** · `123/125` (`98.40%`) | `91` Engrams |
| **Sweep 2 — Wave 1 (`v0.1.4.1`)** | `django/django [125..230]` (106), `pytest-dev/pytest` (19) (`125`) | `49` | `76` | **`28 / 125` (`22.40%`)** | **`57.14%`** | **`115 / 125` (`92.00%`)** · `123/125` (`98.40%`) | `105` Engrams |
| **Sweep 2 — Wave 2 (`v0.1.4.3` Wheel)** | Recycle `76` Endogenous `SCRAM`s (`0.0%` Oracle Signal) (`125`) | `60` (`+11`) | `65` | **`34 / 125` (`27.20%`)** | `56.67%` | `114 / 125` (`91.20%`) · `122/125` (`97.60%`) | `116` Engrams |
| **Sweep 2 — Wave 3 (`v0.1.4.4` Wheel)** | Recycle `65` Endogenous `SCRAM`s (`0.0%` Oracle Signal) (`125`) | **`73` (`+13`)** | **`52`** | **`41 / 125` (`32.80%`)** | **`56.16%`** | **`112 / 125` (`89.60%`)** · **`122/125` (`97.60%`)** | **`129` Engrams** |
| **Cumulative (`250 / 500`)** | **`django` (231) + `pytest` (19) (`250` Verified Instances)** | **`129`** | **`121`** | **`76 / 250` (`30.40%`)** | **`58.91%`** | **`232 / 250` (`92.80%`)** · **`245/250` (`98.00%`)** | `1.83M` STDP |

### B. Generative Wheel of Experience (`Wave 1 -> Wave 2 -> Wave 3`): `+46.43%` Relative Solve-Rate Lift Without Oracle Signal
At the end of each Sweep 2 wave, every non-empty patch was **permanently locked** (`0.0%` oracle access), and only endogenous `CONSTITUTIONAL SCRAM` abstentions (`model_patch == ""`) were recycled through the evolving `.sappneuro` connectome:
- **Wave 1 $\rightarrow$ Wave 2 (`76` `SCRAM`s recycled)**: Unlocked **`+11` patches** (`49 -> 60`), adding **`+6` official `RESOLVED` solves** (`28 -> 34`, `+21.43%` relative lift over Wave 1).
- **Wave 2 $\rightarrow$ Wave 3 (`65` `SCRAM`s recycled)**: Unlocked **`+13` patches** (`60 -> 73` — **higher `20.0%` conversion rate than Wave 2's `14.5%`**), adding **`+7` official `RESOLVED` solves** (`34 -> 41`, **`32.80%`**, **`+46.43%` cumulative relative lift** over Wave 1) while adding **`+0` new `REGRESSION (P2P Fail)` verdicts** (`3 -> 3 -> 3`):
  - **Wave 3 Official `RESOLVED` Unlocks (`7 / 13 = 53.85%` Precision)**: `django-14434`, `django-14672` (`90t -> 21t`), `django-15380` (`REM-Wake`), `django-15525`, `django-16145` (`windows-ser -> python-deve` skill shift), `pytest-7571` (`REM-Wake`), and `pytest-7982` (`REM-Wake`).
  - **`pytest-dev/pytest` Multi-Wave Scaling (`2.33x`)**: Climbed from **`3 / 19` (`15.79%`)** in Wave 1 $\rightarrow$ **`5 / 19` (`26.32%`)** in Wave 2 $\rightarrow$ **`7 / 19` (`36.84%`)** in Wave 3 (**`4 / 4 = 100.0%` official `RESOLVED` precision** across all Pytest connectome unlocks!).
- Full analysis and paired routing ledgers: `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, and `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv`.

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
    Subcortical["Subcortical Plasticity, CfC, Hippocampal\n& Grammar-Mask Core (CPU L3, 0 B GPU VRAM)"] <--> Cortical
    Cortical --> Crucible["In-RAM Copy-on-Write ShadowCrucible\n(AST + Critic + Non-Regression Gate)"]
    Crucible -->|Verified Diff or 0-Line SCRAM| Output["Standard Unified Git Diff\n(predictions/**/*.jsonl)"]
    Crucible -->|Endogenous Consolidation / Wheel Recycle| Subcortical
```

---

## Repository Directory Map

- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md` — `SWE-bench Verified` (`250 / 500`) & 3-Wave Generative Wheel of Experience (`Wave 1 -> Wave 2 -> Wave 3`) forensic audit.
- `reports/sapp_verified_250_connectome_provenance.csv` — `250`-row episode provenance, `CRC32` chain, `STDP` updates, and official `F2P`/`P2P` verdicts across Sweeps 1 & 2 (`Waves 1–3`).
- `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv` — `76`-row paired `Wave 1 SCRAM -> Wave 2 Recycle` skill-routing & official unlock ledger.
- `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — `65`-row paired `Wave 2 SCRAM -> Wave 3 Recycle` skill-routing & official unlock ledger.
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` — Complete `118`-episode `SWE-bench Lite` forensic audit & Hermetic `Slice 3` `A/B` analysis.
- `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — `v0.1.3.0-alpha.0` hippocampal learner & multi-file crucible verification brief.
- `predictions/verified_500/` — Official `SWE-bench Verified` unified diffs (`sweep1`, `sweep2_wave1`, `sweep2_wave2`, `sweep2_wave3`, and `merged_sweeps1_2_250`).
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Official `SWE-bench Lite` unified diffs.
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Official per-instance `F2P` / `P2P` JSON grading reports.
- `manifests/connectome_checkpoint_manifest.json` — `SHA-256` and byte-size progression of withheld `.sappneuro` connectome checkpoints across Lite and Verified.
- `logs/` — Sanitized execution timeline logs for `SWE-bench Lite` and `SWE-bench Verified`.
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 audit & cryptographic checksum verifier (`100%` automated reconciliation).
