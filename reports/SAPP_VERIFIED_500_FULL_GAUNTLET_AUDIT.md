# SAPP `SWE-bench Verified` Complete `500 / 500` (`12`-Repository) Empirical, Methodological & Safety Audit (`v0.1.4.1` – `v0.1.5.5`)

> **Prototype Stage**: `Alpha` Systems-Engineering Research Prototype (`v0.1.4.1` – `v0.1.5.5`; active runtime hardening + subcortical plasticity evaluation)  
> **Benchmark Dataset**: `princeton-nlp/SWE-bench_Verified` (All `500 / 500` Instances Across All `12 / 12` Repositories; Evaluated via Local Windows / Python 3.12 Post-Hoc Harness Against Upstream Held-Out `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` Specs; Raw Diffs Published Verbatim for Independent Upstream Linux Docker Re-Grading)  
> **Hardware Envelope**: `1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB` CPU L3 Subcortical State)  
> **Frozen Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · **`0` Gradient Updates** · **`$0.00` Cloud/API Spend**)  
> **Zero-Leakage Attestation**: Held-out `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` fields are physically stripped prior to inference (`0.0%` oracle feedback at runtime and across all multi-wave connectome recycling; all non-empty Wave-1 and Wave-2 diffs are byte-locked prior to subsequent waves).

---

## 0. Architectural Inflection Point, Provenance Scope & Methodology

### 0.1 Why `SWE-bench Verified` — The 3-Stage Engineering Bridge (Software $\rightarrow$ Simulation $\rightarrow$ Physical Control)
**SAPP (`v0.1.4.1` – `v0.1.5.5`, alongside `v0.1.2.9` `SWE-bench Lite`) is a solo-engineered native Rust deterministic control and non-gradient test-time plasticity runtime built and validated on self-supplied consumer hardware (`1x AMD Radeon RX 9060 XT` `16 GiB`, `$0.00` cloud spend).** Across `618+` closed-loop benchmark episodes (`500` `SWE-bench Verified` + `118` `SWE-bench Lite` + `20 + 20` single-binary Hermetic `Slice 3` `A/B`), SAPP demonstrates volatile Copy-on-Write pre-commit verification (`ShadowCrucible`), `< 80 µs` zero-copy VRAM KV/GDN state probes (`SharedKVReflex`), `< 500 ns` `256`-bit grammar-masked action bounding (`ReceptorMask256`), and `644 KB` CPU-L3 subcortical plasticity on frozen 4-bit `9B` weights (`0` gradients). Rather than competing as a cloud SaaS coding assistant against frontier LLMs, SAPP's software-level runtime foundation is built and its concrete failure ceilings are characterized here—positioning the project at a clear inflection point for unified single-binary Docker-verified benchmarking and simulated closed-loop autonomous control environments without implying untested physical-lab capabilities.

SAPP's long-term engineering target is **sovereign, bounded local OS execution and closed-loop autonomous system control**, where cloud round-trips, unverified state mutations, silent regressions, and multi-day memory or thermal drift are unacceptable. **`SWE-bench Verified` is not presented as a robotics benchmark**; `100k–650k+` LOC open-source repositories with held-out unit-test invariants (`FAIL_TO_PASS` + `PASS_TO_PASS`) are used as a controlled, repeatable, zero-hardware-cost environment for **foundational runtime hardening** across a three-stage progression:

1. **Current Stage Established Here (`Alpha` Software Foundation, `v0.1.2.9` – `v0.1.5.5`)**:
   - **Pre-Commit Execution Verification & Bounded Failure Recovery (`ShadowCrucible` & Grammar-Masked Bounds)**: Pre-commit AST/execution gates and `< 500 ns` `256`-bit hardware action masks prevent imperfect policy proposals from causing silent `PASS_TO_PASS` regressions, defaulting unverified edits to `0`-line `CONSTITUTIONAL SCRAM` abstentions (`495 / 500` = `99.00%` Non-Regression Verdict Safety; `250 / 250` = `100.00%` in Sweeps 3–4).
   - **Persistent `644 KB` CPU-L3 Subcortical State & Cross-Task Adaptation Without Weight Updates**: Testing `.sappneuro` engram consolidation and endogenous `0`-line `SCRAM` recycling (`0` weight gradients, `0.0%` oracle signal) deliberately on a **quantized 4-bit `9B` model (`5.6 GiB` GGUF)** so control-loop and memory-routing bottlenecks are exposed rather than masked behind `$500`-per-run frontier cloud weights.
   - **Multi-Day Offline Operational Stability**: Sustaining `~75.5h+` continuous single-GPU execution (`0` panics, `0` OOMs, steady `~70°C` thermals, bounded `~330 MB` host RAM) across tens of thousands of closed-loop tool and compiler turns.
2. **Immediate Next Milestone (What Current Grant / Pre-Seed Backing Unlocks)**:
   - **(a) Unified Single-Binary Baseline & Upstream Linux Docker Parity (`v0.1.6.0`)**: Executing the single-binary, `0`-engram `500 / 500` `v0.1.6.0` control baseline paired with an independently reproducible upstream Linux Docker evaluation log.
   - **(b) Transfer into Simulated Closed-Loop Autonomous Environments (`Alpha 16.5`)**: Transferring the hardened runtime into simulated closed-loop autonomous environments, measuring closed-loop task performance, online adaptation under environmental perturbations, constraint-violation rates, and bounded recovery against controlled baselines.
3. **Subsequent Milestone (`Beta` Physical Hardware-in-the-Loop)**:
   - Physical robotics infrastructure and hardware-in-the-loop laboratory validation are subsequent milestones following simulation validation—explicitly *not* claims about the current state of the project (`0` physical hardware-in-the-loop experiments conducted to date).

### 0.2 Verification & Provenance Scope (Internal Consistency vs. Independent Provenance)
> - **Tier 1 — Internal Bundle Integrity & Accounting Consistency Check (`python scripts/verify_audit_bundle.py`, `< 1s`)**: Verifies `SHA-256` file-manifest tamper-evidence (`SHA256SUMS.txt`) and reconciles all supplied predictions, CSV episode/unlock ledgers, multi-wave patch-locking invariants, and local post-hoc `grading_reports/`. *Self-published checksums (`SHA256SUMS.txt` and `manifests/connectome_checkpoint_manifest.json`) and internal cross-checks verify internal accounting consistency across supplied files; they do **not** by themselves constitute independent third-party generation provenance.*
> - **Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker `swebench.harness.run_evaluation`)**: Because all `500` (`Verified`) and `118` (`Lite`) unified `git diff` patches are published verbatim in `predictions/`, any external evaluator can independently score the patches in upstream Linux Docker containers without relying on our supplied `grading_reports/`.
> - **Tier 3 — Live Generation Provenance (Technical Due-Diligence Execution)**: Because proprietary Rust runtime source and `.sappneuro` binaries are withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), authenticated *generation* provenance is provided during live technical due diligence (unscripted air-gapped or screen-shared execution on evaluator-selected blind instances/prompts), and executing/publishing an independently reproducible Linux Docker evaluation log is prioritized as part of the next validation pass.

### 0.3 Methodological Disclosures: Grading Harness & Cross-Sweep Confounding
1. **Local Windows / Python 3.12 Post-Hoc Harness vs. Upstream Linux Docker Harness**:
   - All per-instance verdicts in `grading_reports/verified_500/*.json` were evaluated against the upstream `princeton-nlp/SWE-bench_Verified` held-out `test_patch`, `FAIL_TO_PASS` (`F2P`), and `PASS_TO_PASS` (`P2P`) specifications via **SAPP's local Windows / Python 3.12 post-hoc grading harness**, **not** Princeton's upstream Linux Docker container runner.
   - To run legacy `2017–2021` Python and compiled C/Cython codebases natively on Windows / Python 3.12, the local evaluator applies Python 3.12 compatibility shims and, whenever a `P2P` test fails on a patched worktree, checks unpatched `base_commit + test_patch` so pre-existing Windows / Python 3.12 host failures are not misclassified as agent-induced regressions. (The JSON/CSV string `"RESOLVED (Official Pass)"` is the schema label emitted by this local evaluator against the upstream held-out test specification.)
   - **Independent Docker Re-Scoring**: All `500` unified `git diff` predictions are published verbatim in `predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl` so external reviewers can run upstream Linux Docker `swebench.harness.run_evaluation` directly; minor host-OS / Python-version variance of a few instances is expected between a single Windows Python 3.12 host and historical Linux conda containers.
2. **Iterative Engine Hardening (`Sweeps 1 -> 4`, `v0.1.4.1 -> v0.1.5.5`) vs. Isolated Single-Binary Plasticity**:
   - While the `Qwen3.5-9B-Q4_K_M` GGUF weights remained 100% frozen (`0` gradient updates) throughout, **the SAPP Rust runtime was actively debugged and upgraded between sweeps** (`v0.1.4.1 -> v0.1.4.3..4 -> v0.1.5.0..1 -> v0.1.5.5`, adding submit-gate synchronization fixes, Tier-1 AST deletion/shrinkage guards, `< 80 µs` VRAM KV/GDN sequence forking, 6-slot working-register masks, and Python 3.12 host shims). Cross-sweep differences therefore combine **deterministic runtime engineering + accumulated `.sappneuro` state**, not connectome plasticity in isolation.
   - **Pure Single-Binary Plasticity Controls**: Single-binary plasticity without runtime code changes is isolated specifically in: (a) the Hermetic `Slice 3` `A/B` experiment on `SWE-bench Lite` (`3 / 20 -> 6 / 20` on the identical frozen `v0.1.2.9` binary + frozen `9B` weights; see `README.md` Part II.A), and (b) fixed-binary within-sweep multi-wave `SCRAM` recycling in Sweep 3 Waves `2 -> 3` (`v0.1.5.1`) and Sweep 4 Waves `1 -> 2` (`v0.1.5.5`, `34 -> 38 / 125`), where binary, weights, and `0.0%` oracle lock remain fixed and prior-wave diffs are byte-locked. (In Sweep 2, minor harness point-releases `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4` occurred between waves.)
   - **Planned Unified Baseline (`v0.1.6.0`)**: A clean single-binary, `0`-engram `500 / 500` baseline on `v0.1.6.0` is scheduled next to measure the unified architecture across all `500` instances without cross-version drift.

---

## 1. Executive Summary — Complete `500 / 500` `SWE-bench Verified` Results (Local Py3.12 Post-Hoc Harness)

Across all `500` human-verified instances spanning all `12` repositories of `princeton-nlp/SWE-bench_Verified`—ranging from web and test frameworks (`django`, `pytest`, `requests`, `flask`) to symbolic computer algebra, static AST linters, and compiled C/C++/Cython scientific libraries (`sympy`, `sphinx`, `pylint`, `astropy`, `xarray`, `scikit-learn`, `matplotlib`, `seaborn`)—SAPP resolves **`143 / 500` (`28.60%`)** instances on frozen 4-bit `9B` weights (`357 / 500` = `71.40%` unsolved) while keeping **`495 / 500` (`99.00%`)** instances free of `REGRESSION (P2P Fail)` verdicts (`448 / 500` = `89.60%` Strict `P2P`; **`250 / 250` = `100.00%` Non-Regression Verdict Safety across all `10` symbolic and scientific repositories in Sweeps 3 and 4**):

| Evaluation Quartile | Repositories (`N`) | Emitted Patches | Zero-Diff `SCRAM`s | Held-Out `RESOLVED` (`F2P` + `P2P`) | Emitted Precision | Strict `P2P` Pass · `Non-Regression Verdicts` | Connectome State |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`0..124`, `v0.1.4.1`)** | `django/django` (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | `120 / 125` (`96.00%`) · **`123 / 125` (`98.40%`)** | `56` Engrams |
| **Sweep 2 — Final Wave 3 (`125..249`, `v0.1.4.4`)** | `django` (106), `pytest` (19) (`125`) | `73` | `52` | **`41 / 125` (`32.80%`)** *(`+46.4%` lift)* | **`56.16%`** | `112 / 125` (`89.60%`) · **`122 / 125` (`97.60%`)** | `129` Engrams (`1.83M` STDP) |
| **Sweep 3 — Final Wave 3 (`250..374`, `v0.1.5.1`)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (`125`) | `56` | `69` | **`29 / 125` (`23.20%`)** *(`+61.1%` lift)* | **`51.79%`** | `115 / 125` (`92.00%`) · **`125 / 125` (`100.00%`)** | `185` Engrams (`3.91M` STDP) |
| **Sweep 4 — Wave 1 (`375..499`, `v0.1.5.5`)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (`125`) | `60` | `65` | **`34 / 125` (`27.20%`)** | **`56.67%`** | `107 / 125` (`85.60%`) · **`125 / 125` (`100.00%`)** | `245` Engrams (`4.61M` STDP) |
| **Sweep 4 — Final Wave 2 (`375..499`, `v0.1.5.5`)** | Recycle `65` Endogenous `SCRAM`s (`0.0%` Oracle Signal) (`125`) | **`71` (`+11`)** | **`54`** | **`38 / 125` (`30.40%`)** *(`+11.8%` lift)* | **`53.52%`** | `101 / 125` (`80.80%`) · **`125 / 125` (`100.00%`)** | **`256` Engrams (`4.98M` STDP)** |
| **Full `SWE-bench Verified` (`500 / 500`)** | **All `12 / 12` Repositories (`500` Instances)** | **`256`** | **`244`** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`)** · **`495 / 500` (`99.00%`)** | **`256` Engrams (`2` Merged Archetypes)** |

*(Note: Sweep 4 concluded intentionally after Wave 2 [`65 / 65` recycled `SCRAM`s evaluated, `~75.5h` continuous single-GPU uptime, `0` crashes, steady `70°C` thermals] rather than executing Wave 3 so engineering compute could advance directly to `v0.1.6.0`.)*

**Metric definitions:**
- **Strict `P2P` (`448 / 500` = `89.60%`)**: `p2p_passed != False` — `143` `RESOLVED` + `244` zero-diff `SCRAM`s + `61` `UNRESOLVED (F2P Fail)` patches whose `P2P` suite passed. It excludes `47` `UNRESOLVED (F2P Fail)` patches that failed both `F2P` and `P2P` (edit/import/type errors) and the `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500` = `99.00%`; `250 / 250` = `100.00%` in Sweeps 3–4)**: held-out verdict is not `REGRESSION (P2P Fail)` (`F2P` passed but `P2P` regressed). "`0` regressions" or "`0` regression verdicts" in this report always refers specifically to `0` `REGRESSION (P2P Fail)` verdicts.

**`model_name_or_path` runtime-version attribution**: `merged_sweeps1_4_500_predictions.jsonl` tags each instance with the SAPP runtime version of the wave whose byte-locked output was submitted. The backbone is the same frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients) throughout: `sapp-0.1.4.1` (`174`), `sapp-0.1.4.3` (`11`), `sapp-0.1.4.4` (`65`), `sapp-0.1.5.0` (`28`), `sapp-0.1.5.1` (`97`), `sapp-0.1.5.5` (`125`) = `500`.

---

## 2. Per-Repository Breakdown Across All `12` `SWE-bench Verified` Codebases (`500 / 500`)

| Repository | Domain / Stack | Total (`N`) | Emitted Patches | Zero-Diff `SCRAM`s | Held-Out `RESOLVED` | Solve Rate | Emitted Precision | Non-Regression Verdict Safety |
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

## 3. Multi-Wave Endogenous Recycling & `v0.1.5.5` Systems Findings

1. **Multi-Wave Zero-Oracle `SCRAM` Recycling Across `Sweeps 2, 3, and 4`**:
   - In every multi-wave quartile, SAPP byte-locks `100%` of non-empty diffs emitted in prior waves and recycles **only** its own endogenous `0`-line `SCRAM` abstentions (`0.0%` held-out test feedback):
     - **Sweep 2 (`django`, `pytest`; `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4`)**: `28 -> 34 -> 41 / 125` (`22.40% -> 32.80%`, `+46.43%` relative lift; includes Wave 2/3 submit-gate point-fixes).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`; `v0.1.5.0` W1 -> `v0.1.5.1` W2–W3)**: `18 -> 28 -> 29 / 125` (`14.40% -> 23.20%`, `+61.11%` relative lift, `0 / 125` `REGRESSION` verdicts; binary held fixed between W2 and W3).
     - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`; Fixed `v0.1.5.5` Binary Across W1 & W2)**: `34 -> 38 / 125` across `2` waves (`27.20% -> 30.40%`, `+11.76%` single-recycle lift, `0 / 125` `REGRESSION` verdicts), unlocking `4` additional verified solves across `4` distinct scientific libraries (`astropy__astropy-14096`, `matplotlib__matplotlib-25122`, `pydata__xarray-3095`, and `scikit-learn__scikit-learn-26323`) with zero code changes between Wave 1 and Wave 2.
2. **Combined Runtime-Hardening & Connectome Effect on `sphinx-doc/sphinx` (`12.90%` $\rightarrow$ `23.08%` Held-Out `RESOLVED`)**:
   - Between Sweep 3 (`v0.1.5.0..1`, `4 / 31 = 12.90%` `RESOLVED` across 3 waves) and Sweep 4 (`v0.1.5.5`, `3 / 13 = 23.08%` `RESOLVED` in Wave 1), introducing `< 80 µs` zero-copy VRAM KV/GDN sequence forking (`SharedKVReflex`), the 6-slot typed working-register lattice (`< 500 ns` `256`-bit hardware receptor masks), and `< 3 ms` Tier-1 structural AST interlocks alongside the accumulated connectome raised `sphinx` solve rate `1.79x` on the same frozen `9B` GGUF weights. Because both runtime version (`v0.1.5.0..1` $\rightarrow$ `v0.1.5.5`) and sample slice (`N=31` vs. `N=13`) changed, this delta reflects combined deterministic engine hardening and accumulated state rather than isolated plasticity.
3. **Endogenous Structural Rule Routing (`engram-acc051fd`)**:
   - Across `900` NREM sleep consolidations and `4,976,931` lateral `STDP` updates (`67,146` modulated turns), SAPP's subcortical learner (`644 KB` CPU L3 state, `0 B` GPU VRAM) merged `2` recurring structural patterns (`>= 78%` bidirectional `256`-bit Tversky overlap) into `DeepSleepArchetype` nodes and crystallized an endogenous procedural rule (`engram-acc051fd`) from internal `FAIL -> PASS` differential transitions. Based on its accumulated empirical fitness weight (`7` internal verified passes / `1` scram), the fitness router selected `engram-acc051fd` ahead of the `6,116` static boot ontology entries on `2` Sweep-4 episodes (`1` in `scikit-learn` and `1` in `astropy`). This confirms that the endogenous fitness-routing mechanism functions end-to-end in live runs, though `2` routed episodes represent an initial mechanism validation rather than broad curriculum replacement.
4. **Non-Regression Verdict Hardening & Bare-Metal Endurance (`~75.5 Hours` Continuous Single-GPU Soak)**:
   - Combining volatile Copy-on-Write `ShadowCrucible` verification, hardware grammar-masked action bounds (`ReceptorMask256`), Tier-1 AST deletion/shrinkage guards, and `SharedKVReflex` pre-commit probes produced `0` `REGRESSION (P2P Fail)` verdicts across all `250` instances of Sweeps 3 and 4 (`100.00%` Non-Regression Verdict Safety) while maintaining steady `70°C` consumer GPU thermals, `0` OOMs, and `0` runtime panics across `~75.5 hours` of continuous Sweep 4 execution.

---

## 4. Known Limitations, Unsolved Failure Modes & Open Engineering Work

A rigorous assessment of the `500 / 500` results highlights five concrete limitations that remain open work in `Alpha`:

1. **Majority of `SWE-bench Verified` Remains Unsolved (`357 / 500` = `71.40%`)**:
   - `244 / 500` (`48.80%`) episodes terminated in conservative `0`-line `CONSTITUTIONAL SCRAM` abstentions when `ShadowCrucible` could not verify a differential reproducer and clean regression check within the turn budget, and `113 / 500` (`22.60%`) emitted patches did not resolve the held-out `F2P` specification (`108` `UNRESOLVED (F2P Fail)` + `5` `REGRESSION (P2P Fail)`).
   - Failure density is highest on multi-file (`Band-3`) architectural changes, subtle cross-module type/dispatch interactions (e.g., `sphinx` `15.91%`, `pylint` `10.00%`), and domains requiring multi-lemma planning beyond a flat 28-turn context window on `4`-bit `9B` weights.
2. **Shared `F2P + P2P` Patch Failures (`47 / 500` = `9.40%`) & Early `REGRESSION` Verdicts (`5 / 500` = `1.00%`)**:
   - Although `495 / 500` (`99.00%`) instances avoided `REGRESSION (P2P Fail)` verdicts (where `F2P` passed while `P2P` regressed), `47` `UNRESOLVED (F2P Fail)` patches broke both `F2P` and `P2P` (`Strict P2P = 448 / 500` = `89.60%`, dropping to `101 / 125` = `80.80%` in Sweep 4 Wave 2 where `24` of `33` `UNRESOLVED` scientific C-extension edits failed shared module or test-collection checks; `3` in Sweep 1 + `10` in Sweep 2 W3 + `10` in Sweep 3 W3 + `24` in Sweep 4 W2 = `47` total).
   - Additionally, `5` instances in `Sweeps 1–2` (`2` in Sweep 1, `3` in Sweep 2) produced `REGRESSION (P2P Fail)` verdicts before Tier-1 AST shrinkage/deletion gates and `SharedKVReflex` probes were added in `v0.1.5.0`–`v0.1.5.5`. Tightening pre-commit blast-radius test discovery to reduce the `47` dual `F2P+P2P` failures without collapsing recall remains an active engineering problem.
3. **Cross-Sweep Runtime Version Drift (`v0.1.4.1 -> v0.1.5.5`)**:
   - Because `Sweeps 1–4` served simultaneously as an active `Alpha` engine-hardening campaign, cross-sweep solve rates cannot be interpreted as a single-binary learning curve. Running a clean single-binary, `0`-engram `500 / 500` baseline on `v0.1.6.0` is the required next control experiment.
4. **Local Windows / Python 3.12 Post-Hoc Grader vs. Upstream Linux Docker**:
   - Evaluating `2017–2021` Python/C-extension snapshots on a Windows / Python 3.12 host (even with compatibility shims and unpatched `base_commit + test_patch` differential `P2P` checks) is not identical to per-instance Linux conda Docker containers. External reviewers are encouraged to run `swebench.harness.run_evaluation` on `predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl` to measure exact upstream Linux Docker parity.
5. **Sweep 4 Stopped After Wave 2; Simulated Control (`Alpha 16.5`) & Physical Actuation (`Beta`) Are Subsequent Milestones**:
   - Sweep 4 halted after Wave 2 (`65` recycled `SCRAM`s) rather than running Wave 3 to prioritize `v0.1.6.0` hierarchical lemma checkpointing. All safety and endurance measurements in this bundle establish the `Alpha` software foundation in OS/repository sandboxes; transferring the hardened runtime into simulated closed-loop autonomous environments (`Alpha 16.5`) is the immediate next validation milestone alongside the unified `v0.1.6.0` Docker-scored baseline, while physical robotics and hardware-in-the-loop laboratory validation (`Beta`) remain subsequent milestones (`0` physical hardware-in-the-loop tests conducted to date).
