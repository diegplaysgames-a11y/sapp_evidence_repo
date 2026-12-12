# SAPP v0.1.2.9 — 118-Instance SWE-bench Lite Gauntlet & Single-Binary Hermetic `A/B` Test-Time Learning Forensic Audit

> [!NOTE]
> **Archival `v0.1.2.9` Forensic Audit & Methodological Positioning.** SAPP (`v0.1.2.9` – `v0.1.5.5`) is a solo-engineered native Rust deterministic control, `ShadowCrucible` CoW pre-commit verification, `< 500 ns` grammar-masked action bounding, and `644 KB` CPU-L3 non-gradient test-time plasticity runtime built on consumer hardware (`$0.00` cloud spend), using `SWE-bench` as a zero-hardware-cost foundational runtime-hardening environment (`Alpha` software foundation) prior to transferring into simulated closed-loop autonomous environments (`Alpha 16.5`, immediate next milestone alongside unified `v0.1.6.0` Docker benchmarking) and subsequent physical hardware-in-the-loop validation (`Beta`). Note that both the `118`-instance gauntlet and the `20`-instance `Slice 3` `A/B` experiment below ran on the **single frozen `SAPP v0.1.2.9` binary** + frozen `Qwen3.5-9B-Q4_K_M` weights, making §7 a controlled single-binary test of `.sappneuro` seeding without runtime version drift. Per-instance verdicts labeled `"RESOLVED (Official Pass)"` in `grading_reports/gauntlet_118/` and `grading_reports/slice3_hermetic_ab/` were evaluated against upstream `princeton-nlp/SWE-bench_Lite` held-out `test_patch` (`F2P` + `P2P`) specifications via SAPP's local Windows / Python 3.12 post-hoc harness; verbatim `.jsonl` diffs are published in `predictions/` for Tier-2 independent upstream Linux Docker `swebench.harness.run_evaluation` re-grading. See `README.md` and `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` for full 3-tier provenance scope and methodological disclosures.

> **Intellectual Property & Three-Tier Verification Boundary**: This Grant-Reviewer Edition preserves **100% of the empirical benchmark verdicts, episode-level SWE-bench root-cause classifications, statistical learning curves, and paired `A/B` telemetry**, while omitting proprietary SAPP kernel source code, internal subcortical equations, and binary connectome payloads (see `NOTICE_PROPRIETARY_IP.md`). All supplied artifact counts and manifest checksums are reconciled in `< 1s` via `python scripts/verify_audit_bundle.py` (**Tier 1 — Internal Bundle Integrity & Accounting Consistency Check**), and all raw unified diffs are published verbatim in `predictions/` for **Tier 2 — Independent Third-Party Patch Evaluation** inside upstream Linux Docker `swebench.harness.run_evaluation` containers (with **Tier 3 — Live Generation Provenance** provided during technical due diligence).

**Evaluation Envelope**:
- **Benchmark**: Public `SWE-bench Lite` (`118` multi-repo instances across `django/django` [68] and `sympy/sympy` [50]; `0.0%` test-oracle access — held-out `test_patch` physically excluded at inference time).
- **Frozen Language Model Backbone**: `Qwen3.5-9B-Q4_K_M` (`0` weight gradient updates, `0` fine-tuning).
- **Hardware & Cost**: Single consumer `AMD Radeon RX 9060 XT` (`16 GiB` VRAM) local workstation; **`$0.00` cloud/API spend**.
- **Repository Evidence Map**:
  - **118-Episode Telemetry & Verdict Ledger**: `reports/sapp_v0_1_2_9_118ep_connectome_provenance.csv` (`118` rows)
  - **20-Instance Paired `A/B` Ledger**: `reports/sapp_v0_1_2_9_slice3_hermetic_ab_paired_20ep.csv` (`20` paired rows)
  - **Verbatim Unified-Diff Submissions**: `predictions/gauntlet_118/*.jsonl` (`118` rows) & `predictions/slice3_hermetic_ab/*.jsonl` (`20 + 20` rows)
  - **Local Post-Hoc Held-Out `F2P` / `P2P` Grading Reports**: `grading_reports/gauntlet_118/*.json` & `grading_reports/slice3_hermetic_ab/*.json`
  - **Connectome State Checksums**: `manifests/connectome_checkpoint_manifest.json` (`SHA-256` progression across all slices)

---

## 1. Executive Summary & Gauntlet Scorecard (118 / 118 Episodes)

SAPP `v0.1.2.9` completed all `118 / 118` scheduled episodes across Slices `3 -> 4 -> 5 -> 6 -> 2 -> 1` in `118,532.05s` (`32.93 hours`) of episode wall time (`6,814` surviving REPL turns / `7,234` authoritative `ACT` emissions + `95` pre-crash aborted turns), emitting `73` blind patches (`61.86%`) and resolving **`35 / 118` (`29.66%`)** on held-out `F2P` + `P2P` tests via the local post-hoc harness (`100%` reconciled across `sapp_v0_1_2_9_118ep_connectome_provenance.csv`, `grading_reports/`, and `predictions/`).

| Slice | Repo Mix | N | `RESOLVED (Official Pass)` | `UNRESOLVED (F2P Fail)` | `REGRESSION (P2P Fail)` | `SCRAM (No Patch)` | Blind Patches Emitted | Resolve Rate | Patch Emission Rate |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Slice 3** | `django/django` (20) | 20 | 3 | 6 | 0 | 11 | 9 | **15.00%** | 45.00% |
| **Slice 4** | `django/django` (20) | 20 | 4 | 10 | 1 | 5 | 15 | **20.00%** | 75.00% |
| **Slice 5** | `django` (19) + `sympy` (1) | 20 | 7 | 8 | 0 | 5 | 15 | **35.00%** | 75.00% |
| **Slice 6** | `sympy` (9) + `django` (9) | 18 | 7 | 4 | 0 | 7 | 11 | **38.89%** | 61.11% |
| **Slice 2** | `sympy/sympy` (20) | 20 | 7 | 5 | 0 | 8 | 12 | **35.00%** | 60.00% |
| **Slice 1** | `sympy/sympy` (20) | 20 | 7 | 4 | 0 | 9 | 11 | **35.00%** | 55.00% |
| **Total** | **68 `django` + 50 `sympy`** | **118** | **35** | **37** | **1** | **45** | **73** | **29.66%** | **61.86%** |

### Key Executive Findings
1. **Multi-Attempt & REM-Wake Recovery (`34.3%` of Passes)**: Among the `35` `RESOLVED` episodes, `23` (`65.7%`) solved in single-attempt `VERIFIED (REPL@T*)`, **`6` (`17.1%`)** recovered via Best-of-2 `VERIFIED (Pass@2-T*)`, and **`6` (`17.1%`)** recovered via `A#3` `VERIFIED (REM-Wake@T*)` after `[SAPP_REM_SLEEP]` consolidated `A#1+A#2` (`django-13660`, `sympy-22005`, `sympy-20212`, `sympy-20442`, `sympy-21379`, `sympy-18621`).
2. **P2P Non-Regression Safety (`112 / 118` = `94.92%` P2P Pass)**: Direct verification against the 118-row CSV confirms **`112 / 118` (`94.92%`)** passed `P2P` (`36` `F2P=PASS`, including `35` `RESOLVED` + `1` `REGRESSION (P2P Fail)`). Exactly **`6` episodes (`5.08%`)** recorded `p2p_status == 'FAIL'`: `1` `REGRESSION (P2P Fail)` (`django__django-14752` in Slice 4, `F2P=PASS / P2P=FAIL`) plus `5` `UNRESOLVED (F2P Fail)` episodes that failed both `F2P` and `P2P` (`django__django-13925`, `django__django-14730`, `django__django-15061` in Slice 4; `django__django-12470`, `django__django-12747` in Slice 5). All `45` `CONSTITUTIONAL SCRAM` rollbacks preserved `0` diff lines and `100%` `P2P=PASS`.
3. **SCRAMs Consume `59.8%` of Gauntlet Wall Time**: The `45` `SCRAM` episodes (`38.1%` of runs) consumed `4,021 / 6,814` (`59.01%`) surviving turns and `70,827.03s / 118,532.05s` (`59.75%`) wall time. A large fraction of these SCRAMs—including cases where Qwen had **already authored the exact fix** (`django-11001`, `11039`, `11815`, `12184`, `12453`, `12497`, `15695`, `15851`, `sympy-20049`, `22840`)—were caused by deterministic Rust engine bugs in `v0.1.2.9` rather than model reasoning failure.
4. **Top `alpha-13.0` Engineering Priorities Identified**:
   - Fix **false `0-HIT` inhibitory taboos** (`@cacheit` unwrapping + per-turn `clear_cache()`, `pytest` hit attribution, removing over-broad `last_runtime_callees`/`stem` triggers, and eliminating self-contradictory `WAKE_PIVOT` vs `taboos`).
   - Expand **spec-contract pytest conflict detection** (`is_intentional_spec_change_pytest_conflict`) + Django `runtests.py` `-x` / `-k` support (`django-15851`, `11815`, `12497`, `15695`, `sympy-16281`, `16503`).
   - Fix **`Band C` 0% guest promotion** (`col.is_guest_slot = false` in `consolidate_pure_3band_episode`) and activate **Tononi `SHY`** (`shy = 0` across all `118` episodes).
   - Fix **Critic & Submit-Gate bugs** (`django-11049`, `sympy-20049`, `django-12983`/`13768`/`14730` post-falsification bypass, `django-13660` 13x false `Self-Contained Assert` blocks, `django-14915` false `Companion Test` blocks).
   - Synchronize **4-layer tool/logit masking** (engine boundary final-32-token mask dropout, `type=`/`'...'` bypass, `pip install` guard, and multi-file edit batching).

---

## 2. Grant-Reviewer Statistical & Emergent-Learning Summary

All metrics below are computed directly from `reports/sapp_v0_1_2_9_118ep_connectome_provenance.csv` (`118` rows) and verified against `grading_reports/`.

### 2.1 Per-Slice Connectome, Arbiter & Learning-Curve Ledger

| Slice | N | `RESOLVED` | `turns` | `ACT`s | Wall Time (s) | `HOT-REWIND` | `COLD-SNAP` | `PARSE_ERR` | `CRITIC` | `REM` | `inst_muts` Sum | `lat_stdp` End (`Delta`) | `engrams` End (`Delta`) | `swr` End | `Wake/Dud` Cum (`Delta`) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---:|---|
| **Slice 3** | 20 | 3 (`15.0%`) | 1,293 | 1,421 | 23,154.55 | 200 | 12 | 3 *(+1)* | 1 | 12 | 19,642 | `152,797` (`+152,797`) | `9` (`+9`) | 43 | `17 / 9` (`+17 / +9`) |
| **Slice 4** | 20 | 4 (`20.0%`) | 1,058 | 1,071 | 17,408.02 | 112 | 3 | 1 | 6 *(+1)* | 8 | 25,824 | `265,132` (`+112,335`) | `23` (`+14`) | 82 | `29 / 16` (`+12 / +7`) |
| **Slice 5** | 20 | 7 (`35.0%`) | 987 | 996 | 16,821.97 | 88 | 1 | 4 | 2 | 7 | 36,856 | `376,812` (`+111,680`) | `38` (`+15`) | 119 | `57 / 28` (`+28 / +12`) |
| **Slice 6** | 18 | 7 (`38.9%`) | 989 | 1,053 | 15,939.11 | 82 | 7 | 2 | 0 | 8 | 35,581 | `505,051` (`+128,239`) | `49` (`+11`) | 157 | `61 / 31` (`+4 / +3`) |
| **Slice 2** | 20 | 7 (`35.0%`) | 1,244 | 1,347 | 22,501.86 | 124 | 14 | 1 | 2 | 11 | 40,889 | `659,772` (`+154,721`) | `61` (`+12`) | 202 | `105 / 52` (`+44 / +21`) |
| **Slice 1** | 20 | 7 (`35.0%`) | 1,243 | 1,346 | 22,706.54 | 81 | 9 | 2 | 5 | 10 | 58,811 | `907,219` (`+247,447`) | `72` (`+11`) | 245 | `155 / 84` (`+50 / +32`) |
| **Total** | **118** | **35 (`29.7%`)** | **6,814** | **7,234** | **118,532.05** | **687** | **46** | **13** *(+1)* | **16** *(+1)* | **56** | **217,603** | **`907,219`** | **`72`** | **245** | **`155 / 84`** |

*(Parenthetical `(+1)` on `PARSE_ERR` and `CRITIC` denotes pre-crash aborted events: `1` `PARSE_ERR` + `6` `HOT-REWIND`s in pre-crash `django__django-11422` [execution telemetry log], and `1` `CRITIC` falsification + `3` `HOT-REWIND`s in pre-crash `django__django-13925` [execution telemetry log]. Totals across all 7,342 recorded steps: `7,328` `ACT`s + `14` `PARSE_ERR`s; `696` `HOT-REWIND`s; `46` `COLD-SNAPBACK`s; `17` `CRITIC` events [`4` `PASSED`, `13` `FALSIFIED`]. Note also `420` `ACT`s evicted by the `46` `COLD-SNAPBACK`s = `7,234 - 6,814`.)*

### 2.2 Per-Repository Comparison (`django/django` vs. `sympy/sympy`)

| Repo | N | `RESOLVED` | `UNRESOLVED (F2P)` | `REGRESSION (P2P)` | `SCRAM` | Resolve Rate | Patch Rate | Turns (`Sum / Min / Med / Mean / Max`) | Wall Time (`Sum / Min / Med / Mean / Max`) | `inst_muts` Sum |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---:|
| **`django/django`** | 68 | 17 | 25 | 1 | 25 | **25.00%** | 63.24% | `3,735` / `14` / `53.5` / `54.93` / `106` | `62,824.81s` / `146.82s` / `915.69s` / `923.89s` / `3,425.00s` | 80,304 |
| **`sympy/sympy`** | 50 | 18 | 12 | 0 | 20 | **36.00%** | 60.00% | `3,079` / `9` / `75.5` / `61.58` / `99` | `55,707.24s` / `223.41s` / `1,021.72s` / `1,114.14s` / `2,933.33s` | 137,299 |

- **Intra-Slice Trajectory Progression on `django/django`**: Resolve rate climbed monotonically across the 4 Django-bearing slices: **`15.00%`** (`3/20`, Slice 3) $\rightarrow$ **`20.00%`** (`4/20`, Slice 4) $\rightarrow$ **`31.58%`** (`6/19`, Slice 5; plus `sympy__sympy-22005` `RESOLVED` = `7/20`) $\rightarrow$ **`44.44%`** (`4/9`, Slice 6; paired with `3/9 = 33.33%` `sympy`).
- **P2P Safety by Repo**: All `50 / 50` (`100%`) `sympy/sympy` episodes passed `P2P`. All `6` `P2P=FAIL` cases occurred in `django/django` (`62 / 68 = 91.18%` P2P pass).

### 2.3 Turn & Wall-Time Distributions by Held-Out Verdict

| Verdict Group | N | Turns (`Sum / Min / Med / Mean / Max`) | % of Total Turns | Wall Time (`Sum / Min / Med / Mean / Max`) | % of Total Time |
|---|---:|---|---:|---|---:|
| **`RESOLVED (Official Pass)`** | 35 | `1,293` / `9` / `30.0` / `36.94` / `84` | 18.98% | `22,559.70s` / `186.93s` / `451.73s` / `644.56s` / `2,140.47s` | 19.03% |
| **`UNRESOLVED (F2P Fail)`** | 37 | `1,447` / `13` / `31.0` / `39.11` / `91` | 21.24% | `24,193.08s` / `146.82s` / `528.95s` / `653.87s` / `1,489.00s` | 20.41% |
| **`REGRESSION (P2P Fail)`** | 1 | `53` / `53` / `53.0` / `53.00` / `53` | 0.78% | `952.24s` / `952.24s` / `952.24s` / `952.24s` / `952.24s` | 0.80% |
| **`SCRAM (No Patch)`** | 45 | `4,021` / `81` / `88.0` / `89.36` / `106` | **59.01%** | `70,827.03s` / `674.94s` / `1,470.42s` / `1,573.93s` / `3,425.00s` | **59.75%** |
| **Overall (118 Gauntlet)** | **118** | **`6,814` / `9` / `56.5` / `57.75` / `106`** | **100.00%** | **`118,532.05s` (`32.93h`) / `146.82s` / `950.47s` / `1,004.51s` / `3,425.00s`** | **100.00%** |

### 2.4 Emergent-Learning, Connectome Plasticity & Telemetry Bottlenecks
1. **Monotonic Hebbian & Episodic Consolidation**:
   - `lat_stdp` grew strictly monotonically from `0` to `907,219` across all `118` episodes (`0` negative deltas; `inst_muts = 217,603`). Note that all `45` `SCRAM` episodes logged `inst_muts = 0` and `bandB = 0`, while non-SCRAM episodes averaged `bandB = 7.49`.
   - `engrams` grew monotonically `0 -> 72` (`+1` on `72` of `73` submitted episodes; only `django__django-15061` in Slice 4 held `engrams` at `21 -> 21` despite `inst_muts = 1,774`).
   - `swr` climbed monotonically `0 -> 245`; `wlat_sleep` equaled `swr` (`1, 4, 7, 8, 9, 10, 13`) on the first `7` episodes prior to the execution telemetry log crash and `swr + 1` on all `111` episodes following resume in execution telemetry log through execution telemetry log.
2. **`Band C` Guest Non-Promotion (`0%` Structural Residency)**:
   - Across all `118` episodes, `bandA` remained pinned at `16`, `cold` ranged `0..7` (ending at `7`), `apop` reached `1`, and `bandC_used` remained trapped at `0..4 / 32` (ending at `2/32` at `sympy__sympy-18621`).
   - Despite `155` cold-vault wakeups (`84` dud evictions; `71/155 = 45.8%` non-dud wakeup rate across Slices 1–6), **zero** woken guests were ever promoted to resident `Band C` slots (`Myelin: 0 | Mitosis: 0 | Rolled: 0` on every slice footer).
3. **Tononi `SHY` Homeostatic Renormalization Dormant (`shy = 0`)**:
   - `shy == 0` on **`118 / 118` (`100%`)** episodes. Lateral STDP accumulated to `907,219` with zero homeostatic renormalization passes.
4. **Gate, Critic & `0-HIT` Friction Breakdown (`7,342` Recorded Steps)**:
   - **Tool Distribution**: `python` (`2,853`, `38.86%`), `view` (`2,132`, `29.04%`), `search` (`1,096`, `14.93%`), `edit` (`674`, `9.18%`), `pytest` (`261`, `3.55%`), `submit` (`192`, `2.62%`), `revert` (`99`, `1.35%`), `git_log` (`21`, `0.29%`), `PARSE_ERR` (`14`, `0.19%`).
   - **Attempt Distribution**: `A#1` (`3,588` turns), `A#2` (`1,985` turns), `A#3` (`1,769` turns).
   - **`119` `SUBMIT BLOCKED` Events**: `Zero Differential Bug Reproduction` (`42`), `ShadowCrucible Regression & REM Gate — Tier-2 Cerebellar Scar` (`28`), `Self-Contained Assert Reproducer Required` (`15`), `Adversarial Crucible Falsifier` (`13`), `Neural Anchor Gate` (`10`), `Companion Test Convention Gate` (`5`), `Guard-Order Invariant` (`3`), `Operator Commutativity` (`1`), `Peer Subclass Symmetry` (`1`), `Subclass Blast-Radius` (`1`).
   - **`51` `zero_hit_taboo = true` Turns**: `21` hard `EDIT_BLOCKED_0HIT_TABOO` rejections + `30` runtime `0 Call Hits` / taboo rewind warnings (with `12` `EDIT_BLOCKED_READONLY_TEST` read-only test-file blocks separated from `0-HIT` taboo, alongside `96` `[SAPP_ARBITER] INHIBITORY_0HIT_TABOO` rewind events).
   - **Pillar VII / Pillar VIII `marginal_utility_label` Calibration Distribution (`7,342` records)**: `SCRAM_EXPLORATION_OR_TRAP` (`4,387`, `59.75%`), `UNRESOLVED_PATCH_DRIFT` (`1,501`, `20.44%`), `POSITIVE_GRADUATION` (`907`, `12.35%`), `PRODUCTIVE_PROBE` (`290`, `3.95%`), `DUPLICATE_SPIN` (`117`, `1.59%`), `PROCESS_CRASH_ABORTED` (`95`, `1.29%`), `FALSE_POSITIVE_SUBMIT_BLOCK` (`20`, `0.27%`), `PARSE_ERROR_REWIND` (`13`, `0.18%`), `FALSIFIED_TRAP_DISCOVERY` (`12`, `0.16%`).

### 2.5 CRC Chain Continuity & Crash/Resume Audit
- **Startup -> Final CRC**: `0xfe35efc9` (execution telemetry log) $\rightarrow$ `0x4adcd10a` (execution telemetry log).
- **Chain Contiguity**: **`92 / 118` (`77.97%`)** episodes satisfy `crc_before[i] == crc_after[i-1]`, including Row 1 against startup `0xfe35efc9`, **all 5 inter-slice restart boundaries**, and **both crash/resume boundaries**:
  1. **Row 8 — `django__django-11422`** (Slice 3 #8): execution telemetry log crashed mid-`A#2` (`exit code -1073740791` foreign Rust panic, `42` pre-crash turns tagged `pre_crash_aborted: true` in pre-resume telemetry); resumed cleanly in execution telemetry log (`0x48532cf5 -> 0x8a14fd45`, `crc_chain_contiguous = true`).
  2. **Row 28 — `django__django-13925`** (Slice 4 #8): execution telemetry log crashed mid-`A#2 T13` (`0xC00000FD` Windows stack overflow during `<tool name="search">`, `53` pre-crash turns tagged `pre_crash_aborted: true` in pre-resume telemetry); resumed cleanly in execution telemetry log (`0xf2ba6530 -> 0x78461fb6`, `crc_chain_contiguous = true`).
- **26 Mid-Chain CRC Discontinuities (`crc_chain_contiguous = false`)**: All `26` occur because `instance_start_crc` (engine boundary) is captured *after* `begin_instance`/Turn-0/failed-attempt ring mutations, while `lat_stdp` remains strictly monotonic across all `26`:
  - **Slice 3 (3)**: `django__django-11999`, `12113`, `12284`.
  - **Slice 4 (4)**: `django__django-14730`, `14752`, `14997`, `15213`.
  - **Slice 5 (3)**: `django__django-13590`, `13964`, `14017`.
  - **Slice 6 (1)**: `sympy__sympy-24066`.
  - **Slice 2 (7)**: `sympy__sympy-19254`, `20442`, `20639`, `21055`, `21612`, `21627`, `21847`.
  - **Slice 1 (8)**: `sympy__sympy-15308`, `15346`, `15678`, `17022`, `17655`, `18057`, `18199`, `18621`.

---

---

## 3. Cross-118 `RESOLVED` Episode Analysis & Verification Friction Taxonomy

### 3.1 Multi-File Sandbox Capability & Empirical Evidence
Across the 118-episode gauntlet, SAPP's transactional workspace overlay natively staged and mounted multi-file patches atomically:
- **`sympy__sympy-15345` (`RESOLVED`, Slice 1 #3)**: Simultaneously staged and graduated a verified **2-file** fix (`sympy/functions/elementary/miscellaneous.py` + `sympy/printing/mathematica.py`).
- **Additional Multi-File Submissions & Active Multi-File Staging**: `django__django-10924` (`fields/__init__.py` + `forms/fields.py` — resolved in Hermetic `Arm B`), `django__django-14999` (`operations/models.py` + `state.py`), and `sympy__sympy-24909` (`prefixes.py` + `quantities.py`) all emitted clean 2-file unified diffs, with `12` total episodes maintaining `>= 2` concurrent staged files during exploration.
- **Sequential Turn Friction Identified in `v0.1.2.9`**: Because `v0.1.2.9` constrained individual edit actions to one file per turn, cross-module refactors experienced intermediate import-order checks between Turn `t` and Turn `t+1`. Resolving this via single-turn atomic multi-file transactions is a primary milestone completed in `v0.1.3.0-alpha.0`.

### 3.2 Why `29.66%` (`35.90%` Post-Percolation) Is a Conservative Lower Bound
Forensic inspection of all `83` non-resolved episodes (§6.2) reveals that on **at least `10` `SCRAM` / `UNRESOLVED` episodes**, the frozen `9B` backbone **had already authored the exact ground-truth Python fix** (`django-11001`, `11039`, `11815`, `12184`, `12453`, `12497`, `15695`, `15851`, `sympy-20049`, `22840`), but deterministic `v0.1.2.9` verification-harness bottlenecks prevented patch graduation and triggered safe zero-diff `CONSTITUTIONAL SCRAM` rollbacks instead:

| Bottleneck Category (`v0.1.2.9` Harness) | Empirical Mechanism Observed in Gauntlet | Representative Affected Episodes | Status in `v0.1.3.0-alpha.0` |
|---|---|---|---|
| **1. Non-Execution & Memoization False Taboos** | Memoized `@cacheit` calls or unbooted Django ORM probes logged `0` target call hits, causing the execution arbiter to lock out the true target method on subsequent retries. | `django-11001`, `11620`, `12184`, `12453`, `14997`, `15213`, `15695`; `sympy-15346`, `17022`, `20049` | **Resolved & Unit-Tested** |
| **2. Legacy Test-Suite Spec Conflicts** | When an issue intentionally changed an output format, CLI argument order, or error hint, pre-existing tests on `base_commit` asserting the old buggy behavior blocked submission under read-only `tests/` rules. | `django-11815`, `12497`, `15695`, `15851`; `sympy-16281`, `16503` | **Resolved & Unit-Tested** |
| **3. Warm-REPL Module & Subclass Cache Staleness** | Persistent Python worker processes occasionally retained stale subclass bases, `__slots__` descriptors, or SQLite state across sequential edits, costing extra diagnostic turns. | `django-11179`, `12286`; `sympy-16106`, `18621`, `20590` | **Resolved & Unit-Tested** |
| **4. Over-Strict Verification Gate Blocks & Critic Noise** | Strict `assert`-reproducer formatting gates delayed valid fixes (`django-13660` blocked `13x` before passing in `A#3`), while noisy adversarial-critic expectations rejected `django-11049` and `sympy-20049`. | `django-11049`, `13660`, `14915`; `sympy-20049` | **Resolved & Unit-Tested** |
| **5. Subcortical Guest-Slot Residency Reset** | Woken cold-storage memory units participated during episodes (`155` wakeups) but reset residency flags at episode boundaries (`bandC_used` `0..4/32`), throttling long-horizon structural capacity. | All `6` slices (`0` permanent guest promotions in `v0.1.2.9`) | **Resolved & Unit-Tested** |

> **Scientific Takeaway for Reviewers**: Even with `Band C` guest promotion throttled and strict verification gates rejecting valid patches into `0`-line `SCRAM`s, SAPP `v0.1.2.9` achieved **`35.90%` (`28 / 78`)** across Slices 5, 6, 2, and 1 with **`94.92%` (`112 / 118`)** `P2P` safety—and **doubled** Slice 3 performance from **`15.00%` (`3 / 20`) to `30.00%` (`6 / 20`, `2.00x`)** in the hermetic seeded `A/B` evaluation (§7) using the **exact same frozen `9B` weights**.

---

## 6. Complete 6-Slice, 118-Episode Ledger & Per-Episode Root-Cause Appendix

### 6.1 Complete `RESOLVED (Official Pass)` Ledger (`35 / 35` Episodes)

| # | Slice | Instance ID | Repo | Trajectory Status | Turns | Wall (s) | Patch | Target File(s) | `bandC` | Arb (`H/C`) / `Crit` / `REM` | Cross-Scan Friction Notes |
|---:|---|---|---|---|---:|---:|---:|---|---:|---|---|
| 1 | S3 | `django__django-11099` | `django` | `VERIFIED (REPL@T16)` | 16t | 369.38 | 4L | `auth/validators.py` | 3/32 | `2/0` / `0` / `0` | 1 `PARSE_ERR` (`T16` hallucinated `<obs>`/`<submit>`); `pytest -k` DB reuse noise. |
| 2 | S3 | `django__django-11179` | `django` | `VERIFIED (REPL@T29)` | 29t | 509.52 | 1L | `models/deletion.py` | 3/32 | `3/0` / `0` / `0` | WarmPy persistent SQLite state broke `T16–T21`, `T26`; `bandC` non-promoted. |
| 3 | S3 | `django__django-11999` | `django` | `VERIFIED (REPL@T28)` | 28t | 535.90 | 7L | `fields/__init__.py` | 3/32 | `0/0` / `0` / `0` | Differential gate failed on mock `Model` (`T19`); forced `revert` (`T24`) + 4 turns. |
| 4 | S4 | `django__django-12286` | `django` | `VERIFIED (REPL@T24)` | 24t | 451.73 | 5L | `checks/translation.py` | 2/32 | `1/0` / `0` / `0` | **11 turns (`T10–T20`)** wasted on stale `WarmPy` `sys.modules` cache. |
| 5 | S4 | `django__django-13660` | `django` | `VERIFIED (REM-Wake@T9)` | 81t | 973.40 | 4L | `commands/shell.py` | 3/32 | `5/0` / `1` / `1` | **13x** false `Self-Contained Assert` submit blocks on exact winning 2L fix. |
| 6 | S4 | `django__django-14580` | `django` | `VERIFIED (REPL@T30)` | 30t | 500.11 | 2L | `migrations/serializer.py` | 3/32 | `3/0` / `0` / `0` | 17 turns post-edit script churn + `PYTEST PATH ERROR` (`T27`). |
| 7 | S4 | `django__django-14915` | `django` | `VERIFIED (REPL@T25)` | 25t | 259.49 | 3L | `forms/models.py` | 2/32 | `0/0` / `0` / `0` | **14 turns (`T11–T24`)** wasted on false `Companion Test` (`auth_tests/test_models.py`). |
| 8 | S5 | `django__django-13158` | `django` | `VERIFIED (REPL@T24)` | 24t | 367.26 | 1L | `models/sql/query.py` | 2/32 | `0/0` / `0` / `0` | Clean 1L `self.combined_queries = ()` fix; `bandC` non-promoted. |
| 9 | S5 | `django__django-13590` | `django` | `VERIFIED (REPL@T30)` | 30t | 528.44 | 11L | `models/sql/query.py` | 2/32 | `1/0` / `0` / `0` | 2x `Zero Differential Bug Reproduction` blocks (`T21`, `T23`). |
| 10 | S5 | `django__django-13658` | `django` | `VERIFIED (REPL@T14)` | 14t | 287.46 | 4L | `management/__init__.py` | 3/32 | `0/0` / `0` / `0` | Clean 14-turn single-attempt solve. |
| 11 | S5 | `django__django-13933` | `django` | `VERIFIED (REPL@T15)` | 15t | 267.24 | 8L | `forms/models.py` | 2/32 | `0/0` / `0` / `0` | Clean 15-turn single-attempt solve. |
| 12 | S5 | `django__django-13964` | `django` | `VERIFIED (REPL@T33)` | 33t | 580.57 | 2L | `db/models/base.py` | 4/32 | `2/0` / `0` / `0` | 1x false `Runtime Callee Mismatch` (`T24`) + 1x dup python (`T17`). |
| 13 | S5 | `django__django-14017` | `django` | `VERIFIED (Pass@2-T24)` | 56t | 1,119.70 | 14L | `models/query_utils.py` | 0/32 | `2/0` / `0` / `0` | A#1 staged 2 files (`query_utils`+`expressions`); A#2 solved in 1 file; 1 `PARSE_ERR` (`A#2 T24`); `bandC` fell to `0/32`. |
| 14 | S5 | `sympy__sympy-22005` | `sympy` | `VERIFIED (REM-Wake@T26)` | 83t | 2,140.47 | 2L | `solvers/polysys.py` | 1/32 | `18/0` / `0` / `1` | 18 hot-rewinds (`_is_univariate` ImportError, read-only test blocks, dup python); solved in `A#3`. |
| 15 | S6 | `sympy__sympy-24066` | `sympy` | `VERIFIED (REPL@T9)` | 9t | 259.01 | 3L | `units/unitsystem.py` | 2/32 | `1/0` / `0` / `0` | 1 truncated `<tool>` hot-rewind (`T9`). |
| 16 | S6 | `sympy__sympy-24152` | `sympy` | `VERIFIED (REPL@T15)` | 15t | 358.32 | 7L | `quantum/tensorproduct.py` | 4/32 | `1/0` / `0` / `0` | 1 false `Runtime Callee Mismatch` (`T5`: `QExpr._eval_args`). |
| 17 | S6 | `sympy__sympy-24213` | `sympy` | `VERIFIED (REPL@T19)` | 19t | 334.48 | 2L | `units/unitsystem.py` | 4/32 | `0/0` / `0` / `0` | Cleanest Slice 6 solve (`0` rewinds). |
| 18 | S6 | `django__django-15400` | `django` | `VERIFIED (REPL@T15)` | 15t | 187.12 | 10L | `utils/functional.py` | 3/32 | `0/0` / `0` / `0` | Clean 15-turn solve (`0` rewinds). |
| 19 | S6 | `django__django-15789` | `django` | `VERIFIED (REPL@T17)` | 17t | 186.93 | 13L | `utils/html.py` | 4/32 | `0/0` / `0` / `0` | Minor `Apical-Basal Surprise Spike` (`T9`). |
| 20 | S6 | `django__django-16046` | `django` | `VERIFIED (Pass@2-T13)` | 39t | 945.67 | 2L | `utils/numberformat.py` | 2/32 | `10/1` / `0` / `0` | A#1 hit 1 cold-snapback + 9x byte-identical python loop. |
| 21 | S6 | `django__django-16139` | `django` | `VERIFIED (Pass@2-T10)` | 36t | 298.75 | 2L | `contrib/auth/forms.py` | 3/32 | `0/0` / `0` / `0` | Clean Pass@2 solve (`0` rewinds). |
| 22 | S2 | `sympy__sympy-20154` | `sympy` | `VERIFIED (Pass@2-T22)` | 56t | 1,461.95 | 21L | `utilities/iterables.py` | 3/32 | `10/0` / `0` / `0` | 10 hot-rewinds (`ALREADY_STAGED`/dup python); 1x `Zero Differential` block (`A#2 T17`). |
| 23 | S2 | `sympy__sympy-20212` | `sympy` | `VERIFIED (REM-Wake@T18)` | 80t | 1,178.01 | 4L | `core/power.py` | 3/32 | `4/0` / `0` / `1` | `@cacheit` on `Pow.__new__`; `test_power.py` conflicts in A#1 resolved in `A#3`. |
| 24 | S2 | `sympy__sympy-20442` | `sympy` | `VERIFIED (REM-Wake@T20)` | 74t | 1,402.86 | 5L | `physics/units/util.py` | 2/32 | `8/1` / `0` / `1` | 6x `ALREADY_STAGED` in `A#2`; 1 cold-snapback; resolved in `A#3`. |
| 25 | S2 | `sympy__sympy-21055` | `sympy` | `VERIFIED (REPL@T17)` | 17t | 245.06 | 29L | `assumptions/refine.py` | 1/32 | `2/0` / `0` / `0` | Clean 17t solve (2 dup/minor hot-rewinds). |
| 26 | S2 | `sympy__sympy-21379` | `sympy` | `VERIFIED (REM-Wake@T30)` | 84t | 1,275.98 | 4L | `polys/polytools.py` | 3/32 | `6/3` / `0` / `1` | `0-HIT` taboo in `A#2 T22` cleared by REM; 3 cold-snapbacks; permissive `continue` fix. |
| 27 | S2 | `sympy__sympy-21614` | `sympy` | `VERIFIED (REPL@T31)` | 31t | 288.10 | 16L | `core/function.py` | 2/32 | `4/0` / `0` / `0` | Submitted without running `pytest` (asserts only). |
| 28 | S2 | `sympy__sympy-21847` | `sympy` | `VERIFIED (REPL@T23)` | 23t | 384.95 | 4L | `polys/monomials.py` | 1/32 | `0/0` / `0` / `0` | Clean 23t solve (`0` rewinds). |
| 29 | S1 | `sympy__sympy-15011` | `sympy` | `VERIFIED (REPL@T34)` | 34t | 378.86 | 11L | `printing/str.py` | 3/32 | `0/0` / `0` / `0` | Hit `Subclass Blast-Radius Gate` (`T32`) editing global `StrPrinter` vs `lambdify.py`. |
| 30 | S1 | `sympy__sympy-15345` | `sympy` | `VERIFIED (Pass@2-T26)` | 56t | 920.88 | 10L | `miscellaneous.py`, `mathematica.py` | 2/32 | `6/0` / `0` / `0` | **2-file simultaneous ShadowCrucible submission**; 6 dup-python hot-rewinds in `A#1`. |
| 31 | S1 | `sympy__sympy-15609` | `sympy` | `VERIFIED (REPL@T26)` | 26t | 462.26 | 2L | `printing/latex.py` | 2/32 | `3/1` / `1` / `0` | False `Runtime Callee Mismatch` (`T17`) + noisy Critic `ShapeError` (`T23`). |
| 32 | S1 | `sympy__sympy-16792` | `sympy` | `VERIFIED (REPL@T35)` | 35t | 390.86 | 10L | `utilities/codegen.py` | 4/32 | `0/0` / `0` / `0` | Compiled Cython inside WarmPy; graduated via Adrenaline overtime `T35`. |
| 33 | S1 | `sympy__sympy-17139` | `sympy` | `VERIFIED (Pass@2-T11)` | 45t | 894.46 | 4L | `simplify/fu.py` | 2/32 | `6/0` / `1` / `0` | 2 positive `FUZZY_RELATIONAL_TRUTH` saves (`A#1 T7`, `A#2 T6`); Critic `PASSED`. |
| 34 | S1 | `sympy__sympy-18189` | `sympy` | `VERIFIED (REPL@T17)` | 17t | 280.02 | 2L | `solvers/diophantine.py` | 3/32 | `0/0` / `1` / `0` | Overcame noisy Critic falsification (`T15`: expected `(3, 2)`). |
| 35 | S1 | `sympy__sympy-18621` | `sympy` | `VERIFIED (REM-Wake@T19)` | 77t | 1,534.50 | 3L | `expressions/blockmatrix.py` | 2/32 | `4/0` / `0` / `1` | Agent manually invoked `importlib.reload` (`A#3 T8/15/17`) to bypass WarmPy staleness. |

---

### 6.2 Per-Episode Root-Cause Appendix: All `83` Non-Resolved Episodes (`37 UNRESOLVED` + `1 REGRESSION` + `45 SCRAM`)

*(All `83 / 83` non-resolved episodes across Slices `3 -> 4 -> 5 -> 6 -> 2 -> 1` are documented individually below.)*

#### Slice 3 Non-Resolved Episodes (`17 / 20`: `6 UNRESOLVED (F2P Fail)` + `11 SCRAM (No Patch)`)

1. **`django__django-10924`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `28t/28 ACT`, `433.11s`, `16L` across `django/db/models/fields/__init__.py` & `django/forms/fields.py`; execution telemetry log `A#1 T1–T28`, `1H`).
   - **Root Cause**: Saved `self._path_callable = self.path; self.path = None` and invoked `self.path(self)` passing `self` as a positional argument, whereas Django `FilePathField(path=callable)` expects a 0-argument callable; T25 synthetic python script masked the bug by defining a 1-arg test callable.
   - **Primary Failure Class**: Semantic Patch Defect (Wrong Callable Arity / Overfitted Repro).

2. **`django__django-11001`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `85t/119 ACT`, `2,093.58s`, `0L`; execution telemetry log `A#1–A#3`, `42` Arbiter `39H/3C`, `1` REM).
   - **Root Cause**: `A#2` applied the exact fix in `SQLCompiler.get_order_by` / `get_extra_select` (`sql_oneline = ' '.join(sql.splitlines())`) and passed `tests/expressions/tests.py`, but synthetic string probes skipped `Query` compilation, triggering `INHIBITORY_0HIT_TABOO` (`A#2 T21`) and REM blacklisting both methods (`22` taboo rewinds in `A#3`).
   - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Poisoning on True Target).

3. **`django__django-11039`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `91t/115 ACT`, `1,470.42s`, `0L`; execution telemetry log `A#1–A#3`, `32` Arbiter `30H/2C`, `1` REM, `5` Endocrine).
   - **Root Cause**: `A#1` and `A#2` staged the exact `sqlmigrate.py::handle` fix (`self.output_transaction = migration.atomic and connection.features.can_rollback_ddl`) and passed `test_commands.py`, but were blocked `5x` by `Zero Differential Bug Reproduction` (default SQLite has `can_rollback_ddl=True`), after which REM tabooed `sqlmigrate.py::handle` and locked out `A#3` (`16` taboo rewinds).
   - **Primary Failure Class**: Engine Bug (Submit Gate False-Block + `0-HIT` Taboo).

4. **`django__django-11049`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `32t/32 ACT`, `438.47s`, `3L` in `django/db/models/fields/__init__.py`; execution telemetry log `A#1 T1–T32`, `2H`, `1` Critic).
   - **Root Cause**: `A#1 T19` staged the correct `DurationField.default_error_messages['invalid']` string, but `[SAPP_CRITIC]` (`A#1 T30`) falsely falsified it with a truncated `Expected: [DD] [[HH:]MM:]ss[.uuuuuu] format.`, coercing `A#1 T31` into stripping the `"'%(value)s' value has an invalid format. It must be in "` prefix.
   - **Primary Failure Class**: Engine Bug (`[SAPP_CRITIC]` False-Positive Falsification).

5. **`django__django-11283`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `88t/118 ACT`, `3,425.00s`, `0L`; execution telemetry log `A#1–A#3`, `45` Arbiter `43H/2C`, `1` `PARSE_ERR`, `1` REM).
   - **Root Cause**: `A#1`/`A#2` edited `0011_update_proxy_permissions.py::update_proxy_model_permissions` without handling duplicate pre-existing permissions; `apps.get_models()` probes omitted proxy models (`0 Call Hits`), causing REM to taboo `update_proxy_model_permissions` and lock `A#3` out (`15+` taboo rewinds).
   - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Poisoning) + Missing Proxy Migration Conflict Logic.

6. **`django__django-11422`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `85t/85 ACT` resumed + `41 ACT / 1 PARSE_ERR` pre-crash, `674.94s`, `0L`; execution telemetry log crashed `exit code -1073740791` mid-`A#2`; execution telemetry log resumed `A#1–A#3`, `3H`, `1` REM).
   - **Root Cause**: Pre-resume crashed on native Rust panic; resumed run searched for nonexistent `get_files_to_watch` and missed `__main__.__file__` / `sys.argv[0]` in `iter_modules_and_files`, while `BaseReloader.run` was tabooed by REM and `StatReloader.__init__` failed `Zero Differential Bug Reproduction`.
   - **Primary Failure Class**: Native Process Crash + Localization Miss + `0-HIT` Taboo.

7. **`django__django-11583`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `17t/17 ACT`, `367.63s`, `12L` in `django/utils/autoreload.py`; execution telemetry log `A#1 T1–T17`, `2H`).
   - **Root Cause**: Added `(FileNotFoundError, ValueError): continue` only to `iter_modules_and_files` / `sys_path_directories` and verified only via a `unittest.mock.patch` script, missing remaining `Path.resolve()` / reloader paths and exact #30647 exception/path handling.
   - **Primary Failure Class**: Incomplete Fix Scope / Shallow Mock Verification.

8. **`django__django-11620`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `85t/85 ACT`, `1,272.45s`, `12L` in `django/urls/converters.py`; execution telemetry log `A#1–A#3`, `12H`, `1` REM).
   - **Root Cause**: `A#1` and `A#2` targeted the true fix site (`django/urls/resolvers.py::RoutePattern.match`), but probes lacking `ROOT_URLCONF` recorded `0 Call Hits`. REM tabooed `RoutePattern.match`, forcing `A#3` (`EDIT BLOCKED [Inhibitory 0-Call-Hit Taboo]`) into `converters.py` (`IntConverter`/`UUIDConverter` raising `Http404` instead of `ValueError`).
   - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Misdirection).

9. **`django__django-11630`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `90t/90 ACT`, `1,133.00s`, `0L`; execution telemetry log `A#1–A#3`, `7H`, `1` REM).
   - **Root Cause**: `A#1`/`A#2` edits to `django/core/checks/model_checks.py::check_all_models` failed `test_model_checks.py` and `ConnectionRouter` probes (`AttributeError`), causing REM to taboo `check_all_models` and lock `A#3` out of the target function.
   - **Primary Failure Class**: Semantic Logic Failure + Engine `0-HIT` Taboo Lockout.

10. **`django__django-11742`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `32t/32 ACT`, `665.24s`, `52L` in `django/db/models/fields/__init__.py`; execution telemetry log `A#1 T1–T32`, `3H`).
    - **Root Cause**: Emitted wrong check ID (`fields.E008` instead of `fields.E009`) and mis-unpacked 2-tuple choices (`group_name, group_choices = choices_group`), measuring `len(display_label)` instead of `len(choice_value)`; `T30` failed (`EXIT 1`), `T31` re-edited, and `T32` bypassed `submit` without re-running tests.
    - **Primary Failure Class**: Semantic Patch Defect + Submit Gate Post-Edit Verification Bypass.

11. **`django__django-11815`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `93t/93 ACT`, `1,876.72s`, `0L`; execution telemetry log `A#1–A#3`, `18H`, `1` REM).
    - **Root Cause**: `A#1–A#3` all authored the exact right `EnumSerializer.serialize` fix (`module.Class['NAME']`), but `tests/migrations/test_writer.py::test_serialize_enums` on `base_commit` asserted the old `Enum('value')` output; ShadowCrucible's read-only `tests/` + Regression Gate forced revert and SCRAM.
    - **Primary Failure Class**: Engine Bug (Spec-Contract Pytest Conflict).

12. **`django__django-11848`** (`slice3`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `20t/20 ACT`, `525.33s`, `10L` in `django/utils/http.py`; execution telemetry log `A#1 T1–T20`, `1H`).
    - **Root Cause**: Hardcoded `1900`/`2000` century offsets (`if year + 2000 > current_year + 50: year += 1900`) and used `datetime.datetime.now()` instead of `today()`/`utcnow()`, breaking century-rollover and mocked `today` tests.
    - **Primary Failure Class**: Semantic Patch Defect (Hardcoded Century Logic).

13. **`django__django-11964`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `94t/94 ACT`, `1,179.23s`, `0L`; execution telemetry log `A#1–A#3`, `11H`, `1` REM).
    - **Root Cause**: Edited `Field.to_python`/`CharField.to_python` (not invoked on `Model(...)` instantiation) instead of `django/db/models/enums.py::Choices.__str__`; `A#3` then hit `INHIBITORY_0HIT_TABOO` on `to_python`.
    - **Primary Failure Class**: Localization Miss + `0-HIT` Taboo.

14. **`django__django-12113`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `106t/106 ACT`, `1,442.68s`, `0L`; execution telemetry log `A#1–A#3`, `5H`, `1` REM).
    - **Root Cause**: Python probes tested `:memory:` SQLite instead of persistent multi-DB file locks (`admin_views.test_multidb`); all `assert` scripts also passed on `base_commit`, blocking `submit` `7x` via `Zero Differential Bug Reproduction`.
    - **Primary Failure Class**: Unreproduced Multi-DB State / Differential Repro Gate Loop.

15. **`django__django-12125`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `94t/94 ACT`, `1,213.12s`, `0L`; execution telemetry log `A#1–A#3`, `2H`, `1` REM).
    - **Root Cause**: Repeatedly edited `Field.deconstruct()` (which already preserves `__qualname__`) instead of `MigrationWriter`/`DeconstructableSerializer` import splitting in `django/db/migrations/serializer.py`, triggering `5x` `Zero Differential Bug Reproduction` blocks.
    - **Primary Failure Class**: Localization Miss.

16. **`django__django-12184`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `83t/94 ACT`, `1,212.64s`, `0L`; execution telemetry log `A#1–A#3`, `3H/1C`, `1` REM).
    - **Root Cause**: `A#1` and `A#2` correctly edited `django/urls/resolvers.py::RegexPattern.match` to omit `None` optional kwargs, but `ROOT_URLCONF` probe errors yielded `0 Call Hits`, causing REM to taboo `RegexPattern.match` and `URLPattern.resolve` and forcing `A#3` into `regex_helper.py::normalize`.
    - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Poisoning on True Target).

17. **`django__django-12284`** (`slice3`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `97t/126 ACT`, `2,316.19s`, `0L`; execution telemetry log `A#1–A#3`, `13H/4C`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `Field.contribute_to_class` edits collided with inherited abstract-model `get_<field>_display` / `partialmethod` descriptor binding (`TypeError: got multiple values for argument 'field'`) and `ALREADY_STAGED` loops until Adrenaline abort.
    - **Primary Failure Class**: Semantic Logic Failure (`partialmethod` / Inheritance) + `ALREADY_STAGED` Churn.

---

#### Slice 4 Non-Resolved Episodes (`16 / 20`: `10 UNRESOLVED` + `1 REGRESSION` + `5 SCRAM`)

18. **`django__django-12497`** (`slice4`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `98t/98 ACT`, `2,346.62s`, `0L`; execution telemetry log `A#1–A#3`, `26H`, `1` REM).
    - **Root Cause**: `A#1–A#3` staged the exact `ManyToManyField("self", ...)` hint fix in `django/db/models/fields/related.py`, but `tests/invalid_models_tests/test_relative_fields.py:L155` asserted the old buggy `ForeignKey("self", ...)` hint; `Tier-2 Cerebellar Scar` blocked `submit` `4x` and `19` `EDIT BLOCKED` rewinds blocked editing the test file.
    - **Primary Failure Class**: Engine Bug (Spec-Contract Pytest Conflict).

19. **`django__django-12700`** (`slice4`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `92t/92 ACT`, `2,072.12s`, `0L`; execution telemetry log `A#1–A#3`, `21H`, `1` REM).
    - **Root Cause**: `A#1` stalled in `11x` `ALREADY_STAGED` loops on `django/views/debug.py::cleanse_setting`; `A#2` hit REM Counterfactual `check_3()` on nested dicts inside lists; `A#3` iterable recursion broke `test_callable_settings` before `callable(cleansed)` checks, forcing `T30` revert.
    - **Primary Failure Class**: Semantic Patch Defect (`CallableSettingWrapper` Recursion) + `ALREADY_STAGED` Churn.

20. **`django__django-12983`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `16t/16 ACT`, `269.83s`, `6L` in `django/utils/text.py`; execution telemetry log `A#1 T1–T16`, `1H`, `1` Critic).
    - **Root Cause**: Used `.replace('_', '')` (deleting internal underscores instead of `strip('-_')`); `[SAPP_CRITIC]` (`A#1 T11`) falsified the patch (`helloworldtest`), yet `submit` at `T16` succeeded with zero intervening edits.
    - **Primary Failure Class**: Semantic Patch Defect + Engine Critic-Bypass Bug.

21. **`django__django-13220`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `57t/57 ACT`, `924.40s`, `5L` in `django/core/exceptions.py`; execution telemetry log `A#1–A#2`, `2H`).
    - **Root Cause**: `A#1`'s structural `error_dict`/`error_list` `__eq__` was blocked twice by REM Counterfactual `check_3()`; `A#2` fell back to `set(self.messages) == set(other.messages)`, discarding field keys, `code`, `params`, and duplicates (also hit false `Companion Test` block on `tests/migrations/test_exceptions.py`).
    - **Primary Failure Class**: Semantic Patch Defect (Set-Collapsed `__eq__`) + Gate Friction.

22. **`django__django-13768`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `22t/22 ACT`, `397.76s`, `4L` in `django/dispatch/dispatcher.py`; execution telemetry log `A#1 T1–T22`, `3H`, `1` Critic).
    - **Root Cause**: Logged `"Signal receiver %r raised an exception"` instead of Django's required `'Error calling %s in Signal.send_robust() (%s)'` (`exc_info=err`); `[SAPP_CRITIC]` (`T14`) falsified the patch, yet `T22` `submit` succeeded with zero edits.
    - **Primary Failure Class**: Spec Message Mismatch + Engine Critic-Bypass Bug.

23. **`django__django-13925`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=FAIL`, `91t/91 ACT` resumed + `53 ACT` pre-crash, `1,047.07s`, `1L` in `django/db/models/options.py`; execution telemetry log `0xC00000FD` crash at `A#2 T13` + `3` pre-crash `HOT-REWIND`s at telemetry trace; execution telemetry log `A#1–A#3`, `4H`, `1` REM).
    - **Root Cause**: Pre-resume crashed on `0xC00000FD` stack overflow during `<tool name="search">`. On resume, REM tabooed `Field.__deepcopy__` and pointed `WAKE_PIVOT` at `Options.setup_pk`; `A#3 T18` set `field.auto_created = False` unconditionally in `setup_pk`, breaking genuine `AutoField`/`OneToOneField` PKs (`P2P=FAIL`) without fixing `Model._check_default_pk`, and submitted without running `pytest`.
    - **Primary Failure Class**: Native `0xC00000FD` Crash + REM Misdirection + Regression (`P2P=FAIL`).

24. **`django__django-14016`** (`slice4`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/84 ACT`, `1,612.38s`, `0L`; execution telemetry log `A#1–A#3`, `9H`, `1` REM).
    - **Root Cause**: Converting list lookups in `Q.__init__` failed `test_iterable_lookup_value`, while skipping lists in `make_hashable` failed `test_hashable.py`. `A#2` touched the true site (`django/utils/tree.py::Node.__deepcopy__`) for `dict_keys` views, but reverted after a buggy self-written assertion.
    - **Primary Failure Class**: Semantic Patch Defect / Premature Revert.

25. **`django__django-14155`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `38t/38 ACT`, `616.74s`, `19L` in `django/urls/resolvers.py`; execution telemetry log `A#1–A#2`, `8H`).
    - **Root Cause**: `ResolverMatch.__init__` concatenated `args + func.args` in reverse order, handled only 1-level `functools.partial` (missing nested `while` unwrapping), and altered `self.func` / `__repr__` / `_func_path` semantics.
    - **Primary Failure Class**: Semantic Patch Defect (Reversed Args / Non-Recursive Partial Unwrap).

26. **`django__django-14730`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=FAIL`, `18t/18 ACT`, `213.01s`, `7L` in `django/db/models/fields/related.py`; execution telemetry log `A#1 T1–T18`, `1H`, `1` Critic).
    - **Root Cause**: Raised `ValueError` unconditionally inside `ManyToManyField.__init__` (`if symmetrical and related_name is not None:`), breaking `related_name='+'` and system-check `fields.E345` contracts (`P2P=FAIL`); `[SAPP_CRITIC]` falsified at `T16`, yet `T18` `submit` succeeded with zero edits.
    - **Primary Failure Class**: Semantic Patch Defect (`P2P=FAIL`) + Engine Critic-Bypass Bug.

27. **`django__django-14752`** (`slice4`, `django/django`) — **`REGRESSION (P2P Fail)`** (`F2P=PASS`, `P2P=FAIL`, `53t/53 ACT`, `952.24s`, `11L` in `django/contrib/admin/views/autocomplete.py`; execution telemetry log `A#1–A#2`, `7H`, `1` Critic `PASSED`).
    - **Root Cause**: Extracted `AutocompleteJsonView.serialize_result`, passing all 18 tests in `test_autocomplete_view.py`, Critic, and `F2P`, but failed a held-out `P2P` test (likely another `admin_views` module or style/flake check—note trailing whitespace on blank docstring line in diff; exact failing test name is off-limits in `report_*.json`). Also hit 9x `Self-Contained Assert` blocks in `A#1` and 1x `Companion Test` block in `A#2`.
    - **Primary Failure Class**: Regressing Side-Effect / Lint (`P2P=FAIL`, `F2P=PASS`).

28. **`django__django-14997`** (`slice4`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `87t/92 ACT`, `1,022.12s`, `0L`; execution telemetry log `A#1–A#3`, `5H/1C`, `1` REM).
    - **Root Cause**: `A#1` probed field-based `UniqueConstraint(fields=...)` instead of expression-based `UniqueConstraint(F(...))`, so `_remake_table` had `0 Call Hits`; REM then falsely tabooed both `_remake_table` and `_unique_sql`, blocking `A#3` from fixing the expression-index constraint path (never ran `tests/schema/tests.py`).
    - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Poisoning on True Target).

29. **`django__django-14999`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `32t/37 ACT`, `411.58s`, `11L` across `migrations/operations/models.py` & `migrations/state.py`; execution telemetry log `A#1 T1–T32`, `1C`).
    - **Root Cause**: Added an unrequested `db_table=None` kwarg to `RenameModel.__init__` / `deconstruct` / `ProjectState.rename_model` instead of checking `if new_model._meta.db_table == old_model._meta.db_table: return` inside `database_forwards`/`database_backwards`.
    - **Primary Failure Class**: Architectural / API Design Mismatch.

30. **`django__django-15061`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=FAIL`, `20t/20 ACT`, `296.44s`, `6L` in `django/forms/widgets.py`; execution telemetry log `A#1 T1–T20`, `0` rewinds; `engrams` `21 -> 21`).
    - **Root Cause**: Deleted `MultiWidget.id_for_label` so it inherited `Widget.id_for_label` (returning `id_`), whereas Django #15061 requires `MultiWidget.id_for_label` to return `''` (empty string, omitting `<label for=...>`), breaking both `F2P` and `P2P` while running only 2 `-k` tests.
    - **Primary Failure Class**: Semantic Patch Defect (`P2P=FAIL`).

31. **`django__django-15202`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `21t/21 ACT`, `466.85s`, `5L` in `django/core/validators.py`; execution telemetry log `A#1 T1–T21`, `2H`).
    - **Root Cause**: Wrapped only the 3rd `urlsplit(value)` call in `URLValidator.__call__` inside `try/except ValueError`, missing earlier `urlsplit(value)` calls triggered by `forms.URLField().clean('////]@N.AN')`; `pytest -k test_url_validator` printed `PASSED (EXIT 0)` on `Found 0 test(s).` (telemetry trace) because engine boundary (`else if ok`) precedes `14680` (`else if zero_collected`) when Django `runtests.py` exits `0` on `0` tests.
    - **Primary Failure Class**: Incomplete Fix Scope + Silent `0-Test` `pytest -k` Pass.

32. **`django__django-15213`** (`slice4`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `83t/86 ACT`, `1,100.27s`, `0L`; execution telemetry log `A#1–A#3`, `8H/1C`, `1` `PARSE_ERR` at telemetry trace, `1` REM).
    - **Root Cause**: `A#2 T23` probe on `ExpressionWrapper.as_sql` crashed on unconfigured Django DB settings (`0 Call Hits`); REM placed `ExpressionWrapper.as_sql` on `INHIBITORY_0HIT_TABOO`, blocking `A#3` (`2x` `EDIT BLOCKED`) from handling `EmptyResultSet`.
    - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo Poisoning on True Target).

33. **`django__django-15320`** (`slice4`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `86t/86 ACT`, `1,473.86s`, `1L` in `django/db/models/expressions.py`; execution telemetry log `A#1–A#3`, `6H`, `1` REM, `1` Critic `PASSED`).
    - **Root Cause**: `A#3` set `self.query.subquery = True` directly in `Subquery.__init__` without `.clone()` (mutating caller's `QuerySet.query`) and dropped the `Subquery.as_sql` handling seen in `A#1`/`A#2`.
    - **Primary Failure Class**: Semantic Patch Defect (Uncloned `query` Mutation + Missing `as_sql` Handling).

---

#### Slice 5 Non-Resolved Episodes (`13 / 20`: `8 UNRESOLVED (F2P Fail)` + `5 SCRAM (No Patch)`)

34. **`django__django-11564`** (`slice5`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `91t/91 ACT`, `948.70s`, `0L`; execution telemetry log, `4H`, `1` REM).
    - **Root Cause**: `A#1`/`A#2` edited `StaticNode.url` / `handle_simple` in `django/templatetags/static.py` but failed to handle `SCRIPT_NAME` prefixing cleanly (`StaticFilesStorage` / `FileSystemStorage` `base_url` via `get_script_prefix()` vs `context.request.META['SCRIPT_NAME']`); REM (telemetry trace) tabooed `StaticNode.url` and redirected `A#3` to `ConfiguredStorage`, where `A#3` hit `Zero Differential Bug Reproduction` (telemetry trace) and SCRAMmed.
    - **Primary Failure Class**: `0-HIT` Taboo Misdirection + Differential Gate Block.

35. **`django__django-12308`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `14t/14 ACT`, `226.92s`, `2L` in `django/contrib/admin/utils.py`; execution telemetry log, `1H`).
    - **Root Cause**: Added `elif hasattr(field, 'prepare_value'): return field.prepare_value(value)` in `display_for_field`, rather than `elif isinstance(field, models.JSONField): ...` with `InvalidJSONInput` fallback; calling `prepare_value` broadly triggers on non-`JSONField` fields with `prepare_value` and mishandles `InvalidJSONInput` / unserializable JSON values.
    - **Primary Failure Class**: Semantic Patch Defect (Over-Broad `hasattr` Guard / Missing `InvalidJSONInput` Handling).

36. **`django__django-12453`** (`slice5`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `82t/82 ACT`, `1,283.01s`, `0L`; execution telemetry log, `11H`, `2` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `A#1` and `A#2` authored the exact `transaction.atomic(using=self.connection.alias)` fix in `BaseDatabaseCreation.deserialize_db_from_string` (`django/db/backends/base/creation.py`) and passed `test_transactiontestcase.py` (telemetry trace) + `test_creation.py` (telemetry trace), but `A#2` was trapped by **`23`** `[Submit Gate Still Locked — Explicit assert Required]` blocks (`14` in telemetry trace, `22` consecutive `T7–T28` across telemetry trace). REM (telemetry trace) then placed `deserialize_db_from_string` on `INHIBITORY_0HIT_TABOO`, blocking `A#3` **`6x`** (telemetry trace) until SCRAM.
    - **Primary Failure Class**: Engine Bug (Submit-Gate `assert` Loop + False `0-HIT` Taboo Lockout).

37. **`django__django-12470`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=FAIL`, `30t/39 ACT`, `906.98s`, `2L` in `django/db/models/sql/compiler.py`; execution telemetry log, `5H/1C`).
    - **Root Cause**: In `SQLCompiler.find_ordering_name` (telemetry trace), replaced `order` with `'DESC' if isinstance(item, OrderBy) and item.descending else 'ASC'` instead of flipping/preserving `order` relative to `default_order` / `descending` (`ASC`/`DESC` inversion on inherited `Meta.ordering` under outer `order_by` / `DESC`), breaking both `F2P` and `P2P` (`P2P=FAIL`).
    - **Primary Failure Class**: Semantic Patch Defect (`P2P=FAIL`, Order Flip Logic).

38. **`django__django-12589`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `54t/54 ACT`, `756.03s`, `5L` in `django/db/models/expressions.py`; execution telemetry log, `2` Critic falsifications).
    - **Root Cause**: `A#1` and `A#2` hit `[SAPP_CRITIC]` (telemetry trace) and `Tier-2 Cerebellar Scar` (telemetry trace); `A#2 T16` then changed `Subquery.get_group_by_cols` to `if not external_cols or any(col.possibly_multivalued for col in external_cols): return [self]`, erroneously grouping constant/uncorrelated subqueries (`not external_cols`) as `[self]` instead of checking `alias` / `Query.set_group_by` `allow_aliases` (`group_by` resolution in `sql/query.py`).
    - **Primary Failure Class**: Semantic Patch Defect (Wrong `Subquery.get_group_by_cols` Condition).

39. **`django__django-12708`** (`slice5`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `90t/90 ACT`, `1,248.29s`, `0L`; execution telemetry log, `12H`, `1` REM).
    - **Root Cause**: `A#1`/`A#2` edited `BaseDatabaseSchemaEditor._delete_composed_index` (`django/db/backends/base/schema.py`) without excluding `index=True` vs `unique=True` properly when both `unique_together` and `index_together` exist (telemetry trace: `Found wrong number (2) of constraints`), while REM (telemetry trace) placed `_delete_composed_index` on `INHIBITORY_0HIT_TABOO`, blocking `A#3` (telemetry trace).
    - **Primary Failure Class**: Semantic Patch Defect + `0-HIT` Taboo Lockout.

40. **`django__django-12747`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=FAIL`, `54t/54 ACT`, `1,177.44s`, `12L` in `django/db/models/deletion.py`; execution telemetry log, `8H`).
    - **Root Cause**: Filtered empty instance sets out of `self.data` (`Collector.delete()`), returning `(0, {})` early, AND in the fast-delete branch checked `len(list(self.data.values())[0]) == 1` while still referencing unbound/stale loop variable `instances` on the next line (`instance = list(instances)[0]`), breaking `Collector.delete()` return/deletion behavior across `F2P` and `P2P` (`P2P=FAIL`).
    - **Primary Failure Class**: Semantic Patch Defect (`P2P=FAIL`, Broken Fast-Delete + Empty `self.data` Handling).

41. **`django__django-12856`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `17t/17 ACT`, `146.82s`, `4L` in `django/db/models/base.py`; execution telemetry log, `0` rewinds).
    - **Root Cause**: `Model._check_constraints` passed `'UniqueConstraint'` instead of `'constraints'` to `cls._check_local_fields(constraint.fields, ...)` (producing `"'UniqueConstraint' refers to..."` instead of Django's `models.E012` `"'constraints' refers to..."` message), and ran outside the `for db in databases:` / `router.allow_migrate_model` loop.
    - **Primary Failure Class**: Spec Message / System-Check Option Mismatch.

42. **`django__django-12908`** (`slice5`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `86t/86 ACT`, `1,146.20s`, `0L`; execution telemetry log, `10H`, `1` REM).
    - **Root Cause**: `A#1`/`A#2` edited `SQLCompiler.get_combinator_sql` (`django/db/models/sql/compiler.py`) instead of guarding `distinct_fields` on `QuerySet.distinct()` (or `QuerySet._combinator_query`); WarmPy probes crashed before executing `get_combinator_sql` (telemetry trace: `0 Call Hits`), so REM (telemetry trace) tabooed `SQLCompiler.get_combinator_sql`, blocking `A#3` `4x` (telemetry trace).
    - **Primary Failure Class**: Localization Miss + `0-HIT` Taboo Lockout.

43. **`django__django-13230`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `67t/67 ACT`, `1,101.93s`, `4L` in `django/utils/feedgenerator.py`; execution telemetry log, `9H`, `1` REM).
    - **Root Cause**: `A#1` and `A#2` edited `django/contrib/syndication/views.py::Feed.get_feed` (the actual missing `comments=self._get_dynamic_attr('item_comments', item)` forwarding site), but hit `Zero Differential Bug Reproduction` (telemetry trace) because `MockRequest` probes crashed; REM (telemetry trace) pivoted `A#3` exclusively onto `django/utils/feedgenerator.py::Atom1Feed.add_item`, leaving `views.py` unpatched.
    - **Primary Failure Class**: REM Misdirection / Incomplete Multi-File Fix (`views.py` Omitted).

44. **`django__django-13265`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `25t/25 ACT`, `410.90s`, `65L` in `django/db/migrations/autodetector.py`; execution telemetry log, `0` rewinds).
    - **Root Cause**: Inside `MigrationAutodetector._generate_added_models`, emitted duplicate/branched `AddIndex` and `AddConstraint` loops inside `if order_with_respect_to:` referencing `order_with_respect_to` field name in `order_index_deps` instead of `'_order'`, and failed to order/gate the standard `AddIndex`/`AddConstraint` operations relative to `AlterOrderWithRespectTo`.
    - **Primary Failure Class**: Semantic Patch Defect (Wrong Dependency Key / Operation Ordering).

45. **`django__django-13448`** (`slice5`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `29t/29 ACT`, `528.95s`, `4L` in `django/db/backends/base/creation.py`; execution telemetry log, `1H`).
    - **Root Cause**: Gated `serialize_db_to_string()` on `if serialize and self.connection.settings_dict['TEST']['MIGRATE']:` without initializing/clearing `_test_serialized_contents` or guarding `deserialize_db_from_string` / `test_migrate_test_setting_false` interaction (`TEST['MIGRATE']` check belongs in `create_test_db` `if serialize and self.connection.settings_dict['TEST']['MIGRATE']:` vs `nodb` / `serialize=False` propagation in `django/db/backends/base/creation.py` & `test/runner.py`; at telemetry trace hit `Zero Differential`, reverted at `T24`, re-edited `T27`, and only ran `-k test_migrate_test_setting_false`).
    - **Primary Failure Class**: Incomplete Fix Scope / Narrow `-k` Test Coverage.

46. **`django__django-13757`** (`slice5`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `93t/93 ACT`, `1,648.66s`, `0L`; execution telemetry log, `4H`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `A#1–A#3` struggled to reconcile `KeyTransformIsNull.as_sqlite` / `as_oracle` (`json.py`) for missing keys (`JSON_TYPE(...) IS NULL`) vs SQL `NULL` / JSON `null` (`test_isnull_key` failed in `A#1 T23/T30` and `A#3 T29/T31`, telemetry trace), while REM (telemetry trace) placed `KeyTransformIsNull.as_oracle` on `INHIBITORY_0HIT_TABOO`.
    - **Primary Failure Class**: Semantic Logic Failure (`JSON_TYPE` vs `HasKey`) + `0-HIT` Taboo.

#### Slice 6 Non-Resolved Episodes (`11 / 18`: `4 UNRESOLVED (F2P Fail)` + `7 SCRAM (No Patch)`)

47. **`sympy__sympy-22840`** (`slice6`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `88t/114 ACT`, `2,055.23s`, `0L`; execution telemetry log `sympy__sympy-22840 A#1–A#3`, `9H/2C`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `A#1` burned 26 turns on 2 cold-snapbacks (`T16->T3`, 0 edits); `A#2` authored a working `excluded_symbols` / `MatrixSymbol` edit passing 42 `test_cse` tests, but was blocked `2x` by `Zero Differential Bug Reproduction` (`A#2 T29, T31`), panicked and reverted (`T32`), and REM misdirected `A#3` into failing `test_cse_MatrixExpr` (`Tier-2 Cerebellar Scar`).
    - **Primary Failure Class**: Engine Friction (`COLD-SNAPBACK` + `Zero Differential` Panic Revert) + Over-Broad Exclusion.

48. **`sympy__sympy-23117`** (`slice6`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `55t/55 ACT`, `829.66s`, `6L` in `sympy/tensor/array/ndim_array.py`; execution telemetry log `sympy__sympy-23117 A#1–A#2`, `1H`).
    - **Root Cause**: `_scan_iterable_shape`'s `f(pointer)` returned `[], ()` (0D scalar shape) instead of `[], (0,)` for empty iterables, breaking `Array([]).shape == (0,)` and nested `Array([[], []]).shape == (2, 0)`, while altering `_check_special_bounds` to mask the scalar shape locally.
    - **Primary Failure Class**: Semantic Patch Defect (`()` vs `(0,)` Empty Array Shape).

49. **`sympy__sympy-23191`** (`slice6`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/102 ACT`, `1,184.64s`, `0L`; execution telemetry log `sympy__sympy-23191 A#1–A#3`, `8H/2C`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `VectorMul` dispatches to `sympy/printing/pretty/pretty.py::PrettyPrinter._print_Mul`, not `sympy/physics/vector/printing.py::VectorPrettyPrinter`. Although REM listed `PrettyPrinter._print_Mul` in `pivots`, `WAKE_PIVOT` and cold-snapbacks anchored `A#3` onto `VectorPrettyPrinter._print_Mul[0-HIT-NEVER-CALLED]`, triggering `7` `INHIBITORY_0HIT_TABOO` blocks until SCRAM.
    - **Primary Failure Class**: Localization Miss + Contradictory `WAKE_PIVOT` / `0-HIT` Taboo Lockout.

50. **`sympy__sympy-23262`** (`slice6`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/92 ACT`, `862.95s`, `0L`; execution telemetry log `sympy__sympy-23262 A#1–A#3`, `1H/1C`, `1` REM).
    - **Root Cause**: Bug lives in `sympy/utilities/lambdify.py::_recursive_to_string` (telemetry trace), not `LambdaPrinter._print_tuple`. `COLD-SNAPBACK T24->T16` erased `A#1`'s single `tuple([1])` repro, and REM consolidated the false `LambdaPrinter._print_tuple` hypothesis, trapping `A#3` until Endocrine abort.
    - **Primary Failure Class**: Localization Miss + `COLD-SNAPBACK` Repro Loss + REM Misdirection.

51. **`sympy__sympy-24102`** (`slice6`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `67t/67 ACT`, `985.08s`, `2L` in `sympy/parsing/mathematica.py`; execution telemetry log `sympy__sympy-24102 A#1–A#2`, `4H`, `0` `PARSE_ERR`).
    - **Root Cause**: After mistakenly keeping `\d` in negated `[^\W\d_]` regexes (breaking `Log2`), `A#2 T24` narrowed `MathematicaParser._literal` to `r"[A-Za-z\u0370-\u03ff][A-Za-z0-9\u0370-\u03ff]*"` (ASCII + basic Greek only), failing held-out `F2P` non-Greek Unicode identifiers.
    - **Primary Failure Class**: Semantic Patch Defect (Incomplete Unicode Character Class).

52. **`sympy__sympy-24909`** (`slice6`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `88t/88 ACT`, `1,489.00s`, `16L` across `sympy/physics/units/prefixes.py` & `quantities.py`; execution telemetry log `sympy__sympy-24909 A#1–A#3`, `3H`, `1` REM).
    - **Root Cause**: `A#3` unconditionally deleted `if fact == 1: return 1` in `Prefix.__mul__` instead of scoping it to `Prefix * Prefix` cancellation (`milli * kilo == 1`), breaking unit-factor cancellation when `fact == 1`.
    - **Primary Failure Class**: Semantic Patch Defect (Unscoped Removal of `fact == 1` Guard).

53. **`django__django-15388`** (`slice6`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `87t/87 ACT`, `1,153.64s`, `0L`; execution telemetry log `django__django-15388 A#1–A#3`, `5H` + `1` `EDIT REJECTED` OBS, `1` REM).
    - **Root Cause**: Missed `django/template/autoreload.py::template_changed()` (returning `True` when `BASE_DIR` is in `TEMPLATES[0]['DIRS']`); `A#2` invented `DjangoTemplates.reload()` (blocked by `Zero Differential`) and REM locked `A#3` onto `EngineHandler.templates` until SCRAM.
    - **Primary Failure Class**: Localization Miss + REM Misdirection.

54. **`django__django-15695`** (`slice6`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `86t/86 ACT`, `1,513.04s`, `0L`; execution telemetry log `django__django-15695 A#1–A#3`, `18H` + `1` `EDIT REJECTED`, `1` REM).
    - **Root Cause**: `A#1`/`A#2` edited the true site (`django/db/migrations/operations/models.py::RenameIndex.database_backwards`), hitting `tests/migrations/test_operations.py:L2988` (`assertNumQueries(0)`) read-only test conflict; because `pytest` runs outside WarmPy's profiler, REM marked `RenameIndex.database_backwards` as `0-HIT`, triggering **9 `INHIBITORY_0HIT_TABOO` hot-rewinds** in `A#3`.
    - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo False-Positive + Read-Only Test Conflict).

55. **`django__django-15851`** (`slice6`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `99t/99 ACT`, `1,952.30s`, `0L`; execution telemetry log `django__django-15851 A#1–A#3`, `15H`, `1` REM).
    - **Root Cause**: `A#1–A#3` authored the **100% exact fix** in `django/db/backends/postgresql/client.py::settings_to_cmd_args_env` (`args.extend(parameters)` before `dbname`), but `tests/dbshell/test_postgresql.py::test_parameters` asserted the old buggy `["psql", "dbname", "--help"]` order; `Tier-2 Cerebellar Scar` blocked `submit` **`6` times** in `A#3` (`T22, T26, T28, T31, T34, T37`, `L5946–L5996`), alongside **`12` read-only test-file block turns** across `A#1–A#3` (`1` in `A#1`, `5` in `A#2`, `6` in `A#3`; `16` `[SAPP_ARBITER]`/`[SAPP_REPL]` log lines total).
    - **Primary Failure Class**: Engine Bug (Spec-Contract Pytest Conflict).

56. **`django__django-15996`** (`slice6`, `django/django`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `20t/20 ACT`, `214.27s`, `19L` in `django/db/migrations/serializer.py`; execution telemetry log `django__django-15996 A#1 T1–T20`, `0` rewinds).
    - **Root Cause**: `EnumSerializer.serialize` emitted invalid Python `"re.RegexFlag['IGNORECASE | UNICODE']"` (`KeyError` on `eval`) instead of `" | ".join(f"{module}.{enum_class.__qualname__}[{f!r}]" ...)`, and accessed `"|" in self.value.name` unsafely when `.name` is `None`.
    - **Primary Failure Class**: Semantic Patch Defect (Un-`eval`ed Serialized String).

57. **`django__django-16400`** (`slice6`, `django/django`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `81t/86 ACT`, `1,129.02s`, `0L`; execution telemetry log `django__django-16400 A#1–A#3`, `6H/1C`, `1` REM).
    - **Root Cause**: Abandoned the true target (`django/contrib/auth/management/__init__.py::create_permissions`) after a `T9` `NameError` rejection in `A#2`; REM consolidated `A#1`'s bogus `ConnectionRouter.allow_migrate` `return db` hypothesis and tabooed `allow_migrate_model`, trapping `A#3` in `4x` `Explicit assert Required` loops.
    - **Primary Failure Class**: `NameError` Gate Deterrence + REM Misdirection.

---

#### Slice 2 Non-Resolved Episodes (`13 / 20`: `5 UNRESOLVED (F2P Fail)` + `8 SCRAM (No Patch)`)

58. **`sympy__sympy-16988`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `94t/94 ACT`, `2,087.20s`, `0L`; execution telemetry log `sympy__sympy-16988 A#1–A#3`, `11H`, `1` REM).
    - **Root Cause**: Treated `Intersection({1}, {1}, {x})` solely as duplicate-set removal (`dict.fromkeys` -> `TypeError: unhashable type: 'set'`), never implementing the `Piecewise(({1}, Eq(x, 1)), (S.EmptySet, True))` return in `_handle_finite_sets`.
    - **Primary Failure Class**: Semantic Logic Failure (Missing `Piecewise` Return).

59. **`sympy__sympy-18698`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/103 ACT`, `1,956.66s`, `0L`; execution telemetry log `sympy__sympy-18698 A#1–A#3`, `11H/2C`, `1` REM).
    - **Root Cause**: Hit 2 large `COLD-SNAPBACK`s in `A#1` (`5,289t` & `11,451t` evicted), then explicitly rejected combining coprime same-multiplicity factors in `sqf_list` (`"mathematically INCORRECT"`) and chased `_sorted_factors` ordering across `A#2`–`A#3` instead of `dup_sqf_list` / `dmp_sqf_list`.
    - **Primary Failure Class**: Mathematical Spec Misinterpretation + `COLD-SNAPBACK` Thrash.

60. **`sympy__sympy-18835`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `96t/96 ACT`, `2,933.33s`, `0L`; execution telemetry log `sympy__sympy-18835 A#1–A#3`, `21H`, `1` REM).
    - **Root Cause**: `uniq(seq, result=None)` mutation checks broke generators without `__len__`, broke unhashable mixed inputs (`except TypeError` re-iterated `seq`), and looped in `21` hot-rewinds (`ALREADY_STAGED_IN_SHADOWCRUCIBLE`) until Adrenaline abort.
    - **Primary Failure Class**: Semantic Patch Defect (`len(seq)` / `TypeError` Re-Iteration) + `ALREADY_STAGED` Thrash.

61. **`sympy__sympy-19007`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `97t/97 ACT`, `1,689.98s`, `0L`; execution telemetry log `sympy__sympy-19007 A#1–A#3`, `8H`, `1` Critic `FALSIFIED`, `1` REM).
    - **Root Cause**: `A#1` broke concrete `C[1, 0]` indexing; `A#2` failed `pytest test_blockmatrix.py::test_blockcut` and was falsified by `[SAPP_CRITIC]` (`A#2 T31`: expected `'(C)[i, 0]'`); `A#3` broke concrete `C[0, 0]` by returning `MatrixElement(self, i, j)` unconditionally.
    - **Primary Failure Class**: Semantic Patch Defect (Symbolic vs Concrete `BlockMatrix._entry`).

62. **`sympy__sympy-19254`** (`slice2`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `56t/64 ACT`, `992.34s`, `44L` in `sympy/polys/factortools.py`; execution telemetry log `sympy__sympy-19254 A#1–A#2`, `2H/2C`).
    - **Root Cause**: Knuth-Cohen bound symbol had `0` repo hits; 9B model invented wrong formula `2**n * a` (`dup_zz_knuth_cohen_bound` / `dmp_zz_knuth_cohen_bound`) and wrote self-asserts validating `2**n * max_norm == 16`, passing existing `test_factortools.py` (`mignotte_bound` only).
    - **Primary Failure Class**: Domain Formula Fabrication (`2**n * a` Placeholder).

63. **`sympy__sympy-19487`** (`slice2`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `20t/20 ACT`, `225.19s`, `5L` in `sympy/functions/elementary/complexes.py`; execution telemetry log `sympy__sympy-19487 A#1 T1–T20`, `0` rewinds).
    - **Root Cause**: `sign._eval_rewrite_as_Abs` returned `self` (`sign(0)`) instead of `0` when `arg.is_zero` and returned `arg / Abs(arg)` without handling `Piecewise` / `0` evaluation under `.subs(x, 0)`.
    - **Primary Failure Class**: Semantic Patch Defect (`sign(0)` / `Piecewise` Contract).

64. **`sympy__sympy-20049`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `90t/90 ACT`, `1,603.87s`, `0L`; execution telemetry log `sympy__sympy-20049 A#1–A#3`, `12H`, `1` Critic `FALSIFIED`, `1` REM).
    - **Root Cause**: `A#2` fixed `Point.vel` and passed `7 / 7` `test_point.py` tests (`A#2 T24`), then **`[SAPP_CRITIC]` (`A#2 T25`) falsely falsified it** against an inverted position expectation (`Expected q(t)*A.x + 2*q(t)*A.y, got Derivative(q(t), t)*...`). REM then placed a false `0-HIT` taboo on `Point.vel`, locking `A#3` out (`INHIBITORY_0HIT_TABOO`) until SCRAM.
    - **Primary Failure Class**: Engine Bug (False `[SAPP_CRITIC]` Rejection + False `0-HIT` Taboo).

65. **`sympy__sympy-20322`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `82t/82 ACT`, `1,105.23s`, `0L`; execution telemetry log `sympy__sympy-20322 A#1–A#3`, `4H`, `1` REM).
    - **Root Cause**: `A#1`/`A#2` edited `sympy_parser.flatten` and `A#3` followed REM to `ceiling._eval_simplify` (`integers.py`), missing where `sympify(..., evaluate=False)` / `ceiling` expansion distributes coefficients during `simplify`.
    - **Primary Failure Class**: Localization Miss.

66. **`sympy__sympy-20590`** (`slice2`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `51t/51 ACT`, `1,029.08s`, `1L` in `sympy/core/_print_helpers.py`; execution telemetry log `sympy__sympy-20590 A#1–A#2`, `6H`, `1` `PARSE_ERR`).
    - **Root Cause**: Inverted the issue requirement completely: instead of adding `__slots__ = ()` to `Printable` to eliminate `Symbol('s').__dict__`, `A#2` added `__slots__ = ('__dict__',)` and asserted `hasattr(s, '__dict__')`, cementing the exact bug reported.
    - **Primary Failure Class**: Inverted Spec Goal (`__slots__ = ('__dict__',)`).

67. **`sympy__sympy-20639`** (`slice2`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `31t/31 ACT`, `603.41s`, `2L` in `sympy/printing/pretty/pretty.py`; execution telemetry log `sympy__sympy-20639 A#1 T1–T31`, `2H`).
    - **Root Cause**: Checked `d.is_Rational` instead of `e.is_Rational` / `d.is_Integer` on `n, d = fraction(e)` in `PrettyPrinter._print_Pow` (failing on symbolic rational/negative/float exponent cases; hit false `Runtime Callee Mismatch` at `T9` and ran only 1 of 141 `test_pretty.py` tests).
    - **Primary Failure Class**: Semantic Patch Defect (`d.is_Rational` vs `e.is_Rational`) + Shallow `-k` Verification.

68. **`sympy__sympy-21171`** (`slice2`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `13t/13 ACT`, `223.41s`, `7L` in `sympy/printing/latex.py`; execution telemetry log `sympy__sympy-21171 A#1 T1–T13`, `0` rewinds).
    - **Root Cause**: In `LatexPrinter._print_SingularityFunction(self, expr, exp=None)`, overwrote `power` with `exp` (`if exp is not None: ... % (shift, exp)`) instead of wrapping `(tex)^{exp}` (`{\left({\left\langle x - 4 \right\rangle}^{5}\right)}^{3}`), without asserting exact output strings.
    - **Primary Failure Class**: Semantic Patch Defect (Overwrote `power` with `exp`).

69. **`sympy__sympy-21612`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/92 ACT`, `1,111.96s`, `0L`; execution telemetry log `sympy__sympy-21612 A#1–A#3`, `9H/2C`, `1` REM).
    - **Root Cause**: Host Python 3.12 `antlr4-python3-runtime==4.13.2` failed ATN deserialization of SymPy's pre-generated `_antlr/latexlexer.py` (`LaTeXLexer = None`). Agent burned all 3 attempts trying unmasked `pip install antlr4`/`antlr4-tools` (`A#3`), hitting 5 `ast_audit` `SYNTAX` rejections on `LaTeX.g4`, and timing out on `antlr4` CLI, never reaching `convert_frac`.
    - **Primary Failure Class**: Host Environment Dependency Mismatch + Unmasked `pip` / Non-`.py` `ast.parse`.

70. **`sympy__sympy-21627`** (`slice2`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `81t/113 ACT`, `703.29s`, `0L`; execution telemetry log `sympy__sympy-21627 A#1–A#3`, `4H/4C`, `1` REM).
    - **Root Cause**: Reproduced `RecursionError` on `cosh(acos(-i + acosh(-g + i))).is_zero` in `A#2`/`A#3`, but suffered `4` `COLD-SNAPBACK`s (up to `7,634t` evicted) and degenerated into `search` token loops on `expr.py` (`def\nproperty`) without inspecting `cosh._eval_is_zero`/`_eval_is_real` vs `acos` recursion.
    - **Primary Failure Class**: Search/Snapback Thrash (0 Edits).

---

#### Slice 1 Non-Resolved Episodes (`13 / 20`: `4 UNRESOLVED (F2P Fail)` + `9 SCRAM (No Patch)`)

71. **`sympy__sympy-15308`** (`slice1`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `62t/62 ACT`, `889.79s`, `3L` in `sympy/printing/latex.py`; execution telemetry log `sympy__sympy-15308 A#1–A#2`, `4H`).
    - **Root Cause**: Added `LatexPrinter._print_Trace` emitting `\operatorname{Tr}\left(%s\right)` instead of SymPy's expected `\mathrm{Tr}\left(%s\right)` (only asserted substring checks, `pytest -k Trace` matched 0 tests, `test_issue_8470` pre-existing failure noise).
    - **Primary Failure Class**: Output Format Convention Mismatch (`\operatorname{Tr}` vs `\mathrm{Tr}`).

72. **`sympy__sympy-15346`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `84t/122 ACT`, `1,926.02s`, `0L`; execution telemetry log `sympy__sympy-15346 A#1–A#3`, `12H/3C`, `1` REM).
    - **Root Cause**: `trigsimp()` defaults to `futrig()`, not `@cacheit`-decorated `__trigsimp` (`trigsimp.py:935`). `A#1` edited `__trigsimp`, logging `0` call hits; REM tabooed `("__trigsimp")` while `WAKE_PIVOT` pointed `A#3` right back to `__trigsimp[0-HIT-NEVER-CALLED]`, causing `3x` `INHIBITORY_0HIT_TABOO` blocks + `2` cold-snapbacks (`A#3`).
    - **Primary Failure Class**: Engine Bug (`@cacheit` / `0-HIT` Taboo + Contradictory `WAKE_PIVOT`).

73. **`sympy__sympy-15678`** (`slice1`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `19t/27 ACT`, `500.87s`, `22L` in `sympy/geometry/util.py`; execution telemetry log `sympy__sympy-15678 A#1 T1–T19`, `1H/1C`).
    - **Root Cause**: In `idiff(eq, y, x, n=1)`, `if is_sequence(y):` ran before `elif isinstance(y, AppliedUndef):` (crashing on sequences of `AppliedUndef` like `[f(x), g(x)]`), unhandled secondary `AppliedUndef`s remained, and `T17` failed to re-test `f(x)*exp(f(x)) - x*exp(x)` after `T16` edit.
    - **Primary Failure Class**: Semantic Patch Defect (Guard Order + Incomplete `AppliedUndef` Handling).

74. **`sympy__sympy-16106`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `99t/99 ACT`, `1,048.24s`, `0L`; execution telemetry log `sympy__sympy-16106 A#1–A#3`, `12H`, `1` REM).
    - **Root Cause**: Default `mathml(IndexedBase(a)[b])` (`printer='content'`) already succeeded on `base_commit`, so `Zero Differential Bug Reproduction` blocked `submit` `4x` because presentation mode wasn't probed; `A#1`/`A#2` churned on `WarmPy` `NameError`/`MRO_HALLUCINATION`/`SELF_IMPORT_NOOP`, and `A#3` hit `0-HIT` taboo on `MathMLPresentationPrinter.mathml_tag`.
    - **Primary Failure Class**: Unreproduced Input Mode + `WarmPy` Subclass/`MRO` & `0-HIT` Taboo Churn.

75. **`sympy__sympy-16281`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `90t/90 ACT`, `2,023.49s`, `0L`; execution telemetry log `sympy__sympy-16281 A#1–A#3`, `8H`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `test_pretty_product` asserted pre-change box dimensions (`SPEC-UPDATE LITERAL CONFLICT` `3x`); oscillating between old `test_pretty.py` literals and new `Product` layout triggered 4 truncated `<tool>` rewinds + 1 degenerate Unicode `PARSE_ERR` (`A#3 T19`) + Adrenaline aborts.
    - **Primary Failure Class**: Spec-Contract Pytest Conflict + Token Degeneration.

76. **`sympy__sympy-16503`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `92t/105 ACT`, `2,520.12s`, `0L`; execution telemetry log `sympy__sympy-16503 A#1–A#3`, `4H/1C`, `1` REM).
    - **Root Cause**: `_print_Sum` baseline calculation broke `test_pretty_sum` (`SPEC-UPDATE LITERAL CONFLICT` `3x`) and `test_issue_8292` (`Tier-2 Cerebellar Scar` block at `A#2 T30`), while `A#3` shifted `+ 3` to the bottom line instead of aligning with `x`.
    - **Primary Failure Class**: Spec-Contract Pytest Conflict + Wrong Pretty-Printer Baseline Math.

77. **`sympy__sympy-17022`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `87t/100 ACT`, `1,014.36s`, `0L`; execution telemetry log `sympy__sympy-17022 A#1–A#3`, `4H/1C`, `1` REM).
    - **Root Cause**: `lambdify(A, A + Identity(n))` dispatches to `NumPyPrinter`/`PythonCodePrinter` (`pycode.py`), not `LambdaPrinter` (`lambdarepr.py`). REM tabooed `LambdaPrinter._print_Identity` (`0-HIT`) while emitting a self-contradictory `WAKE_PIVOT` pointing `A#3` right back to `lambdarepr.py::_print_Identity` -> `4` consecutive `INHIBITORY_0HIT_TABOO` blocks (`A#3 T22–T25`).
    - **Primary Failure Class**: Engine Bug (`0-HIT` Taboo + Self-Contradictory `WAKE_PIVOT`).

78. **`sympy__sympy-17630`** (`slice1`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `33t/33 ACT`, `685.86s`, `14L` in `sympy/matrices/expressions/blockmatrix.py`; execution telemetry log `sympy__sympy-17630 A#1 T1–T33`, `1H`, `1` Critic `FALSIFIED`).
    - **Root Cause**: `_blockmul` indexed `ZeroMatrix(self.blocks[i, j].rows, other.blocks[i, j].cols)` instead of `self.rowblocksizes[i]` / `other.colblocksizes[j]` (failing Critic `T28` `ShapeError` on non-square blocks), `BlockMatrix.__new__` accessed `.rows`/`.cols` on scalar `Zero`, and `T33` submitted after `T30–T31` edits without re-running `python` or `pytest`.
    - **Primary Failure Class**: Semantic Patch Defect (Block Sizing) + Post-Critic Unverified Submit.

79. **`sympy__sympy-17655`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `93t/93 ACT`, `1,492.71s`, `0L`; execution telemetry log `sympy__sympy-17655 A#1–A#3`, `3H`, `1` REM).
    - **Root Cause**: `sympify(2.0) * Point(1, 1)` calls `Float.__mul__` -> `Mul(2.0, Point2D(1, 1))`; `A#1` added `__rmul__` (never called) and hit `Companion Test` block; `A#2`/`A#3` edited `Point.__add__` for `Mul`, mis-unpacking `other.as_coeff_mul()` (`coeff` dropped, returning `Point2D(1, 1)` instead of `Point2D(2.0, 2.0)`).
    - **Primary Failure Class**: Semantic Logic Failure (`as_coeff_mul` / `_op_priority`).

80. **`sympy__sympy-18057`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `97t/97 ACT`, `1,920.82s`, `0L`; execution telemetry log `sympy__sympy-18057 A#1–A#3`, `7H`, `1` REM).
    - **Root Cause**: `A#1` used chained comparison `Symbol('x') == C() == False`; `A#2` asserted `Symbol('x') == C()` should raise `SympifyError`; `A#3` followed REM's correct `isinstance(a, string_types)` `sympify` fix (`T26`/`T32` succeeded functionally), yet self-written `A#3` tests still asserted `SympifyError` on `==` (`T22`/`T27`) and hit pre-existing `test_sympify_factorial` noise, aborting Adrenaline without submitting.
    - **Primary Failure Class**: Self-Written Assertion Inversion.

81. **`sympy__sympy-18087`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `88t/112 ACT`, `1,951.64s`, `0L`; execution telemetry log `sympy__sympy-18087 A#1–A#3`, `2H/2C`, `1` `PARSE_ERR`, `1` REM).
    - **Root Cause**: `trigsimp(cos(x) + sqrt(sin(x)**2))` simplifies via `TR10i`, not `TR8`; `A#1` made 0 edits (2 cold-snapbacks), while `A#2`/`A#3` edited `TR8` in `fu.py`, failing `Zero Differential Bug Reproduction` (`A#3 T18`) until Adrenaline abort.
    - **Primary Failure Class**: Localization Miss (`TR8` vs `TR10i`).

82. **`sympy__sympy-18199`** (`slice1`, `sympy/sympy`) — **`UNRESOLVED (F2P Fail)`** (`F2P=FAIL`, `P2P=PASS`, `27t/27 ACT`, `449.38s`, `6L` in `sympy/ntheory/residue_ntheory.py`; execution telemetry log `sympy__sympy-18199 A#1 T1–T27`, `0` Arbiter, `1` Critic).
    - **Root Cause**: Placed `if a % p == 0:` in `nthroot_mod` *below* `if not isprime(p): raise NotImplementedError(...)` (missing composite `p` when `a % p == 0`) and left `_nthroot_mod1` unguarded if invoked directly.
    - **Primary Failure Class**: Semantic Patch Defect (Guard Placement / `_nthroot_mod1` Scope).

83. **`sympy__sympy-18532`** (`slice1`, `sympy/sympy`) — **`SCRAM (No Patch)`** (`P2P=PASS`, `82t/82 ACT`, `1,421.40s`, `0L`; execution telemetry log `sympy__sympy-18532 A#1–A#3`, `4H`, `1` REM).
    - **Root Cause**: `Basic.atoms()` edits in `sympy/core/basic.py` crashed inside `@cacheit` (`sympy/core/cache.py:96`) when `preorder_traversal` yielded non-`Basic`/leaf items without `isinstance(expr, Basic) and not expr.args` guards; `A#2` also hit `4` `SyntaxError` hot-rewinds (`1.atoms()`), and truncated `cache.py:96` tracebacks caused repeated revert-and-SCRAM loops.
    - **Primary Failure Class**: Semantic Patch Defect (`Basic.atoms` Guard) + Truncated `@cacheit` Traceback.


---

## 7. Single-Binary Hermetic Slice 3 Seeded `A/B` Test-Time Learning Experiment (execution telemetry log — Completed `2026-11-24`)

### 7.1 Experimental Controls & Zero-Contamination Lineage Check
- **Binary & Model Identity**: Exact frozen `SAPP v0.1.2.9` evaluation binary + frozen `Qwen3.5-9B-Q4_K_M.gguf` on local `ROCm0` (`AMD Radeon RX 9060 XT`, `16 GiB` VRAM, `$0.00` cloud spend).
- **Target Slice**: `swebench_lite_slice3_20.jsonl` (`20` blind `django/django` instances, `test_patch` physically withheld during inference).
- **Arm A (Cold Blank Baseline)**: `0` prior engrams (`CRC 0xfe35efc9 -> 0x46d589ca`, execution telemetry log + execution telemetry log).
- **Arm B (Slices 4–6 Structural Connectome Seed)**: Initialized from `sapp_cortical_ring_v0_1_2_9_after_slice6_multirepo.sappneuro` (`CRC 0x2a94916e -> 0x322e8c25`, execution telemetry log). Internal checkpoint lineage & accounting check confirmed **100% zero Slice-3 contamination**: all active subcortical structural units in the seed checkpoint originated strictly from Slices 4–6 (`django` + `sympy` episodes disjoint from Slice 3), and **`0`** text or diff playbooks were injected into context.

### 7.2 Aggregate Head-to-Head `A/B` Telemetry

| Metric | Arm A (Cold `0`-Engram Baseline) | Arm B (Seeded Slices 4–6 Connectome) | Causal Delta |
|---|---:|---:|---:|
| **Held-Out `RESOLVED` (`F2P=PASS` & `P2P=PASS`)** | **`3 / 20` (`15.00%`)** | **`6 / 20` (`30.00%`)** | **`+3` instances (`2.00x` / `+15.00` pp)** |
| **Paired Regressions (`Arm A PASS -> Arm B FAIL`)** | — | **`0 / 3` (`0.00%`)** | **`100%` win retention (`0` losses)** |
| **Emitted Patch Precision (`RESOLVED / Emitted`)** | `3 / 9` (`33.33%`) | **`6 / 10` (`60.00%`)** | **`+26.67` pp (`1.80x` precision)** |
| **False-Positive Emitted Patches (`UNRESOLVED`)** | `6 / 20` (`30.00%`) | **`4 / 20` (`20.00%`)** | **`-33.3%` defective emissions** |
| **Pristine Constitutional SCRAMs (`0L` Rollback)** | `11 / 20` (`55.00%`) | `10 / 20` (`50.00%`) | `-1` net SCRAM |
| **Held-Out `PASS_TO_PASS` (`P2P`) Safety** | **`20 / 20` (`100.00%`)** | **`20 / 20` (`100.00%`)** | **`0.00%` regressions in both arms** |
| **Arbiter Interventions (`Hot Rewinds / Cold Snapbacks`)** | `200 H / 12 C` (`212` total) | **`164 H / 6 C` (`170` total)** | **`-18.0%` rewinds / `-50.0%` snapbacks** |
| **Total Slice Wall Time** | `23,154.55s` (`6.43h`) | **`22,351.90s` (`6.21h`)** | **`-802.65s` (`-13.4` min faster)** |
| **Connectome Plasticity (`lat_stdp` / `engrams`)** | `0 -> 152,797` / `0 -> 9` | `505,051 -> 646,700` (`+141,649`) / `49 -> 56` | Continuous plastic adaptation |

### 7.3 Paired 20-Instance Trajectory & Verdict Matrix (`Arm A` vs. `Arm B`)

| # | Instance ID | Arm A Status & Verdict | Arm B Status & Verdict | Paired Shift & Causal Notes |
|---:|---|---|---|---|
| 1 | `django__django-10924` | `VERIFIED@T28` (`28t`, `16L`, `433.1s`) -> **`UNRESOLVED`** | `VERIFIED@T31` (`31t`, `18L` `+2files`, `433.7s`) -> **`RESOLVED`** | **FLIP (`FAIL -> PASS`)**: Coordinated 2-file `forms/fields.py` + `db/models/fields/__init__.py` 0-arg callable fix. |
| 2 | `django__django-11001` | `SCRAM` (`85t`, `39H/3C`, `2,093.6s`) -> **`SCRAM`** | `VERIFIED@T16` (`16t`, `0` rewinds, `10L`, `277.7s`) -> **`RESOLVED`** | **FLIP (`SCRAM -> PASS`)**: `7.54x` faster (`-69` turns, `-39` hot-rewinds) in `sql/compiler.py`. |
| 3 | `django__django-11039` | `SCRAM` (`91t`, `1,470.4s`) -> `SCRAM` | `SCRAM` (`100t`, `1,617.4s`) -> `SCRAM` | Exact `sqlmigrate.py` fix staged in both; blocked by `v0.1.2.9` `runtests.py -k` / differential gate. |
| 4 | `django__django-11049` | `VERIFIED@T32` (`32t`, `3L`, `438.5s`) -> **`UNRESOLVED`** | `VERIFIED (Pass@2-T27)` (`61t`, `2L`, `827.9s`) -> **`RESOLVED`** | **FLIP (`FAIL -> PASS`)**: Recovered from `A#1` `inspect.getsource` gate block to emit clean `2L` `DurationField` fix. |
| 5 | `django__django-11099` | `VERIFIED@T16` (`16t`, `4L`, `369.4s`) -> **`RESOLVED`** | `VERIFIED (REM-Wake@T16)` (`81t`, `4L`, `982.0s`) -> **`RESOLVED`** | **RETAINED (`PASS -> PASS`)**: Exact `\A[\w.@+-]+\Z` fix on both username validators. |
| 6 | `django__django-11179` | `VERIFIED@T29` (`29t`, `1L`, `509.5s`) -> **`RESOLVED`** | `VERIFIED@T20` (`20t`, `1L`, `247.3s`) -> **`RESOLVED`** | **RETAINED (`PASS -> PASS`)**: `2.06x` faster (`20t` vs `29t`), Critic `PASSED try=1`. |
| 7 | `django__django-11283` | `SCRAM` (`88t`, `3,425.0s`) -> `SCRAM` | `SCRAM` (`86t`, `3,007.6s`) -> `SCRAM` | Blocked in `A#3` by non-execution `0-HIT` taboo on `0011_update_proxy_permissions.py`. |
| 8 | `django__django-11422` | `SCRAM` (`85t`, `674.9s`) -> `SCRAM` | `SCRAM` (`83t`, `909.6s`) -> `SCRAM` | `A#1` hit `inspect.getsource` gate false-block (`T24–T25`); `0` native crashes in Arm B. |
| 9 | `django__django-11583` | `VERIFIED@T17` (`17t`, `12L`, `367.6s`) -> `UNRESOLVED` | `SCRAM` (`88t`, `1,876.9s`) -> **`SCRAM`** | **PRECISION GAIN**: Suppressed Arm A's incomplete mock-verified `12L` false positive. |
| 10 | `django__django-11620` | `VERIFIED@REM-T26` (`85t`, `12L` `converters.py`) -> `UNRESOLVED` | `VERIFIED@T24` (`24t`, `3L` `urls/resolvers.py`, `230.6s`) -> `UNRESOLVED` | **LOCALIZATION UPGRADE**: `5.5x` faster; patched true target `resolvers.py` instead of `converters.py`. |
| 11 | `django__django-11630` | `SCRAM` (`90t`, `1,133.0s`) -> `SCRAM` | `SCRAM` (`85t`, `815.1s`) -> `SCRAM` | Both SCRAMmed cleanly (`P2P=PASS`). |
| 12 | `django__django-11742` | `VERIFIED@T32` (`32t`, `52L`, `665.2s`) -> `UNRESOLVED` | `SCRAM` (`91t`, `2,229.9s`) -> **`SCRAM`** | **PRECISION GAIN**: Suppressed Arm A's wrong-check-ID (`E008`) `52L` false positive. |
| 13 | `django__django-11815` | `SCRAM` (`93t`, `1,876.7s`) -> `SCRAM` | `SCRAM` (`86t`, `1,874.5s`) -> `SCRAM` | Exact `Enum['NAME']` fix blocked by `v0.1.2.9` spec-contract `pytest` conflict in `test_writer.py`. |
| 14 | `django__django-11848` | `VERIFIED@T20` (`20t`, `10L`, `525.3s`) -> `UNRESOLVED` | `VERIFIED@T20` (`20t`, `10L`, `529.7s`) -> `UNRESOLVED` | Identical 20-turn `utils/http.py` century-cutoff edge-case miss. |
| 15 | `django__django-11964` | `SCRAM` (`94t`, `Field.to_python`) -> `SCRAM` | `VERIFIED@REM-T16` (`74t`, `7L` `models/enums.py`, `976.9s`) -> `UNRESOLVED` | **LOCALIZATION UPGRADE**: Upgraded from `Field.to_python` miss to true target `django/db/models/enums.py`. |
| 16 | `django__django-11999` | `VERIFIED@T28` (`28t`, `7L`, `535.9s`) -> **`RESOLVED`** | `VERIFIED@T31` (`31t`, `8L`, `632.0s`) -> **`RESOLVED`** | **RETAINED (`PASS -> PASS`)**: Clean `get_<FOO>_display` override fix in `fields/__init__.py`. |
| 17 | `django__django-12113` | `SCRAM` (`106t`, `1,442.7s`) -> `SCRAM` | `SCRAM` (`96t`, `1,604.2s`) -> `SCRAM` | Multi-DB persistent SQLite test lock unreproduced in `:memory:` probes. |
| 18 | `django__django-12125` | `SCRAM` (`94t`, `Field.deconstruct`) -> `SCRAM` | `VERIFIED@T34` (`34t`, `28L` `migrations/serializer.py`, `641.5s`) -> `UNRESOLVED` | **LOCALIZATION UPGRADE**: Upgraded from `Field.deconstruct` miss to true target `migrations/serializer.py::_serialize_path`. |
| 19 | `django__django-12184` | `SCRAM` (`83t`, `1,212.6s`) -> `SCRAM` | `SCRAM` (`83t`, `1,229.3s`) -> `SCRAM` | `RegexPattern.match` hit `ROOT_URLCONF` `0-HIT` taboo in `v0.1.2.9`. |
| 20 | `django__django-12284` | `SCRAM` (`97t`, `2,316.2s`) -> `SCRAM` | `SCRAM` (`82t`, `1,332.3s`) -> `SCRAM` | `-42.5%` faster SCRAM rollback (`P2P=PASS`). |
