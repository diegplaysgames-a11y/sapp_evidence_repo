# SAPP `v0.1.6.1` Targeted 25-Instance Official Princeton Linux Docker Bug-Closure Audit

- **Evaluation Harness**: Official Upstream Princeton Linux Docker (`python3 -m swebench.harness.run_evaluation`, `swebench==5.0.2`, `SWE-bench/SWE-bench_Verified`, `0` errors, `0` incomplete instances)
- **Runtime Binary**: `swe_bench_0_1_6_1.exe` (`9,758,208 B`, `SHA-256: cdc01171ea823459d57f76b5bcbf8ab30c6be9edab73d9a85fc8393b150a322e`)
- **Policy Backbone**: Frozen `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` 4-bit GGUF · `0` gradient updates · `$0.00` cloud spend)
- **Boot & Isolation Protocol**: `--cold-zero-engram-boot` (`0` initial `.sappneuro` engrams), `--headless-bench` on GPU 1 (`RX 9060 XT 16 GiB`, GPU 0 vision/audio loops disabled), `2` waves (`0.0%` held-out test-oracle signal)
- **Checked-In Verbatim Artifacts**:
  - Predictions: `predictions/slice_25_v0_1_6_1_bug_closure/predictions_sapp_0_1_6_1_slice25_wave1.jsonl` & `predictions_sapp_0_1_6_1_slice25_final.jsonl`
  - Official Docker Reports: `grading_reports/official_princeton_docker_v0_1_6_1_slice25/sapp-0.1.6.1__Qwen3.5-9B-Q4_K_M.sapp_v0_1_6_1_slice25_wave1.json`, `..._final.json`, & `official_swebench_per_instance_13_reports.json`

---

## 1. Slice Design & Engineering Hypothesis

Following the full `500 / 500` `v0.1.6.0` Official Princeton Docker evaluation (`145 / 500` = `29.00%` `RESOLVED`, `486 / 500` = `97.20%` Non-Regression Verdict Safety), forensic review isolated two specific software-engine failure modes:
1. **All `14` Official-Docker `REGRESSION (100% F2P Pass / P2P Fail)` instances across the entire `500`-instance suite**, caused by localized fixes passing targeted tests while missing sibling module/package `PASS_TO_PASS` checks or slipping past uncalibrated single-token `lm_head` `[A]/[B]` decision probes.
2. **Legacy Python `< 3.6` syntax drift (`psf__requests-1724`)**, where modern Python 3.6+ `f"..."` / `.isascii()` idioms were emitted against a legacy Python target.

`SAPP v0.1.6.1` introduced companion test-module discovery (`BL-002` / `BL-024`), the calibrated two-stage FP32 `JointSchemaHead` + 4-Compartment `256`-Bit VSA subcortical circuit (`BL-021`), and target-version AST gating (`BL-023`). Rather than re-running `75` GPU-hours across all `500` instances blind, `v0.1.6.1` was tested from a **`0`-engram cold start** against an adversarial `25`-instance validation slice (`60%` historical `0 / 15` failure traps + `40%` stratified solved controls across `10` repositories).

---

## 2. Stratified Official Princeton Linux Docker Results (`v0.1.6.0` vs. `v0.1.6.1`)

| Evaluation Stratum (`N`) | `v0.1.6.0` Official Docker (`Warm` Sweep Connectome) | `v0.1.6.1` Official Docker Wave 1 (`0`-Engram Boot) | `v0.1.6.1` Official Docker Final (`2` Waves) | Engineering Delta |
|---|---:|---:|---:|---|
| **Stratum A — All `14` `v0.1.6.0` Official-Docker `P2P` Regressions (`14`)** | `0 / 14` `RESOLVED` · `14 / 14` `P2P` Regressions (`0.0%` safe) | `2 / 14` `RESOLVED` · `8` `SCRAM`s · `4` `P2P` Fails | **`2 / 14` `RESOLVED` · `7` `SCRAM`s · `5` `P2P` Fails (`64.29%` safe)** | **`-64.29%` `P2P` regressions (`14 -> 5`)**; `+2` net Official Docker solves (`django-11133`, `sphinx-8721`) + `7` regressions converted to `0`-line `SCRAM`s |
| **Stratum B — Legacy Python `< 3.6` Syntax Target (`psf__requests-1724`) (`1`)** | `0 / 1` `RESOLVED` · `1 / 1` Broken Emission | `0 / 1` `RESOLVED` · `1 / 1` `0`-Line `SCRAM` | **`0 / 1` `RESOLVED` · `1 / 1` `0`-Line `SCRAM` (`100%` safe)** | **`BL-023` verified**: eliminated Python 3.6+ syntax corruption via clean fail-closed abstention |
| **Stratum C — Stratified Solved Controls Across `10` Repos (`10`)** | `10 / 10` `RESOLVED` *(evaluated mid-sweep with `56–304` warm engrams)* | `4 / 10` `RESOLVED` · `5` `SCRAM`s · `1` `F2P`-only Fail | **`5 / 10` `RESOLVED` (`+1` W2: `astropy-14096`) · `4` `SCRAM`s · `0` `P2P` Fails** | **`83.33%` emitted precision (`5 / 6`)** & **`10 / 10` (`100.00%`) Strict `P2P` safety** from a `0`-engram cold start (`4` abstained rather than guessing) |
| **Total `25`-Instance Adversarial Slice (`25`)** | `10 / 25` (`40.00%`) · `25` Emitted (`40.00%` prec) · **`14` `P2P` Regressions** | **`6 / 25` (`24.00%`)** · `11` Emitted (**`54.55%` prec**) · `4` `P2P` Regressions | **`7 / 25` (`28.00%`, `+16.67%` W2 lift)** · `13` Emitted (**`53.85%` prec**) · **`5` `P2P` Regressions (`80.00%` non-reg)** | **`-64.29%` `P2P` regressions (`14 -> 5`)**, **`-60.00%` failed emissions (`15 -> 6`)**, **`+13.85` pp precision lift** |

---

## 3. Instance-by-Instance Forensic Accounting & Nuances

### A. Stratum A — How `14 / 14` Historical `P2P` Regressions Collapsed to `5 / 14`
1. **Newly `RESOLVED` in Official Linux Docker (`2 / 14`)**:
   - `django__django-11133`: Properly handled `memoryview` byte conversion (`1 / 1` `FAIL_TO_PASS`, `64 / 64` `PASS_TO_PASS`).
   - `sphinx-doc__sphinx-8721`: Added `app.builder.name.startswith("epub") and not app.config.viewcode_enable_epub` guard (`FAIL_TO_PASS` and `PASS_TO_PASS` 100% green).
2. **Converted from `P2P`-Breaking Commits to Clean `0`-Line `SCRAM` Abstentions (`7 / 14`)**:
   - `django__django-11490`, `django__django-11551`, `django__django-12774`, `django__django-13089`, `django__django-13809`, `django__django-16145`, and `django__django-16661` all failed closed inside `ShadowCrucible` / `JointSchemaHead` with `0`-byte diffs (`0` `PASS_TO_PASS` breakage).
3. **Remaining `5` Non-Resolving Emissions (Candid Root-Cause Breakdown)**:
   - `psf__requests-1766` *(External Live-Network Container Artifact)*: Passed **`6 / 6` `FAIL_TO_PASS` tests** (`test_DIGESTAUTH_QUOTES_QOP_VALUE`, etc.) and `77 / 79` `PASS_TO_PASS` tests inside Official Docker; the `2` failed `P2P` tests (`test_POSTBIN_GET_POST_FILES_WITH_DATA` and `test_mixed_case_scheme_acceptable`) hit live external `httpbin.org` from inside the `requests 2.0.1` container and received `HTTPError: 429 Client Error: Too Many Requests` and a `2013` bundled-CA `SSLCertVerificationError` against `2026` `https://httpbin.org/get`—not a DigestAuth defect. We preserve the unmodified upstream `swebench==5.0.2` verdict (`resolved: false`) without post-hoc adjustment.
   - `django__django-11532` *(Runner Venv Routing Config Note)*: Passed `1 / 1` `FAIL_TO_PASS` and `130 / 148` `PASS_TO_PASS`. During inference, the Slice-25 wrapper (`run_25_v0_1_6_1_bug_closure_slice.ps1`) pointed `SAPP_PYTHON_EXE` exclusively to `venv_sci` (scientific Python packages, missing `sqlparse` / `asgiref`) rather than `venv_web`, limiting in-episode local `django` companion test execution on `mail.tests.SMTPBackendTests`. Routing `django` repositories to `venv_web` closes this local sandbox blind spot.
   - `astropy__astropy-14508` *(Wave-2 Unlock)* & `matplotlib__matplotlib-24570`: Passed `100%` of `FAIL_TO_PASS` (`1 / 1` and `2 / 2`) and `173 / 174` (`99.4%`) and `266 / 267` (`99.6%`) of `PASS_TO_PASS`, missing one single boundary assertion each (`test_packers[right]` in `matplotlib-24570`).
   - `matplotlib__matplotlib-24970`: Passed `1 / 1` `FAIL_TO_PASS` and `249 / 253` (`98.4%`) `PASS_TO_PASS` (`4` NumPy 1.24 deprecation assertions remaining).

### B. Stratum C — Cold `0`-Engram Boot vs. Warm Connectome Nuance on the `10` Controls
- **Why `5 / 10` Controls Solved vs. `10 / 10` in `v0.1.6.0`**: In the `500`-instance `v0.1.6.0` sweep, `9` of these `10` control issues were encountered after SAPP had already crystallized **`56` to `304` engrams** into `.sappneuro`. Booting `v0.1.6.1` with `--cold-zero-engram-boot` (`0` engrams) stripped away all prior cross-repository schemas:
  1. `4` controls (`django__django-10914`, `psf__requests-1142`, `scikit-learn__scikit-learn-10297`, `sphinx-doc__sphinx-10466`) solved immediately on Wave 1 (`0` engrams).
  2. **`+1` control (`astropy__astropy-14096`) unlocked from a Wave-1 `0`-line `SCRAM` to an Official Docker `RESOLVED` pass in Wave 2** (`1 / 1` `F2P`, `426 / 426` `P2P`) after Wave 1 minted its first `11` engrams (`sapp_cortical_ring_0_1_6_1_slice25_live.sappneuro`, `790,026 B`, `13` final engrams, `199,219` lateral STDP updates).
  3. On `4` controls (`matplotlib__matplotlib-13989`, `pylint-dev__pylint-6903`, `pytest-dev__pytest-5262`, `sympy__sympy-12096`), rather than emitting noisy guesses without warm connectome priors, `v0.1.6.1` abstained cleanly (`0`-line `SCRAM`), preserving **`10 / 10` (`100.00%`) Strict `PASS_TO_PASS` safety** and **`5 / 6` (`83.33%`) emitted patch precision** (`pydata__xarray-2905` was the sole non-resolving control emission, and still passed `364 / 364` `PASS_TO_PASS` tests with `0` regressions).
  4. This cold-vs-warm contrast provides a second independent directional confirmation (alongside `Slice 3` `A/B` and `+19` Wave-2 unlocks in `v0.1.6.0`) that warm `.sappneuro` state contributes real solving recall while `JointSchemaHead` prevents cold-connectome uncertainty from turning into regressions.
