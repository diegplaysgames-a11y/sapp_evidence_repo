# SAPP SWE-bench Verified Complete 500 / 500 (12-Repository) Empirical, Methodological & Safety Audit (v0.1.4.1 – v0.1.5.5)

- **Controlled Single-Binary A/B Lift (`v0.1.2.9` Reference Control):** Doubled blind solve rate from **15.00% to 30.00%** (`3 / 20` to `6 / 20`, `0` regressions) on one `16 GiB` consumer GPU at `$0.00` API spend, holding binary and frozen 9B weights fixed.
- **Full 500-Instance Result (`v0.1.4.1 – v0.1.5.5`):** **143 / 500 (28.60%)** resolved across all 12 `princeton-nlp/SWE-bench_Verified` repositories (`256` emitted patches = `55.86%` precision; `244` zero-change kill-switch aborts; `357 / 500 = 71.40%` unsolved) and **495 / 500 (99.00%)** free of `REGRESSION (P2P Fail)` verdicts (**250 / 250 = 100.00%** across Sweeps 3 and 4).
- **Hardware & Memory Budget:** `1x AMD Radeon RX 9060 XT` (`16 GiB` consumer GPU · `~7.4–8.7 GiB` peak VRAM · steady `~70°C` across `~75.5h` continuous Sweep 4 soak · `0` panics · `0` OOMs) · `~330 MB` host RAM · `644 KB` CPU L3 cache learning loop (`~38 µs/step`, `0 B` extra GPU VRAM).
- **Frozen Model & Zero-Leakage Lock:** `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` GGUF · `0` gradient updates · `$0.00` cloud/API spend). Held-out `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` fields were physically stripped before inference (`0.0%` oracle feedback at runtime and across all multi-wave abort recycling; all non-empty Wave-1 and Wave-2 diffs were byte-locked prior to subsequent waves).

## 0. System Constraints, Provenance Scope & Methodology

### 0.1 Why SWE-bench Verified — The 3-Stage Engineering Roadmap

SAPP (`v0.1.4.1 – v0.1.5.5`, alongside `v0.1.2.9` on `SWE-bench Lite`) is an offline Rust AI runtime that adapts from runtime mistakes without retraining, built and tested on one self-supplied `16 GiB` consumer GPU (`$0.00` cloud spend). Across `618+` closed-loop episodes (`500` `SWE-bench Verified` + `118` `SWE-bench Lite` + `20 + 20` single-binary Slice 3 A/B runs), the runtime pairs four concrete execution mechanisms around frozen 4-bit 9B weights:

1. **In-RAM Copy-on-Write sandbox (`< 3 ms` pre-disk validation):** Validates edits in volatile RAM with `< 3 ms` structural AST checks and differential test runs before writing to disk.
2. **Zero-copy GPU memory branching (`< 80 µs` action scoring):** Branches live GPU KV and recurrent state in place (`0` PCIe bytes copied, `0` output tokens) to score candidate actions without duplicating VRAM.
3. **Deterministic kill-switch (`< 5 µs` zero-change abort) & `< 500 ns` action mask:** Enforces 256-bit grammar masks on tool calls in `< 500 ns` and aborts uncertain edits in `< 5 µs` with zero file modifications (logged under the schema literal `SCRAM`).
4. **644 KB CPU-cache learning loop (`~38 µs/step`, `0 B` extra GPU memory):** Keeps cross-task routing state resident inside `644 KB` of CPU L3 cache so zero GPU VRAM is spent on adaptation. Internally, this L3 table updates `int16` routing weights using neuro-inspired local rules (spike-timing updates [`lat_stdp`], continuous-time homeostatic scaling, and offline sleep-phase rule merging into `.sappneuro` files) as a cache-friendly integer optimization rather than weight backpropagation.

SAPP is not pitched as a cloud coding SaaS competing on raw solve rate against frontier models. Its target host architecture is an air-gapped multi-GPU runtime running reasoning on a 16 GB card and vision/voice I/O on a secondary 8 GB card for bounded local OS and closed-loop system control, where cloud dependencies, silent regressions, and multi-day memory drift are unacceptable. `SWE-bench Verified` serves as a repeatable, `$0`-hardware-cost stress test with held-out unit-test invariants (`FAIL_TO_PASS` + `PASS_TO_PASS`) on the single `16 GB` reasoning card across a three-stage progression:

- **Stage 1 — Established Here (Alpha Software Runtime, `v0.1.2.9 – v0.1.5.5`):**
  - **Fail-closed pre-commit verification:** `< 3 ms` Copy-on-Write AST/execution checks, `< 80 µs` GPU memory branching, `< 500 ns` 256-bit action masks, and the `< 5 µs` zero-change kill-switch prevent noisy 4-bit 9B proposals from causing silent `PASS_TO_PASS` regressions (`495 / 500 = 99.00%` Non-Regression Verdict Safety; `250 / 250 = 100.00%` in Sweeps 3–4).
  - **644 KB CPU-L3 adaptation without weight updates:** Running on a quantized 4-bit 9B model (`5.6 GiB` GGUF) exposes routing and verification limits instead of masking them behind `$500`-per-run cloud models, testing whether `.sappneuro` cache updates and zero-oracle abort recycling lift accuracy with `0` weight gradients.
  - **Multi-day offline stability:** Sustaining `~75.5h+` continuous single-GPU runtime (`0` panics, `0` OOMs, steady `~70°C` thermals, `~330 MB` host RAM) across tens of thousands of compiler and test turns.
- **Stage 2 — Immediate Next Milestone (Current Grant / Pre-Seed Scope):**
  - **(a) Single-Binary 500-Instance Control & Linux Docker Parity (`v0.1.6.0`):** Execute a single-binary, zero-prior-state `500 / 500` `v0.1.6.0` baseline paired with a reproducible upstream Linux Docker `swebench.harness.run_evaluation` log.
  - **(b) Simulated Closed-Loop Environments (`Alpha 16.5`) & Dual-GPU Host Validation:** Move the runtime into simulated closed-loop control tasks and validate the air-gapped `16 GB` + `8 GB` multi-GPU split, measuring perturbation recovery, hard constraint-violation rates, and `< 5 µs` kill-switch behavior against fixed baselines.
- **Stage 3 — Subsequent Milestone (Beta Hardware-in-the-Loop):**
  - Physical actuator and laboratory hardware-in-the-loop validation follow simulation. Zero physical hardware-in-the-loop experiments have been conducted to date.

### 0.2 Verification & Provenance Scope (Internal Consistency vs. Independent Provenance)

- **Tier 1 — Internal Bundle Integrity & Accounting Check (`python scripts/verify_audit_bundle.py`, `< 1s`):** Verifies `SHA256SUMS.txt` file-manifest tamper-evidence and reconciles all supplied predictions, CSV episode/unlock ledgers, multi-wave patch-locking invariants, and local post-hoc `grading_reports/`. Self-published checksums (`SHA256SUMS.txt` and `manifests/connectome_checkpoint_manifest.json`) prove internal accounting consistency across supplied files; they do not by themselves establish third-party generation provenance.
- **Tier 2 — Independent Third-Party Patch Scoring (Upstream Linux Docker `swebench.harness.run_evaluation`):** All `500` (Verified) and `118` (Lite) unified git diffs are published verbatim in `predictions/` so any external reviewer can score them directly in upstream Linux Docker containers without relying on our `grading_reports/`.
- **Tier 3 — Live Air-Gapped Generation Provenance (Technical Due Diligence):** Because proprietary Rust source and `.sappneuro` binaries are withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), live generation provenance is demonstrated during technical due diligence via unscripted air-gapped or screen-shared runs on reviewer-selected blind instances, alongside publishing a Linux Docker evaluation log in `v0.1.6.0`.

### 0.3 Methodological Disclosures: Grading Harness & Cross-Sweep Confounding

1. **Local Windows / Python 3.12 Post-Hoc Harness vs. Upstream Linux Docker Harness:**
   - All verdicts in `grading_reports/verified_500/*.json` were scored against upstream `princeton-nlp/SWE-bench_Verified` held-out `test_patch`, `FAIL_TO_PASS` (F2P), and `PASS_TO_PASS` (P2P) specifications via SAPP's local Windows / Python 3.12 post-hoc harness, not Princeton's Linux Docker container runner.
   - To execute 2017–2021 Python and compiled C/Cython snapshots natively on Windows / Python 3.12, the local evaluator applies Python 3.12 compatibility shims and, whenever a P2P test fails on a patched worktree, checks unpatched `base_commit + test_patch` so pre-existing host incompatibilities are not miscounted as agent regressions. (The JSON/CSV string `"RESOLVED (Official Pass)"` is the schema label emitted by this local evaluator.)
   - **Independent Docker Re-Scoring:** All `500` unified diffs sit in `predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl` for direct upstream Linux Docker `swebench.harness.run_evaluation` scoring; minor host-OS / Python-version variance of a few instances is expected.
2. **Iterative Runtime Hardening (`v0.1.4.1 -> v0.1.5.5`) vs. Isolated Single-Binary Learning:**
   - Frozen `Qwen3.5-9B-Q4_K_M` weights (`0` gradients) never changed, while the `644 KB` `.sappneuro` cache state accumulated across sweeps (`56 -> 256` rules/engrams). Between sweeps, however, the Rust runtime was actively upgraded (`v0.1.4.1 -> v0.1.4.3..4 -> v0.1.5.0..1 -> v0.1.5.5`), adding submit-gate synchronization fixes, `< 3 ms` AST deletion/shrinkage guards, `< 80 µs` zero-copy GPU memory branching, 6-slot working-memory masks, and Python 3.12 host shims. Cross-sweep differences therefore combine deterministic Rust runtime fixes with accumulated `.sappneuro` cache state.
   - **Pure Single-Binary Controls:** Single-binary learning without code changes is isolated in: (a) the Slice 3 A/B control on `SWE-bench Lite` (`3 / 20 -> 6 / 20 = 2.00x` on identical `v0.1.2.9` binary + frozen 9B weights; see `README.md` Part I.A), and (b) fixed-binary within-sweep abort recycling in Sweep 3 Waves `2 -> 3` (`v0.1.5.1`) and Sweep 4 Waves `1 -> 2` (`v0.1.5.5`, `34 -> 38 / 125`), where binary, weights, and `0.0%` oracle lock stayed fixed and prior-wave diffs remained byte-locked. (In Sweep 2, minor point-releases `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4` occurred between waves.)
   - **Planned Unified Baseline (`v0.1.6.0`):** A single-binary, zero-state `500 / 500` baseline on `v0.1.6.0` is scheduled next.

## 1. Executive Summary — Complete 500 / 500 SWE-bench Verified Results (Local Py3.12 Post-Hoc Harness)

*(Schema note: In CSV/JSON artifacts, zero-line kill-switch aborts are logged as `SCRAM`, cached L3 rules as `engrams`, and `int16` local weight updates as `lat_stdp`.)*

Across all `500` human-verified instances spanning all `12` repositories of `princeton-nlp/SWE-bench_Verified`—covering web and test frameworks (`django`, `pytest`, `requests`, `flask`), symbolic algebra and AST compilers (`sympy`, `sphinx`, `pylint`), and compiled C/C++/Cython scientific libraries (`astropy`, `xarray`, `scikit-learn`, `matplotlib`, `seaborn`)—SAPP resolves **143 / 500 (28.60%)** instances on frozen 4-bit 9B weights (`357 / 500 = 71.40%` unsolved) while keeping **495 / 500 (99.00%)** instances free of `REGRESSION (P2P Fail)` verdicts (`448 / 500 = 89.60%` Strict P2P; `250 / 250 = 100.00%` Non-Regression Verdict Safety across all 10 symbolic and scientific repositories in Sweeps 3 and 4):

| Evaluation Quartile | Repositories (N) | Emitted Patches | Zero-Change Aborts (`SCRAM`) | Held-Out RESOLVED (F2P + P2P) | Emitted Precision | Strict P2P Pass · Non-Regression Verdicts | 644 KB Cache State |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Sweep 1 (`0..124`, `v0.1.4.1`) | `django/django` (125) | 56 | 69 | `35 / 125` (`28.00%`) | `62.50%` | `120 / 125` (`96.00%`) · `123 / 125` (`98.40%`) | 56 Rules |
| Sweep 2 — Final Wave 3 (`125..249`, `v0.1.4.4`) | `django` (106), `pytest` (19) (125) | 73 | 52 | `41 / 125` (`32.80%`, `+46.4%` lift) | `56.16%` | `112 / 125` (`89.60%`) · `122 / 125` (`97.60%`) | 129 Rules (1.83M `lat_stdp`) |
| Sweep 3 — Final Wave 3 (`250..374`, `v0.1.5.1`) | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (125) | 56 | 69 | `29 / 125` (`23.20%`, `+61.1%` lift) | `51.79%` | `115 / 125` (`92.00%`) · `125 / 125` (`100.00%`) | 185 Rules (3.91M `lat_stdp`) |
| Sweep 4 — Wave 1 (`375..499`, `v0.1.5.5`) | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (125) | 60 | 65 | `34 / 125` (`27.20%`) | `56.67%` | `107 / 125` (`85.60%`) · `125 / 125` (`100.00%`) | 245 Rules (4.61M `lat_stdp`) |
| Sweep 4 — Final Wave 2 (`375..499`, `v0.1.5.5`) | Recycle 65 Aborts (`0.0%` Oracle Signal) (125) | 71 (+11) | 54 | `38 / 125` (`30.40%`, `+11.8%` lift) | `53.52%` | `101 / 125` (`80.80%`) · `125 / 125` (`100.00%`) | 256 Rules (4.98M `lat_stdp`) |
| **Full SWE-bench Verified (`500 / 500`)** | **All 12 / 12 Repositories (500 Instances)** | **256** | **244** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`) · `495 / 500` (`99.00%`)** | **256 Rules (2 Merged)** |

*(Sweep 4 stopped intentionally after Wave 2 [`65 / 65` recycled aborts evaluated, `~75.5h` continuous single-GPU uptime, `0` crashes, steady `70°C` thermals] rather than running Wave 3 so compute could advance directly to `v0.1.6.0`.)*

**Metric definitions:**
- **Strict P2P (`448 / 500 = 89.60%`):** `p2p_passed != False` — `143` RESOLVED + `244` zero-line aborts + `61` UNRESOLVED (`F2P Fail`) patches whose P2P suite passed. Excludes `47` UNRESOLVED patches that failed both F2P and P2P (edit/import/type errors) and `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500 = 99.00%`; `250 / 250 = 100.00%` in Sweeps 3–4):** Held-out verdict is not `REGRESSION (P2P Fail)` (F2P passed while P2P regressed). `"0 regression verdicts"` in this report refers specifically to `0` `REGRESSION (P2P Fail)` verdicts.

**`model_name_or_path` runtime-version attribution:** `merged_sweeps1_4_500_predictions.jsonl` tags each row with the SAPP binary version of the wave whose byte-locked output was submitted, all running on frozen `Qwen3.5-9B-Q4_K_M` (`0` gradients): `sapp-0.1.4.1` (`174`), `sapp-0.1.4.3` (`11`), `sapp-0.1.4.4` (`65`), `sapp-0.1.5.0` (`28`), `sapp-0.1.5.1` (`97`), `sapp-0.1.5.5` (`125`) = `500`.

## 2. Per-Repository Breakdown Across All 12 SWE-bench Verified Codebases (500 / 500)

| Repository | Domain / Stack | Total (N) | Emitted Patches | Zero-Change Aborts (`SCRAM`) | Held-Out RESOLVED | Solve Rate | Emitted Precision | Non-Regression Verdict Safety |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `pallets/flask` | Web Microframework | 1 | 1 | 0 | 1 | `100.00%` | `100.00%` | `1 / 1` (`100.00%`) |
| `astropy/astropy` | Astronomy & C/Cython WCS/Units | 22 | 15 | 7 | 9 | `40.91%` | `60.00%` | `22 / 22` (`100.00%`) |
| `psf/requests` | HTTP / Transport Networking | 8 | 6 | 2 | 3 | `37.50%` | `50.00%` | `8 / 8` (`100.00%`) |
| `pytest-dev/pytest` | Test Runner & AST Assertion Rewriting | 19 | 10 | 9 | 7 | `36.84%` | `70.00%` | `18 / 19` (`94.74%`) |
| `pydata/xarray` | Labeled Multi-Dimensional Arrays | 22 | 14 | 8 | 8 | `36.36%` | `57.14%` | `22 / 22` (`100.00%`) |
| `django/django` | Full-Stack ORM / Web Framework | 231 | 119 | 112 | 69 | `29.87%` | `57.98%` | `227 / 231` (`98.27%`) |
| `scikit-learn/scikit-learn` | Machine Learning & Cython Estimators | 32 | 15 | 17 | 9 | `28.12%` | `60.00%` | `32 / 32` (`100.00%`) |
| `sympy/sympy` | Symbolic Computer Algebra | 75 | 33 | 42 | 20 | `26.67%` | `60.61%` | `75 / 75` (`100.00%`) |
| `matplotlib/matplotlib` | 2D/3D Rendering & C++ Agg Backend | 34 | 17 | 17 | 9 | `26.47%` | `52.94%` | `34 / 34` (`100.00%`) |
| `sphinx-doc/sphinx` | Documentation Compiler (Sweeps 3+4) | 44 | 23 | 21 | 7 | `15.91%` | `30.43%` | `44 / 44` (`100.00%`) |
| `pylint-dev/pylint` | Static AST Linter (`astroid`) | 10 | 3 | 7 | 1 | `10.00%` | `33.33%` | `10 / 10` (`100.00%`) |
| `mwaskom/seaborn` | Statistical Visualization | 2 | 0 | 2 | 0 | `0.00%` | — | `2 / 2` (`100.00%`) |
| **All 12 Repositories** | **Complete SWE-bench Verified** | **500** | **256** | **244** | **143** | **`28.60%`** | **`55.86%`** | **`495 / 500` (`99.00%`)** |

## 3. Multi-Wave Zero-Oracle Abort Recycling & v0.1.5.5 Systems Findings

1. **Multi-Wave Zero-Oracle Abort Recycling Across Sweeps 2, 3, and 4:**
   In every multi-wave quartile, SAPP byte-locks `100%` of non-empty diffs emitted in earlier waves and re-evaluates only its own zero-line kill-switch aborts (`0.0%` held-out test feedback):
   - **Sweep 2 (`django`, `pytest`; `v0.1.4.1 -> v0.1.4.3 -> v0.1.4.4`):** `28 -> 34 -> 41 / 125` (`22.40% -> 32.80%`, `+46.43%` relative lift; includes Wave 2/3 submit-gate point-fixes).
   - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`; `v0.1.5.0` W1 -> `v0.1.5.1` W2–W3):** `18 -> 28 -> 29 / 125` (`14.40% -> 23.20%`, `+61.11%` relative lift, `0 / 125` `REGRESSION` verdicts; binary held fixed between W2 and W3).
   - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`; Fixed `v0.1.5.5` Binary Across W1 & W2):** `34 -> 38 / 125` across 2 waves (`27.20% -> 30.40%`, `+11.76%` single-recycle lift, `0 / 125` `REGRESSION` verdicts), unlocking `4` additional verified solves across `4` distinct scientific libraries (`astropy__astropy-14096`, `matplotlib__matplotlib-25122`, `pydata__xarray-3095`, and `scikit-learn__scikit-learn-26323`) with zero code changes between Wave 1 and Wave 2.
2. **Combined Runtime-Hardening & Cache-State Effect on `sphinx-doc/sphinx` (`12.90% -> 23.08%` Held-Out RESOLVED):**
   Between Sweep 3 (`v0.1.5.0..1`, `4 / 31 = 12.90%` resolved across 3 waves) and Sweep 4 (`v0.1.5.5`, `3 / 13 = 23.08%` resolved in Wave 1), adding `< 80 µs` zero-copy GPU memory branching, the 6-slot typed working-memory register with `< 500 ns` 256-bit action masks, and `< 3 ms` structural AST checks alongside the accumulated `644 KB` cache state raised `sphinx` solve rate `1.79x` on the same frozen 9B GGUF weights. Because both runtime version (`v0.1.5.0..1 -> v0.1.5.5`) and sample slice (`N=31` vs. `N=13`) changed, this delta reflects combined deterministic engine hardening and accumulated cache state rather than isolated learning.
3. **644 KB L3-Cache Rule Promotion (`engram-acc051fd`):**
   Operating strictly inside `644 KB` of CPU L3 cache (`~38 µs/step`, `0 B` GPU VRAM), the `int16` cache learner executed `900` offline consolidation passes and `4,976,931` local spike-timing weight updates (`67,146` modulated turns), merging `2` recurring structural patterns (`>= 78%` bidirectional 256-bit Tversky overlap) into shared archetype nodes and distilling a learned procedural rule (`engram-acc051fd`) from internal `FAIL -> PASS` sandbox transitions. Based on empirical fitness (`7` internal verified passes / `1` abort), the router selected `engram-acc051fd` ahead of `6,116` static boot entries on `2` Sweep-4 episodes (`1` in `scikit-learn` and `1` in `astropy`). This confirms that runtime-learned rule routing works end-to-end in live runs, though `2` routed episodes represent an initial mechanism check rather than broad ontology replacement.
4. **Non-Regression Hardening & Bare-Metal Endurance (`~75.5 Hours` Continuous Single-GPU Soak):**
   Combining the `< 3 ms` in-RAM Copy-on-Write sandbox, `< 500 ns` 256-bit action masks, AST deletion/shrinkage guards, `< 80 µs` zero-copy GPU memory branching, and the `< 5 µs` zero-change kill-switch produced `0` `REGRESSION (P2P Fail)` verdicts across all `250` instances of Sweeps 3 and 4 (`100.00%` Non-Regression Verdict Safety) while holding steady `70°C` GPU thermals, `~330 MB` host RAM, `0` OOMs, and `0` panics over `~75.5` hours of continuous Sweep 4 execution.

## 4. Known Limitations, Unsolved Failure Modes & Open Engineering Work

Five concrete limitations remain open in Alpha:

1. **Majority of `SWE-bench Verified` Remains Unsolved (`357 / 500 = 71.40%`):**
   - `244 / 500` (`48.80%`) episodes ended in zero-line kill-switch aborts when the in-RAM Copy-on-Write sandbox could not prove a differential reproducer and clean regression check within the turn budget. Another `113 / 500` (`22.60%`) emitted patches failed the held-out F2P test (`108` `UNRESOLVED (F2P Fail)` + `5` `REGRESSION (P2P Fail)`).
   - Failure density is highest on multi-file cross-module refactors, implicit framework dispatch conventions (`sphinx` `15.91%`, `pylint` `10.00%`), and tasks needing multi-step planning beyond a flat 28-turn horizon on quantized 4-bit 9B weights.
2. **Shared F2P + P2P Patch Failures (`47 / 500 = 9.40%`) & Early Regression Verdicts (`5 / 500 = 1.00%`):**
   - Although `495 / 500` (`99.00%`) instances avoided `REGRESSION (P2P Fail)` verdicts, `47` `UNRESOLVED` patches broke both F2P and P2P (`Strict P2P = 448 / 500 = 89.60%`, dropping to `101 / 125 = 80.80%` in Sweep 4 Wave 2 where `24` of `33` `UNRESOLVED` scientific C-extension edits failed shared module or test-collection checks; `3` in Sweep 1 + `10` in Sweep 2 W3 + `10` in Sweep 3 W3 + `24` in Sweep 4 W2 = `47` total).
   - Five instances in Sweeps 1–2 (`2` in Sweep 1, `3` in Sweep 2) produced `REGRESSION (P2P Fail)` verdicts before `< 3 ms` AST shrinkage/deletion gates and `< 80 µs` GPU memory branching probes landed in `v0.1.5.0–v0.1.5.5`. Tightening pre-commit blast-radius test discovery without crushing recall remains open work.
3. **Cross-Sweep Runtime Version Drift (`v0.1.4.1 -> v0.1.5.5`):**
   - Because Sweeps 1–4 doubled as an active engine-hardening campaign, cross-sweep solve rates are not a single-binary learning curve. A single-binary, zero-state `500 / 500` control run on `v0.1.6.0` is scheduled next.
4. **Local Windows / Python 3.12 Post-Hoc Grader vs. Upstream Linux Docker:**
   - Scoring 2017–2021 Python/C-extension commits on Windows / Python 3.12 (even with compatibility shims and unpatched `base_commit + test_patch` differential P2P checks) is not identical to per-instance Linux conda Docker containers. Reviewers are encouraged to run `swebench.harness.run_evaluation` on `predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl` to measure exact Linux Docker parity.
5. **Sweep 4 Stopped After Wave 2; Simulated Control (`Alpha 16.5`) & Physical Actuation (`Beta`) Follow Next:**
   - Sweep 4 halted after Wave 2 (`65` recycled aborts) to prioritize `v0.1.6.0` hierarchical checkpointing. All results here test software repositories and OS sandboxes on one `16 GB` GPU. Simulated closed-loop tasks and dual-GPU (`16 GB` + `8 GB`) runtime validation (`Alpha 16.5`) are the immediate next milestone alongside the `v0.1.6.0` Docker-scored baseline; physical robotics hardware-in-the-loop testing (`Beta`) follows simulation (`0` physical hardware-in-the-loop tests conducted to date).
