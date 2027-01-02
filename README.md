# SAPP — Deterministic Control & CPU-Cache Test-Time Adaptation Evidence Bundle (`v0.1.2.9` – `v0.1.6.1` & `v0.1.7.5`)

> **Technical Due-Diligence & Reproducibility Repository (`Alpha` Systems-Engineering Prototype)**  
> **Headline Empirical Results (Official Upstream Princeton Linux Docker `swebench 5.0.2` Harness)**:  
> - **Unconfounded Single-Binary `v0.1.6.0` `500 / 500` `SWE-bench Verified` Control (`0`-Engram Cold Boot, Max `2` Waves, `0` Mid-Run Edits)**: **`126 / 500` (`25.20%`) Wave-1 First Pass $\rightarrow$ `145 / 500` (`29.00%`) Final `RESOLVED` (`+19` Zero-Oracle Wave-2 Connectome Solves = `+15.08%` Lift)** across all `12` repositories inside Princeton's official `swebench/sweb.eval.x86_64.*` Linux Docker containers (**`454 / 500` = `90.80%` Strict `P2P`**; **`486 / 500` = `97.20%` Non-Regression Verdict Safety**; `0` regressions across `scikit-learn` [`13/32` = `40.62%` @ `76.47%` precision], `sympy` [`22/75` = `29.33%`], `xarray` [`8/22` = `36.36%`], `pytest`, and `pylint`; `488 / 500` = `97.60%` instance-level parity with SAPP's `147 / 500` local pre-check).  
> - **Controlled Single-Binary `50`-Issue `SWE-bench Verified` A/B Architecture Ablation (`Naked Frozen 9B` vs. `Full SAPP v0.1.6.1`, All `12` Repositories, Official Princeton Docker `swebench==5.0.2`)**: Running the **exact same compiled binary (`SHA-256: 7e870907...`)** and **exact same frozen `Qwen3.5-9B-Q4_K_M` weights** on a cryptographically stratified `50`-instance `12`-repository slice (`0` cherry-picking), **Arm A (`Naked Frozen 9B`, SAPP Core OFF) crashed into turn exhaustion without submitting on `33 / 50` (`66.00%`) episodes, achieving only `10 / 50` (`20.00%`) rule-compliant completed & submitted `RESOLVED` patches** (`11 / 50` = `22.00%` incl. `astropy-7166` test-file tampering; `78` duplicate tool-call loops across `23` issues, `29` `<think>`/XML parse failures, `3` unauthorized `tests/` edits across `2` issues, and `52` broken `PASS_TO_PASS` unit tests), whereas **Arm B (`Full SAPP v0.1.6.1`, SAPP Core ON) achieved `16 / 50` (`32.00%`, `1.60x`) on Cold `0`-Engram Wave 1 $\rightarrow$ `18 / 50` (`36.00%`, `+16.00 pp` / `+80.00%` = `1.80x` lift) after Wave-2 CPU-L3 consolidation** (`0` unverified dirty-timeout dumps, `0` unauthorized `tests/` edits, `2.40x` more `>= 15`-line multi-hunk fixes [`12` vs. `5`], and `0` vs. `39` broken `django` `PASS_TO_PASS` tests—including solving `django-14493` in Wave 2 where Naked `9B` broke `30` unit tests; full raw working-tree crash-dump accounting disclosed in `reports/SAPP_V0_1_6_1_50_ISSUE_ARCHITECTURE_ABLATION.md`).  
> - **Targeted `v0.1.6.1` `25`-Instance Adversarial Bug-Closure Slice (`0`-Engram Cold Boot, Official Princeton Docker)**: Tested directly against **all `14` `v0.1.6.0` Official-Docker `P2P` regressions + `1` legacy Py3.5 syntax trap + `10` solved controls**, cutting `P2P` regressions by **`-64.29%` (`14 / 14` $\rightarrow$ `5 / 14`)**, converting `2` prior `P2P` failures into full Official Docker `RESOLVED` passes (`django-11133`, `sphinx-8721`) and `7` into safe `0`-line `SCRAM`s (`0` broken syntax on `requests-1724`), while holding **`10 / 10` (`100.00%`) Strict `P2P` safety** and **`83.33%` emitted precision (`5 / 6`, including Wave-2 unlock `astropy-14096`)** on cold-boot controls (`reports/SAPP_V0_1_6_1_BUG_CLOSURE_SLICE25_AUDIT.md`).  
> - **Controlled Single-Binary `Slice 3` `A/B` (`SWE-bench Lite`)**: **`2.00x` task solve lift (`15.00%` $\rightarrow$ `30.00%`)** & **`33.33%` $\rightarrow$ `60.00%` precision** (`0` regressions).  
> - **Formal Third-Party Google DeepMind `robosim_gauntlet` (`mujoco_playground v1.1.1`) Paired CRN Robotics Benchmark (`SO-101`, `45` CRN Episodes / Arm = `180` `.mcap` Rollouts across `T0–T4`, `0` Gradients)**: Evaluated strictly unprivileged against Google DeepMind's official open-source `robosim_gauntlet` reference baselines (`v0` = **`5 / 45` [`11.11%`]**; `v1` = **`22 / 45` [`48.89%`]**), **SAPP Tandem Spine Wave 1 (`Cold 0-Schema`) scored `22 / 45` (`48.89%`, `100.0%` fault-abort precision)** and **SAPP Wave 2 (`Consolidated Schemas`, `:7878` live) climbed to `28 / 45` (`62.22%`, `+13.33 pp` / `+27.27%` relative lift over both `DeepMind v1` and `SAPP Wave 1`; `5.60x` over `DeepMind v0`)**—achieving **`"verdict": "BETTER"` (`vetoes = 0`, `a_only = 0`) across all `4 / 4` official `robosim_gauntlet.cli` exact one-sided McNemar scorecards** (`23-0` vs `v0` [`p = 1.19e-7`], `6-0` vs `v1` [`p = 0.0156 < 0.025`], `6-0` Wave-2 vs Wave-1 plasticity [`p = 0.0156 < 0.025`], `17-0` Wave-1 vs `v0` [`p = 7.63e-6`]), including **`15 / 15` (`100.00%`) on `cube_in_bowl`** and **`9 / 9` (`100.00%`) on `T4` self-model mismatch & terminal `camera_freeze`/`dead_gripper` hardware fault aborts** (`reports/SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md`).  
> - **Unanchored `1.52 m` (`5 ft`, `32.2 kg`) Bipedal Humanoid (`Talos-5ft`) Google DeepMind `robosim_gauntlet` (`T0–T4`) Evaluation & Coupled `(Geometry, Skill)` Printable OpenCASCADE Co-Design (`135` `.mcap` CRN Rollouts + `8 / 8` `supports=OFF` B-Rep Parts, `0` Gradients)**: Coupled `Build123d` OpenCASCADE B-Rep co-design (`SO-101` V-groove jaw + anti-slip caddy paired CRN **`1 / 12` [`8.33%`] $\rightarrow$ `12 / 12` [`100.00%`]**, `11-0`, `p = 0.000977`, **`"ADOPT"`**; `5 / 5` `Talos-5ft` quick-swap wrist, 3-finger & palmar-thenar 5-finger hands `100%` watertight, `0.00%–0.31%` overhang, `0.0 mm³` tool interference, `0.0 mm` floating wrist-to-hand gap). Under unmodified `robosim_gauntlet` `AllowlistWrapper` and strict **`35.0 N`** grasp-force limits (`xfrc_applied == 0`), `Talos-5ft` climbed from **`9 / 45` (`20.00%`)** on `baseline_v0` (custom unprivileged RGB-D + 8-DOF whole-body IK reference baseline) to **`38 / 45` (`84.44%`, `29-0`, `p = 1.8626e-9`, `"BETTER"`)** on cold-connectome `sapp_wave1` and **`40 / 45` (`88.89%`, `4.44x`, `31-0`, `p = 4.6566e-10`, `"BETTER"`, `100.0%` fault-abort precision, `0` safety vetoes)** on consolidated `sapp_wave2` (`reports/SAPP_TALOS5FT_HUMANOID_GAUNTLET_AND_CODESIGN.md`).  
> - **Top-Down Frozen `Qwen3.5-9B` Embodied Motor-ISA Synthesis, `846 µs` Zero-Token VSA Motor Engram Recall & Multi-Environment Bipedal Suite (`xfrc_applied == 0`, `0` Hardcoded Gestures)**: Frozen `Qwen3.5-9B-Q4_K_M` discovers body kinematics via live Jacobian probing, synthesizes arbitrary `SO(3)` 6-DOF & bimanual tasks from plain English (`309.1 mm` / `45.1°` mid-air hold [`0.1°` tilt error, `6.20 N`]; first-principles 5-finger `wave_hello` minted after upright `0`-veto verification into `Murmur3` VSA engram `0xb45f628a256e16c6` and subsequently recalled in **`846 µs` with `0` LLM tokens**), and passes the full unanchored 12-DOF multi-environment suite: **`5 / 5` (`100.00%`)** randomized strewn-obstacle rooms (`0` collisions, `5.0 mm` mean far-table placement residual), mechanical spring-lever + sliding steel latch-bolt door breach (`0.25°` locked `20 N·m` shove negative control vs. `47.6°` lever depress $\rightarrow$ `88.0°` open + spacious Room B `301.1 mm` @ `45.4°` hold), and full `5.15 m` two-room apartment gauntlet (`3.4 mm` automated / `19.6 mm` live `:7878` `9B` `11/11`-primitive run + recalled `wave_hello`, `0` vetoes; `reports/SAPP_EMBODIED_9B_MOTOR_ISA_AND_MULTI_ENV_SUITE.md`).  
> - **Tandem `Murmur3` Spinal + 4-Compartment VSA Robotics Simulation Benchmark (`72` Rollouts: `3` Waves × `24` Perturbations, `0` Gradients)**: **`6 / 24` (`25.00%`) Cold Wave 1 $\rightarrow$ `23 / 24` (`95.83%`) Wave 2 $\rightarrow$ `24 / 24` (`100.00%`, `4.00x`) Wave 3** (`40.73 mm` $\rightarrow$ `7.19 mm` mean placement error = `-82.35%`; **`0 / 72` catastrophic collisions** across `5,085` `1 kHz` ticks at **`2.32 µs` mean / `4.60 µs` p99** & **`0.955 µs` `468-byte FWC3` hot-swaps**; `304` $\rightarrow$ `310` engram `SWE-bench` connectome co-residency with `0` column evictions; explicit simulation boundary in `reports/SAPP_ROBOTICS_TANDEM_SPINE_BENCHMARK.md`).  
> - **Hardware & Cost Envelope**: **`1x AMD Radeon RX 9060 XT` (`16 GiB` Consumer GPU · `~7.4–8.7 GiB` Peak VRAM · `~330 MB` Host RAM · `644 KB`–`1.22 MB` CPU-L3 Adaptation State)**  
> - **Frozen Policy Backbone**: `Qwen3.5-9B-Q4_K_M` (`5.6 GiB` 4-bit GGUF · **`0` Gradient Updates**) · **Cloud/API Spend**: **`$0.00`**

---

## Plain-English Systems Glossary (Subsystem-to-Constraint Map)

SAPP borrows biological naming internally for cache-resident memory tiers and reflex loops. For systems, control, and ML reviewers, every internal subsystem maps directly to a concrete hardware or reliability constraint:

| Internal Spec Term | Concrete Engineering Mechanism & Constraint Solved |
|---|---|
| **SAPP (`Subcortical Autonomic Plasticity & Percolation`)** | Offline native Rust control and execution runtime that adapts from runtime mistakes across tasks **without retraining or modifying LLM weights (`0` gradients, `$0.00` API spend)**. |
| **Hippocampal Schema Learner + Cortical Ring (`.sappneuro`)** | **`644 KB`–`1.2 MB` CPU-L3 cache adaptation loop (`~38 µs/step`, `< 8 ns` `256`-bit integer ALU checks)** using fixed-point matrices and bitwise structural fingerprints to improve task accuracy with **`0 B` extra GPU VRAM**. |
| **`ShadowCrucible`** | **Volatile in-RAM Copy-on-Write (`CoW`) sandbox** that validates candidate code/state mutations against `< 3 ms` AST, shrinkage, and execution invariants before touching disk. |
| **`SharedKVReflex`** | **`< 80 µs` zero-copy GPU VRAM KV/SSM sequence branching** that scores candidate actions on the live transformer trunk without re-prefilling context or duplicating VRAM. |
| **`SpinalEStopLatch` / `CONSTITUTIONAL SCRAM`** | **`< 5 µs` deterministic safety kill-switch** that forces uncertain or constraint-violating actions into clean **`0`-line fail-closed aborts** rather than corrupting baseline system state. |
| **Asymmetric Dual-GPU OS Runtime (`v0.1.6.0+`)** | Air-gapped local multi-GPU runtime isolating reasoning on a **`16 GiB` GPU (`RX 9060 XT`)** and real-time vision/neural-speech I/O on a secondary **`8 GiB` GPU (`RX 6600 XT`)** with **`0` outbound network sockets**. |

---

## Architectural Foundation, Inflection Point & Why `SWE-bench Verified`

**SAPP is built as a bounded, sovereign local autonomy and closed-loop control runtime—not a cloud SaaS coding assistant competing on raw parameter IQ against `$500`-per-run frontier cloud LLMs.** Across **`1,158` completed closed-loop benchmark episodes archived in this bundle** (`500 / 500` unconfounded single-binary `v0.1.6.0` `SWE-bench Verified` + `500 / 500` archival `v0.1.4.1–v0.1.5.5` `SWE-bench Verified` + `118` `SWE-bench Lite` + paired `20 + 20` single-binary `Slice 3` `A/B` controls), SAPP wraps a frozen 4-bit **`9B` local model (`5.6 GiB` GGUF)** inside deterministic Copy-on-Write pre-commit verification, zero-copy VRAM branching, `< 500 ns` `256`-bit action masking, and a CPU-cache-resident non-gradient learning loop.

### Why `SWE-bench Verified` — Deterministic Engine-Hardening Battleground (Software $\rightarrow$ Simulation $\rightarrow$ Physical Control)
SAPP's target domain is **sovereign local OS agency and closed-loop cyber-physical/robotics control**, where cloud latency, unverified state mutations, silent regressions, and multi-day memory drift are unacceptable. **`SWE-bench Verified` is not presented as a robotics benchmark or a solved end-state**; it serves as a brutal, zero-hardware-cost **engine-hardening battleground** (`100k–650k+` LOC repositories with held-out `FAIL_TO_PASS` and `PASS_TO_PASS` invariants) to prove three control-theoretic properties before moving into simulated and physical actuators:

1. **Fail-Closed Pre-Commit Verification (`99.0%–100.0%` Non-Regression on Noisy `9B` Proposals)**: Volatile CoW staging (`ShadowCrucible`), `< 3 ms` structural AST interlocks, and `< 80 µs` VRAM probes (`SharedKVReflex`) force unverified outputs from a quantized `9B` model to fail closed into `0`-line `SCRAM` abstentions (`495 / 500` = `99.00%` non-regression across `v0.1.4.1–v0.1.5.5`, `250 / 250` = `100.00%` in `Sweeps 3–4`, and monotonic **`6` $\rightarrow$ `2` $\rightarrow$ `0` regression collapse** across `Sweeps 1–3` on the frozen `v0.1.6.0` binary).
2. **CPU-L3 Non-Gradient Cross-Task Adaptation (`0` Gradients, `0.0%` Test-Oracle Signal)**: Deliberately locking the policy model to a **4-bit `9B` GGUF (`5.6 GiB`)** exposes control-loop, localization, and memory-routing bottlenecks directly rather than hiding them behind `671B` cloud APIs, testing whether `.sappneuro` CPU-cache state measurably lifts resolution across waves and episodes without touching model weights.
3. **Multi-Day Unattended Operational Soak Stability**: Sustaining `74.6h–75.5h+` uninterrupted closed-loop compiler/test sweeps on a single `16 GiB` consumer GPU at `~70°C` steady thermals with `0` runtime panics, `0` OOMs, and `~330 MB` host RAM.

---

## Honest `9B` Baseline Context & Architectural Comparison

### 1. Why an Unconstrained 4-Bit `9B` Model Cannot Produce These Results Without SAPP
A reasonable reviewer question is how much of SAPP's performance comes from `Qwen3.5-9B` versus the SAPP control and CPU-cache plasticity architecture. Four empirical anchors establish the baseline separation:

1. **Published Open-Weights `7B–9B` Reference Floor on `SWE-bench`**:
   - In standard stateless agent scaffolds (`SWE-agent`, `OpenHands / CodeAct`), general-purpose `7B–9B` open-weights checkpoints (without `32B–72B+` teacher trajectory fine-tuning or best-of-$N$ oracle filtering) typically resolve **`~3%–12%` in `BF16/FP16`**, and degrade further under **4-bit `Q4_K_M` quantization (`5.6 GiB`)** due to malformed patch hunks, repetitive search loops, unauthorized test edits, and broken `PASS_TO_PASS` suites. Reaching the **`~28%–31%` band on `SWE-bench Verified`** in stateless scaffolds ordinarily requires **`32B–72B+` dense or `235B–671B` MoE models** consuming `24–160+ GiB` VRAM.
2. **Controlled Single-Binary, Identical-Weights Ablations Inside This Repository**:
   - **Cold `0`-Engram vs. Seeded `.sappneuro` (`v0.1.2.9` Hermetic `Slice 3` `A/B`, Part II.A)**: Holding the **exact `v0.1.2.9` binary** and **exact `Qwen3.5-9B-Q4_K_M` weights** constant on `20` blind `django` issues (`0` prompt playbooks, `0%` overlap), seeding `.sappneuro` doubled solve rate from **`3 / 20` (`15.00%`) $\rightarrow$ `6 / 20` (`30.00%`, `2.00x`)** and lifted emitted precision from **`33.33%` $\rightarrow$ `60.00%`** with `0` regressions.
   - **Intra-Wave-1 Cold-Boot Ramp (`v0.1.6.0` Frozen Binary Sweep 1)**: Booting `swe_bench_0_1_6_0` from `0` engrams on `125` blind `django` issues, Wave-1 first-pass solve rate climbed across consecutive blind thirds from **`22.0%` (`1–41`) and `19.0%` (`42–83`) $\rightarrow$ `38.1%` (`84–125`)**.
   - **Fixed-Binary Zero-Oracle Wave-2 `SCRAM` Unlocks (`0.0%` Held-Out Test Feedback)**: On the single frozen `v0.1.6.0` binary across all `500` instances, Wave 2 recycled `248` zero-diff Wave-1 `SCRAM`s and unlocked **`+55` new verified patches and `+19` official Princeton Linux Docker `RESOLVED` solves (`126 / 500` $\rightarrow$ `145 / 500`, `+15.08%` lift: `+3` in Sweep 1, `+7` in Sweep 2, `+4` in Sweep 3, `+5` in Sweep 4)**—every one of which is an instance where the **identical `9B` weights failed to produce a valid patch in Wave 1** and succeeded in Wave 2 solely via endogenous subcortical consolidation (`reports/v0_1_6_0_single_binary_wave1_to_wave2_unlocks.csv`).
3. **Structural Non-Regression Invariant (`98%–100%` Non-Regression)**:
   - An unconstrained 4-bit `9B` autoregressive sampler has no internal mechanism to abort safely when uncertain on `500k`-LOC repositories—when stumped, raw small models guess and break existing `PASS_TO_PASS` functionality. Converting policy uncertainty into `0`-line fail-closed `SCRAM`s (`0 / 125` `REGRESSION` verdicts in `v0.1.6.0` Sweep 3; `0 / 250` across `v0.1.5.1–v0.1.5.5` Sweeps 3–4) is strictly a property of `ShadowCrucible` + AST interlocks + `SharedKVReflex`.
4. **Completed Direct Naked-`9B` vs. Full-SAPP `50`-Issue Single-Binary A/B Control (`v0.1.6.1`, All `12` Repositories, Official Princeton Docker `swebench==5.0.2`)**:
   - Executed on one hash-locked binary (`SHA-256: 7e870907...`) and identical `Qwen3.5-9B-Q4_K_M` weights across a cryptographically stratified `50`-instance `12`-repository slice (`predictions/ablation_50_v0_1_6_1_architecture_ab/` & `grading_reports/official_princeton_docker_v0_1_6_1_ablation50/`), establishing the full 3-step ablation staircase in Official Upstream Princeton Linux Docker: **(1) Arm A Unassisted `Qwen3.5-9B` (`SAPP Core OFF`)**: `10 / 50` (`20.00%`) rule-compliant completed & submitted `RESOLVED` (`66.00%` turn-exhaustion crashes, `78` duplicate tool-call loops, `3` unauthorized `tests/` edits, `52` broken `PASS_TO_PASS` unit tests) $\rightarrow$ **(2) Arm B SAPP Deterministic Spine (`Cold 0-Engram Wave 1`)**: `16 / 50` (`32.00%`, `1.60x`) $\rightarrow$ **(3) Arm B SAPP Spine + Wave-2 CPU-L3 Plasticity**: **`18 / 50` (`36.00%`, `1.80x` / `+80.00%` lift, `0` test-file edits, `0` dirty timeout dumps)** (`reports/SAPP_V0_1_6_1_50_ISSUE_ARCHITECTURE_ABLATION.md`).

### 2. Comparison Against Nearest Existing Architectures

| Nearest Architecture Class | Representative Systems | Shared Ground | Structural Gap SAPP Addresses |
|---|---|---|---|
| **Stateless Coding Scaffolds** | `OpenHands (CodeAct)`, `SWE-agent`, `Moatless`, `Agentless` | Closed-loop repository exploration, editing, and test execution | Stateless Python wrappers built around `32B–671B` / cloud APIs. `0` cross-episode plasticity, `0` `< 80 µs` in-VRAM KV branching, `0` `< 500 ns` bitwise action masks. |
| **Prompt / RAG Experience Memory** | `Reflexion`, `ExpeL`, `Dynamic Cheatsheet`, `Voyager` | Non-gradient test-time learning across episodes | Inject text summaries into the **LLM context window**, increasing token latency and degrading attention SNR on `9B` models. SAPP stores adaptation in **`644 KB`–`1.2 MB` CPU-L3 circuits** (`0` prompt bloat). |
| **Test-Time Weight Updates** | `TTT` (Test-Time Training), `Titans`, Online LoRA | Sub-model state adaptation during inference | Require **runtime gradient backpropagation** (extra VRAM, optimizer state, catastrophic forgetting across domains, uncertifiable weight drift). SAPP runs **`0` gradients** with CRC-audited, rollback-journaled `.sappneuro` state. |
| **System-1 Decision Heads & VLAs** | `Cloudflare Clef-Flash` (`mlx-decision`), `OpenVLA`, `π0` | `Clef-Flash` uses frozen `Qwen3.5-9B` + zero-token decision head; VLAs run local visuomotor policies | `Clef-Flash` is a **stateless one-shot classifier** (no execution sandbox, no Shared-KV System-1/System-2 trunk, no persistent plasticity). VLAs emit raw motor actions without a **`< 1 ms` `Welford`/`Page-CUSUM` spinal safety latch** or CoW pre-commit crucible. |

---

## Primary Benchmark Record: Official Upstream Princeton Linux Docker Evaluation of Single-Binary `v0.1.6.0` (`500 / 500` `SWE-bench Verified`, `0`-Engram Cold Boot, `2` Waves Max)

To eliminate both methodological caveats of the archival `v0.1.4.1 -> v0.1.5.5` series (**cross-sweep binary edits** and **local Windows/Py3.12 post-hoc grading**), **one frozen `v0.1.6.0` binary (`SHA-256: 49b38d5161686d6b99e3b7d8f41264e3b8ff49ba265e14977cd9120bee08886b`, `manifests/frozen_v0_1_6_0_provenance_manifest.json`)** was booted from **`0` engrams** (`max 2 waves` per sweep, `0.0%` oracle feedback, `0` mid-run code changes) across all `500 / 500` `SWE-bench Verified` instances (`12 / 12` repositories) and scored directly via **Princeton's official upstream Linux Docker evaluation harness (`python3 -m swebench.harness.run_evaluation`, `swebench==5.0.2`, `SWE-bench/SWE-bench_Verified`, `0` errors, `0` incomplete instances)**:

| `v0.1.6.0` Single-Binary Sweep (`0`-Engram Boot $\rightarrow$ `1.22 MB` `.sappneuro`) | Repositories (`N=125` each) | Official Docker Wave 1 `RESOLVED` (`Emitted` · `Prec`) | Official Docker Final 2-Wave `RESOLVED` (`Lift`) | Final `Emitted` (`SCRAM`s · `Prec`) | Official Docker `REGRESSION`s | Local Py3.12 Pre-Check |
|---|---|---:|---:|---:|---:|---:|
| **Sweep 1 (`COMPLETE`, Official Docker)** | `django` [0..124] | `34 / 125` (`71` · `47.9%`) | **`37 / 125` (`29.60%` · `+3`)** | `84` (`41` · `44.0%`) | `7 / 125` (`94.40%` safe) | `35 / 125` (`+2` in Docker) |
| **Sweep 2 (`COMPLETE`, Official Docker)** | `django` (106), `pytest` (19) | `36 / 125` (`65` · **`55.4%`**) | **`43 / 125` (`34.40%` · `+7`)** | `83` (`42` · `51.8%`) | `2 / 125` (`98.40%` safe) | `43 / 125` (Exact match) |
| **Sweep 3 (`COMPLETE`, Official Docker)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) | `24 / 125` (`55` · `43.6%`) | **`28 / 125` (`22.40%` · `+4`)** | `68` (`57` · `41.2%`) | `2 / 125` (`98.40%` safe) | `31 / 125` (`SymPy` `22/22` exact) |
| **Sweep 4 (`COMPLETE`, Official Docker)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) | `32 / 125` (`61` · `52.5%`) | **`37 / 125` (`29.60%` · `+5`)** | `72` (`53` · `51.4%`) | `3 / 125` (`97.60%` safe) | `38 / 125` (`sklearn` `+1` in Docker) |
| **Full `500 / 500` Official Docker Total** | **All `12 / 12` Repositories (`500` Verified)** | **`126 / 500` (`25.20%` · `252` · `50.0%`)** | **`145 / 500` (`29.00%` · `+19` W2 Lift)** | **`307` (`193` · `47.23%`)** | **`14 / 500` (`97.20%` safe · `90.80%` Strict `P2P`)** | `147 / 500` (`97.60%` agreement) |

- **Official Princeton Linux Docker Per-Repository Solve Rates (`v0.1.6.0`, Frozen 4-Bit `9B` Weights, `0` Gradients)**:
  - `scikit-learn` **`40.62%`** (`13 / 32`, **`76.47%` precision**, **`0` regressions**), `xarray` **`36.36%`** (`8 / 22`, **`61.54%` precision**, **`0` regressions**), `django` **`32.47%`** (`75 / 231`, `48.39%` precision, `+3` higher in Official Linux Docker than local Windows pre-check), `astropy` **`31.82%`** (`7 / 22`, `1` regression), `sympy` **`29.33%`** (`22 / 75`, **`59.46%` precision**, **`0` regressions**), `pytest` **`26.32%`** (`5 / 19`, **`0` regressions**), `matplotlib` **`20.59%`** (`7 / 34`, `50.00%` precision), `pylint` **`20.00%`** (`2 / 10`, **`0` regressions**), `requests` `12.50%` (`1 / 8`), `sphinx` `11.36%` (`5 / 44`), `seaborn` `0.00%` (`0 / 2`), `flask` `0.00%` (`0 / 1`).
- **Official Princeton Linux Docker Reports & Verbatim Diffs Included**:
  - Verbatim `swebench 5.0.2` summary & per-container evaluation JSONs: `grading_reports/official_princeton_docker_v0_1_6_0/sapp-0.1.6.0__Qwen3.5-9B-Q4_K_M.sapp_v0_1_6_0_single_binary_final.json`, `..._wave1.json`, and `official_swebench_per_instance_307_reports.json` (recording exact container `FAIL_TO_PASS` and `PASS_TO_PASS` test arrays for every non-empty patch).
  - Verbatim unified git diffs: `predictions/verified_500_v0_1_6_0_single_binary/predictions_sapp_0_1_6_0_verified_500_wave1.jsonl` (`SHA-256: 7c2b1420...`) and `predictions_sapp_0_1_6_0_verified_500_final.jsonl` (`SHA-256: cf4aa5c7...`).
  - **Cross-Harness Transparency (`488 / 500` = `97.60%` Identical Verdicts)**: Official Linux Docker (`145 / 500` = `29.00%`) and SAPP's local Windows/Py3.12 harness (`147 / 500` = `29.40%`) differed by only `2` net instances (`+5` Official Docker PASS / Local FAIL vs. `-7` Local PASS / Official Docker FAIL, documented instance-by-instance in `reports/SAPP_V0_1_6_0_SINGLE_BINARY_500_AUDIT.md`).
- **Candid `v0.1.6.0` Fault Accounting**:
  1. *Submit-Gate Calibration vs. Recall Trade-Off*: `v0.1.6.0` emitted `307` patches (`50.00%` Wave-1 precision; `47.23%` Final precision in Official Docker) vs. `256` (`55.86%`) in the archival series—outperforming the 3-wave multi-binary series in `2` waves (`145` Official Docker / `147` Local vs. `143` Local archival) while motivating calibrated System-1 decision gating (`v0.1.6.1` `JointSchemaHead`) to trim false-positive emissions.
  2. *Under-Populated `256`-Bit Neuron Bitplanes (`~34.4%` active `req_mask` utilization)*: Static and live `.sappneuro` inspection showed `7.40` average active bits per `256`-bit neuron and `0` active inhibitory `anti_mask` vetoes—meaning the `29.00%` official Docker solve rate and `+19` (`+15.08%`) Wave-2 lift were achieved using roughly one-third of allocated subcortical bit capacity.

---

## Next Engineering Targets & Grant Capital Allocation (Use of Funds)

### 1. Immediate Technical Roadmap (`v0.1.6.1` $\rightarrow$ `v0.1.7.5` Simulation $\rightarrow$ `Beta` Physical Hardware)
1. **`v0.1.6.1` — Calibrated System-1 `JointSchemaHead` + 4-Compartment `256`-Bit Vector-Symbolic (`VSA`) Subcortical Circuit**:
   - Replace single-token `lm_head` `[A]/[B]` probes in `EmbeddedDecisionCortex` with an in-process FP32 **Two-Stage Attention-Routing `JointSchemaHead` + hot-toggled Rank-256 LoRA** (`scale 0.0` during System-2 reasoning, `1.0` during System-1 rubric evaluation; `0 B` second-model VRAM) calibrated under **Brier + Label-Smoothed Cross-Entropy + RLCD ordinal loss**, paired with mandatory companion-module test runs and sibling call-site checks to recover precision (`target > 60%`) and raise `9B` resolution toward `36%–42%+`.
   - Upgrade `256`-bit `.sappneuro` neurons inside their existing `64 B` footprint (`< 8 ns` integer ALU) from flat 1D keyword flags to a **4-Compartment Connected VSA Circuit** (`Basal` topology + `XOR` `Role ⊗ Trait` binding + `rotate_left` causal phase & `anti_mask` false-friend vetoes + `256 -> 64` vector prediction error + high-precision cross-repository structural transfer).
2. **`v0.1.7.5` — Simulated Closed-Loop Robotics & Physical Design Validation Lab (Tandem `Murmur3` Spine + 3D Lab Wired & Benchmarked)**:
   - Wired SAPP's deterministic `Murmur3`-attested `468-byte FWC3` / `117-byte Q7` `CartridgeSwapper` + `Welford` / `Page-CUSUM` / `GoldenAnchor` Tier-0 Spinal Reflex supervisor (`2.32 µs` mean / `4.60 µs` p99 tick latency, `0.955 µs` atomic cartridge hot-swap, `EmergencyBrakedPark`, binary `128-byte` `SpatialCartridge128B` frames, hash-chained SQLite `PersistenceWal`) and multi-camera Unified Reality RGB24 perception (`784×448` / `448×252`) over local loopback (`:7878` $\leftrightarrow$ `:7890`) into SAPP's air-gapped **3D MuJoCo WASM + Analytical/DLS IK Robotics Validation Laboratory** (`grading_reports/robotics_tandem_v0_1_7_5/robotics_multiwave_perturbation_report.json` & `reports/SAPP_ROBOTICS_TANDEM_SPINE_BENCHMARK.md`: `25.00%` $\rightarrow$ `95.83%` $\rightarrow$ `100.00%` across `72` simulated perturbation rollouts with `0` catastrophic collisions and automated `72`-sample Halton `URDF/MJCF` hardware readiness audits).
3. **`Beta` — Physical Hardware-in-the-Loop Actuator Validation**:
   - Transfer verified `URDF/MJCF` robot designs and SAPP's Tier-0 Spinal + CPU-L3 plasticity loop onto physical tabletop articulated manipulators (`0` physical robotics experiments have been claimed or executed prior to this stage).

### 2. What Grant / Pre-Seed Funding Directly Unlocks (Concrete Capital Allocation)
To date, `100%` of SAPP—the native Rust runtime, Asymmetric Dual-GPU OS agent, `3D` MuJoCo robotics validation lab skeleton, and `1,000+` hours of continuous single-GPU soak runs—has been **bootstrapped by one engineer working out of a residential dining-room workbench** on self-supplied consumer hardware (`1x RX 9060 XT 16 GiB` + `1x RX 6600 XT 8 GiB`). Grant capital goes directly into removing three physical bottlenecks:

1. **Dedicated Local Multi-GPU Soak & Container Evaluation Compute (`~45%`)**: Additional local workstation/server GPUs, ECC host RAM, and dedicated NVMe arrays so `75-hour` `500`-instance benchmark sweeps, upstream Linux Docker `swebench` evaluation workers, and continuous 3D physics/visuomotor loops run concurrently instead of blocking a single consumer desktop for a week per validation cycle.
2. **Physical Robotics, Manipulator & Sensor Testbench Hardware (`~30%`)**: Tabletop 6-DOF/7-DOF articulated manipulator hardware, actuator/CAN bus controllers, calibrated multi-angle RGB-D / global-shutter cameras, force-torque load cells, and hardware E-stop relays to validate real robot designs audited in the MuJoCo lab under SAPP closed-loop control.
3. **Dedicated Engineering Office / Isolated Hardware Lab Space (`~25%`)**: Moving `24/7` multi-day thermal soak servers, calibrated camera/acoustic rigs, and moving physical manipulator hardware out of a residential dining room into a dedicated, safe engineering office and hardware testbench workspace.

---

## Verification & Provenance Scope (Three-Tier Boundary)

To maintain strict evidentiary precision while core runtime source IP is withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), this repository separates **internal bundle consistency** from **independent experimental provenance** across three explicit tiers:

> - **Tier 1 — Internal Bundle Integrity & Accounting Consistency Check (`python scripts/verify_audit_bundle.py`, `< 1s`)**: Verifies `SHA-256` file-manifest tamper-evidence (`SHA256SUMS.txt`) and deterministically cross-checks supplied `.jsonl` predictions, CSV episode/unlock ledgers, multi-wave `0`-line `SCRAM` patch-locking invariants, and local post-hoc `grading_reports/`. *Self-published checksums (`SHA256SUMS.txt` and `manifests/connectome_checkpoint_manifest.json`) and internal reconciliation prove internal accounting consistency and bundle integrity across supplied artifacts; they do **not** by themselves constitute independent third-party generation provenance.*
> - **Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker `swebench.harness.run_evaluation`)**: Because all `500` (`SWE-bench Verified`), `118` (`SWE-bench Lite`), and `20 + 20` (`Slice 3` `A/B`) unified `git diff` patches are published verbatim in `predictions/`, any external evaluator can independently score the patches inside Princeton's upstream Linux Docker containers without relying on our supplied local `grading_reports/`.
> - **Tier 3 — Live Generation Provenance (Technical Due-Diligence Execution)**: Because proprietary Rust runtime source code and `.sappneuro` binaries are withheld pre-seed (`NOTICE_PROPRIETARY_IP.md`), authenticated *generation* provenance is provided during live technical due diligence (unscripted air-gapped or screen-shared execution on evaluator-selected blind instances/prompts), complementing the verbatim `v0.1.6.0` unified diffs and official upstream Princeton Linux Docker (`swebench==5.0.2`) evaluation outputs checked into `grading_reports/official_princeton_docker_v0_1_6_0/`.

---

## Methodological Transparency & Experimental Boundaries (Archival `v0.1.2.9` – `v0.1.5.5` Series vs. Canonical Single-Binary `v0.1.6.0` & Simulated `v0.1.7.5` Robotics Artifacts)

Reviewers inspecting all `85` tracked bundle files (`v0.1.2.9` – `v0.1.6.0` software artifacts + `v0.1.7.5` simulated robotics artifacts) should note two explicit methodological boundaries upfront:

### 1. Local Windows / Python 3.12 Post-Hoc Harness (Archival Series) vs. Upstream Linux Docker Harness (Canonical `v0.1.6.0`)
- **How Archival `grading_reports/verified_500/*.json` & `gauntlet_118/*.json` Were Generated**: The archival `v0.1.2.9` – `v0.1.5.5` per-instance grading JSONs (and the local pre-check sidecar `grading_reports/verified_500_v0_1_6_0_single_binary/`) were generated by **SAPP's local Windows / Python 3.12 post-hoc evaluation harness** running against the upstream `princeton-nlp/SWE-bench_Verified` (`500` instances) and `princeton-nlp/SWE-bench_Lite` (`118` instances) held-out `test_patch`, `FAIL_TO_PASS` (`F2P`), and `PASS_TO_PASS` (`P2P`) specifications (physically withheld during inference).
- **Host Compatibility Shims & Unpatched-Baseline `P2P` Checks**: Because legacy `2017–2021` Python and C-extension commits were executed natively on a Windows / Python 3.12 workstation, the local post-hoc evaluator applies Python 3.12 stdlib/C-extension compatibility shims and, whenever a `P2P` test fails on a patched worktree, checks unpatched `base_commit + test_patch` so pre-existing Windows / Python 3.12 host incompatibilities are not misclassified as agent-induced regressions. (Note: the verdict string `"RESOLVED (Official Pass)"` inside archival `grading_reports/**/*.json` and `reports/*.csv` is the schema literal emitted by this local evaluator.)
- **Canonical Upstream Princeton Linux Docker Scoring Checked In (`v0.1.6.0` `500 / 500`)**: All raw unified `git diff` predictions are published verbatim in `predictions/` for independent Linux Docker scoring, and the primary `v0.1.6.0` `500 / 500` benchmark uses **Princeton's upstream Linux Docker `swebench.harness.run_evaluation` (`swebench==5.0.2`) output directly as the canonical score** (`126 / 500` Wave 1 $\rightarrow$ `145 / 500` = `29.00%` Final in `grading_reports/official_princeton_docker_v0_1_6_0/`, matching SAPP's `147 / 500` local pre-check on `488 / 500` = `97.60%` of instances).

### 2. Iterative Engine Hardening (`Sweeps 1 -> 4`, `v0.1.4.1 -> v0.1.5.5`) vs. Isolated Single-Binary Plasticity (`v0.1.6.0`)
- **Cross-Sweep Comparisons in `v0.1.4.1 -> v0.1.5.5` Are Confounded by Active Runtime Engineering**: While `Qwen3.5-9B-Q4_K_M` weights remained 100% frozen (`0` gradients) and `.sappneuro` accumulated continuously (`56 -> 256` engrams), **the SAPP Rust runtime was actively debugged across `v0.1.4.1 -> v0.1.5.5`** (adding submit-gate synchronization fixes in `v0.1.4.3..4`, Tier-1 AST deletion/shrinkage guards in `v0.1.5.0..1`, and `< 80 µs` `SharedKVReflex` state branching in `v0.1.5.5`). Cross-sweep differences in that archival series reflect **runtime hardening + connectome state combined**, which is precisely why the unconfounded single-binary `v0.1.6.0` `500 / 500` run (`SHA-256: 49b38d51...`) was executed and scored inside Princeton's official Linux Docker harness.
- **Where Pure Single-Binary Test-Time Plasticity Is Strictly Isolated**:
  1. **Unconfounded Single-Binary `v0.1.6.0` `500 / 500` Official Princeton Docker Run**: `126 / 500` (`25.20%`) Wave 1 $\rightarrow$ `145 / 500` (`29.00%`, `+19` Wave-2 unlocks = `+15.08%` lift) across Sweeps `1 -> 4` (`+3`, `+7`, `+4`, `+5`) on one hash-locked binary (`0` mid-run code edits, `0.0%` oracle feedback).
  2. **Hermetic `Slice 3` `A/B` Experiment (`SWE-bench Lite`, `v0.1.2.9`)**: `3 / 20` (`15.00%`) $\rightarrow$ `6 / 20` (`30.00%`, `2.00x`) on the exact same binary and `9B` weights (`0.0%` Slice-3 overlap, `0` prompt playbooks).
  3. **Single-Binary Tandem `Murmur3` Spinal + 4-Compartment VSA Robotics Simulation (`72` Rollouts)**: `6 / 24` (`25.00%`) Wave 1 $\rightarrow$ `23 / 24` (`95.83%`) Wave 2 $\rightarrow$ `24 / 24` (`100.00%`, `4.00x`) Wave 3 (`0` gradients, `0` catastrophic collisions).
  4. **Formal Third-Party Google DeepMind `robosim_gauntlet` Paired CRN Evaluation (`SO-101`, `180` `.mcap` Rollouts)**: `22 / 45` (`48.89%`) SAPP Wave 1 $\rightarrow$ **`28 / 45` (`62.22%`, `+13.33 pp`)** SAPP Wave 2 (`6` discordant unlocks, `0` losses, `0` safety vetoes, exact one-sided McNemar `p = 0.015625 < 0.025`, official **`"verdict": "BETTER"`** against both `SAPP Wave 1` and Google DeepMind's `v1` reference controller [`22 / 45` = `48.89%`] as well as `v0` [`5 / 45` = `11.11%`, `p = 1.19e-7`]).
  5. **Controlled Single-Binary `50`-Issue `SWE-bench Verified` A/B Architecture Ablation (`v0.1.6.1`, Official Princeton Docker `swebench==5.0.2`)**: `10 / 50` (`20.00%`) rule-compliant completed & submitted `RESOLVED` in Arm A (`Naked Frozen 9B`, `SAPP Core OFF`) $\rightarrow$ `16 / 50` (`32.00%`, `1.60x`) in Arm B (`SAPP Cold 0-Engram Wave 1`) $\rightarrow$ **`18 / 50` (`36.00%`, `1.80x` / `+80.00%` lift)** in Arm B (`SAPP Wave 2 CPU-L3 Consolidated`, `0` test-file edits, `0` dirty timeout dumps, `+2` net Official Docker Wave-2 unlocks including `django-14493` where Arm A broke `30` `PASS_TO_PASS` unit tests).
  6. **Unanchored `1.52 m` `Talos-5ft` Bipedal Humanoid `robosim_gauntlet` Paired CRN Evaluation & Zero-Token VSA Motor Engram Consolidation (`135` `.mcap` Rollouts + Live `:7878` `Qwen3.5-9B` Multi-Room Suite)**: `9 / 45` (`20.00%`) `baseline_v0` $\rightarrow$ `38 / 45` (`84.44%`, `29-0`, `p = 1.8626e-9`, `"BETTER"`) `sapp_wave1` $\rightarrow$ **`40 / 45` (`88.89%`, `31-0`, `p = 4.6566e-10`, `"BETTER"`, `0` regressions, `0` vetoes)** `sapp_wave2`, paired with verified System-2 `Qwen3.5-9B` motor synthesis consolidating `wave_hello` (`0xb45f628a256e16c6`) into **`846 µs` (`0` LLM tokens)** System-1 VSA recall across tabletop and spacious multi-room obstacle/door environments.

---

## Summary of Archival & Supporting Checked-In Artifacts (`v0.1.2.9` – `v0.1.5.5` Series alongside Canonical `v0.1.6.0` & `v0.1.7.5` Bundles)

1. **`SWE-bench Verified` — All `500 / 500` Instances Across All `12 / 12` Repositories (`Sweeps 1 – 4`, `v0.1.4.1` – `v0.1.5.5`, Local Py3.12 Post-Hoc Harness)**:
   - **Aggregate `500 / 500` Result**: **`143 / 500` (`28.60%`) `RESOLVED`** (`256` emitted patches = **`55.86%` emitted precision**, `244` zero-diff `SCRAM` abstentions; `357 / 500` = `71.40%` unsolved) and **`495 / 500` (`99.00%`) free of `REGRESSION (P2P Fail)` verdicts** (`448 / 500` = `89.60%` Strict `P2P`), including **`250 / 250` (`100.00%`, `0` `REGRESSION` verdicts) across the `10` symbolic and C/Cython scientific repositories in `Sweeps 3 + 4`**.
   - **Per-Repository Solve Rates on Frozen 4-Bit `9B` Weights (`0` Gradients)**: `flask` `100.00%` (`1/1`), `astropy` `40.91%` (`9/22`), `requests` `37.50%` (`3/8`), `pytest` `36.84%` (`7/19`, `70.00%` precision), `xarray` `36.36%` (`8/22`), `django` `29.87%` (`69/231`), `scikit-learn` `28.12%` (`9/32`), `sympy` `26.67%` (`20/75`), `matplotlib` `26.47%` (`9/34`), `sphinx` `15.91%` (`7/44`), `pylint` `10.00%` (`1/10`), and `seaborn` `0.00%` (`0/2`).
   - **Multi-Wave Zero-Oracle `SCRAM` Recycling (`0.0%` Held-Out Test Feedback)**:
     - **Sweep 2 (`django` + `pytest`, 3 Waves, `v0.1.4.1 -> v0.1.4.4`)**: `22.40% -> 27.20% -> 32.80%` `RESOLVED` (`28 -> 34 -> 41 / 125`, `+46.43%` relative lift, `+0` Wave-3 regression verdicts).
     - **Sweep 3 (`sympy`, `sphinx`, `pylint`, `requests`, `flask`, 3 Waves, `v0.1.5.0 -> v0.1.5.1`)**: `14.40% -> 22.40% -> 23.20%` `RESOLVED` (`18 -> 28 -> 29 / 125`, `+61.11%` relative lift, `0 / 125` regression verdicts).
     - **Sweep 4 (`sphinx`, `xarray`, `seaborn`, `matplotlib`, `scikit-learn`, `astropy`, 2 Waves, Fixed `v0.1.5.5` Binary)**: `27.20% -> 30.40%` `RESOLVED` (`34 -> 38 / 125`, `+11.76%` single-recycle lift, `0 / 125` regression verdicts, `256` crystallized `.sappneuro` engrams, `2` `DeepSleepArchetype` merges, and `4.98M` lateral `STDP` updates across `~75.5h` continuous `70°C` single-GPU operation).
2. **`SWE-bench Lite` (`118`-Instance Multi-Repo Gauntlet + Hermetic `Slice 3` `A/B` Experiment, `v0.1.2.9`)**:
   - **`35 / 118` (`29.66%`) `RESOLVED` overall** (`28 / 78` = `35.90%` post-percolation across Slices 5–1; `38.89%` Slice-6 peak; `112 / 118` = `94.92%` `P2P`) and **`3 / 20` (`15.00%`) $\rightarrow$ `6 / 20` (`30.00%`, `2.00x`)** on the single-binary Hermetic `Slice 3` seeded `A/B` control (`0` paired `Arm A pass -> Arm B fail` regressions, `20 / 20` `P2P` in both arms).

---

## Verification & Re-Evaluation Quickstart (Tier 1 & Tier 2)

### 1. Tier 1 — Internal Bundle Integrity & Accounting Consistency Check (`< 1s`)
Requires only standard **Python 3.8+** (`0` third-party packages); verifies `SHA256SUMS.txt` file-manifest tamper-evidence and cross-checks all supplied predictions, CSV ledgers, patch-locking invariants, privacy/IP rules, and local post-hoc reports:

```bash
python scripts/verify_audit_bundle.py
```

### 2. Tier 2 — Independent Third-Party Patch Evaluation (Upstream Linux Docker `SWE-bench`)
To independently score SAPP's verbatim unified diffs inside Princeton's upstream Linux Docker evaluation containers without relying on our supplied `grading_reports/`:

```bash
# SWE-bench Verified — Unconfounded Single-Binary v0.1.6.0 Complete 500 / 500 Predictions (Final 2-Wave & Wave-1)
python -m swebench.harness.run_evaluation \
  --dataset_name SWE-bench/SWE-bench_Verified \
  --predictions_path predictions/verified_500_v0_1_6_0_single_binary/predictions_sapp_0_1_6_0_verified_500_final.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_6_0_single_binary_final

python -m swebench.harness.run_evaluation \
  --dataset_name SWE-bench/SWE-bench_Verified \
  --predictions_path predictions/verified_500_v0_1_6_0_single_binary/predictions_sapp_0_1_6_0_verified_500_wave1.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_6_0_single_binary_wave1

# SWE-bench Verified — Archival v0.1.4.1..v0.1.5.5 500 / 500 Predictions
python -m swebench.harness.run_evaluation \
  --dataset_name SWE-bench/SWE-bench_Verified \
  --predictions_path predictions/verified_500/merged_sweeps1_4_500_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_verified_archival_500

# SWE-bench Lite — 118-Instance Multi-Repo Gauntlet Predictions
python -m swebench.harness.run_evaluation \
  --dataset_name SWE-bench/SWE-bench_Lite \
  --predictions_path predictions/gauntlet_118/sapp_v0_1_2_9_merged_118_predictions.jsonl \
  --max_workers 4 \
  --run_id sapp_v0_1_2_9_118gauntlet
```

---

## Part I — Archival `SWE-bench Verified` Series (`500 / 500` Evaluated Across All `12` Repositories, `v0.1.4.1` – `v0.1.5.5`)

### A. `Sweeps 1 – 4` Scoreboard (`0` Gradient Updates, `$0.00` Cloud Spend, Local Py3.12 Post-Hoc Harness)

| Benchmark Stage | Repositories (`N`) | Emitted | `SCRAM`s | Held-Out `RESOLVED` (`F2P` + `P2P`) | Precision | Strict `P2P` · `Non-Regression Verdicts` | Connectome |
|---|---|---:|---:|---:|---:|---:|---|
| **Sweep 1 (`v0.1.4.1`)** | `django` [0..124] (`125`) | `56` | `69` | **`35 / 125` (`28.00%`)** | **`62.50%`** | `120 / 125` (`96.00%`) · **`123 / 125` (`98.40%`)** | `56` Engrams |
| **Sweep 2 — Wave 1 (`v0.1.4.1`)** | `django` (106), `pytest` (19) (`125`) | `49` | `76` | **`28 / 125` (`22.40%`)** | **`57.14%`** | `115 / 125` (`92.00%`) · **`123 / 125` (`98.40%`)** | `105` Engrams |
| **Sweep 2 — Wave 2 (`v0.1.4.3` Wheel)** | Recycle `76` `SCRAM`s (`0.0%` Oracle) (`125`) | `60` (`+11`) | `65` | **`34 / 125` (`27.20%`)** | `56.67%` | `114 / 125` (`91.20%`) · `122 / 125` (`97.60%`) | `116` Engrams |
| **Sweep 2 — Wave 3 (`v0.1.4.4` Wheel)** | Recycle `65` `SCRAM`s (`0.0%` Oracle) (`125`) | **`73` (`+13`)** | **`52`** | **`41 / 125` (`32.80%`, `+46.4%`)** | **`56.16%`** | `112 / 125` (`89.60%`) · **`122 / 125` (`97.60%`)** | `129` Engrams |
| **Sweep 3 — Wave 1 (`v0.1.5.0`)** | `sympy` (75), `sphinx` (31), `pylint` (10), `requests` (8), `flask` (1) (`125`) | `28` | `97` | **`18 / 125` (`14.40%`)** | **`64.29%`** | `122 / 125` (`97.60%`) · **`125 / 125` (`100.00%`)** | `157` Engrams |
| **Sweep 3 — Wave 2 (`v0.1.5.1` Wheel)** | Recycle `97` `SCRAM`s (`0.0%` Oracle) (`125`) | `52` (`+24`) | `73` | **`28 / 125` (`22.40%`, `+55.6%`)** | `53.85%` | `116 / 125` (`92.80%`) · **`125 / 125` (`100.00%`)** | `181` Engrams |
| **Sweep 3 — Wave 3 (`v0.1.5.1` Wheel)** | Recycle `73` `SCRAM`s (`0.0%` Oracle) (`125`) | **`56` (`+4`)** | **`69`** | **`29 / 125` (`23.20%`, `+61.1%`)** | **`51.79%`** | `115 / 125` (`92.00%`) · **`125 / 125` (`100.00%`)** | `185` Engrams |
| **Sweep 4 — Wave 1 (`v0.1.5.5`)** | `sphinx` (13), `xarray` (22), `seaborn` (2), `matplotlib` (34), `scikit-learn` (32), `astropy` (22) (`125`) | `60` | `65` | **`34 / 125` (`27.20%`)** | **`56.67%`** | `107 / 125` (`85.60%`) · **`125 / 125` (`100.00%`)** | `245` Engrams |
| **Sweep 4 — Wave 2 (`v0.1.5.5` Wheel)** | Recycle `65` `SCRAM`s (`0.0%` Oracle) (`125`) | **`71` (`+11`)** | **`54`** | **`38 / 125` (`30.40%`, `+11.8%`)** | **`53.52%`** | `101 / 125` (`80.80%`) · **`125 / 125` (`100.00%`)** | **`256` Engrams (`2` Merged)** |
| **Full `500 / 500` Benchmark** | **All `12 / 12` Repositories (`500` Verified Instances)** | **`256`** | **`244`** | **`143 / 500` (`28.60%`)** | **`55.86%`** | **`448 / 500` (`89.60%`)** · **`495 / 500` (`99.00%`)** | **`4.98M` STDP** |

**Metric definitions (why the two safety columns differ by `47` instances):**
- **Strict `P2P` (`448 / 500` = `89.60%`)**: instances whose grading report has `p2p_passed != False` — `143` `RESOLVED` + `244` zero-diff `SCRAM` abstentions + `61` `UNRESOLVED (F2P Fail)` patches whose existing `PASS_TO_PASS` suite still passed. It excludes `47` `UNRESOLVED (F2P Fail)` patches in which an edit/import/type error failed both `F2P` and `P2P`, plus the `5` `REGRESSION (P2P Fail)` verdicts.
- **Non-Regression Verdicts (`495 / 500` = `99.00%`; `250 / 250` = `100.00%` in Sweeps 3–4)**: instances whose held-out verdict is not `REGRESSION (P2P Fail)` (i.e., not a case where `F2P` passed but `P2P` regressed). Throughout this repository, "`0` regressions" or "`0` regression verdicts" specifically means `0` `REGRESSION (P2P Fail)` verdicts, not `100%` Strict `P2P`.

**`model_name_or_path` runtime-version attribution (`v0.1.4.1 -> v0.1.5.5`)**: In `merged_sweeps1_4_500_predictions.jsonl`, each row's `model_name_or_path` records the SAPP runtime version of the wave whose byte-locked output was submitted for that instance (`sapp-0.1.4.1`: `174`, `sapp-0.1.4.3`: `11`, `sapp-0.1.4.4`: `65`, `sapp-0.1.5.0`: `28`, `sapp-0.1.5.1`: `97`, `sapp-0.1.5.5`: `125`), all using the identical frozen `Qwen3.5-9B-Q4_K_M` GGUF (`0` gradients).

---

## Part II — `SWE-bench Lite` (`118`-Instance Gauntlet & Single-Binary Hermetic `A/B` Control)

### A. Controlled Single-Binary Hermetic `Slice 3` Test-Time Learning `A/B` Experiment (`2.00x`, `0` Gradients)

Using the **exact same frozen `SAPP v0.1.2.9` binary** and **exact same frozen `Qwen3.5-9B-Q4_K_M` model weights** on the `20` blind `django/django` instances of `Slice 3` (`0.0%` Slice-3 contamination; `0` text/diff playbooks injected; evaluated via local post-hoc `F2P`/`P2P` harness):

| Metric | Arm A: Cold `0`-Engram Baseline | Arm B: Seeded (`Slices 4–6` Connectome) | Measured Shift |
|---|---:|---:|---:|
| **Held-Out `RESOLVED` (`F2P` & `P2P` Pass)** | **`3 / 20` (`15.00%`)** | **`6 / 20` (`30.00%`)** | **`2.00x` (`+15.00` pp)** |
| **Paired Regressions (`Arm A Pass -> Arm B Fail`)** | — | **`0 / 3` (`0.00%`)** | **`100%` win retention** |
| **Emitted Patch Precision (`RESOLVED / Emitted`)** | `3 / 9` (`33.33%`) | **`6 / 10` (`60.00%`)** | **`+26.67` pp (`1.80x`)** |
| **Held-Out `PASS_TO_PASS` (`P2P`) Safety** | **`20 / 20` (`100.00%`)** | **`20 / 20` (`100.00%`)** | **`0.00%` regressions** |

### B. 118-Instance Multi-Repo `SWE-bench Lite` Gauntlet (`v0.1.2.9`, `Slice 3 -> 4 -> 5 -> 6 -> 2 -> 1`)

| Execution Order | Repo Composition | N | Held-Out `RESOLVED` | Pass Rate | `P2P` Non-Regression | Cumulative `STDP` Updates | Consolidated Engrams |
|---|---|---:|---:|---:|---:|---:|---:|
| **1. Slice 3 (Cold Start)** | `django/django` (20) | 20 | 3 | `15.00%` | `20 / 20` (`100.0%`) | `152,797` | `9` |
| **2. Slice 4 (Warmup)** | `django/django` (20) | 20 | 4 | `20.00%` | `16 / 20` (`80.0%`) | `265,132` | `23` |
| **3. Slice 5 (Percolation)** | `django` (19) + `sympy` (1) | 20 | **7** | **`35.00%`** | `18 / 20` (`90.0%`) | `376,812` | `38` |
| **4. Slice 6 (Multi-Repo Peak)** | `django` (9) + `sympy` (9) | 18 | **7** | **`38.89%`** | **`18 / 18` (`100.0%`)** | `505,051` | `49` |
| **5. Slice 2 (Cross-Repo Transfer)** | `sympy/sympy` (20) | 20 | **7** | **`35.00%`** | **`20 / 20` (`100.0%`)** | `659,772` | `61` |
| **6. Slice 1 (Sustained Plateau)** | `sympy/sympy` (20) | 20 | **7** | **`35.00%`** | **`20 / 20` (`100.0%`)** | `907,219` | `72` |
| **Post-Percolation (`Slices 5–1`)** | `django` (28) + `sympy` (50) | **78** | **28** | **`35.90%`** | **`76 / 78` (`97.44%`)** | — | — |
| **Full 118-Instance Gauntlet** | **`django` (68) + `sympy` (50)** | **118** | **35** | **`29.66%`** | **`112 / 118` (`94.92%`)** | **`907,219`** | **`72`** |

---

## Known Limitations & Unsolved Failure Modes

1. **`~70%` of `SWE-bench Verified` Remains Unsolved on Quantized 4-Bit `9B` Weights**:
   - In the archival `500`-instance suite, `357 / 500` (`71.40%`) remained unsolved (`244` zero-diff `SCRAM` abstentions + `113` non-resolving emissions). Deep multi-module refactors, implicit framework conventions, and symbolic edge cases hit real localization and working-memory ceilings on a `5.6 GiB` 4-bit `9B` checkpoint.
2. **Submit-Gate Calibration vs. Turnover (`v0.1.6.0` Backlog)**:
   - While `v0.1.6.0` increased multi-file reach and drove regressions down `6 -> 2 -> 0`, uncalibrated single-token `lm_head` `[A]/[B]` decision probes lowered submit precision (`41.7%–51.8%` vs `55.86%`) and caused `~8–12` solved-set swaps per sweep—directly motivating the `v0.1.6.1` Brier/RLCD `JointSchemaHead` + 4-Compartment VSA upgrade.
3. **Simulation vs. Physical Hardware-in-the-Loop (`Beta` Hardware Bench Pending Grant Capital)**:
   - Software benchmarks in `predictions/` and `grading_reports/` exercise real `100k–650k+` LOC repositories inside upstream Linux Docker containers (`swebench==5.0.2`), and the `72`-episode Tandem `Murmur3` Spinal + 4-Compartment VSA Robotics benchmark (`grading_reports/robotics_tandem_v0_1_7_5/`) exercises deterministic `500 Hz` / `1 kHz` 7-DOF rigid-body contact, Coulomb friction, CoM wrench, and DLS-Jacobian simulation paired with SAPP's air-gapped 3D MuJoCo WASM validation laboratory (`25.00% -> 95.83% -> 100.00%`, `0` catastrophic collisions). **`0` physical servo or benchtop robotics actuator experiments have been performed to date**—funding the physical manipulator/sensor testbench and dedicated lab space is the direct purpose of the grant hardware budget.

---

## High-Level System Interface (Black-Box Control Loop)

```mermaid
flowchart LR
    Input["Task / Multi-Camera RGB24 / Repo State\n(Held-Out Oracle Withheld)"] --> Cortical["Frozen 4-Bit 9B Policy Backbone\n(Qwen3.5-9B-Q4_K_M, 0 Gradients)"]
    Subcortical["644 KB - 1.2 MB CPU-L3 Plasticity & Bitwise Gate\n(.sappneuro + CfC + 256-Bit Masks, 0 B GPU VRAM)"] <--> Cortical
    Cortical --> Fork["<80 us Zero-Copy VRAM KV/SSM Branch\n(SharedKVReflex System-1 Rubric)"]
    Fork --> Crucible["In-RAM Copy-on-Write ShadowCrucible\n(<3 ms AST + Execution + <5 us Spinal E-Stop)"]
    Crucible -->|Verified Output or 0-Line Fail-Closed SCRAM| Output["Committed Patch / Bounded Actuator Command"]
    Crucible -->|Endogenous Hindsight Consolidation| Subcortical
```

---

## Repository Directory Map

- `grading_reports/deepmind_robosim_gauntlet_so101/` & `reports/SAPP_DEEPMIND_ROBOSIM_GAUNTLET_BENCHMARK.md` — **Formal Third-Party Google DeepMind `robosim_gauntlet` (`SO-101`, `180` `.mcap` CRN Rollouts) Evaluation Bundle** (`v0` `5/45` [`11.11%`] & `v1` `22/45` [`48.89%`] vs. `SAPP Wave 1` `22/45` $\rightarrow$ **`SAPP Wave 2` `28/45` [`62.22%`]**, `4 / 4` exact McNemar `"BETTER"` verdicts, `p = 0.0156 < 0.025`).
- `grading_reports/deepmind_robosim_gauntlet_talos5ft/` & `reports/SAPP_TALOS5FT_HUMANOID_GAUNTLET_AND_CODESIGN.md` — **Unanchored `1.52 m` `Talos-5ft` Bipedal Humanoid `robosim_gauntlet` (`135` `.mcap` CRN Rollouts) & OpenCASCADE Printable Hardware Co-Design Bundle** (`9/45` [`20.00%`] $\rightarrow$ `38/45` [`84.44%`] $\rightarrow$ **`40/45` [`88.89%`, `4.44x`, `p = 4.66e-10`, `"BETTER"`]**, `100.0%` fault-abort precision, `0` safety vetoes).
- `grading_reports/embodied_9b_and_multi_env_biped/`, `figures/robotics_v0_1_7_5/`, & `reports/SAPP_EMBODIED_9B_MOTOR_ISA_AND_MULTI_ENV_SUITE.md` — **Top-Down Frozen `Qwen3.5-9B` Embodied Motor-ISA, `846 µs` Zero-Token VSA Motor Engram Recall (`0xb45f628a256e16c6`), Coupled `Build123d` Printable B-Rep Co-Design (`SO-101` `1/12 -> 12/12` CRN `ADOPT` + `8/8` `supports=OFF` Parts), & Multi-Environment Bipedal Suite** (`5/5` randomized strewn-obstacle rooms with `0` collisions & `5.0 mm` mean residual, `0.25°` vs `88.0°` mechanical latch-bolt door breach, `3.4 mm` & `19.6 mm` spacious two-room apartment runs, and 2×2 verification sheets).
- `grading_reports/official_princeton_docker_v0_1_6_0/` — **Canonical Upstream Princeton Linux Docker (`swebench==5.0.2`) `500 / 500` Evaluation Summary & Per-Container JSONs** (`sapp-0.1.6.0__Qwen3.5-9B-Q4_K_M.sapp_v0_1_6_0_single_binary_final.json`: **`145 / 500` = `29.00%` `RESOLVED`**; `..._wave1.json`: **`126 / 500` = `25.20%` `RESOLVED`**, `+19` Wave-2 lift; and `official_swebench_per_instance_307_reports.json` with full `FAIL_TO_PASS` & `PASS_TO_PASS` container arrays).
- `grading_reports/official_princeton_docker_v0_1_6_1_slice25/`, `predictions/slice_25_v0_1_6_1_bug_closure/`, & `reports/SAPP_V0_1_6_1_BUG_CLOSURE_SLICE25_AUDIT.md` — **Official Upstream Princeton Linux Docker (`swebench==5.0.2`) `25`-Instance `v0.1.6.1` Adversarial Bug-Closure Validation Bundle** (`6 / 25` Wave 1 $\rightarrow$ `7 / 25` Final `RESOLVED` from `0` engrams, cutting historical `v0.1.6.0` `P2P` regressions `14 -> 5` [`-64.29%`] with `10 / 10` Strict `P2P` on controls and `13` verbatim per-container reports).
- `grading_reports/robotics_tandem_v0_1_7_5/robotics_multiwave_perturbation_report.json` & `reports/SAPP_ROBOTICS_TANDEM_SPINE_BENCHMARK.md` — **Tandem `Murmur3` Spinal + 4-Compartment VSA Robotics Simulation & URDF Readiness Benchmark** (`72` physical perturbation rollouts across `3` waves: `6/24 -> 23/24 -> 24/24`, `0` catastrophic collisions across `5,085` `1 kHz` ticks at `2.32 µs` mean / `4.60 µs` p99, `0.955 µs` `468B FWC3` hot-swaps, `304 -> 310` `SWE-bench` connectome co-residency with `0` evictions, and `3` `72`-sample Halton `URDF/MJCF` design audits).
- `reports/SAPP_V0_1_6_0_SINGLE_BINARY_500_AUDIT.md` & `reports/v0_1_6_0_single_binary_wave1_to_wave2_unlocks.csv` — **Primary Unconfounded Single-Binary `v0.1.6.0` `500 / 500` Technical Audit & `248`-row `Wave 1 SCRAM -> Wave 2` Unlock Ledger** (`+19` official Docker Wave-2 solves, `454 / 500` = `90.80%` Strict `P2P`, `486 / 500` = `97.20%` Non-Regression, `488 / 500` = `97.60%` parity with local pre-check).
- `predictions/verified_500_v0_1_6_0_single_binary/` & `grading_reports/verified_500_v0_1_6_0_single_binary/` — Verbatim `v0.1.6.0` single-binary unified git diffs (`sweep1..4` Wave-1 & Final, `predictions_sapp_0_1_6_0_verified_500_wave1.jsonl`, and `predictions_sapp_0_1_6_0_verified_500_final.jsonl`) + per-instance held-out `F2P`/`P2P` JSON reports and `rollup_sapp_0_1_6_0_verified_500.json`.
- `manifests/frozen_v0_1_6_0_provenance_manifest.json` — Pre-run `SHA-256` cryptographic hash-lock manifest for `swe_bench_0_1_6_0.exe` (`49b38d51...`), `Qwen3.5-9B-Q4_K_M.gguf` (`cd76ec20...`), and all four blind `125`-issue splits.
- `reports/SAPP_VERIFIED_500_FULL_GAUNTLET_AUDIT.md` — Archival `v0.1.4.1–v0.1.5.5` `500 / 500` (`12`-repository) `SWE-bench Verified` empirical, methodological & failure-mode audit (`143 / 500` = `28.60%` `RESOLVED`; `495 / 500` = `99.00%` Non-Regression Verdict Safety).
- `reports/sweep4_experience_wheel_wave1_to_wave2_unlocks.csv` — `65`-row Sweep 4 `Wave 1 SCRAM -> Wave 2` zero-oracle unlock & held-out verdict ledger (`34 -> 38` `RESOLVED`, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_375_AND_SWEEP4_LIVE_AUDIT.md` & `reports/sweep3_experience_wheel_wave1_to_wave3_unlocks.csv` — Archival `Sweeps 1–3` (`375 / 500`) milestone audit & `97`-row Sweep 3 unlock ledger (`+61.11%` relative lift, `0` `REGRESSION (P2P Fail)` verdicts).
- `reports/SAPP_VERIFIED_250_EXPERIENCE_WHEEL_AUDIT.md`, `reports/sapp_verified_250_connectome_provenance.csv`, `reports/sweep2_experience_wheel_wave1_to_wave2_unlocks.csv`, `reports/sweep2_experience_wheel_wave2_to_wave3_unlocks.csv` — Archival `Sweeps 1–2` (`250 / 500`) milestone audit & unlock ledgers (`+46.43%` relative lift).
- `reports/SAPP_V0_1_2_9_118GAUNTLET_FORENSIC_AUDIT.md` & `reports/SAPP_V0_1_3_0_ALPHA_VERIFICATION_BRIEF.md` — Archival `118`-episode `SWE-bench Lite` forensic root-cause audit, single-binary `Slice 3` `A/B` analysis, and `v0.1.3.0-alpha.0` hardening brief.
- `predictions/verified_500/` — Raw `SWE-bench Verified` unified git diffs (`sweep1`, `sweep2_wave1..3`, `sweep3_wave1..3`, `sweep4_wave1..2`, `merged_sweeps1_2_250`, `merged_sweeps1_3_375`, and **`merged_sweeps1_4_500_predictions.jsonl`**) for independent upstream Linux Docker evaluation.
- `predictions/gauntlet_118/` & `predictions/slice3_hermetic_ab/` — Raw `SWE-bench Lite` unified git diffs (`118`-instance gauntlet and `20 + 20` paired `Slice 3` `A/B`).
- `grading_reports/verified_500/`, `grading_reports/gauntlet_118/`, & `grading_reports/slice3_hermetic_ab/` — Per-instance post-hoc `F2P` / `P2P` JSON evaluation reports generated against upstream held-out `test_patch` specs via SAPP's local Windows / Python 3.12 grading harness.
- `manifests/connectome_checkpoint_manifest.json` — Self-published `SHA-256` and byte-size state-progression manifest of withheld `.sappneuro` connectome checkpoints (`9 -> 256` engrams, `4.98M` STDP updates; internal bundle integrity record rather than independent third-party generation provenance).
- `scripts/verify_audit_bundle.py` — Zero-dependency Python 3 **Internal Bundle Integrity & Accounting Consistency Check** (`SHA-256` file-manifest tamper-evidence + `100%` deterministic accounting reconciliation across all `500` `Verified` + `118` `Lite` + `20` `A/B` supplied artifacts).
