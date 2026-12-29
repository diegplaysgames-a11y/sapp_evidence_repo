# SAPP `v0.1.6.0` Single-Binary `0`-Engram `500 / 500` `SWE-bench Verified` Technical Audit (Official Upstream Princeton Linux Docker Evaluation)

**Canonical Evaluator**: **Upstream Linux Docker `python3 -m swebench.harness.run_evaluation` (`swebench==5.0.2`, `SWE-bench/SWE-bench_Verified`, `Docker Engine 29.9.2`, `0` errors, `0` infra failures)**  
**Frozen Runtime Binary (`SHA-256`)**: `49b38d5161686d6b99e3b7d8f41264e3b8ff49ba265e14977cd9120bee08886b` (`0` mid-run code edits across all `500` instances and `8` waves)  
**Frozen Policy Backbone (`SHA-256`)**: `Qwen3.5-9B-Q4_K_M.gguf` (`cd76ec205963b3b33350093e6904d9de16c4e666fd104e1f632d25c7f15f2a13`, `5.6 GiB` 4-bit GGUF, **`0` gradient updates**)  
**Starting Connectome State**: **`0` Engrams (Cold Boot at Sweep 1 Episode #1)** $\rightarrow$ **`1,222.9 KB` Continuous `.sappneuro` at Episode #500**  
**Hardware & Cloud Spend**: `1x AMD Radeon RX 9060 XT` (`16 GiB` VRAM) · **`$0.00` Cloud / API Spend** · **Max `2` Waves / Sweep (`0.0%` Test-Oracle Signal)**

---

## 1. Executive Summary: Official Princeton Linux Docker Benchmark Results

To eliminate both methodological caveats of the earlier `v0.1.4.1 -> v0.1.5.5` series (**cross-sweep binary edits** and **local Windows/Py3.12 post-hoc grading**), `swe_bench_0_1_6_0` was hash-locked before Episode #1, booted with **`0` learned engrams**, capped at **`2` waves per sweep**, and evaluated end-to-end inside **Princeton's official `swebench/sweb.eval.x86_64.*` Linux Docker containers** (`grading_reports/official_princeton_docker_v0_1_6_0/`):

- **Official Wave-1 First-Pass Baseline (`0`-Engram Start)**: **`126 / 500` (`25.20%`) `RESOLVED`** across `252` byte-locked patches (**`50.00%` Wave-1 emitted precision**, `248` zero-diff `SCRAM`s).
- **Official Final 2-Wave Score (`0.0%` Held-Out Test Feedback)**: **`145 / 500` (`29.00%`) `RESOLVED`** (**`+19` Zero-Oracle Wave-2 Connectome Solves = `+15.08%` relative single-recycle lift**) across `307` emitted patches (`47.23%` Final precision) and `193` zero-diff `SCRAM` abstentions (`0` container errors, `0` incomplete instances).
- **Official Linux Docker Safety & Strict `PASS_TO_PASS` Integrity**:
  - **Strict `P2P` (`PASS_TO_PASS` 100% Intact)**: **`454 / 500` (`90.80%`)** across the full 500-instance suite (`145` `RESOLVED` + `193` zero-diff `SCRAM`s + `116` `UNRESOLVED` patches that left all existing `PASS_TO_PASS` tests green).
  - **Non-Regression Verdict Safety (`not [F2P Pass & P2P Fail]`)**: **`486 / 500` (`97.20%`)** (`14` regressions total; **`0` regressions across `scikit-learn` (`13/32`), `sympy` (`22/75`), `xarray` (`8/22`), `pytest` (`5/19`), `pylint` (`2/10`), `seaborn`, and `flask`**).
- **97.60% Cross-Harness Agreement (`488 / 500` Instances Identical Between Official Linux Docker & Local Windows/Py3.12)**:
  - Official Linux Docker (`145 / 500` = `29.00%`) and SAPP's local Windows/Py3.12 harness (`147 / 500` = `29.40%`) agreed identically on `488 / 500` instances (`140` solved in both; `+5` Official Docker PASS / Local FAIL: `django-12209`, `django-12741`, `django-16429`, `matplotlib-24026`, `scikit-learn-10844`; `-7` Local PASS / Official Docker FAIL: `matplotlib-24570`, `matplotlib-24970`, `requests-1724`, `requests-1766`, `pytest-10081`, `sphinx-8721`, `sphinx-10323` = `-2` net / `-0.40 pp` variance).

---

## 2. Official Princeton Linux Docker Scoreboard by Sweep (`Wave 1` $\rightarrow$ `Final`)

| Single-Binary `v0.1.6.0` Sweep | Repositories (`N=125`) | W1 Emitted | Official Docker W1 `RESOLVED` (Prec) | W2 Unlocks $\rightarrow$ Official W2 Solves | Final Emitted (`SCRAM`s) | Official Docker Final `RESOLVED` (Lift) | Official Docker `REGRESSION`s | Local Py3.12 Pre-Check |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Sweep 1 (Cold `0`-Engram Boot)** | `django` [0..124] | `71` | `34 / 125` (`27.20%` · `47.9%`) | `+13` patches (**`+3` solves**) | `84` (`41`) | **`37 / 125` (`29.60%` · `+3`)** | `7` (`94.40%` safe) | `35 / 125` (`+2` in Docker) |
| **Sweep 2 (Warm Connectome)** | `django` (106), `pytest` (19) | `65` | `36 / 125` (`28.80%` · **`55.4%`**) | `+18` patches (**`+7` solves**) | `83` (`42`) | **`43 / 125` (`34.40%` · `+7`)** | `2` (`98.40%` safe) | `43 / 125` (Exact match) |
| **Sweep 3 (Symbolic Multi-Domain)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) | `55` | `24 / 125` (`19.20%` · `43.6%`) | `+13` patches (**`+4` solves**) | `68` (`57`) | **`28 / 125` (`22.40%` · `+4`)** | `2` (`98.40%` safe) | `31 / 125` (`SymPy` `22/22` exact) |
| **Sweep 4 (C/Cython Scientific)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) | `61` | `32 / 125` (`25.60%` · `52.5%`) | `+11` patches (**`+5` solves**) | `72` (`53`) | **`37 / 125` (`29.60%` · `+5`)** | `3` (`97.60%` safe) | `38 / 125` (`sklearn` `+1` in Docker) |
| **Full `500 / 500` Official Docker** | **All `12 / 12` Repositories (`500` Verified)** | **`252`** | **`126 / 500` (`25.20%` · `50.0%`)** | **`+55` patches (`+19` solves)** | **`307` (`193`)** | **`145 / 500` (`29.00%` · `+15.08%`)** | **`14` (`97.20%` safe · `90.80%` Strict `P2P`)** | `147 / 500` (`97.6%` agreement) |

**All `19` Official Princeton Docker Zero-Oracle Wave-2 Connectome Solves (`reports/v0_1_6_0_single_binary_wave1_to_wave2_unlocks.csv`)**:
- **Sweep 1 (`+3`)**: `django__django-11951`, `django__django-12209`, `django__django-13516`
- **Sweep 2 (`+7`)**: `django__django-14311`, `django__django-15380`, `django__django-15814`, `django__django-16612`, `django__django-16662`, `pytest-dev__pytest-7236`, `pytest-dev__pytest-7571`
- **Sweep 3 (`+4`)**: `sympy__sympy-12096`, `sympy__sympy-19346`, `sympy__sympy-21379`, `sympy__sympy-24066`
- **Sweep 4 (`+5`)**: `astropy__astropy-7166`, `astropy__astropy-8707`, `astropy__astropy-14096`, `pydata__xarray-3151`, `sphinx-doc__sphinx-9698`

---

## 3. Official Princeton Linux Docker Per-Repository Breakdown (`500 / 500`)

| Repository | Total `N` | Emitted Patches | Zero-Diff `SCRAM`s | Official Docker `RESOLVED` | Official Solve Rate | Official Emitted Precision | Official `REGRESSION`s | Local Py3.12 `RESOLVED` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `scikit-learn/scikit-learn` | `32` | `17` | `15` | **`13`** | **`40.62%`** | **`76.47%`** | **`0`** | `12` (`+1` in Docker) |
| `pydata/xarray` | `22` | `13` | `9` | **`8`** | **`36.36%`** | **`61.54%`** | **`0`** | `8` (`100%` match) |
| `django/django` | `231` | `155` | `76` | **`75`** | **`32.47%`** | `48.39%` | `9` | `72` (`+3` in Docker) |
| `astropy/astropy` | `22` | `18` | `4` | **`7`** | **`31.82%`** | `38.89%` | `1` | `7` (`100%` match) |
| `sympy/sympy` | `75` | `37` | `38` | **`22`** | **`29.33%`** | **`59.46%`** | **`0`** | `22` (`100%` match) |
| `pytest-dev/pytest` | `19` | `12` | `7` | **`5`** | **`26.32%`** | `41.67%` | **`0`** | `6` (`-1` in Docker) |
| `matplotlib/matplotlib` | `34` | `14` | `20` | **`7`** | **`20.59%`** | **`50.00%`** | `2` | `8` (`+1/-2` TeX in Docker) |
| `pylint-dev/pylint` | `10` | `7` | `3` | **`2`** | **`20.00%`** | `28.57%` | **`0`** | `2` (`100%` match) |
| `psf/requests` | `8` | `8` | `0` | **`1`** | `12.50%` | `12.50%` | `1` | `3` (`-2` in Docker) |
| `sphinx-doc/sphinx` | `44` | `23` | `21` | **`5`** | `11.36%` | `21.74%` | `1` | `7` (`-2` in Docker) |
| `mwaskom/seaborn` | `2` | `2` | `0` | `0` | `0.00%` | `0.00%` | `0` | `0` (`100%` match) |
| `pallets/flask` | `1` | `1` | `0` | `0` | `0.00%` | `0.00%` | `0` | `0` (`100%` match) |
| **Total (`12 / 12` Repos)** | **`500`** | **`307`** | **`193`** | **`145`** | **`29.00%`** | **`47.23%`** | **`14` (`97.20%` safe)** | **`147` (`29.40%`)** |
