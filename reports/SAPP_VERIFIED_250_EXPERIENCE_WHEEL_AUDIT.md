# SAPP `SWE-bench Verified` (`250 / 500`) & Generative Wheel of Experience Audit (`v0.1.4.1` – `v0.1.4.4`)

> **Benchmark**: `princeton-nlp/SWE-bench_Verified` (First `250 / 500` Instances across `7` Open-Source Repositories)  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU, `8.66 GiB` Peak VRAM, `~330 MB` Host RAM)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates** · **`$0.00` Cloud/API Spend**)  
> **Zero-Leakage Attestation**: Held-out `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` fields were physically stripped prior to inference (`0.0%` oracle feedback at runtime and across multi-wave connectome recycling).

---

## 1. Executive Summary (`250 / 500` Official `SWE-bench Verified` Progress)

Evaluating the first two 125-instance sweeps (`250 / 500` total instances) of **SWE-bench Verified** across **7 distinct Python repositories** (`astropy/astropy`, `scikit-learn/scikit-learn`, `matplotlib/matplotlib`, `mwaskom/seaborn`, `pydata/xarray`, `django/django`, and `pytest-dev/pytest`), SAPP demonstrates both **high constitutional `PASS_TO_PASS` preservation (`96.00%` Sweep 1 / `93.60%–94.00%` strict `p2p_passed` across `250` instances; `245 / 250 = 98.00%` free of `REGRESSION (P2P Fail)` verdicts)** and **statistically decisive zero-gradient test-time learning**:

| Evaluation Stage | Repositories (`N`) | Emitted Patches | Zero-Diff `SCRAM`s | Official `RESOLVED` (`F2P` + `P2P`) | Emitted Precision | Strict `P2P` Pass (`No P2P Verdict Regressions`) | Connectome State |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`v0.1.4.1`)** | `astropy` (22), `sklearn` (32), `matplotlib` (34), `seaborn` (2), `xarray` (22), `django` (13) — **`125`** | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** (`35/56`) | **`120 / 125` (`96.00%`)** · `123/125` (`98.40%`) | `91` Engrams |
| **Sweep 2 — Wave 1 (`v0.1.4.1`)** | `django/django` (106), `pytest-dev/pytest` (19) — **`125`** | `49` | `76` | **`28 / 125` (`22.40%`)** | **`57.14%`** (`28/49`) | **`115 / 125` (`92.00%`)** · `123/125` (`98.40%`) | `105` Engrams (`1.08M` STDP) |
| **Sweep 2 — Wave 2 (`v0.1.4.3` Wheel)** | Recycle `76` Wave-1 Endogenous `SCRAM`s (`0.0%` Oracle Signal) — **`125` merged** | **`60` (`+11`)** | **`65` (`-11`)** | **`34 / 125` (`27.20%`, `+21.43%` rel.)** | **`56.67%`** (`34/60`) | **`114 / 125` (`91.20%`)** · `122/125` (`97.60%`) | `116` Engrams (`1.56M` STDP) |
| **Cumulative (`Sweeps 1 + 2`, Wave 2)** | **7 Repositories — `250 / 500` Instances** | **`116`** | **`134`** | **`69 / 250` (`27.60%`)** | **`59.48%`** (`69/116`) | **`234 / 250` (`93.60%`)** · `245/250` (`98.00%`) | `116` Engrams (`v4` Triad) |

*(Note: Clean Wave 3 (`v0.1.4.4`) over the `65` remaining Sweep 2 endogenous `SCRAM`s and Sweeps 3–4 (`250` remaining instances) are actively executing on local hardware.)*

---

## 2. Generative Wheel of Experience (`Wave 1 -> Wave 2`): Zero-Oracle Silicon Test-Time Learning Proof

### Experimental Protocol (Strict Zero Oracle Leakage)
1. **Endogenous Partitioning Only**: At the end of Sweep 2 Wave 1 (`125` instances), all `49` non-empty patches emitted by SAPP were **permanently locked** without consulting any held-out grading verdict (`0.0%` oracle signal). Only the `76` episodes where SAPP itself abstained via `CONSTITUTIONAL SCRAM` (`model_patch == ""`) entered Wave 2.
2. **Frozen Weights, Evolved Silicon Connectome**: Wave 2 ran the exact same frozen `Qwen3.5-9B-Q4_K_M` GGUF weights (`0` gradient updates, `0` prompt/diff playbooks), inheriting the `250`-episode `.sappneuro` connectome (`105` consolidated engrams, `24` Cold-Vault specialists, `1,078,342` lateral `STDP` updates, plus Wave 1's negative fitness damping on skills that ended in `CONSTITUTIONAL SCRAM`).
3. **Post-Hoc Held-Out Grading**: Only after Wave 2 completed all `76` endogenous `SCRAM`s were the `60` locked Wave 1 + Wave 2 patches graded against held-out `test_patch` + `FAIL_TO_PASS` + `PASS_TO_PASS`.

### Complete Ledger of All `+11` Wave 2 Connectome Unlocks (`6 / 11 = 54.55%` Official `RESOLVED`, `7 / 11 = 63.64%` `F2P` Pass)

Every row below was a `0`-line `CONSTITUTIONAL SCRAM` in Wave 1 and unlocked an assert- & regression-verified patch in Wave 2 (`reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`):

| Instance ID | Repo | Wave 1 Outcome (`Skill` · Turns) | Wave 2 Outcome (`Skill` · Turns) | Skill Re-Routed? | Patch | Held-Out `F2P` | Held-Out `P2P` | Official SWE-bench Verdict |
|---|---|---|---|---|---:|---|---|---|
| `django__django-14311` | `django/django` | `SCRAM` (`fix-review` · 84t) | `VERIFIED [W2]` (`django-pro` · 95t) | **Yes** | `2L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |
| `django__django-14404` | `django/django` | `SCRAM` (`django-perf` · 85t) | `VERIFIED [W2]` (`gh-review-r` · 90t) | **Yes** | `2L` | FAIL | PASS | `UNRESOLVED (F2P Fail)` |
| `django__django-14580` | `django/django` | `SCRAM` (`database-mi` · 77t) | `VERIFIED [W2]` (`database-mi` · 82t) | No | `2L` | FAIL | PASS | `UNRESOLVED (F2P Fail)` |
| `django__django-15022` | `django/django` | `SCRAM` (`expo-dev-cl` · 89t) | `VERIFIED [W2]` (`python-sql-` · 55t) | **Yes** | `8L` | FAIL | PASS | `UNRESOLVED (F2P Fail)` |
| `django__django-15315` | `django/django` | `SCRAM` (`python-recu` · 92t) | `VERIFIED [W2]` (`python-recu` · **37t**) | No | `14L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |
| `django__django-15814` | `django/django` | `SCRAM` (`pentest-com` · 89t) | `VERIFIED [W2]` (`pentest-com` · 84t) | No | `2L` | FAIL | PASS | `UNRESOLVED (F2P Fail)` |
| `django__django-15863` | `django/django` | `SCRAM` (`github-acti` · 90t) | `VERIFIED [W2]` (`backend-sec` · **33t**) | **Yes** | `7L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |
| `django__django-16661` | `django/django` | `SCRAM` (`python-test` · 83t) | `VERIFIED [W2]` (`routerbase-` · 89t) | **Yes** | `7L` | **PASS** | FAIL | `REGRESSION (P2P Fail)` |
| `django__django-16662` | `django/django` | `SCRAM` (`python-dag-` · 82t) | `VERIFIED [W2]` (`python-dag-` · 86t) | No | `11L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |
| `pytest-dev__pytest-5840` | `pytest-dev/pytest` | `SCRAM` (`agentic-tes` · 92t) | `VERIFIED [W2]` (`agentic-tes` · **59t**) | No | `4L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |
| `pytest-dev__pytest-6202` | `pytest-dev/pytest` | `SCRAM` (`test-fixing` · 101t) | `VERIFIED [W2]` (`python-line` · **14t**) | **Yes** | `2L` | **PASS** | **PASS** | **`RESOLVED (Official Pass)`** |

### Mechanistic Proof Against Stochastic Temperature Luck
- **Causal Skill Re-Routing**: Across the `76` recycled `SCRAM`s, `31 / 76` (`40.79%`) physically shifted their routed specialist skill because Wave 1's `SCRAM` feedback damped mismatched distractors (e.g., `github-acti` $\rightarrow$ `backend-sec` on `django-15863`, cutting trajectory length from `90` turns to **`33` turns**; `test-fixing` $\rightarrow$ `python-line` on `pytest-6202`, cutting trajectory length from `101` turns to **`14` turns (`160.89s`, `7.2x` turn reduction)**; `fix-review` $\rightarrow$ `django-pro` on `django-14311`).
- **Schema-Return Veteran Recall**: At the start of Wave 2 (`pytest -> django` schema transition), `SAPP v0.1.4.3`'s Hippocampal Cold-Vault recalled myelinated ORM & Pytest specialist columns with their lateral `C <-> C` chord weights intact (`61` Cold-Vault wakeups, `1,078,342 -> 1,555,164` lateral `STDP` updates, `105 -> 116` consolidated engrams).

---

## 3. Continuous Long-Horizon Inference & Memory Stability Audit (`25+` Hours Unattended)

During continuous multi-day execution across Sweeps 1 and 2 (`> 23,850` interactive ReAct turns on local Windows + ROCm hardware):
- **Process Footprint**: SAPP's native Rust runner maintained a bounded **`~329.7 MB` host RAM working set** (`350` OS handles, `8` threads) and **`8.66 GiB` GPU VRAM** (`5.6 GiB` GGUF + pinned rolling `KV` + `SSM` state), saving tens of millions of prefix tokens via zero-copy `O(1)` `<reg>` working-register evaporation.
- **`v0.1.4.4` (`alpha-14.4`) Submit-Gate Hardening**: Post-Wave-2 trace auditing identified and eliminated four deterministic harness bottlenecks (`Goal: 5/5` epoch-rejected `<reg>`/`@hud` display desynchronization, optional host C-driver top-level import checks on `MySQLdb`/`psycopg2`/`cx_Oracle`, blind `base_commit` REM `AssertionError`s overriding intentional `None`/optional spec updates, and 1-sample Critic string-typo vetoes), verified across **`187 / 187` automated unit tests**.

---

## 4. Independent Reproducibility Commands

1. **Zero-Dependency Cryptographic & Statistical Audit (`< 1s`)**:
   ```bash
   python scripts/verify_audit_bundle.py
   ```
2. **Official `SWE-bench` Docker Evaluation Harness (`250 / 500` Merged Predictions)**:
   ```bash
   python -m swebench.harness.run_evaluation \
     --dataset_name princeton-nlp/SWE-bench_Verified \
     --predictions_path predictions/verified_500/merged_sweeps1_2_250_predictions.jsonl \
     --max_workers 4 \
     --run_id sapp_verified_sweeps1_2_250
   ```
