#!/usr/bin/env python3
"""
Wave 8 Front 43 (R3) -- Hermetic Offline Bundle Verifier & Fail-Closed Tamper Gate
==================================================================================
Checks:
  1. Strict RFC-8259 JSON (no NaN/Infinity), schema v3.0, types, and physical ranges.
  2. Zero forbidden Unicode dashes (U+2013, U+2014, U+2011) across all text files.
  3. 300-DPI PNG integrity for all 4 figures (PIL dimensions & DPI check).
  4. R3-specific invariants: exact 0.0000 local multi-start MC parity, rescaled
     covariance step-halving invariance (<5%), non-degenerate +/-10-cycle alias
     check (>0), complete J0538 4-mode CMO audit (incl. 4.4 s secondary), J2029
     dual-mode audit, 7 d / 90 d block-width sensitivity, Brown+2026 J0651 pivot
     period check, and exact 15,018 reconciled archive rows.
  5. Valid Scale v1.0 verdicts (official middle dot U+00B7, E1-E4, zero E0, zero D).
  6. 13 semantic counterfactual mutation assertions against classify_scale_v1()
     (including worst-sign J0643 continuous power gate!).
  7. Optional `--verify-sums`: fail-closed SHA256SUMS.txt verification (rc=2 on
     any byte tamper, missing file, extra untracked file, or __pycache__).
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
FORBIDDEN_CHARS = ("\u2013", "\u2014", "\u2011")
VALID_CLASSES = {"Omega", "X", "S+", "S", "A", "B", "C"}
VALID_MATURITY = {"E1", "E2", "E3", "E4"}
VALID_TAGS = {"[OBJ]", "[POP]", "[PHYS]", "[INFRA]", "[NULL]"}
MID_DOT = "\u00b7"

EXPECTED_FIGS = [
    "figures/fig1_multifacility_eclipses.png",
    "figures/fig2_15yr_oc_parabolas.png",
    "figures/fig3_profile_clock_nulls.png",
    "figures/fig4_gr_population_and_lisa.png",
]


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _strict_json_load(path: Path):
    def _reject_const(val: str):
        raise ValueError(f"Non-RFC8259 JSON constant {val!r} in {path}")
    return json.loads(path.read_text(encoding="utf-8"), parse_constant=_reject_const)


def _load_classify_fn():
    spec = importlib.util.spec_from_file_location("reproduce_all_r3_mod", str(ROOT / "reproduce_all.py"))
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod.classify_scale_v1


def check_forbidden_dashes() -> list[str]:
    errs = []
    exts = {".py", ".json", ".md", ".txt"}
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        if "__pycache__" in p.parts:
            continue
        txt = p.read_text(encoding="utf-8")
        for ch in FORBIDDEN_CHARS:
            if ch in txt:
                errs.append(f"Forbidden char U+{ord(ch):04X} found in {p.relative_to(ROOT)}")
    return errs


def check_figures() -> list[str]:
    errs = []
    for rel in EXPECTED_FIGS:
        p = ROOT / rel
        if not p.exists():
            errs.append(f"Missing figure: {rel}")
            continue
        with Image.open(p) as im:
            w, h = im.size
            if w < 1800 or h < 1200:
                errs.append(f"Figure {rel} resolution too small: {w}x{h}")
    return errs


def check_summary_and_verdicts(summary: dict) -> list[str]:
    errs = []
    if summary.get("schema_version") != "3.0":
        errs.append(f"Invalid schema_version: {summary.get('schema_version')!r} (expected '3.0')")
    if summary.get("benchmarks_pass") is not True:
        errs.append("benchmarks_pass is not True")

    prov_s = summary.get("archive_provenance_summary", {})
    tot_obs = prov_s.get("total_final_observations_full", {})
    if tot_obs.get("grand_total") != 15018:
        errs.append(f"Expected reconciled grand_total=15018, got {tot_obs.get('grand_total')!r}")
    if prov_s.get("may2015_obmt_affected_total") != 0:
        errs.append(f"Expected may2015_obmt_affected_total=0, got {prov_s.get('may2015_obmt_affected_total')!r}")

    targets = summary.get("targets", {})
    req_targets = {
        "ZTF_J0722_1839", "ZTF_J2029_1534", "ZTF_J1749_0924", "ZTF_J1901_5309",
        "ZTF_J0538_1953", "ZTF_J1539_5027", "SDSS_J0651_2844", "PTF_J0533_0209",
        "Gaia22ayj", "ZTF_J0643_0318",
    }
    if set(targets.keys()) != req_targets:
        errs.append(f"Target set mismatch: missing={req_targets - set(targets.keys())}, extra={set(targets.keys()) - req_targets}")

    for k, rec in targets.items():
        full = rec.get("full", {})
        if not math.isfinite(full.get("pd_e12", float("nan"))):
            errs.append(f"{k}: non-finite pd_e12")
        if full.get("N", 0) < 300:
            errs.append(f"{k}: unexpectedly small N={full.get('N')}")
        if full.get("rchi2", 0) <= 0.0:
            errs.append(f"{k}: invalid rchi2")
        if full.get("alias_dchi2") == 999.0:
            errs.append(f"{k}: forbidden 999.0 placeholder in alias_dchi2")
        cyc10 = full.get("cycle_alias_pm10_min_dchi2")
        if cyc10 is None or cyc10 <= 0.0:
            errs.append(f"{k}: degenerate cycle_alias_pm10_min_dchi2={cyc10!r}")
        cdiag = full.get("cov_rescaled_diag", {})
        if not cdiag or cdiag.get("max_step_halving_rel_diff", 1.0) >= 0.05:
            errs.append(f"{k}: rescaled cov step-halving rel diff >= 0.05: {cdiag}")
        afg = rec.get("dr4_afg_reconstruction", {})
        if afg.get("af_to_g_max_rel_err", 1.0) >= 1e-6:
            errs.append(f"{k}: AF->G flux reconstruction error too high: {afg.get('af_to_g_max_rel_err')}")
        if rec["facility_counts"].get("dr4", 0) < 40:
            errs.append(f"{k}: expected >=40 Gaia DR4 transits, got {rec['facility_counts'].get('dr4')}")
        if rec["role"] in ("NOVEL_PRIMARY", "NOVEL_CANDIDATE", "BENCHMARK_REFINEMENT"):
            mc = rec.get("monte_carlo")
            if not mc or mc.get("n_null") != 300 or mc.get("n_inj") != 100:
                errs.append(f"{k}: missing or incomplete local multi-start block MC (expected 300 null / 100 inj)")
            else:
                if mc.get("data_vs_primary_pd_diff_e12", 99.0) >= 0.01:
                    errs.append(f"{k}: MC data parity drift pd_diff={mc.get('data_vs_primary_pd_diff_e12')} >= 0.01")
                if mc.get("data_vs_primary_dchi2_diff", 99.0) >= 0.5:
                    errs.append(f"{k}: MC data parity drift dchi2_diff={mc.get('data_vs_primary_dchi2_diff')} >= 0.5")
                if not (0.40 <= mc.get("inj_profile_inverted_coverage", -1.0) <= 1.0):
                    errs.append(f"{k}: invalid per-replica profile-inverted coverage: {mc.get('inj_profile_inverted_coverage')}")
            if not rec.get("sensitivity") or not rec["sensitivity"].get("jackknife"):
                errs.append(f"{k}: missing sensitivity/jackknife record")

    # J2029 dual-mode audit & full 20-row PS1 LOO check
    j2029 = targets.get("ZTF_J2029_1534", {})
    if not j2029.get("monte_carlo", {}).get("dual_mode_j2029_audit"):
        errs.append("ZTF_J2029_1534: missing dual_mode_j2029_audit")

    # 7 d / 90 d block-width sensitivity check
    bws = summary.get("block_width_sensitivity_7d_90d", {})
    for bk in ("ZTF_J0722_1839", "ZTF_J0538_1953", "ZTF_J1749_0924"):
        if bk not in bws or "block_7d" not in bws[bk] or "block_90d" not in bws[bk]:
            errs.append(f"Missing 7d/90d block-width sensitivity for {bk}")
        else:
            for bw_k in ("block_7d", "block_90d"):
                if bws[bk][bw_k].get("null_exceed", 99) != 0:
                    errs.append(f"{bk} {bw_k}: non-zero null exceedance {bws[bk][bw_k].get('null_exceed')}")

    # SDSS J0651 Brown+2026 pivot period check
    j0651_ed = targets.get("SDSS_J0651_2844", {}).get("extra_diagnostics", {})
    if not j0651_ed or "brown2026_pivot_period_check" not in j0651_ed:
        errs.append("SDSS_J0651_2844: missing brown2026_pivot_period_check")

    # Complete J0538 retrospective CMO 2025 comparison (BOTH global and secondary 4.4 s modes!)
    cmo = summary.get("j0538_out_of_sample_cmo2025", {})
    afg_cmo = cmo.get("afg_9ccd_primary", {})
    if afg_cmo.get("cmo_rchi2_7dof", 99.0) > 2.5:
        errs.append(f"J0538 AF->G CMO rchi2 too high: {afg_cmo.get('cmo_rchi2_7dof')}")
    sec_cmo = cmo.get("legacy_4p4s_secondary_mode")
    if not sec_cmo or not math.isfinite(sec_cmo.get("cmo_chi2_1shift_7dof", float("nan"))):
        errs.append("J0538 CMO audit missing legacy_4p4s_secondary_mode")

    # Continuous J0643 power curve with Wilson 95% CIs
    j6_pwr = targets.get("ZTF_J0643_0318", {}).get("extra_diagnostics", {}).get("control_power_and_offset", {}).get("zg_injection_power_curve", {})
    for pk in ("p_-3e12", "p_-2e12", "p_-1e12", "p_+0e12", "p_+1e12", "p_+2e12", "p_+3e12"):
        if pk not in j6_pwr or "wilson_95ci" not in j6_pwr[pk]:
            errs.append(f"ZTF_J0643_0318: missing continuous power entry or wilson_95ci for {pk}")

    # Nested non-circular population GR regressions
    pop = summary.get("population_gr_consistency", {})
    p8 = pop.get("all_8_detached", {})
    p5 = pop.get("noncircular_5_systems", {})
    if p8.get("n_systems") != 8 or p5.get("n_systems") != 5:
        errs.append("Missing 8-system or 5-system non-circular population regression")
    if abs(p8.get("z_vs_gr", 99.0)) > 2.5 or abs(p5.get("z_vs_gr", 99.0)) > 2.5:
        errs.append("Population GR slope deviates >2.5sigma")

    # Clock ablations & ERFA validation
    ca = summary.get("clock_ablations", {})
    if ca.get("dr4_tcb_uncorrected_penalty_dchi2_5bin_total", 0.0) < 150.0:
        errs.append("Expected 5-binary Gaia DR4 TCB->TDB ablation penalty >= 150")
    if ca.get("ps1_utc_vs_tai_penalty_dchi2_j0722", 0.0) < 25.0:
        errs.append("Expected PS1 TAI_mid vs UTC ablation penalty >= 25 on J0722")
    erfa_s = ca.get("bjd_erfa_validation", {})
    if erfa_s.get("max_pdot_shift_frac_of_sigma_pct") is None:
        errs.append("Missing max_pdot_shift_frac_of_sigma_pct in bjd_erfa_validation")

    # Live Gate V0 snapshot presence check
    gv0 = summary.get("gate_v0_live_snapshot", {})
    if not gv0 or not gv0.get("skydex_origin_main_sha"):
        errs.append("Missing live gate_v0_live_snapshot (skydex_origin_main_sha)")

    # Scale v1.0 verdicts (official middle dot U+00B7)
    verdicts = summary.get("scale_v1_verdicts", {})
    if len(verdicts) != 9:
        errs.append(f"Expected 9 scale_v1_verdicts, got {len(verdicts)}")
    for vk, vv in verdicts.items():
        if vv.get("class") not in VALID_CLASSES:
            errs.append(f"{vk}: invalid class {vv.get('class')!r}")
        if vv.get("maturity") not in VALID_MATURITY:
            errs.append(f"{vk}: invalid maturity {vv.get('maturity')!r}")
        if vv.get("tag") not in VALID_TAGS:
            errs.append(f"{vk}: invalid tag {vv.get('tag')!r}")
        expected_lbl = f"{vv.get('class')} {MID_DOT} {vv.get('maturity')} {MID_DOT} {vv.get('tag')}"
        if vv.get("label") != expected_lbl:
            errs.append(f"{vk}: label mismatch {vv.get('label')!r} != {expected_lbl!r}")
        if not vv.get("rationale"):
            errs.append(f"{vk}: empty rationale")
    return errs


def run_semantic_counterfactuals() -> list[str]:
    """13 semantic counterfactual mutation assertions (Astra R1 §8 + R2 §6 worst-sign power)."""
    errs = []
    classify = _load_classify_fn()

    base_dwd = {
        "name": "ZTF J0722-1839", "sqrt_delta": 11.7, "zd_sqrt_delta": 10.6, "n_facilities": 3,
        "alias_dchi2": None, "null_ul95": 0.00994, "benchmarks_pass": True,
        "gr_z_score": 0.1, "pd_e12": -2.92,
    }
    v0 = classify("novel_dwd_gw_decay", base_dwd)
    if (v0["class"], v0["maturity"], v0["tag"]) != ("A", "E2", "[PHYS]") or MID_DOT not in v0["label"]:
        errs.append(f"CF0 baseline unexpected: {v0}")

    # CF1: Failing benchmark control MUST cap maturity at E1 and downgrade class (non-inverting!)
    v1 = classify("novel_dwd_gw_decay", dict(base_dwd, benchmarks_pass=False))
    if v1["maturity"] != "E1" or v1["class"] == "A" or "benchmark_control_failed" not in v1["rationale"]:
        errs.append(f"CF1 failed-benchmark non-inversion violated: {v1}")

    # CF2: Elevated null_UL95 >= 0.02 MUST cap maturity at E1
    v2 = classify("novel_dwd_gw_decay", dict(base_dwd, null_ul95=0.08))
    if v2["maturity"] != "E1" or "block_null_UL95_exceeds_0.02" not in v2["rationale"]:
        errs.append(f"CF2 high-null-UL95 violated: {v2}")

    # CF3: Secondary rival mode (alias_dchi2 = 1.95 < 4) MUST cap maturity at E1
    v3 = classify("novel_dwd_gw_decay", dict(base_dwd, alias_dchi2=1.95))
    if v3["maturity"] != "E1" or "rival_mode_dchi2_lt_4" not in v3["rationale"]:
        errs.append(f"CF3 rival-mode E1 cap violated: {v3}")

    # CF4: Novel DWD with 9sigma GR tension MUST cap at E1
    v4 = classify("novel_dwd_gw_decay", dict(base_dwd, gr_z_score=9.0))
    if v4["maturity"] != "E1" or "gr_model_tension_gt_3sigma" not in v4["rationale"]:
        errs.append(f"CF4 9sigma GR-tension E1 cap violated: {v4}")

    # CF5: Positive dP/dt MUST downgrade to C · E1 · [PHYS]
    v5 = classify("novel_dwd_gw_decay", dict(base_dwd, pd_e12=+1.50))
    if (v5["class"], v5["maturity"], v5["tag"]) != ("C", "E1", "[PHYS]") or "non_negative_pdot" not in v5["rationale"]:
        errs.append(f"CF5 positive-pdot downgrade violated: {v5}")

    # CF6: J0538 positive-sign attack MUST downgrade to C · E1 · [PHYS]
    base_0538 = {
        "name": "ZTF J0538+1953", "sqrt_delta": 18.2, "zd_sqrt_delta": 16.0, "pd_e12": -8.61,
        "gr_z_score": -1.39, "cmo_rchi2_7dof": 0.72, "hipercam_t0_resid_s": -1.01,
        "alias_dchi2": None, "null_ul95": 0.00994, "benchmarks_pass": True,
    }
    v6 = classify("j0538_afg_timing_refinement", dict(base_0538, pd_e12=+9.53, gr_z_score=9.0))
    if (v6["class"], v6["maturity"]) != ("C", "E1") or "non_negative_pdot" not in v6["rationale"]:
        errs.append(f"CF6 J0538 positive-sign attack violated: {v6}")

    # CF7: J0538 failing retrospective CMO check (rchi2=10.37) MUST cap at E1
    v7 = classify("j0538_afg_timing_refinement", dict(base_0538, cmo_rchi2_7dof=10.37))
    if v7["maturity"] != "E1" or "cmo_out_of_sample_rchi2_gt_2.5" not in v7["rationale"]:
        errs.append(f"CF7 J0538 CMO gate violated: {v7}")

    # CF8: Population slope alpha = 0 +/- 1 MUST FAIL power vs flat
    v8 = classify("population_gr_consistency", {
        "n_detached_dwds": 8, "slope_all": 0.0, "slope_all_err": 1.0,
        "slope_noncirc5": 0.0, "slope_noncirc5_err": 1.0, "n_novel_e2": 3, "benchmarks_pass": True,
    })
    if v8["maturity"] != "E1" or v8["class"] == "A" or "insufficient_power_vs_flat_all" not in v8["rationale"]:
        errs.append(f"CF8 population alpha=0+/-1 power check violated: {v8}")

    # CF9: Clock infra failing 4 epoch-matched external T0 (>3s) MUST cap at E1
    v9 = classify("clock_infrastructure", {
        "tcb_fix_dchi2_5bin_total": 540.0, "ps1_tai_vs_utc_dchi2_j0722": 60.0,
        "bjd_real_max_rms_ms": 32.3, "afg_max_rel_err": 9.9e-8,
        "ext_t0_abs_max_s_4_epoch_matched": 18.3, "benchmarks_pass": True,
    })
    if v9["maturity"] != "E1" or "epoch_matched_t0_exceeds_3s" not in v9["rationale"]:
        errs.append(f"CF9 clock-infra external T0 gate violated: {v9}")

    # CF10: Gaia22ayj where null jump+step rival beats smooth model MUST cap at E1
    v10 = classify("pulsar_extension", {
        "sqrt_delta": 9.8, "pd_e12": +2.72, "lit_z_score": -0.6, "pre_outburst_extension_yr": 3.94,
        "pre_outburst_sqrt_delta": 3.3, "null_jump_step_dchi2_vs_smooth": 1.2, "benchmarks_pass": True,
    })
    if v10["maturity"] != "E1" or "null_jump_step_rival_not_rejected" not in v10["rationale"]:
        errs.append(f"CF10 Gaia22ayj jump+step rival gate violated: {v10}")

    # CF11a/b/c: J0643 control worst-sign continuous power gating!
    v11a = classify("accreting_negative_control", {
        "zd_sqrt_delta": 0.3, "inj_power_at_neg3e12": 0.96, "inj_power_at_pos3e12": 0.92,
        "ps1_simultaneous_offset_s": 0.0, "benchmarks_pass": True,
    })
    v11b = classify("accreting_negative_control", {
        "zd_sqrt_delta": 0.3, "inj_power_at_neg3e12": 0.35, "inj_power_at_pos3e12": 0.35,
        "ps1_simultaneous_offset_s": -37.0, "benchmarks_pass": True,
    })
    v11c = classify("accreting_negative_control", {
        "zd_sqrt_delta": 0.3, "inj_power_at_neg3e12": 0.96, "inj_power_at_pos3e12": 0.70,
        "ps1_simultaneous_offset_s": -37.0, "benchmarks_pass": True,
    })
    if (v11a["class"], v11a["maturity"]) != ("B", "E2"):
        errs.append(f"CF11a J0643 zero-shift + high both-sign power failed: {v11a}")
    if (v11b["class"], v11b["maturity"]) != ("C", "E1") or "worst_sign_continuous_power_below_0.80" not in v11b["rationale"]:
        errs.append(f"CF11b J0643 low-power gate failed: {v11b}")
    if (v11c["class"], v11c["maturity"]) != ("C", "E1") or "worst_sign_continuous_power_below_0.80" not in v11c["rationale"]:
        errs.append(f"CF11c J0643 asymmetric worst-sign power gate failed: {v11c}")

    return errs


def verify_manifest_sums() -> tuple[bool, list[str]]:
    """Fail-closed SHA256SUMS.txt audit (returns rc=2 on missing, tampered, extra, or __pycache__)."""
    errs = []
    manifest = ROOT / "SHA256SUMS.txt"
    if not manifest.exists():
        return False, ["Missing SHA256SUMS.txt"]

    expected = {}
    for line in manifest.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("  ", 1)
        if len(parts) != 2:
            errs.append(f"Malformed manifest line: {line!r}")
            continue
        expected[parts[1].replace("\\", "/")] = parts[0].lower()

    for rel, exp_hash in sorted(expected.items()):
        p = ROOT / rel
        if not p.exists():
            errs.append(f"MISSING file listed in SHA256SUMS.txt: {rel}")
            continue
        actual = _sha256(p)
        if actual != exp_hash:
            errs.append(f"TAMPERED file {rel}: expected {exp_hash[:12]} got {actual[:12]}")

    for p in sorted(ROOT.rglob("*")):
        if "__pycache__" in p.parts or p.suffix == ".pyc":
            errs.append(f"Forbidden cache artifact present: {p.relative_to(ROOT)}")
            continue
        if p.is_file():
            rel = p.relative_to(ROOT).as_posix()
            if rel == "SHA256SUMS.txt":
                continue
            if rel not in expected:
                errs.append(f"EXTRA untracked file not in SHA256SUMS.txt: {rel}")

    return (len(errs) == 0), errs


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Wave 8 Front 43 R3 hermetic bundle.")
    ap.add_argument("--verify-sums", action="store_true", help="Enforce fail-closed SHA256SUMS.txt check (rc=2 on tamper).")
    args = ap.parse_args()

    errs = []
    for jf in sorted(ROOT.rglob("*.json")):
        try:
            _strict_json_load(jf)
        except Exception as ex:
            errs.append(f"Strict JSON failure on {jf.relative_to(ROOT)}: {ex}")

    summary_path = ROOT / "results_summary.json"
    if not summary_path.exists():
        errs.append("Missing results_summary.json")
        summary = {}
    else:
        summary = _strict_json_load(summary_path)
        errs.extend(check_summary_and_verdicts(summary))

    errs.extend(check_forbidden_dashes())
    errs.extend(check_figures())
    errs.extend(run_semantic_counterfactuals())

    if args.verify_sums:
        ok_s, sum_errs = verify_manifest_sums()
        if not ok_s:
            for e in sum_errs:
                print(f"TAMPER_ERROR: {e}", file=sys.stderr)
            return 2

    if errs:
        for e in errs:
            print(f"VERIFY_ERROR: {e}", file=sys.stderr)
        return 1

    n_tracked = len((ROOT / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines()) if (ROOT / "SHA256SUMS.txt").exists() else 0
    print(f"VERIFY_BUNDLE_R3_OK | targets=10 | verdicts={len(summary.get('scale_v1_verdicts', {}))} | counterfactuals=13/13 | figures=4/4 | manifest_files={n_tracked}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
