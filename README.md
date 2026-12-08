# SAPP — Independent Benchmark & Silicon Test-Time Learning Verification Repository (`v0.1.2.9` – `v0.1.5.5`)

> **Grant & Technical Due-Diligence Evidence Bundle**  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB` CPU L3 Subcortical State)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates**) · **Cloud/API Spend**: **`$0.00`**

This repository provides **cryptographically verifiable empirical artifacts** for the **SAPP (Subcortical Autonomic Plasticity & Percolation)** edge control and execution runtime across:
1. **Official `SWE-bench Verified` (`375 / 500` Officially Graded Across `7` Repositories + `104 / 125` Live `Sweep 4` Wave 1 Across Final `5` Scientific C-Extension Repositories = `479 / 500` Evaluated Across All `12 / 12` Repositories)**:
   - **Cumulative Graded (`Sweeps 1 + 2 + 3` = `375 / 500`)**: **`105 / 375` (`28.00%`) official `RESOLVED`**, **`370 / 375` (`98.67%`) free of `REGRESSION (P2P Fail)` verdicts** (**`0 / 125` = `100.00%` Non-Regression Verdict Safety across all 3 waves of multi-domain Sweep 3**), **`185` crystallized `.sappneuro` engrams**, and **`3.91M` lateral `STDP` updates**.
   - **Repeatable Zero-Oracle 3-Wave Generative Wheel Lift (`0.0%` Oracle Signal)**:
     - **Sweep 2 (`django` + `pytest`)**: **`22.40% -> 27.20% -> 32.80%` `RESOLVED`** (**`+46.43%` relative lift**, `+0` Wave-3 regression verdicts, `2.33x` Pytest scaling).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`)**: **`14.40% -> 22.40% -> 23.20%` `RESOLVED`** (**`+61.11%` relative lift**, **`0 / 125` regression verdicts**, `sympy` `14.67% -> 26.67%` [`+81.82%`]).
   - **Live `Sweep 4` (`375..500`, `v0.1.5.5` — Scientific C/Cython Quartile: `sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`)**: **`104 / 125` Wave 1 completed** (`38h+` uninterrupted bare-metal uptime, `0` panics), **`49 / 104` (`47.12%`) verified patches emitted in Wave 1 alone** (including `8 / 13 = 61.54%` on `sphinx`, `12 / 22 = 54.55%` on `xarray`, and `16 / 34 = 47.06%` on `matplotlib`), **`< 80 µs` zero-copy VRAM KV/GDN sequence forking** (`17.7+ min` prefill saved), **`234+` engrams**, and **`2` autonomously merged `DeepSleepArchetype` nodes** (`42 µs` CPU L3 step). *(Official Sweep 4 `F2P`/`P2P` grading executes strictly after Wave 3 completes to preserve `0.0%` oracle signal.)*
2. **Official `SWE-bench Lite` (`118`-Instance Multi-Repo Gauntlet + Hermetic `Slice 3` `A/B` Proof)** — **`29.66%` overall (`35.90%` post-percolation, `38.89%` peak)** and **`15.00% -> 30.00%` (`2.00x`)** causal seeded `A/B` doubling.

To protect core intellectual property (`NOTICE_PROPRIETARY_IP.md`), proprietary SAPP Rust source code and binary `.sappneuro` connectome payloads are withheld. Everything a technical reviewer needs to independently verify SAPP's empirical claims—**raw unified `git diff` predictions (`375` graded + `125`-slot live Sweep 4 Wave 1 interim file), official `F2P`/`P2P` grading reports, episode-by-episode telemetry & unlock ledgers, checkpoint `SHA-256` chains, and a zero-dependency verification suite**—is included in full.

---

## 1-Second Independent Verification Quickstart

Requires only standard **Python 3.8+** (`0` third-party packages):

```bash
python scripts/verify_audit_bundle.py
```

To independently re-grade SAPP's unified diffs using the official open-source `SWE-bench` Docker harness:

```bash
# Official SWE-bench Verified (First 375 / 500 Graded Instances: Sweeps 1 + 2 + 3 = 105 / 375 RESOLVED)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Verified \
  --predictions_path predictions/verified_500/merged_sweeps1_3_375_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_verified_sweeps1_3_375

# Official SWE-bench Lite (118-Instance Multi-Repo Gauntlet)
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Part I — Official `SWE-bench Verified` (`375 / 500` Graded + `Sweep 4` Live `104 / 125`)

### A. `Sweeps 1 – 4` Progression Across All `12` `SWE-bench Verified` Repositories (`0` Gradient Updates)

| Benchmark Stage | Repositories (`N`) | Emitted | `SCRAM`s | Official `RESOLVED` | Precision | Strict `P2P` · `Non-Regression Verdicts` | Connectome |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`v0.1.4.1`)** | `django` [0..124] (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | `120 / 125` (`96.00%`) · **`123 / 125` (`98.40%`)** | `91` Engrams |
| **Sweep 2 — Wave 1 (`v0.1.4.1`)** | `django` (106), `pytest` (19) (`125`) | `49` | `76` | **`28 / 125` (`22.40%`)** | **`57.14%`** | `115 / 125` (`92.00%`) · **`123 / 125` (`98.40%`)** | `105` Engrams |
| **Sweep 2 — Wave 2 (`v0.1.4.3` Wheel)** | Recycle `76` `SCRAM`s (`0.0%` Oracle) (`125`) | `60` (`+11`) | `65` | **`34 / 125` (`27.20%`)** | `56.67%` | `114 / 125` (`91.20%`) · `122 / 125` (`97.60%`) | `116` Engrams |
| **Sweep 2 — Wave 3 (`v0.1.4.4` Wheel)** | Recycle `65` `SCRAM`s (`0.0%` Oracle) (`125`) | **`73` (`+13`)** | **`52`** | **`41 / 125` (`32.80%`, `+46.4%`)** | **`56.16%`** | `112 / 125` (`89.60%`) · **`122 / 125` (`97.60%`)** | `129` Engrams |
| **Sweep 3 — Wave 1 (`v0.1.5.0`)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (`125`) | `28` | `97` | **`18 / 125` (`14.40%`)** | **`64.29%`** | `122 / 125` (`97.60%`) · **`125 / 125` (`100.00%`)** | `153` Engrams |
| **Sweep 3 — Wave 2 (`v0.1.5.1` Wheel)** | Recycle `97` `SCRAM`s (`0.0%` Oracle) (`125`) | `52` (`+24`) | `73` | **`28 / 125` (`22.40%`, `+55.6%`)** | `53.85%` | `116 / 125` (`92.80%`) · **`125 / 125` (`100.00%`)** | `181` Engrams |
| **Sweep 3 — Wave 3 (`v0.1.5.1` Wheel)** | Recycle `73` `SCRAM`s (`0.0%` Oracle) (`125`) | **`56` (`+4`)** | **`69`** | **`29 / 125` (`23.20%`, `+61.1%`)** | **`51.79%`** | `115 / 125` (`92.00%`) · **`125 / 125` (`100.00%`)** | `185` Engrams |
| **Cumulative Graded (`375 / 500`)** | **`7` Repositories (`375` Verified Instances)** | **`185`** | **`190`** | **`105 / 375` (`28.00%`)** | **`56.76%`** | **`347 / 375` (`92.53%`)** · **`370 / 375` (`98.67%`)** | `3.91M` STDP |
| **Sweep 4 — Wave 1 (`v0.1.5.5`, *Live*)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) — **`104 / 125` done** | **`49`** *(W1)* | `55` *(to W2)* | *Post-Wave-3 Oracle Lock* | — | *`0` Panics / `38h+` Bare-Metal Run* | **`234+` Engrams (`2` Merged)** |

### B. Multi-Domain 3-Wave Generative Wheel Replication (`+46.43%` in Sweep 2, `+61.11%` in Sweep 3)
- **Sweep 2 (`django` + `pytest`)**: Climbed **`28 -> 34 -> 41` `RESOLVED` (`+46.43%` relative lift)** with `+0` Wave-3 regression verdicts (`pytest`: `15.79% -> 36.84%`, `4/4` unlock precision).
- **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`)**: Climbed **`18 -> 28 -> 29` `RESOLVED` (`+61.11%` relative lift)** with **`0 / 125` `REGRESSION (P2P Fail)` verdicts across all 3 waves (`100.00%` Non-Regression Verdict Safety)**, scaling `sympy` from `14.67% -> 26.67%` (`11 -> 20`) and doubling `sphinx` (`2 -> 4`).
- **Sweep 4 (`v0.1.5.5` Live Upgrade Signal)**: Adding `< 80 µs` zero-copy VRAM KV/GDN sequence forking (`SharedKVReflex`), a 6-slot typed working-register lattice (`< 500 ns` `256`-bit receptor masks), and Tier-1 AST/revert interlocks lifted **same-repository `sphinx-doc/sphinx` Wave-1 verified patch emission `4.77x`** (`12.90%` in Sweep 3 Wave 1 $\rightarrow$ **`61.54%` [`8 / 13`]** in Sweep 4 Wave 1) while emitting **`16 / 34` (`47.06%`)** on `matplotlib` and **`12 / 22` (`54.55%`)** on `xarray` in Wave 1 alone.
- Full technical audit: `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` and `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`.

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

- `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` — `SWE-bench Verified` (`375 / 500` graded across `7` repos + live `v0.1.5.5` `Sweep 4` `104 / 125` across scientific C-stack) audit & hardware state-forking report.
- `reports/sweep3_experience_wheel_wave1_to_wave3_unlocks.csv` — `97`-row Sweep 3 `Wave 1 SCRAM -> Wave 2/3` zero-oracle unlock & official verdict ledger (`+61.11%` lift, `0` regressions).
- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md` — `Sweeps 1 + 2` (`250 / 500`) & 3-Wave Generative Wheel forensic audit.
- `reports/sapp_verified_250_connectome_provenance.csv`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — Episode provenance & paired unlock ledgers for Sweeps 1–2.
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` & `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — `118`-episode `SWE-bench Lite` forensic audit & `Slice 3` `A/B` analysis.
- `predictions/verified_500/` — Official `SWE-bench Verified` unified diffs (`sweep1`, `sweep2_wave1..3`, `sweep3_wave1..3`, `merged_sweeps1_2_250`, `merged_sweeps1_3_375`, and live `sweep4_wave1_interim_125`).
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Official `SWE-bench Lite` unified diffs.
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Official per-instance `F2P` / `P2P` JSON grading reports (`Sweeps 1, 2, 3` + `Lite`).
- `manifests/connectome_checkpoint_manifest.json` — `SHA-256` and byte-size progression of withheld `.sappneuro` connectome checkpoints (`9 -> 234+` engrams).
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 audit & cryptographic checksum verifier (`100%` automated reconciliation).
