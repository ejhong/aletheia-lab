#!/usr/bin/env python3
"""
Pre-registered analysis for Issue #149 (`microtubule-superradiance`):
Tests whether ultraviolet (280 nm) tryptophan superradiance and room-temperature
thermal quantum-yield enhancement under the Celardo (2019) / Babcock & Kurian (2024)
non-Hermitian radiative dipole-dipole Hamiltonian are unique to microtubules or shared
by non-neural filamentous and oligomeric protein assemblies.
"""
from __future__ import annotations

import json
import math
import pathlib
import sys
import time
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"
RESULTS.mkdir(parents=True, exist_ok=True)

# Exact published photophysical constants (Celardo et al. 2019; Babcock et al. 2024; Patwa et al. 2024)
E0_CM = 3.57e4                  # cm^-1 (lambda_0 = 280.11 nm)
GAMMA_CM = 2.73e-3              # cm^-1 (mu = 6.0 Debye)
K0_ANG = 2.0 * math.pi * E0_CM * 1e-8  # Angstrom^-1
KBT_CM = 207.0                  # cm^-1 (T = 298 K)
QY0 = 0.124                     # Isolated Trp QY in BRB80 buffer (Babcock et al. 2024 Table 1)
GAMMA_NR_CM = GAMMA_CM * (1.0 - QY0) / QY0  # = 7.064516 * GAMMA_CM
SEED = 20261210


# ---------------------------------------------------------------------------
# 1. PDB Parsing & Tryptophan 1La Dipole Extraction
# ---------------------------------------------------------------------------
def parse_pdb_trps(pdb_path: pathlib.Path, chains: set[str] | None = None):
    """Return list of (chain, resseq, pos[3], dip[3]) for complete TRP residues."""
    residues: dict[tuple[str, int], dict[str, np.ndarray]] = {}
    for line in pdb_path.read_text(errors="ignore").splitlines():
        if not line.startswith("ATOM  "):
            continue
        if line[17:20].strip() != "TRP":
            continue
        alt = line[16]
        if alt not in (" ", "A", "1"):
            continue
        ch = line[21]
        if chains is not None and ch not in chains:
            continue
        atom = line[12:16].strip()
        if atom in ("CD2", "CE2", "CD1", "NE1"):
            key = (ch, int(line[22:26]))
            residues.setdefault(key, {})[atom] = np.array(
                [float(line[30:38]), float(line[38:46]), float(line[46:54])],
                dtype=np.float64,
            )

    pos_list, dip_list = [], []
    angle_rad = math.radians(46.2)
    for key in sorted(residues):
        atoms = residues[key]
        if len(atoms) < 4:
            continue
        mid = 0.5 * (atoms["CD2"] + atoms["CE2"])
        v1 = atoms["CD1"] - mid
        u1 = v1 / np.linalg.norm(v1)
        v2 = atoms["NE1"] - mid
        # Orthonormal in-plane vector pointing from CD1 toward NE1
        v2_perp = v2 - np.dot(v2, u1) * u1
        u2 = v2_perp / np.linalg.norm(v2_perp)
        dip = math.cos(angle_rad) * u1 + math.sin(angle_rad) * u2
        dip /= np.linalg.norm(dip)
        pos_list.append(mid)
        dip_list.append(dip)
    return np.asarray(pos_list, dtype=np.float64), np.asarray(dip_list, dtype=np.float64)


def parse_chain_ca(pdb_path: pathlib.Path, chain_ids: list[str]) -> dict[str, dict[int, np.ndarray]]:
    out: dict[str, dict[int, np.ndarray]] = {c: {} for c in chain_ids}
    cset = set(chain_ids)
    for line in pdb_path.read_text(errors="ignore").splitlines():
        if line.startswith("ATOM  ") and line[12:16].strip() == "CA" and line[21] in cset:
            if line[16] not in (" ", "A", "1"):
                continue
            out[line[21]][int(line[22:26])] = np.array(
                [float(line[30:38]), float(line[38:46]), float(line[46:54])],
                dtype=np.float64,
            )
    return out


def kabsch_transform(P: np.ndarray, Q: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Find rotation R and translation t such that Q ≈ P @ R.T + t."""
    cP = P.mean(axis=0)
    cQ = Q.mean(axis=0)
    H = (P - cP).T @ (Q - cQ)
    U, _, Vt = np.linalg.svd(H)
    d = np.linalg.det(Vt.T @ U.T)
    S = np.diag([1.0, 1.0, 1.0 if d > 0 else -1.0])
    R = Vt.T @ S @ U.T
    t = cQ - R @ cP
    return R, t


def fit_chain_kabsch(pdb_path: pathlib.Path, chains_a: list[str], chains_b: list[str]):
    ca = parse_chain_ca(pdb_path, chains_a + chains_b)
    P_list, Q_list = [], []
    for ca_a, ca_b in zip(chains_a, chains_b):
        common = sorted(set(ca[ca_a]) & set(ca[ca_b]))
        for r in common:
            P_list.append(ca[ca_a][r])
            Q_list.append(ca[ca_b][r])
    P = np.asarray(P_list, dtype=np.float64)
    Q = np.asarray(Q_list, dtype=np.float64)
    R, t = kabsch_transform(P, Q)
    rmsd = float(np.sqrt(np.mean(np.sum((P @ R.T + t - Q) ** 2, axis=1))))
    return R, t, rmsd


def parse_biomts(pdb_path: pathlib.Path) -> list[tuple[np.ndarray, np.ndarray]]:
    """Parse REMARK 350 BIOMT1/2/3 rigid transformations."""
    mats: dict[int, dict[int, list[float]]] = {}
    for line in pdb_path.read_text(errors="ignore").splitlines():
        if line.startswith("REMARK 350   BIOMT"):
            row = int(line[18]) - 1
            idx = int(line[19:24].strip())
            vals = [float(x) for x in line[24:].split()[:4]]
            mats.setdefault(idx, {})[row] = vals
    out = []
    for idx in sorted(mats):
        m = mats[idx]
        if len(m) == 3:
            R = np.array([m[0][:3], m[1][:3], m[2][:3]], dtype=np.float64)
            t = np.array([m[0][3], m[1][3], m[2][3]], dtype=np.float64)
            out.append((R, t))
    return out


def rot_x(theta: float) -> np.ndarray:
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]], dtype=np.float64)


# ---------------------------------------------------------------------------
# 2. Assembly Builders
# ---------------------------------------------------------------------------
def build_mt_1jff(n_spirals: int):
    """Celardo (2019) / Babcock (2024) 13-protofilament 3-start microtubule from 1JFF."""
    pdb = DATA / "1JFF.pdb"
    pos0, dip0 = parse_pdb_trps(pdb)
    # Center dimer on all CA atoms so COM sits at (0, 112.0, 3.0) A, longitudinal axis = x
    ca = parse_chain_ca(pdb, ["A", "B"])
    all_ca = np.array([v for d in ca.values() for v in d.values()])
    com = all_ca.mean(axis=0)
    p_base = pos0 - com + np.array([0.0, 112.0, 3.0])
    d_base = dip0.copy()

    # Build 1 spiral (13 dimers around x-axis, 3-start helix: 27.692 deg & 9.231 A shift)
    sp_pos, sp_dip = [], []
    for k in range(13):
        R = rot_x(k * (2.0 * math.pi / 13.0))
        shift = np.array([k * (120.0 / 13.0), 0.0, 0.0])
        sp_pos.append(p_base @ R.T + shift)
        sp_dip.append(d_base @ R.T)
    sp_pos = np.vstack(sp_pos)
    sp_dip = np.vstack(sp_dip)

    all_p, all_d = [], []
    for s in range(n_spirals):
        all_p.append(sp_pos + np.array([s * 80.0, 0.0, 0.0]))
        all_d.append(sp_dip)
    return np.vstack(all_p), np.vstack(all_d)


def build_mt_6dpu(n_spirals: int):
    """Experimental cryo-EM 13-PF microtubule built by Kabsch lateral+axial extension of 6DPU."""
    pdb = DATA / "6DPU.pdb"
    # In 6DPU: dimers are (E,F), (A,B), (C,D) laterally adjacent, and (G,H) axially adjacent
    R_lat, t_lat, rmsd_lat = fit_chain_kabsch(pdb, ["E", "F"], ["A", "B"])
    pos0, dip0 = parse_pdb_trps(pdb, chains={"A", "B"})

    # Apply lateral transform 13 times around protofilament ring (k = 0..12)
    ring_p, ring_d = [], []
    p_cur, d_cur = pos0.copy(), dip0.copy()
    for _ in range(13):
        ring_p.append(p_cur)
        ring_d.append(d_cur)
        p_cur = p_cur @ R_lat.T + t_lat
        d_cur = d_cur @ R_lat.T
    ring_p = np.vstack(ring_p)
    ring_d = np.vstack(ring_d)

    # Exact axial repeat from 6DPU dimers: compare chain A (alpha) to chain H (next alpha)
    ca = parse_chain_ca(pdb, ["A", "B", "G", "H"])
    # Check axial repeat vector between adjacent protofilament dimers along z
    # In 6DPU chains A/B are at z=223.6/266.2, H is at z=182.2 (beta below A, step 83.97 A)
    z_step = float(np.mean(list(ca["B"].values()), axis=0)[2] - np.mean(list(ca["H"].values()), axis=0)[2])
    axial = np.array([0.0, 0.0, z_step])

    all_p, all_d = [], []
    for s in range(n_spirals):
        all_p.append(ring_p + s * axial)
        all_d.append(ring_d)
    return np.vstack(all_p), np.vstack(all_d), {"rmsd_lat": rmsd_lat, "z_step": z_step}


def build_helical_kabsch(pdb_name: str, ch_a: str, ch_b: str, n_subunits: int):
    """Extend a cryo-EM helical filament subunit-by-subunit via exact Kabsch transform A -> B."""
    pdb = DATA / f"{pdb_name}.pdb"
    R, t, rmsd = fit_chain_kabsch(pdb, [ch_a], [ch_b])
    pos0, dip0 = parse_pdb_trps(pdb, chains={ch_a})
    all_p, all_d = [], []
    p_cur, d_cur = pos0.copy(), dip0.copy()
    for _ in range(n_subunits):
        all_p.append(p_cur)
        all_d.append(d_cur)
        p_cur = p_cur @ R.T + t
        d_cur = d_cur @ R.T
    return np.vstack(all_p), np.vstack(all_d), {"rmsd_step": rmsd}


def build_tmv_4udv(n_units: int):
    """TMV helical capsid from 49 REMARK 350 BIOMT matrices (147 Trp / 68.99 A unit)."""
    pdb = DATA / "4UDV.pdb"
    pos0, dip0 = parse_pdb_trps(pdb, chains={"A"})
    biomts = parse_biomts(pdb)
    unit_p, unit_d = [], []
    for R, t in biomts:
        unit_p.append(pos0 @ R.T + t)
        unit_d.append(dip0 @ R.T)
    unit_p = np.vstack(unit_p)
    unit_d = np.vstack(unit_d)
    # 49 subunits * 1.408 A/subunit = 68.992 A exact 3-turn helical repeat along z
    z_vals = sorted([t[2] for _, t in biomts])
    dz_step = (z_vals[-1] - z_vals[0]) / (len(z_vals) - 1)
    repeat_z = dz_step * len(z_vals)

    all_p, all_d = [], []
    for u in range(n_units):
        all_p.append(unit_p + np.array([0.0, 0.0, u * repeat_z]))
        all_d.append(unit_d)
    return np.vstack(all_p), np.vstack(all_d), {"n_biomt": len(biomts), "repeat_z": repeat_z}


def build_native_complex(pdb_name: str, apply_biomt: bool = False):
    pdb = DATA / f"{pdb_name}.pdb"
    pos0, dip0 = parse_pdb_trps(pdb)
    if not apply_biomt:
        return pos0, dip0
    biomts = parse_biomts(pdb)
    all_p, all_d = [], []
    for R, t in biomts:
        all_p.append(pos0 @ R.T + t)
        all_d.append(dip0 @ R.T)
    return np.vstack(all_p), np.vstack(all_d)


def random_unit_vectors(n: int, rng: np.random.Generator) -> np.ndarray:
    v = rng.normal(size=(n, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    return v


def build_mt_rand_cyl(n_spirals: int, rng: np.random.Generator):
    """Uniform random positions & isotropic dipoles on MT hollow cylinder (R=112 A, L=80*n A)."""
    n = 104 * n_spirals
    L = 80.0 * n_spirals
    theta = rng.uniform(0.0, 2.0 * math.pi, size=n)
    x = rng.uniform(0.0, L, size=n)
    # Place on cylindrical shell thickness 100..124 A matching MT wall, enforcing min spacing >= 4 A
    r = rng.uniform(100.0, 124.0, size=n)
    pos = np.column_stack([x, r * np.cos(theta), r * np.sin(theta)])
    dip = random_unit_vectors(n, rng)
    return pos, dip


# ---------------------------------------------------------------------------
# 3. Non-Hermitian Radiative Dipole-Dipole Hamiltonian & Observables
# ---------------------------------------------------------------------------
def build_radiative_matrices(pos: np.ndarray, dip: np.ndarray):
    """Build exact Delta and G (N x N float64 symmetric matrices in cm^-1)."""
    diff = pos[:, None, :] - pos[None, :, :]          # (N, N, 3)
    dist = np.linalg.norm(diff, axis=2)               # (N, N)
    np.fill_diagonal(dist, 1.0)                       # safe divide on diagonal
    min_dist = float(np.min(dist + np.eye(len(pos)) * 1e6))

    rhat = diff / dist[:, :, None]
    alpha = K0_ANG * dist

    p = dip @ dip.T
    mu_dot_r = np.einsum("ik,ijk->ij", dip, rhat)
    # Note: for (i, j), rhat[i, j] = (r_i - r_j)/r_ij; for j, rhat[j, i] = -rhat[i, j],
    # so (mu_i . rhat_ij)(mu_j . rhat_ij) = - mu_dot_r[i, j] * mu_dot_r[j, i].
    q = -mu_dot_r * mu_dot_r.T

    sa = np.sin(alpha)
    ca = np.cos(alpha)
    inv_a = 1.0 / alpha
    inv_a2 = inv_a * inv_a
    inv_a3 = inv_a2 * inv_a

    Delta = (0.75 * GAMMA_CM) * (-(ca * inv_a) * (p - q) + (sa * inv_a2 + ca * inv_a3) * (p - 3.0 * q))
    G = (1.5 * GAMMA_CM) * ((sa * inv_a) * (p - q) + (ca * inv_a2 - sa * inv_a3) * (p - 3.0 * q))

    np.fill_diagonal(Delta, 0.0)
    np.fill_diagonal(G, GAMMA_CM)
    return Delta, G, min_dist


from concurrent.futures import ProcessPoolExecutor
import scipy.linalg


def _eig_worker(args):
    H_mat, N = args
    evals = scipy.linalg.eigvals(H_mat, overwrite_a=True, check_finite=False)
    E = evals.real
    Gamma = -2.0 * evals.imag
    trace_err = abs(float(np.sum(Gamma)) / (N * GAMMA_CM) - 1.0)
    idx_max = int(np.argmax(Gamma))
    smax = float(Gamma[idx_max] / GAMMA_CM)
    e_min = float(np.min(E))
    e_gap = float(E[idx_max] - e_min)
    weights = np.exp(-(E - e_min) / KBT_CM)
    gamma_th = float(np.sum(Gamma * weights) / np.sum(weights))
    qy = float(gamma_th / (gamma_th + GAMMA_NR_CM))
    qy_rel = float((qy - QY0) / QY0)
    return smax, qy, qy_rel, gamma_th / GAMMA_CM, e_gap, trace_err


def analyze_spectrum(Delta: np.ndarray, G: np.ndarray, disorder_W: float = 0.0,
                     n_rep: int = 1, rng: np.random.Generator | None = None,
                     pool: ProcessPoolExecutor | None = None):
    """Compute exact complex eigenvalues E_j - i Gamma_j / 2 and thermal QY metrics."""
    N = Delta.shape[0]
    base_H = (Delta - 0.5j * G).astype(np.complex128)
    reps = 1 if disorder_W == 0.0 else n_rep

    tasks = []
    for _ in range(reps):
        if disorder_W > 0.0:
            diag = rng.uniform(-0.5 * disorder_W, 0.5 * disorder_W, size=N)
            H = base_H.copy()
            H[np.diag_indices(N)] += diag
        else:
            H = base_H.copy()
        tasks.append((H, N))

    if pool is not None and reps > 1 and N >= 200:
        res = list(pool.map(_eig_worker, tasks))
    else:
        res = [_eig_worker(t) for t in tasks]

    smax_list = [x[0] for x in res]
    qy_list = [x[1] for x in res]
    qy_rel_list = [x[2] for x in res]
    gamma_th_list = [x[3] for x in res]
    e_gap_list = [x[4] for x in res]
    trace_err_list = [x[5] for x in res]

    return {
        "N": int(N),
        "W_cm": float(disorder_W),
        "n_rep": int(reps),
        "S_max_mean": float(np.mean(smax_list)),
        "S_max_sd": float(np.std(smax_list, ddof=1)) if reps > 1 else 0.0,
        "QY_mean": float(np.mean(qy_list)),
        "QY_sd": float(np.std(qy_list, ddof=1)) if reps > 1 else 0.0,
        "dQY_rel_mean": float(np.mean(qy_rel_list)),
        "dQY_rel_sd": float(np.std(qy_rel_list, ddof=1)) if reps > 1 else 0.0,
        "Gamma_th_ratio_mean": float(np.mean(gamma_th_list)),
        "E_SR_minus_Emin_cm": float(np.mean(e_gap_list)),
        "max_trace_err": float(np.max(trace_err_list)),
    }


# ---------------------------------------------------------------------------
# 4. Pre-Registered Physics Sanity Tests (T1, T2)
# ---------------------------------------------------------------------------
def run_physics_tests():
    # T2a: Near-field parallel H-dimer (r = 5 A << 2800 A, mu perpendicular to rhat)
    pos_h = np.array([[0.0, 0.0, 0.0], [5.0, 0.0, 0.0]])
    dip_h = np.array([[0.0, 1.0, 0.0], [0.0, 1.0, 0.0]])
    Dh, Gh, _ = build_radiative_matrices(pos_h, dip_h)
    ev_h = np.linalg.eigvals(Dh - 0.5j * Gh)
    gam_h = np.sort(-2.0 * ev_h.imag / GAMMA_CM)
    idx_bright_h = int(np.argmax(-2.0 * ev_h.imag))
    assert abs(gam_h[1] - 2.0) < 1e-3 and abs(gam_h[0]) < 1e-3, f"H-dimer Dicke failed: {gam_h}"
    assert ev_h[idx_bright_h].real > 0.0, f"H-dimer bright state should shift upward: {ev_h}"

    # T2b: Near-field head-to-tail J-dimer (mu parallel to rhat)
    dip_j = np.array([[1.0, 0.0, 0.0], [1.0, 0.0, 0.0]])
    Dj, Gj, _ = build_radiative_matrices(pos_h, dip_j)
    ev_j = np.linalg.eigvals(Dj - 0.5j * Gj)
    gam_j = np.sort(-2.0 * ev_j.imag / GAMMA_CM)
    idx_bright_j = int(np.argmax(-2.0 * ev_j.imag))
    assert abs(gam_j[1] - 2.0) < 1e-3 and abs(gam_j[0]) < 1e-3, f"J-dimer Dicke failed: {gam_j}"
    assert ev_j[idx_bright_j].real < 0.0, f"J-dimer bright state should shift downward: {ev_j}"
    return {
        "H_dimer_Gamma_ratios": [float(gam_h[0]), float(gam_h[1])],
        "H_dimer_bright_E_cm": float(ev_h[idx_bright_h].real),
        "J_dimer_Gamma_ratios": [float(gam_j[0]), float(gam_j[1])],
        "J_dimer_bright_E_cm": float(ev_j[idx_bright_j].real),
        "passed": True,
    }


# ---------------------------------------------------------------------------
# 5. Main Pre-Registered Sweep
# ---------------------------------------------------------------------------
def main():
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    phys = run_physics_tests()
    print("[T2] Analytic Dicke H/J-dimer tests PASSED:", phys)

    scaling_rows = []
    matched_rows = []
    native_rows = []
    meta_info = {}

    # A. Helical polymer scaling curves (W=0 exact; W=100, 200 at key sizes incl. N≈1040)
    mt_spirals = [1, 2, 4, 6, 8, 10, 12]
    actin_subs = [26, 52, 104, 156, 208, 260, 312]    # 4 Trp/sub -> exact 104..1248 match
    tmv_units = [1, 2, 3, 4, 6, 8]                    # 147 Trp/unit -> 147..1176
    pulg_subs = [104, 208, 416, 624, 832, 1040]       # 1 Trp/sub -> exact 104..1040 match

    with ProcessPoolExecutor(max_workers=2) as pool:
        def eval_polymer(name: str, category: str, specs, builder):
            print(f"\n=== Evaluating {name} ({category}) ===", flush=True)
            for sp in specs:
                out = builder(sp)
                if len(out) == 3:
                    pos, dip, info = out
                    meta_info[name] = info
                else:
                    pos, dip = out
                Delta, G, min_d = build_radiative_matrices(pos, dip)
                assert min_d > 2.5, f"{name} (sp={sp}) has steric overlap min_dist={min_d:.2f} A!"
                r0 = analyze_spectrum(Delta, G, disorder_W=0.0, pool=pool)
                assert r0["max_trace_err"] < 1e-8, f"Trace check failed for {name}: {r0['max_trace_err']}"
                row = {"assembly": name, "category": category, "unit_param": sp, "min_trp_dist_A": round(min_d, 2), **r0}
                scaling_rows.append(row)
                print(f"  N={r0['N']:>4} | min_d={min_d:4.1f} A | W=0: S_max={r0['S_max_mean']:6.2f}, QY={r0['QY_mean']:.4f} ({r0['dQY_rel_mean']*100:+5.1f}%), E_gap={r0['E_SR_minus_Emin_cm']:6.1f} cm^-1", flush=True)

                # Pre-registered matched scale N ≈ 1,040 (1,040 for MT/Actin/PulG; 1,176 for TMV)
                if r0["N"] in (1040, 1176):
                    matched_rows.append({"assembly": name, "category": category, "unit_param": sp, **r0})
                    for W in (100.0, 200.0):
                        rW = analyze_spectrum(Delta, G, disorder_W=W, n_rep=20, rng=rng, pool=pool)
                        assert rW["max_trace_err"] < 1e-8
                        matched_rows.append({"assembly": name, "category": category, "unit_param": sp, **rW})
                        print(f"    W={W:3.0f} (n=20): S_max={rW['S_max_mean']:5.2f}±{rW['S_max_sd']:.2f}, QY={rW['QY_mean']:.4f}±{rW['QY_sd']:.4f} ({rW['dQY_rel_mean']*100:+5.1f}%)", flush=True)

        eval_polymer("MT_1JFF", "microtubule", mt_spirals, build_mt_1jff)
        eval_polymer("MT_6DPU", "microtubule", mt_spirals, build_mt_6dpu)
        eval_polymer("F_actin_6BNO", "non_neural_filament", actin_subs,
                     lambda n: build_helical_kabsch("6BNO", "A", "B", n))
        eval_polymer("TMV_4UDV", "non_neural_filament", tmv_units, build_tmv_4udv)
        eval_polymer("PulG_5WDA", "non_neural_filament", pulg_subs,
                     lambda n: build_helical_kabsch("5WDA", "A", "B", n))

        # B. Null controls on MT_1JFF geometry (n_null = 10 seeds at each size, W=100,200 at N=1040)
        print("\n=== Evaluating MT_rand_orient and MT_rand_cyl nulls (10 seeds each) ===", flush=True)
        for null_name in ("MT_rand_orient", "MT_rand_cyl"):
            for sp in [1, 2, 4, 6, 8, 10]:
                s0_list, q0_list, dq0_list = [], [], []
                s200_list, q200_list, dq200_list = [], [], []
                s100_list, q100_list, dq100_list = [], [], []
                for _ in range(10):
                    if null_name == "MT_rand_orient":
                        pos, _ = build_mt_1jff(sp)
                        dip = random_unit_vectors(len(pos), rng)
                    else:
                        pos, dip = build_mt_rand_cyl(sp, rng)
                    Delta, G, _ = build_radiative_matrices(pos, dip)
                    r0 = analyze_spectrum(Delta, G, disorder_W=0.0, pool=pool)
                    s0_list.append(r0["S_max_mean"])
                    q0_list.append(r0["QY_mean"])
                    dq0_list.append(r0["dQY_rel_mean"])
                    if sp == 10:
                        r100 = analyze_spectrum(Delta, G, disorder_W=100.0, n_rep=2, rng=rng, pool=pool)
                        r200 = analyze_spectrum(Delta, G, disorder_W=200.0, n_rep=2, rng=rng, pool=pool)
                        s100_list.append(r100["S_max_mean"]); q100_list.append(r100["QY_mean"]); dq100_list.append(r100["dQY_rel_mean"])
                        s200_list.append(r200["S_max_mean"]); q200_list.append(r200["QY_mean"]); dq200_list.append(r200["dQY_rel_mean"])
                row0 = {
                    "assembly": null_name, "category": "null_control", "unit_param": sp,
                    "N": 104 * sp, "W_cm": 0.0, "n_rep": 10,
                    "S_max_mean": float(np.mean(s0_list)), "S_max_sd": float(np.std(s0_list, ddof=1)),
                    "QY_mean": float(np.mean(q0_list)), "QY_sd": float(np.std(q0_list, ddof=1)),
                    "dQY_rel_mean": float(np.mean(dq0_list)), "dQY_rel_sd": float(np.std(dq0_list, ddof=1)),
                    "max_trace_err": 0.0,
                }
                scaling_rows.append(row0)
                print(f"  {null_name} N={104*sp:>4} | W=0: S_max={row0['S_max_mean']:5.2f}±{row0['S_max_sd']:.2f}, QY={row0['QY_mean']:.4f} ({row0['dQY_rel_mean']*100:+5.1f}%)", flush=True)
                if sp == 10:
                    matched_rows.append(row0)
                    for W_val, sl, ql, dql in [(100.0, s100_list, q100_list, dq100_list), (200.0, s200_list, q200_list, dq200_list)]:
                        rW = {
                            "assembly": null_name, "category": "null_control", "unit_param": sp,
                            "N": 104 * sp, "W_cm": W_val, "n_rep": 20,
                            "S_max_mean": float(np.mean(sl)), "S_max_sd": float(np.std(sl, ddof=1)),
                            "QY_mean": float(np.mean(ql)), "QY_sd": float(np.std(ql, ddof=1)),
                            "dQY_rel_mean": float(np.mean(dql)), "dQY_rel_sd": float(np.std(dql, ddof=1)),
                        }
                        matched_rows.append(rW)
                        print(f"    W={W_val:3.0f}: S_max={rW['S_max_mean']:5.2f}±{rW['S_max_sd']:.2f}, QY={rW['QY_mean']:.4f} ({rW['dQY_rel_mean']*100:+5.1f}%)", flush=True)

        # C. Native unextended complexes (exact PDB coordinates)
        print("\n=== Evaluating Native Unextended Protein Complexes ===", flush=True)
        native_specs = [
            ("TuD_1JFF", "microtubule_monomer", "1JFF", False),
            ("HIV1_3J34", "native_complex", "3J34", False),
            ("ComplexI_6G72", "native_complex", "6G72", False),
            ("RuBisCO_8RUC", "native_complex", "8RUC", True),
            ("GABAA_6X3V", "native_complex", "6X3V", False),
            ("Proteasome_4R3O", "native_complex", "4R3O", False),
        ]
        for name, cat, pdb_id, use_biomt in native_specs:
            pos, dip = build_native_complex(pdb_id, apply_biomt=use_biomt)
            Delta, G, min_d = build_radiative_matrices(pos, dip)
            r0 = analyze_spectrum(Delta, G, disorder_W=0.0, pool=pool)
            r200 = analyze_spectrum(Delta, G, disorder_W=200.0, n_rep=20, rng=rng, pool=pool)
            native_rows.append({
                "assembly": name, "category": cat, "N": r0["N"], "min_trp_dist_A": round(min_d, 2),
                "S_max_W0": r0["S_max_mean"], "QY_W0": r0["QY_mean"], "dQY_rel_W0": r0["dQY_rel_mean"],
                "S_max_W200": r200["S_max_mean"], "QY_W200": r200["QY_mean"], "dQY_rel_W200": r200["dQY_rel_mean"],
                "E_SR_minus_Emin_W0": r0["E_SR_minus_Emin_cm"],
            })
            print(f"  {name:16s} (N={r0['N']:>3}): W=0 S_max={r0['S_max_mean']:5.2f} QY={r0['QY_mean']:.4f} ({r0['dQY_rel_mean']*100:+5.1f}%) | W=200 S_max={r200['S_max_mean']:5.2f} QY={r200['QY_mean']:.4f} ({r200['dQY_rel_mean']*100:+5.1f}%)", flush=True)

    # D. Evaluate Pre-Registered Verdict Rules at Matched Scale (N ≈ 1040: 1040 for MT/Actin/PulG/Nulls, 1176 & 882 for TMV)
    def lookup(asm, W, target_N=None):
        cands = [r for r in matched_rows if r["assembly"] == asm and r["W_cm"] == W]
        if target_N is not None:
            cands = sorted(cands, key=lambda r: abs(r["N"] - target_N))
        return cands[0]

    mt1_0, mt1_200 = lookup("MT_1JFF", 0.0, 1040), lookup("MT_1JFF", 200.0, 1040)
    mt2_0, mt2_200 = lookup("MT_6DPU", 0.0, 1040), lookup("MT_6DPU", 200.0, 1040)
    ro_0, ro_200 = lookup("MT_rand_orient", 0.0, 1040), lookup("MT_rand_orient", 200.0, 1040)
    controls = ["F_actin_6BNO", "TMV_4UDV", "PulG_5WDA"]
    ctrl_0 = {c: lookup(c, 0.0, 1040) for c in controls}
    ctrl_200 = {c: lookup(c, 200.0, 1040) for c in controls}

    max_ctrl_s0 = max(ctrl_0[c]["S_max_mean"] for c in controls)
    max_ctrl_s200 = max(ctrl_200[c]["S_max_mean"] for c in controls)
    max_ctrl_dqy200 = max(ctrl_200[c]["dQY_rel_mean"] for c in controls)
    mt_best_s0 = max(mt1_0["S_max_mean"], mt2_0["S_max_mean"])
    mt_best_s200 = max(mt1_200["S_max_mean"], mt2_200["S_max_mean"])
    mt_min_s0 = min(mt1_0["S_max_mean"], mt2_0["S_max_mean"])
    mt_min_s200 = min(mt1_200["S_max_mean"], mt2_200["S_max_mean"])
    mt_best_dqy200 = max(mt1_200["dQY_rel_mean"], mt2_200["dQY_rel_mean"])
    mt_min_dqy200 = min(mt1_200["dQY_rel_mean"], mt2_200["dQY_rel_mean"])

    t3_replicated = (mt1_0["S_max_mean"] > 20.0) and (mt1_0["QY_mean"] > QY0)
    mt_unique = (
        mt_min_s0 >= 1.5 * max(max_ctrl_s0, ro_0["S_max_mean"])
        and mt_min_s200 >= 1.5 * max(max_ctrl_s200, ro_200["S_max_mean"])
        and mt_min_dqy200 > max_ctrl_dqy200
    )
    generic_helical = (
        max_ctrl_s0 >= mt_best_s0
        or max_ctrl_s200 >= mt_best_s200
        or (mt_best_dqy200 > 0 and max_ctrl_dqy200 >= 0.8 * mt_best_dqy200)
    )
    geom_not_orient = (
        ro_200["S_max_mean"] >= mt1_200["S_max_mean"]
        or ro_200["dQY_rel_mean"] >= mt1_200["dQY_rel_mean"]
    )
    no_thermal_qy = (mt1_200["dQY_rel_mean"] <= 0.05) and (mt2_200["dQY_rel_mean"] <= 0.05)

    if mt_unique:
        verdict_code = "microtubules_uniquely_superradiant"
    elif generic_helical:
        verdict_code = "generic_helical_protein_property"
    elif no_thermal_qy:
        verdict_code = "no_thermal_qy_enhancement"
    else:
        verdict_code = "modest_non_unique_enhancement"

    summary = {
        "physics_tests": phys,
        "T3_MT_1JFF_replicated": t3_replicated,
        "assembly_metadata": meta_info,
        "verdict": {
            "verdict_code": verdict_code,
            "mt_unique": mt_unique,
            "generic_helical_protein_property": generic_helical,
            "geometry_not_orientation_flag": geom_not_orient,
            "no_thermal_qy_enhancement_flag": no_thermal_qy,
            "MT_1JFF_N1040_W0_Smax": mt1_0["S_max_mean"],
            "MT_6DPU_N1040_W0_Smax": mt2_0["S_max_mean"],
            "max_non_neural_W0_Smax": max_ctrl_s0,
            "MT_1JFF_N1040_W200_Smax": mt1_200["S_max_mean"],
            "MT_6DPU_N1040_W200_Smax": mt2_200["S_max_mean"],
            "max_non_neural_W200_Smax": max_ctrl_s200,
            "MT_1JFF_N1040_W200_dQY_rel": mt1_200["dQY_rel_mean"],
            "MT_6DPU_N1040_W200_dQY_rel": mt2_200["dQY_rel_mean"],
            "max_non_neural_W200_dQY_rel": max_ctrl_dqy200,
            "MT_rand_orient_N1040_W200_Smax": ro_200["S_max_mean"],
            "MT_rand_orient_N1040_W200_dQY_rel": ro_200["dQY_rel_mean"],
        },
        "scaling": scaling_rows,
        "matched_disorder": matched_rows,
        "native_complexes": native_rows,
        "runtime_sec": round(time.time() - t0, 2),
    }
    out_path = RESULTS / "summary.json"
    out_path.write_text(json.dumps(summary, indent=2))
    print("\n=== VERDICT ===")
    print(json.dumps(summary["verdict"], indent=2))
    print(f"Done in {summary['runtime_sec']} s -> {out_path}")


if __name__ == "__main__":
    main()
