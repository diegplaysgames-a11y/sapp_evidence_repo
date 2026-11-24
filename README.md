# SAPP — Independent Benchmark & Test-Time Learning Verification Repository (`v0.1.2.9` & `v0.1.3.0-alpha.0`)

> **Grant & Technical Due-Diligence Evidence Bundle**  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU) · **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`0` Gradient Updates) · **Cloud/API Spend**: **`$0.00`**

This repository provides **cryptographically verifiable empirical artifacts** for the **SAPP (Subcortical Autonomic Plasticity & Percolation)** cognitive architecture on the public **SWE-bench Lite** benchmark (`django/django` and `sympy/sympy`).

To protect core intellectual property (`NOTICE_PROPRIETARY_IP.md`), proprietary SAPP engine source code and binary `.sappneuro` connectome payloads are withheld. Everything a technical reviewer needs to independently verify SAPP's empirical claims—**raw unified `git diff` predictions, official `F2P`/`P2P` grading reports, episode-by-episode telemetry ledgers, checkpoint `SHA-256` chains, and a zero-dependency verification suite**—is included in full.

---

## 1-Second Independent Verification Quickstart

Requires only standard **Python 3.8+** (`0` third-party packages):

```bash
python scripts/verify_audit_bundle.py
```

To independently re-grade all `118` unified diffs or the `20 vs. 20` Hermetic `A/B` runs using the official open-source `SWE-bench` Docker harness:

```bash
python -m swebench.harness.run_evaluation \
  --dataset_name princeton-nlp/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Headline Empirical Results (`SAPP v0.1.2.9`)

### A. Causal Hermetic `Slice 3` Test-Time Learning `A/B` Proof (`2.00x` Pass Rate, `0` Gradient Updates)

Using the **exact same frozen `SAPP v0.1.2.9` binary** and **exact same frozen `Qwen3.5-9B-Q4_K_M` model weights** on the `20` blind `django/django` instances of `Slice 3` (`0.0%` Slice-3 contamination; `0` text/diff playbooks injected):

| Metric | Arm A: Cold `0`-Engram Baseline | Arm B: Seeded (`Slices 4–6` Connectome) | Verified Causal Shift |
|---|---:|---:|---:|
| **Official `RESOLVED` (`F2P` & `P2P` Pass)** | **`3 / 20` (`15.00%`)** | **`6 / 20` (`30.00%`)** | **`2.00x` (`+15.00` pp)** |
| **Paired Regressions (`Arm A Pass -> Arm B Fail`)** | — | **`0 / 3` (`0.00%`)** | **`100%` win retention** |
| **Emitted Patch Precision (`RESOLVED / Emitted`)** | `3 / 9` (`33.33%`) | **`6 / 10` (`60.00%`)** | **`+26.67` pp (`1.80x`)** |
| **Official `PASS_TO_PASS` (`P2P`) Safety** | **`20 / 20` (`100.00%`)** | **`20 / 20` (`100.00%`)** | **`0.00%` regressions** |

- **Paired `Fail -> Pass` Flips (`+3`)**: `django__django-10924` (coordinated 2-file callable fix), `django__django-11001` (`85`-turn SCRAM $\rightarrow$ `16`-turn `0`-rewind clean solve, `7.54x` faster), and `django__django-11049`.
- **Retained Wins (`3 / 3`)**: `django__django-11099`, `django__django-11179` (`2.06x` faster), `django__django-11999`.

---

### B. 118-Instance Multi-Repo `SWE-bench Lite` Gauntlet (`Slice 3 -> 4 -> 5 -> 6 -> 2 -> 1`)

Continuous sequential execution across `68` `django/django` and `50` `sympy/sympy` instances (`32.93h` total episode wall time on a single `16 GiB` consumer GPU):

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

- **Monotonic Intra-`django` Climb**: Across the four sequential `django/django` cohorts, `django` resolve rate climbed strictly monotonically: **`15.00%`** (`3/20`, Slice 3) $\rightarrow$ **`20.00%`** (`4/20`, Slice 4) $\rightarrow$ **`31.58%`** (`6/19`, Slice 5) $\rightarrow$ **`44.44%`** (`4/9`, Slice 6).
- **Constitutional Non-Regression**: Across the final three slices (`58` consecutive instances), SAPP achieved **`58 / 58` (`100.00%`) `PASS_TO_PASS` safety** (`0` regressions). All `45` `CONSTITUTIONAL SCRAM` episodes rolled back cleanly to `0` diff lines.

---

## High-Level System Interface (Black-Box Overview)

```mermaid
flowchart LR
    Issue["Blind SWE-bench Issue\n(test_patch withheld)"] --> Cortical["Frozen 9B LLM Backbone\n(Qwen3.5-9B-Q4_K_M, 0 Gradients)"]
    Subcortical["Subcortical Plasticity & Arbiter Core\n(CPU-Resident, 0 GPU VRAM Overhead)"] <--> Cortical
    Cortical --> Crucible["Transactional Verification Crucible\n(Isolated Repo Overlay + Non-Regression Gate)"]
    Crucible -->|Verified Diff or 0-Line SCRAM| Output["Standard Unified Git Diff\n(predictions/*.jsonl)"]
    Crucible -->|Episode Consolidation Signal| Subcortical
```

---

## `v0.1.3.0-alpha.0` Architecture Hardening Milestone (Tag: `v0.1.3.0-alpha.0`)

Forensic root-cause analysis of all `83` non-resolved `v0.1.2.9` episodes revealed that on `10+` `SCRAM` episodes, the frozen `9B` model had already authored the exact Python fix before hitting deterministic `v0.1.2.9` harness friction (memoization `0-hit` lockouts, legacy spec-update test conflicts, single-file-per-turn edit constraints, and episode-boundary guest residency resets).

**`SAPP v0.1.3.0-alpha.0`** resolves all five bottleneck classes while adding CPU-resident procedural schema consolidation at **`49 µs` step latency and `0 B` additional GPU VRAM** (`175 / 175` automated verification tests passing). See `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` for the full verification brief.

---

## Repository Directory Map

- `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — `v0.1.3.0-alpha.0` hardening summary, `175/175` test verification certificate, and pre-registered evaluation protocol.
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` — Complete 118-episode forensic audit, statistical tables, `35/35` resolved ledger, `83/83` non-resolved root-cause appendix, and Hermetic `Slice 3` `A/B` analysis.
- `reports/sapp_v0_1_2_9_118ep_connectome_provenance.csv` — 118-row episode telemetry, `CRC32` chain, `STDP` plasticity counts, and official `F2P`/`P2P` verdicts.
- `reports/sapp_v0_1_2_9_slice3_hermetic_ab_paired_20ep.csv` — 20-row paired `Arm A` vs. `Arm B` test-time learning ledger.
- `predictions/gauntlet_118/` — Official SWE-bench unified diffs per slice + merged `118`-row JSONL.
- `predictions/slice3_hermetic_ab/` — Paired `Arm A` (Cold) and `Arm B` (Seeded) unified diffs (`20` rows each).
- `grading_reports/` — Official per-instance `F2P` / `P2P` grading reports (`JSON`).
- `manifests/connectome_checkpoint_manifest.json` — `SHA-256` and byte-size progression of withheld `.sappneuro` connectome checkpoints.
- `logs/` — Summary execution timeline logs for the 118-instance gauntlet and Hermetic `Slice 3` `A/B` evaluation.
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 audit & cryptographic checksum verifier.
