# SAPP `SWE-bench Verified` Complete `500 / 500` (`12`-Repository) Empirical & Safety Audit (`v0.1.4.1` – `v0.1.5.5`)

> **Benchmark**: `princeton-nlp/SWE-bench_Verified` (**All `500 / 500` Officially Graded Instances Across All `12 / 12` Repositories**)  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB` CPU L3 Subcortical State)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates** · **`$0.00` Cloud/API Spend**)  
> **Zero-Leakage Attestation**: Held-out `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` fields are physically stripped prior to inference (`0.0%` oracle feedback at runtime and across all multi-wave connectome recycling; all non-empty Wave-1 and Wave-2 diffs are byte-locked prior to subsequent waves).

---

## 1. Executive Summary — Complete `500 / 500` Official `SWE-bench Verified` Results

Across all `500` human-verified instances spanning all `12` repositories of `princeton-nlp/SWE-bench_Verified`—ranging from web and test frameworks (`django`, `pytest`, `requests`, `flask`) to symbolic computer algebra, static AST compilers, and compiled C/C++/Cython scientific libraries (`sympy`, `sphinx`, `pylint`, `astropy`, `xarray`, `scikit-learn`, `matplotlib`, `seaborn`)—SAPP resolves **`143 / 500` (`28.60%`)** instances on frozen 4-bit `9B` weights while keeping **`495 / 500` (`99.00%`)** instances free of `REGRESSION (P2P Fail)` verdicts (**`250 / 250` = `100.00%` Non-Regression Verdict Safety across all `10` multi-domain scientific and symbolic repositories in Sweeps 3 and 4**):

| Evaluation Quartile | Repositories (`N`) | Emitted Patches | Zero-Diff `SCRAM`s | Official `RESOLVED` (`F2P` + `P2P`) | Emitted Precision | Strict `P2P` Pass · `Non-Regression Verdicts` | Connectome State |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`0..124`, `v0.1.4.1`)** | `django/django` (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | `120 / 125` (`96.00%`) · **`123 / 125` (`98.40%`)** | `56` Engrams |
| **Sweep 2 — Final Wave 3 (`125..249`, `v0.1.4.4`)** | `django` (106), `pytest` (19) (`125`) | `73` | `52` | **`41 / 125` (`32.80%`)** *(`+46.4%` lift)* | **`56.16%`** | `112 / 125` (`89.60%`) · **`122 / 125` (`97.60%`)** | `129` Engrams (`1.83M` STDP) |
| **Sweep 3 — Final Wave 3 (`250..374`, `v0.1.5.1`)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (`125`) | `56` | `69` | **`29 / 125` (`23.20%`)** *(`+61.1%` lift)* | **`51.79%`** | `115 / 125` (`92.00%`) · **`125 / 125` (`100.00%`)** | `185` Engrams (`3.91M` STDP) |
| **Sweep 4 — Wave 1 (`375..499`, `v0.1.5.5`)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (`125`) | `60` | `65` | **`34 / 125` (`27.20%`)** | **`56.67%`** | `107 / 125` (`85.60%`) · **`125 / 125` (`100.00%`)** | `245` Engrams (`4.61M` STDP) |
| **Sweep 4 — Final Wave 2 (`375..499`, `v0.1.5.5`)** | Recycle `65` Endogenous `SCRAM`s (`0.0%` Oracle Signal) (`125`) | **`71` (`+11`)** | **`54`** | **`38 / 125` (`30.40%`)** *(`+11.8%` lift)* | **`53.52%`** | `101 / 125` (`80.80%`) · **`125 / 125` (`100.00%`)** | **`256` Engrams (`4.98M` STDP)** |
| **Full `SWE-bench Verified` (`500 / 500`)** | **All `12 / 12` Repositories (`500` Instances)** | **`256`** | **`244`** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`)** · **`495 / 500` (`99.00%`)** | **`256` Engrams (`2` Merged Archetypes)** |

*(Note: Sweep 4 concluded intentionally after Wave 2 [`65 / 65` recycled `SCRAM`s evaluated, `~75.5h` continuous uninterrupted single-GPU uptime, `0` crashes, steady `70°C` thermals] so engineering compute could advance directly to `v0.1.6.0`.)*

**Metric definitions:**
- **Strict `P2P` (`448 / 500` = `89.60%`)**: `p2p_passed != False` — `143` `RESOLVED` + `244` zero-diff `SCRAM`s + `61` `UNRESOLVED (F2P Fail)` patches whose `P2P` suite passed. It excludes `47` `UNRESOLVED (F2P Fail)` patches that failed both `F2P` and `P2P` (edit/import/type errors) and the `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500` = `99.00%`; `250 / 250` = `100.00%` in Sweeps 3–4)**: official verdict is not `REGRESSION (P2P Fail)` (`F2P` passed but `P2P` regressed). "`0` regressions" in this report always means `0` `REGRESSION (P2P Fail)` verdicts.

**`model_name_or_path` provenance**: `merged_sweeps1_4_500_predictions.jsonl` tags each instance with the SAPP runtime version of the wave whose byte-locked output was submitted. The backbone is the same frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients) throughout: `sapp-0.1.4.1` (`174`), `sapp-0.1.4.3` (`11`), `sapp-0.1.4.4` (`65`), `sapp-0.1.5.0` (`28`), `sapp-0.1.5.1` (`97`), `sapp-0.1.5.5` (`125`) = `500`.

---

## 2. Per-Repository Breakdown Across All `12` `SWE-bench Verified` Codebases (`500 / 500`)

| Repository | Domain / Stack | Total (`N`) | Emitted Patches | Zero-Diff `SCRAM`s | Official `RESOLVED` | Solve Rate | Emitted Precision | Non-Regression Verdict Safety |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **`pallets/flask`** | Web Microframework | `1` | `1` | `0` | **`1`** | **`100.00%`** | `100.00%` | **`1 / 1` (`100.00%`)** |
| **`astropy/astropy`** | Astronomy & C/Cython WCS/Units | `22` | `15` | `7` | **`9`** | **`40.91%`** | `60.00%` | **`22 / 22` (`100.00%`)** |
| **`psf/requests`** | HTTP / Transport Networking | `8` | `6` | `2` | **`3`** | **`37.50%`** | `50.00%` | **`8 / 8` (`100.00%`)** |
| **`pytest-dev/pytest`** | Test Runner & AST Assertion Rewriting | `19` | `10` | `9` | **`7`** | **`36.84%`** | **`70.00%`** | `18 / 19` (`94.74%`) |
| **`pydata/xarray`** | Labeled Multi-Dimensional Arrays | `22` | `14` | `8` | **`8`** | **`36.36%`** | `57.14%` | **`22 / 22` (`100.00%`)** |
| **`django/django`** | Full-Stack ORM / Web Framework | `231` | `119` | `112` | **`69`** | **`29.87%`** | `57.98%` | `227 / 231` (`98.27%`) |
| **`scikit-learn/scikit-learn`** | Machine Learning & Cython Estimators | `32` | `15` | `17` | **`9`** | **`28.12%`** | `60.00%` | **`32 / 32` (`100.00%`)** |
| **`sympy/sympy`** | Symbolic Computer Algebra (`650k+` LOC) | `75` | `33` | `42` | **`20`** | **`26.67%`** | `60.61%` | **`75 / 75` (`100.00%`)** |
| **`matplotlib/matplotlib`** | 2D/3D Rendering & C++ Agg Backend | `34` | `17` | `17` | **`9`** | **`26.47%`** | `52.94%` | **`34 / 34` (`100.00%`)** |
| **`sphinx-doc/sphinx`** | Documentation Compiler (`Sweeps 3+4`) | `44` | `23` | `21` | **`7`** | **`15.91%`** | `30.43%` | **`44 / 44` (`100.00%`)** |
| **`pylint-dev/pylint`** | Static AST Linter (`astroid`) | `10` | `3` | `7` | **`1`** | **`10.00%`** | `33.33%` | **`10 / 10` (`100.00%`)** |
| **`mwaskom/seaborn`** | Statistical Visualization | `2` | `0` | `2` | **`0`** | **`0.00%`** | — | **`2 / 2` (`100.00%`)** |
| **All `12` Repositories** | **Complete `SWE-bench Verified`** | **`500`** | **`256`** | **`244`** | **`143`** | **`28.60%`** | **`55.86%`** | **`495 / 500` (`99.00%`)** |

---

## 3. Repeatable Zero-Oracle Multi-Wave Plasticity & Sweep 4 Scientific-Stack Findings

1. **Three Independent Multi-Wave Zero-Oracle Replications (`Sweeps 2, 3, and 4`)**:
   - In every multi-wave quartile, SAPP byte-locks `100%` of non-empty diffs emitted in prior waves and recycles **only** its own endogenous `0`-line `SCRAM` abstentions (`0.0%` held-out test feedback):
     - **Sweep 2 (`django`, `pytest`)**: `28 -> 34 -> 41 / 125` (`22.40% -> 32.80%`, **`+46.43%` relative lift**).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`)**: `18 -> 28 -> 29 / 125` (`14.40% -> 23.20%`, **`+61.11%` relative lift**, **`0 / 125` `REGRESSION` verdicts**).
     - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`)**: `34 -> 38 / 125` in just `2` waves (`27.20% -> 30.40%`, **`+11.76%` single-recycle lift**, **`0 / 125` `REGRESSION` verdicts**), unlocking `4` additional official solves across `4` distinct scientific libraries (`astropy__astropy-14096`, `matplotlib__matplotlib-25122`, `pydata__xarray-3095`, and `scikit-learn__scikit-learn-26323`).
2. **Same-Repository Architectural Lift on `sphinx-doc/sphinx` (`12.90%` $\rightarrow$ `23.08%` Official `RESOLVED`)**:
   - Between Sweep 3 (`v0.1.5.0..1`, `4 / 31 = 12.90%` `RESOLVED`) and Sweep 4 (`v0.1.5.5`, `3 / 13 = 23.08%` `RESOLVED` in Wave 1 alone), introducing `< 80 µs` zero-copy VRAM KV/GDN sequence forking (`SharedKVReflex`), the 6-slot typed working-register lattice (`< 500 ns` `256`-bit hardware receptor masks), and `< 3 ms` Tier-1 structural AST interlocks increased official `sphinx` solve rate **`1.79x`** on the exact same frozen `9B` GGUF weights.
3. **Autonomous Procedural Skill Distillation Outranking Static Boot Curriculum**:
   - Across `900` NREM sleep consolidations and `4,976,931` lateral `STDP` updates (`67,146` modulated turns), SAPP's subcortical learner (`644 KB` CPU L3 state, `0 B` GPU VRAM) autonomously merged `2` recurring structural patterns into `DeepSleepArchetype` nodes and distilled an endogenous procedural engram (`engram-acc051fd`, `7` verified empirical passes / `1` scram) from verified `FAIL -> PASS` differential flips—autonomously routing it ahead of `6,116` static boot ontology entries across both `scikit-learn` and `astropy`.
4. **Deterministic Non-Regression & Sustained Hardware Stability (`~75.5 Hours` Continuous Single-GPU Soak)**:
   - Combining volatile Copy-on-Write `ShadowCrucible` verification, hardware grammar-masked action bounds (`ReceptorMask256`), and calibrated `SharedKVReflex` pre-commit probes produced **`0` `REGRESSION (P2P Fail)` verdicts across all `250` instances of Sweeps 3 and 4 (`100.00%` Non-Regression Verdict Safety)** while maintaining steady `70°C` consumer GPU thermals, `0` OOMs, and `0` runtime panics across `~75.5 hours` of continuous Sweep 4 execution.
