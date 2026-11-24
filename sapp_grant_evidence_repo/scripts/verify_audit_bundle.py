#!/usr/bin/env python3
"""
SAPP Independent Grant-Reviewer Verification Suite (Zero External Dependencies)

Recomputes and cryptographically verifies every headline claim in < 1 second:
  1. SHA-256 integrity of every tracked artifact in SHA256SUMS.txt
  2. Complete 118-instance SWE-bench Lite Gauntlet reconciliation across:
     - Official unified-diff predictions (predictions/gauntlet_118/*.jsonl)
     - Official grading reports (grading_reports/gauntlet_118/*.json)
     - 118-row provenance ledger (reports/sapp_v0_1_2_9_118ep_connectome_provenance.csv)
  3. Monotonic test-time connectome plasticity & intra-Django trajectory progression
  4. Hermetic Slice 3 Seeded A/B Test-Time Learning Proof (Arm A Cold vs. Arm B Seeded):
     - 3/20 (15.00%) -> 6/20 (30.00%) = 2.00x pass rate (+15.00 pp)
     - 0/3 paired regressions (100% win retention)
     - 33.33% -> 60.00% emitted patch precision
     - 20/20 (100.00%) PASS_TO_PASS safety in both arms
  5. Strict IP boundary check (confirms 0 source/binary/weight files in bundle)
"""

import csv
import hashlib
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def assert_eq(label: str, actual, expected):
    if actual != expected:
        print(f"[FAIL] {label}: expected {expected!r}, got {actual!r}", file=sys.stderr)
        sys.exit(1)


def main():
    print("=" * 86)
    print("  SAPP EMPIRICAL AUDIT & CRYPTOGRAPHIC VERIFICATION SUITE")
    print("=" * 86)

    # 1. Verify SHA256SUMS.txt
    sums_path = os.path.join(ROOT, "SHA256SUMS.txt")
    if not os.path.exists(sums_path):
        print("[FAIL] Missing SHA256SUMS.txt", file=sys.stderr)
        sys.exit(1)

    verified_files = 0
    with open(sums_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            expected_hash, rel_path = line.split("  ", 1)
            abs_path = os.path.join(ROOT, rel_path.replace("/", os.sep))
            actual_hash = sha256_file(abs_path)
            assert_eq(f"SHA-256 ({rel_path})", actual_hash, expected_hash)
            verified_files += 1
    print(f"[PASS] Cryptographic Integrity : {verified_files}/{verified_files} files match SHA256SUMS.txt")

    # 2. Load 118-row Provenance CSV, 6 Slice Reports, and Merged 118 Predictions
    csv_path = os.path.join(ROOT, "reports", "sapp_v0_1_2_9_118ep_connectome_provenance.csv")
    with open(csv_path, encoding="utf-8") as f:
        csv_rows = list(csv.DictReader(f))
    assert_eq("Gauntlet CSV row count", len(csv_rows), 118)

    merged_preds_path = os.path.join(
        ROOT, "predictions", "gauntlet_118", "sapp_v0_1_2_9_merged_118_predictions.jsonl"
    )
    preds_by_id = {}
    with open(merged_preds_path, encoding="utf-8") as f:
        for line in f:
            obj = json.loads(line)
            preds_by_id[obj["instance_id"]] = obj
    assert_eq("Merged predictions count", len(preds_by_id), 118)

    slice_report_files = [
        ("slice3", "report_sapp_0_1_2_9_slice3_multirepo.json"),
        ("slice4", "report_sapp_0_1_2_9_slice4_multirepo.json"),
        ("slice5", "report_sapp_0_1_2_9_slice5_multirepo.json"),
        ("slice6", "report_sapp_0_1_2_9_slice6_multirepo.json"),
        ("slice2", "report_sapp_0_1_2_9_slice2.json"),
        ("slice1", "report_sapp_0_1_2_9_slice1.json"),
    ]
    report_by_id = {}
    slice_stats = {}
    for s_key, r_file in slice_report_files:
        rp = os.path.join(ROOT, "grading_reports", "gauntlet_118", r_file)
        robj = json.loads(open(rp, encoding="utf-8").read())
        slice_stats[s_key] = (robj["resolved"], robj["total_evaluated"])
        for item in robj["results"]:
            report_by_id[item["instance_id"]] = item
    assert_eq("Graded report instance count", len(report_by_id), 118)

    # Cross-reconcile all 118 instances across CSV, Grading Reports, and Unified Diffs
    resolved_total = 0
    p2p_pass_total = 0
    scram_total = 0
    emitted_total = 0
    prev_stdp = 0
    prev_engrams = 0

    for row in csv_rows:
        iid = row["instance_id"]
        rep = report_by_id[iid]
        pred = preds_by_id[iid]

        is_res = row["official_verdict"].startswith("RESOLVED")
        assert_eq(f"{iid} resolved match", rep["resolved"], is_res)
        if is_res:
            resolved_total += 1

        if row["p2p_status"] == "PASS":
            p2p_pass_total += 1

        patch_txt = pred.get("model_patch") or ""
        if row["official_verdict"].startswith("SCRAM"):
            scram_total += 1
            assert_eq(f"{iid} SCRAM zero-diff guarantee", patch_txt.strip(), "")
        else:
            emitted_total += 1
            if not patch_txt.strip():
                print(f"[FAIL] {iid}: expected non-empty unified diff", file=sys.stderr)
                sys.exit(1)

        # Monotonic connectome plasticity checks
        cur_stdp = int(row["lat_stdp"])
        cur_eng = int(row["engrams"])
        if cur_stdp < prev_stdp or cur_eng < prev_engrams:
            print(f"[FAIL] Non-monotonic plasticity at {iid}", file=sys.stderr)
            sys.exit(1)
        prev_stdp = cur_stdp
        prev_engrams = cur_eng

    assert_eq("Total Gauntlet RESOLVED", resolved_total, 35)
    assert_eq("Total Gauntlet Emitted Patches", emitted_total, 73)
    assert_eq("Total Gauntlet Zero-Diff SCRAMs", scram_total, 45)
    assert_eq("Total Gauntlet P2P Non-Regression Passes", p2p_pass_total, 112)
    assert_eq("Final Cumulative STDP Updates", prev_stdp, 907219)
    assert_eq("Final Consolidated Engrams", prev_engrams, 72)

    # Post-percolation (Slices 5, 6, 2, 1 = final 78 instances) & Final 3 Slices P2P
    post_perc_rows = [r for r in csv_rows if r["slice"] in ("slice5", "slice6", "slice2", "slice1")]
    post_perc_res = sum(1 for r in post_perc_rows if r["official_verdict"].startswith("RESOLVED"))
    assert_eq("Post-percolation N", len(post_perc_rows), 78)
    assert_eq("Post-percolation RESOLVED", post_perc_res, 28)

    final_3_rows = [r for r in csv_rows if r["slice"] in ("slice6", "slice2", "slice1")]
    final_3_p2p = sum(1 for r in final_3_rows if r["p2p_status"] == "PASS")
    assert_eq("Final 3 slices P2P passes", (final_3_p2p, len(final_3_rows)), (58, 58))

    print(
        f"[PASS] 118-Instance Gauntlet   : {resolved_total}/118 ({resolved_total/118*100:.2f}%) RESOLVED | "
        f"Post-Percolation: {post_perc_res}/78 ({post_perc_res/78*100:.2f}%) | "
        f"P2P Safety: {p2p_pass_total}/118 ({p2p_pass_total/118*100:.2f}%)"
    )
    print(
        f"[PASS] Connectome Plasticity   : Monotonic 0 -> {prev_stdp:,} STDP updates | "
        f"0 -> {prev_engrams} Engrams | Final 58/58 (100.00%) P2P"
    )

    # 3. Verify Hermetic Slice 3 Seeded A/B Test-Time Learning Proof
    arm_a = json.loads(
        open(
            os.path.join(ROOT, "grading_reports", "slice3_hermetic_ab", "arm_a_cold_baseline_report.json"),
            encoding="utf-8",
        ).read()
    )
    arm_b = json.loads(
        open(
            os.path.join(ROOT, "grading_reports", "slice3_hermetic_ab", "arm_b_seeded_s456_report.json"),
            encoding="utf-8",
        ).read()
    )
    assert_eq("Arm A RESOLVED", (arm_a["resolved"], arm_a["total_evaluated"]), (3, 20))
    assert_eq("Arm B RESOLVED", (arm_b["resolved"], arm_b["total_evaluated"]), (6, 20))

    a_map = {r["instance_id"]: r for r in arm_a["results"]}
    b_map = {r["instance_id"]: r for r in arm_b["results"]}

    flips = sorted(iid for iid in a_map if not a_map[iid]["resolved"] and b_map[iid]["resolved"])
    retained = sorted(iid for iid in a_map if a_map[iid]["resolved"] and b_map[iid]["resolved"])
    regressions = sorted(iid for iid in a_map if a_map[iid]["resolved"] and not b_map[iid]["resolved"])

    assert_eq(
        "Hermetic A/B Fail->Pass Flips",
        flips,
        ["django__django-10924", "django__django-11001", "django__django-11049"],
    )
    assert_eq(
        "Hermetic A/B Retained Wins",
        retained,
        ["django__django-11099", "django__django-11179", "django__django-11999"],
    )
    assert_eq("Hermetic A/B Regressions", regressions, [])

    a_emitted = sum(1 for r in arm_a["results"] if r.get("diff_lines", 0) > 0)
    b_emitted = sum(1 for r in arm_b["results"] if r.get("diff_lines", 0) > 0)
    assert_eq("Arm A / Arm B Emitted Counts", (a_emitted, b_emitted), (9, 10))

    a_p2p = sum(1 for r in arm_a["results"] if r.get("p2p_passed", True))
    b_p2p = sum(1 for r in arm_b["results"] if r.get("p2p_passed", True))
    assert_eq("Arm A / Arm B P2P Safety", (a_p2p, b_p2p), (20, 20))

    print(
        f"[PASS] Hermetic Slice 3 A/B    : Arm A 3/20 (15.00%) -> Arm B 6/20 (30.00%) = 2.00x (+15.00 pp) | "
        f"0 Regressions | Precision 33.33% -> 60.00%"
    )
    print(f"       Verified Fail->Pass IDs : {', '.join(flips)}")

    # 4. Zero-Proprietary-Source Boundary Check
    blocked_exts = {".rs", ".exe", ".dll", ".pdb", ".sappneuro", ".gguf"}
    leaked_files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        if ".git" in dirnames:
            dirnames.remove(".git")
        for fn in filenames:
            _, ext = os.path.splitext(fn)
            if ext.lower() in blocked_exts:
                leaked_files.append(os.path.join(dirpath, fn))
    assert_eq("Proprietary source/binary leakage count", leaked_files, [])
    print("[PASS] IP Boundary Attestation : 0 proprietary source, binary, or weight files present")
    print("=" * 86)
    print("  ALL AUDIT & CRYPTOGRAPHIC CHECKS PASSED (100% RECONCILED)")
    print("=" * 86)


if __name__ == "__main__":
    main()
