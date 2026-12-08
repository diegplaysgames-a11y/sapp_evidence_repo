# Intellectual Property & Verification Scope Notice

**Copyright (c) 2026 SAPP Architecture Research. All Rights Reserved.**

## Scope of This Repository
This repository contains **independent empirical verification artifacts** for the **SAPP (Subcortical Autonomic Plasticity & Percolation)** cognitive architecture evaluated on public **SWE-bench Verified** (`375 / 500` officially graded instances + `Sweep 4` live Wave-1 interim predictions spanning all `12 / 12` repositories: `django`, `pytest`, `sympy`, `sphinx`, `pylint`, `requests`, `flask`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, and `astropy`) and **SWE-bench Lite** (`118` instances across `django` and `sympy`):

1. **Standard SWE-bench Unified Diff Predictions (`predictions/`)**: Blind git diffs emitted at inference time (`0.0%` test-oracle access; `test_patch`, `FAIL_TO_PASS`, and `PASS_TO_PASS` physically withheld).
2. **Official Grading Reports (`grading_reports/`)**: Per-instance `FAIL_TO_PASS` (`F2P`) and `PASS_TO_PASS` (`P2P`) verification results.
3. **Connectome State & Episode Telemetry Ledgers (`reports/`, `manifests/`)**: Black-box episode telemetry, Experience Wheel skill-routing shifts, state-progression checksums (`SHA-256` and `CRC32`), and forensic failure-mode classifications.
4. **Zero-Dependency Reproducibility Verifier (`scripts/verify_audit_bundle.py`)**: Deterministic audit script recomputing all statistical claims, paired `A/B` & multi-wave Experience Wheel test-time learning flips, local-path privacy hygiene, and cryptographic file digests.

## Reservation of Proprietary Rights
- **No Source Code License**: Proprietary SAPP engine source code, subcortical bit-level plasticity kernels, constrained decoding automatons, hardware KV/SSM state schedulers, embedded hippocampal learner weights, and binary `.sappneuro` connectome payloads are **strictly confidential trade secrets and proprietary intellectual property** and are intentionally excluded from this repository.
- **Third-Party Benchmark Diffs**: Unified diff patches inside `predictions/` apply to open-source benchmark instances from `SWE-bench Verified` and `SWE-bench Lite` (MIT License).
- **Grant & Technical Due Diligence Use**: Reviewers are invited to inspect all predictions, run `python scripts/verify_audit_bundle.py`, and evaluate `predictions/verified_500/*.jsonl`, `predictions/gauntlet_118/*.jsonl`, and `predictions/slice3_hermetic_ab/*.jsonl` directly against the official `swebench` evaluation harness.
