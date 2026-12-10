#!/usr/bin/env python3
"""
Pre-registered quantitative reanalysis and meta-analysis for Issue #150 (`epothilone-anesthesia`):
Tests whether brain-penetrant microtubule stabilization consistently causes general anesthesia
resistance across all published rodent studies:
  - Khan, Huang, Timucin, ..., Wiest (2024, eNeuro, PMC11363512): EpoB rats, 4% isoflurane LORR latency
  - Li, You, Ren, ..., Mao & Martyn (2025, BMC Anesthesiology, PMC11869693): EpoD/Paclitaxel/Vinblastine/Morphine mice, steady-state isoflurane LORR EC50 + 1.2% latency
  - Huang, Qiu, Yu, ..., Wiest (2026, Neuropharmacology, PMID 41519196): EpoB mice, isoflurane LORR latency
Plus contextual audit of Emerson et al. (2013, Xenopus tadpoles) and Linganna et al. (2015, human surgical charts).
"""
from __future__ import annotations

import json
import math
import pathlib
import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 1. Exact Primary Published Numbers
# ---------------------------------------------------------------------------
# Khan et al. (2024, eNeuro, PMC11363512) Table 3 & Results
KHAN_2024 = {
    "N_main": 8,
    "N_tol": 4,
    "dose_mg_kg": 0.75,
    "mean_diff_s": 69.0,
    "cohens_d_all": 1.9,
    "p_all": 0.0016,
    "cohens_d_no_outliers": 5.4,
    "p_no_outliers": 0.005,
    "n_post_outliers_removed": 8,
    "post_window_days": 22.0,
    "main_pre_interval_d": 3.1,
    "main_pre_slope_s_d": -1.3,
    "main_pre_slope_ci": (-3.43, 0.90),
    "main_post_interval_d": 2.0,
    "main_post_slope_s_d": 4.5,
    "main_post_slope_ci": (-0.20, 9.11),
    "tol_pre_interval_d": 4.6,
    "tol_pre_slope_s_d": 0.97,
    "tol_pre_slope_ci": (0.29, 1.60),
    "tol_pre_early_vs_late_diff_s": 69.0,
    "tol_pre_early_vs_late_p": 0.009,
    "tol_pre_early_vs_late_no_outlier_s": 109.0,
    "tol_pre_early_vs_late_no_outlier_p": 0.00019,
    "tol_post_hiatus_days": 41.0,
    "tol_post_interval_d": 2.65,
    "tol_post_slope_s_d": 4.5,
    "tol_post_slope_sd": 1.0,
    "tol_post_slope_ci": (1.57, 7.45),
    "tol_post_vs_initial_diff_s": 40.0,
    "tol_post_vs_initial_p": 0.0017,
    "authors_conservative_2d_slope_s_d": 2.5,
    "authors_projected_tol_s": 40.0,
}

# Li, You, ..., Mao & Martyn (2025, BMC Anesthesiology 25:109, PMC11869693)
# Steady-state isoflurane LORR EC50 (%) with 95% CIs and sample sizes (male CD1 mice, 37 +/- 0.5 C)
LI_2025_ARMS = [
    {
        "drug": "Epothilone D", "mechanism": "brain_penetrant_MT_stabilizer", "bbb": "high",
        "dose": "2 mg/kg i.p. daily x 14d", "n_drug": 12, "n_sal": 12,
        "ec50_drug": 0.75, "ci_drug": (0.73, 0.77),
        "ec50_sal": 0.97, "ci_sal": (0.96, 0.98),
        "ind_p": 0.08, "ind_dir": "shorter (sensitized)", "emerg_p": 0.09, "emerg_dir": "longer (sensitized)",
        "blood_gas_changed": True, "weight_changed": False,
    },
    {
        "drug": "Paclitaxel", "mechanism": "poor_BBB_MT_stabilizer", "bbb": "low",
        "dose": "20 mg/kg i.p. 3x/wk x 4wk", "n_drug": 11, "n_sal": 12,
        "ec50_drug": 1.05, "ci_drug": (1.03, 1.06),
        "ec50_sal": 0.98, "ci_sal": (0.97, 0.99),
        "ind_p": 0.50, "ind_dir": "none", "emerg_p": 0.30, "emerg_dir": "none",
        "blood_gas_changed": False, "weight_changed": True,
    },
    {
        "drug": "Vinblastine", "mechanism": "MT_destabilizer", "bbb": "low",
        "dose": "0.2 mg/kg i.p. daily x 5wk", "n_drug": 11, "n_sal": 12,
        "ec50_drug": 0.74, "ci_drug": (0.73, 0.75),
        "ec50_sal": 0.98, "ci_sal": (0.97, 0.99),
        "ind_p": 0.03, "ind_dir": "shorter (96.5 vs 211 s)", "emerg_p": 0.001, "emerg_dir": "shorter (98 vs 176 s)",
        "blood_gas_changed": False, "weight_changed": False,
    },
    {
        "drug": "Morphine", "mechanism": "opioid_comparator", "bbb": "high",
        "dose": "10 mg/kg i.p. daily x 14d", "n_drug": 11, "n_sal": 12,
        "ec50_drug": 1.16, "ci_drug": (1.15, 1.16),
        "ec50_sal": 0.97, "ci_sal": (0.96, 0.98),
        "ind_p": 0.003, "ind_dir": "longer (275 vs 211 s)", "emerg_p": 0.02, "emerg_dir": "shorter (58 vs 176 s)",
        "blood_gas_changed": False, "weight_changed": True,
    },
]

# Huang, Qiu, Yu, ..., Wiest (2026, Neuropharmacology 287:110834, PMID 41519196)
HUANG_2026 = {
    "drug": "Epothilone B", "species": "C57BL/6 mice", "dose": "8 mg/kg s.c. single dose",
    "endpoint": "isoflurane LORR induction latency (day 1 within-subject)",
    "mean_diff_s": 29.0, "cohens_d_within": 0.80,
    "n_reported_in_abstract": None,  # paywalled full text; sensitivity tested over N = 8..24
}

# Emerson et al. (2013, ACS Chem. Neurosci., PMC3671381) Xenopus tadpoles
EMERSON_2013 = {
    "1AMA_EpoD": {"immob_ctrl": (10, 17), "immob_drug": (4, 18), "ec50_ctrl_uM": 8.0, "ec50_drug_uM": 16.0},
    "1AMA_Disco": {"immob_ctrl": (10, 17), "immob_drug": (5, 27)},
    "1AZA_EpoD": {"immob_ctrl": (10, 16), "immob_drug": (8, 23)},
}


# ---------------------------------------------------------------------------
# 2. Analysis A: Khan (2024) Tolerance-Slope Confound Audit
# ---------------------------------------------------------------------------
def run_khan_tolerance_audit():
    # In Khan 2024, post-EpoB sessions ran over up to 22 days at avg 2.0-day intervals
    # (effective mean post-EpoB time ~11 days, end-of-window ~16-22 days).
    # Infer paired SD of the difference from d = 1.9 and mean_diff = 69 s -> SD_diff = 69 / 1.9 = 36.32 s
    sd_diff = KHAN_2024["mean_diff_s"] / KHAN_2024["cohens_d_all"]
    se_diff = sd_diff / math.sqrt(KHAN_2024["N_main"])

    scenarios = [
        ("Zero tolerance (authors' null)", 0.0, 11.0),
        ("Tolerance group pre-pause slope (0.97 s/d, mean t=11 d)", 0.97, 11.0),
        ("Authors' 2-day slope (2.5 s/d, mean t=11 d)", 2.50, 11.0),
        ("Authors' own reported 2-day projection (40 s)", 40.0 / 11.0, 11.0),
        ("Tolerance post-pause slope (4.5 s/d at 2.65 d int, mean t=11 d)", 4.50, 11.0),
        ("Tolerance post-pause slope (4.5 s/d, end-of-window t=16 d)", 4.50, 16.0),
        ("Tolerance group observed early-vs-late shift (69 s)", 69.0 / 11.0, 11.0),
    ]
    rows = []
    for label, slope, eff_days in scenarios:
        tol_s = slope * eff_days
        resid_s = KHAN_2024["mean_diff_s"] - tol_s
        resid_d = resid_s / sd_diff
        t_stat = resid_s / se_diff
        p_val = float(2.0 * stats.t.sf(abs(t_stat), df=KHAN_2024["N_main"] - 1))
        rows.append({
            "scenario": label,
            "slope_s_d": round(slope, 2),
            "effective_days": eff_days,
            "predicted_tolerance_s": round(tol_s, 1),
            "pct_of_69s_explained": round(100.0 * tol_s / 69.0, 1),
            "residual_epoB_s": round(resid_s, 1),
            "residual_d": round(resid_d, 2),
            "residual_t": round(t_stat, 2),
            "residual_p_two_sided": round(p_val, 4),
        })
    return {
        "inferred_sd_diff_s": round(sd_diff, 2),
        "inferred_se_diff_s": round(se_diff, 2),
        "post_epoB_slope_equals_tol_post_pause_slope": (KHAN_2024["main_post_slope_s_d"] == KHAN_2024["tol_post_slope_s_d"]),
        "tol_early_vs_late_equals_headline_69s": (KHAN_2024["tol_pre_early_vs_late_diff_s"] == KHAN_2024["mean_diff_s"]),
        "scenarios": rows,
    }


# ---------------------------------------------------------------------------
# 3. Analysis B: Li (2025) Standardized Effect Sizes & Mechanism Check
# ---------------------------------------------------------------------------
def compute_li2025_effects():
    out = []
    for arm in LI_2025_ARMS:
        # Derive SE from 95% CI width: CI = mean +/- t_{0.975, df} * SE (or 1.96 * SE for logistic EC50 CI)
        # Use conservative t-quantile for n-1 df -> larger SD -> smaller |d| (avoids inflating |d| against Orch OR!)
        t_d = stats.t.ppf(0.975, arm["n_drug"] - 1)
        t_s = stats.t.ppf(0.975, arm["n_sal"] - 1)
        se_d = (arm["ci_drug"][1] - arm["ci_drug"][0]) / (2.0 * t_d)
        se_s = (arm["ci_sal"][1] - arm["ci_sal"][0]) / (2.0 * t_s)
        sd_d = se_d * math.sqrt(arm["n_drug"])
        sd_s = se_s * math.sqrt(arm["n_sal"])
        sd_pool = math.sqrt(((arm["n_drug"] - 1) * sd_d**2 + (arm["n_sal"] - 1) * sd_s**2) / (arm["n_drug"] + arm["n_sal"] - 2))
        diff = arm["ec50_drug"] - arm["ec50_sal"]
        pct_shift = 100.0 * diff / arm["ec50_sal"]
        d = diff / sd_pool
        df = arm["n_drug"] + arm["n_sal"] - 2
        J = 1.0 - 3.0 / (4.0 * df - 1.0)
        g = J * d
        var_g = (arm["n_drug"] + arm["n_sal"]) / (arm["n_drug"] * arm["n_sal"]) + (g ** 2) / (2.0 * (arm["n_drug"] + arm["n_sal"]))
        out.append({
            "drug": arm["drug"],
            "mechanism": arm["mechanism"],
            "bbb": arm["bbb"],
            "n_drug": arm["n_drug"],
            "n_sal": arm["n_sal"],
            "ec50_drug": arm["ec50_drug"],
            "ec50_sal": arm["ec50_sal"],
            "pct_shift": round(pct_shift, 1),
            "direction": "resistance (rightward)" if diff > 0 else "sensitization (leftward)",
            "cohens_d": round(d, 2),
            "hedges_g": round(g, 2),
            "se_g": round(math.sqrt(var_g), 3),
            "var_g": round(var_g, 4),
            "ind_p": arm["ind_p"],
            "emerg_p": arm["emerg_p"],
            "blood_gas_changed": arm["blood_gas_changed"],
            "weight_changed": arm["weight_changed"],
        })
    return out


# ---------------------------------------------------------------------------
# 4. Analysis C: Random-Effects Meta-Analysis Across Brain-Penetrant Rodent Epothilones
# ---------------------------------------------------------------------------
def dersimonian_laird(g_vals, var_vals):
    g = np.asarray(g_vals, dtype=float)
    v = np.asarray(var_vals, dtype=float)
    k = len(g)
    w_fe = 1.0 / v
    g_fe = float(np.sum(w_fe * g) / np.sum(w_fe))
    Q = float(np.sum(w_fe * (g - g_fe) ** 2))
    df = k - 1
    p_Q = float(stats.chi2.sf(Q, df)) if df > 0 else 1.0
    C = float(np.sum(w_fe) - np.sum(w_fe ** 2) / np.sum(w_fe))
    tau2 = max(0.0, (Q - df) / C) if C > 0 else 0.0
    I2 = max(0.0, 100.0 * (Q - df) / Q) if Q > 0 else 0.0
    w_re = 1.0 / (v + tau2)
    g_re = float(np.sum(w_re * g) / np.sum(w_re))
    se_re = math.sqrt(1.0 / float(np.sum(w_re)))
    z_re = g_re / se_re
    p_re = float(2.0 * stats.norm.sf(abs(z_re)))
    return {
        "k_studies": k,
        "pooled_g_RE": round(g_re, 2),
        "se_RE": round(se_re, 2),
        "ci95_RE": [round(g_re - 1.96 * se_re, 2), round(g_re + 1.96 * se_re, 2)],
        "z_RE": round(z_re, 2),
        "p_RE": round(p_re, 4),
        "cochran_Q": round(Q, 2),
        "df_Q": df,
        "p_Q": p_Q,
        "I2_pct": round(I2, 1),
        "tau2": round(tau2, 2),
    }


def run_rodent_meta(li_arms):
    # 1. Khan 2024 (EpoB rats, N=8 paired): Hedges' g = J * d_z, var(g_z) ≈ 1/N + g^2/(2N)
    J_k = 1.0 - 3.0 / (4.0 * 7 - 1.0)
    g_khan = J_k * KHAN_2024["cohens_d_all"]
    v_khan = 1.0 / 8.0 + (g_khan ** 2) / 16.0

    # 2. Li 2025 (EpoD mice, n=12 vs 12): from compute_li2025_effects()
    epod = next(x for x in li_arms if x["drug"] == "Epothilone D")
    g_epod, v_epod = epod["hedges_g"], epod["var_g"]

    # 3. Huang 2026 (EpoB mice, within-subject d = 0.80; N sensitivity over N = 8, 12, 16, 24)
    sens = []
    for n_h in (8, 12, 16, 24):
        J_h = 1.0 - 3.0 / (4.0 * (n_h - 1) - 1.0)
        g_h = J_h * HUANG_2026["cohens_d_within"]
        v_h = 1.0 / n_h + (g_h ** 2) / (2.0 * n_h)
        re = dersimonian_laird([g_khan, g_epod, g_h], [v_khan, v_epod, v_h])
        sens.append({"huang_assumed_N": n_h, "huang_g": round(g_h, 2), **re})

    # Also test including Li 2025 Paclitaxel (all 4 MT-stabilizer rodent arms) at N_huang=16
    pac = next(x for x in li_arms if x["drug"] == "Paclitaxel")
    J_h16 = 1.0 - 3.0 / (4.0 * 15 - 1.0)
    g_h16 = J_h16 * HUANG_2026["cohens_d_within"]
    v_h16 = 1.0 / 16.0 + (g_h16 ** 2) / 32.0
    all4 = dersimonian_laird([g_khan, g_epod, g_h16, pac["hedges_g"]], [v_khan, v_epod, v_h16, pac["var_g"]])

    # Also test Khan 2024 AFTER subtracting authors' own 40 s conservative tolerance projection
    g_khan_adj = J_k * ((69.0 - 40.0) / (69.0 / 1.9))
    v_khan_adj = 1.0 / 8.0 + (g_khan_adj ** 2) / 16.0
    re_tol_adj = dersimonian_laird([g_khan_adj, g_epod, g_h16], [v_khan_adj, v_epod, v_h16])

    # Non-rodent context: Emerson 2013 Fisher exact tests
    em_tests = {}
    for k, v in EMERSON_2013.items():
        c_im, c_n = v["immob_ctrl"]
        d_im, d_n = v["immob_drug"]
        _, p = stats.fisher_exact([[d_im, d_n - d_im], [c_im, c_n - c_im]])
        em_tests[k] = {
            "ctrl_pct": round(100.0 * c_im / c_n, 1),
            "drug_pct": round(100.0 * d_im / d_n, 1),
            "fisher_p": round(float(p), 4),
        }

    return {
        "studies_primary_N16": [
            {"study": "Khan et al. 2024 (eNeuro)", "drug": "Epothilone B", "species": "Rat", "endpoint": "4% iso LORR latency", "design": "before-after (no concurrent control)", "g": round(g_khan, 2), "se_g": round(math.sqrt(v_khan), 2)},
            {"study": "Li et al. 2025 (BMC Anesth.)", "drug": "Epothilone D", "species": "Mouse", "endpoint": "steady-state iso LORR EC50", "design": "randomized concurrent control", "g": round(g_epod, 2), "se_g": round(math.sqrt(v_epod), 2)},
            {"study": "Huang et al. 2026 (Neuropharm.)", "drug": "Epothilone B", "species": "Mouse", "endpoint": "iso LORR latency (day 1)", "design": "within-subject", "g": round(g_h16, 2), "se_g": round(math.sqrt(v_h16), 2)},
        ],
        "meta_brain_penetrant_sensitivity": sens,
        "meta_brain_penetrant_primary_N16": next(x for x in sens if x["huang_assumed_N"] == 16),
        "meta_brain_penetrant_khan_tol_adjusted": re_tol_adj,
        "meta_all4_stabilizers_incl_paclitaxel": all4,
        "emerson2013_tadpoles_context": em_tests,
    }


def main():
    tol = run_khan_tolerance_audit()
    li = compute_li2025_effects()
    meta = run_rodent_meta(li)

    prim = meta["meta_brain_penetrant_primary_N16"]
    epod = next(x for x in li if x["drug"] == "Epothilone D")
    vinb = next(x for x in li if x["drug"] == "Vinblastine")
    # Pre-registered verdict logic
    sign_consistent = (prim["I2_pct"] < 50.0) and (epod["hedges_g"] > 0)
    pooled_positive = (prim["ci95_RE"][0] > 0.0)
    if sign_consistent and pooled_positive:
        code = "consistent_anesthetic_resistance"
    elif (not sign_consistent) and (not pooled_positive):
        code = "inconsistent_opposite_directions_and_confounded"
    else:
        code = "mixed_heterogeneous_evidence"

    verdict = {
        "verdict_code": code,
        "sign_consistent_across_epothilones": sign_consistent,
        "pooled_RE_g_N16": prim["pooled_g_RE"],
        "pooled_RE_ci95_N16": prim["ci95_RE"],
        "pooled_RE_p_N16": prim["p_RE"],
        "heterogeneity_I2_pct": prim["I2_pct"],
        "heterogeneity_Q": prim["cochran_Q"],
        "epod_vs_vinblastine_ec50_ratio": round(epod["ec50_drug"] / vinb["ec50_drug"], 3),
        "khan_post_slope_matches_tol_slope": tol["post_epoB_slope_equals_tol_post_pause_slope"],
    }
    out = {"verdict": verdict, "khan2024_tolerance_audit": tol, "li2025_arms": li, "meta_analysis": meta}
    (RESULTS / "summary.json").write_text(json.dumps(out, indent=2))
    print(json.dumps(verdict, indent=2))


if __name__ == "__main__":
    main()
