# SAPP `v0.1.3.0-alpha.0` (`alpha-13.0`) — Architecture Hardening & Pre-Benchmark Verification Brief

> [!NOTE]
> **Archival Milestone Snapshot (pre-`SWE-bench Verified`) & Positioning Note.** SAPP (`v0.1.2.9` – `v0.1.5.5`) is a solo-engineered native Rust deterministic control, `ShadowCrucible` CoW verification, `< 500 ns` grammar-masked action bounding, and `644 KB` CPU-L3 non-gradient test-time plasticity runtime built on consumer hardware (`$0.00` cloud spend), using `SWE-bench` as a zero-hardware-cost foundational runtime-hardening environment (`Alpha` software foundation) prior to transferring into simulated closed-loop autonomous environments (`Alpha 16.5`, immediate next milestone alongside unified `v0.1.6.0` Docker benchmarking) and subsequent physical hardware-in-the-loop validation (`Beta`). This brief records the `v0.1.3.0-alpha.0` hardening release between the `v0.1.2.9` `SWE-bench Lite` gauntlet and the `v0.1.4.1 -> v0.1.5.5` `SWE-bench Verified` sweeps. For final `500 / 500` Verified results, 3-tier verification & provenance scope, methodological disclosures (local Windows/Py3.12 post-hoc grading vs. upstream Linux Docker re-grading, cross-sweep runtime hardening vs. isolated single-binary plasticity), and open limitations, see `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` and `README.md`.

> **Release Tag**: `v0.1.3.0-alpha.0` · **Verification Suite**: **`175 / 175` Automated Tests Passing (`147` Core Library + `28` Runner Integration, `0` Warnings)** · **Subcortical Step Latency**: **`49 µs` on CPU (`0 B` Additional GPU VRAM)**

## 1. Purpose of `v0.1.3.0-alpha.0`
Following completion of the `118`-instance `v0.1.2.9` SWE-bench Lite gauntlet and the `2.00x` (`15.0% -> 30.0%`) single-binary Hermetic `Slice 3` Seeded `A/B` test-time learning experiment, forensic audit (`reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md`, §3.2) showed that **at least `10` zero-diff `SCRAM` episodes** in `v0.1.2.9` had already authored the exact ground-truth Python fix on the frozen `9B` backbone, but were held back by deterministic verification-harness friction.

`SAPP v0.1.3.0-alpha.0` resolves every high-leverage harness bottleneck identified in the `v0.1.2.9` audit while expanding subcortical schema consolidation strictly within CPU cache (`0 B` added GPU VRAM footprint on the `16 GiB` `RX 9060 XT`).

---

## 2. Verified Architectural Upgrades (`v0.1.2.9` $\rightarrow$ `v0.1.3.0-alpha.0`)

| Subsystem Area | `v0.1.2.9` Forensic Bottleneck | `v0.1.3.0-alpha.0` Resolution (Black-Box Capability) | Verification Status |
|---|---|---|---|
| **Atomic Multi-File Crucible Transactions** | Single-file-per-turn edits triggered intermediate cross-file import checks during multi-module refactors. | Single-turn atomic multi-file staging & deferred post-transaction syntax/import verification across `.py` and config/grammar assets. | **Verified (`PASS`)** |
| **True-Execution Call Attribution** | `@cacheit` memoization, static `inspect` probes, and external test runners caused false `0-hit` lockouts on valid target functions (`django-11001`, `11620`, `15695`; `sympy-20049`). | Per-probe memoization clearing, line-scoped static-probe exemption, external test-runner hit attribution, and elimination of contradictory pivot/taboo signals. | **Verified (`PASS`)** |
| **Intentional Spec-Update Recognition** | Issue-mandated changes to CLI argument order or error messages conflicted with legacy `base_commit` assertions (`django-11815`, `12497`, `15851`). | Expanded spec-contract conflict exemption and fail-closed zero-test `-k` detection (`django-15202`) with native `--failfast` isolation. | **Verified (`PASS`)** |
| **Warm-Worker State Hygiene** | Persistent Python worker retained stale subclass bases, `__slots__` descriptors, or unguarded package commands (`django-12286`; `sympy-16106`, `21612`). | Cross-module subclass base rebinding, automatic cold worker respawn on revert or descriptor edits, and hermetic package-manager blocking. | **Verified (`PASS`)** |
| **Subcortical Residency & Schema Consolidation** | Woken cold-storage units reset residency at episode end (`0` permanent guest promotions in `v0.1.2.9`); homeostatic sleep scaling remained dormant. | Episode-boundary promotion of verified guest units into active subcortical residency, calibrated homeostatic sleep normalization, and CPU L3 hippocampal procedural schema consolidation (`49 µs`/step, `~644 KB` CPU RAM, `0 B` GPU VRAM). | **Verified (`PASS`)** |
| **Host Stack & Process Resilience** | Deep regex search recursion caused a native `0xC00000FD` stack overflow prior to auto-resume on `django-13925`. | Explicit `32 MiB` worker thread stack allocation and bounded decoder/arbiter loop termination through the final token budget. | **Verified (`PASS`)** |

---

## 3. Build & Automated Verification Certificate (`v0.1.3.0-alpha.0`)

| Verification Check | Measured Result |
|---|---|
| **Core Architecture Unit Suite** | **`147 / 147` Passed** (`0` failures, `0` compiler warnings) |
| **Benchmark Harness & Crucible Suite** | **`28 / 28` Passed** (`0` failures, `0` compiler warnings) |
| **Total Automated Test Coverage** | **`175 / 175` (`100.00%` Green)** |
| **Subcortical Consolidation Step Latency** | **`49 µs`** on CPU (`0 B` GPU VRAM overhead) |
| **Live Telemetry & Diagnostic Endpoint Probe** | **`HTTP 200 OK`** (`VER=0.1.3.0`, `STAGE=alpha-13.0`, active sleep-consolidation cycle verified) |

---

## 4. Pre-Registered Next Benchmark Protocol
1. **Strict Zero-Oracle Discipline**: Identical to `v0.1.2.9`, all future `v0.1.3.0` evaluations withhold `test_patch`, `FAIL_TO_PASS` test names, and grading reports during inference (`0.0%` benchmark leakage).
2. **Same Frozen `9B` Backbone & `16 GiB` Hardware Envelope**: All comparisons keep `Qwen3.5-9B-Q4_K_M` (`0` gradient updates) and the single local `AMD Radeon RX 9060 XT` (`16 GiB` VRAM, `$0.00` cloud spend) fixed to isolate architectural gains strictly to SAPP's subcortical & crucible upgrades.
