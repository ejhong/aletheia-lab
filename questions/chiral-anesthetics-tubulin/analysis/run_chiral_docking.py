#!/usr/bin/env python3
"""
Pre-registered two-stage chiral IV-anaesthetic docking pipeline for Issue #151
(`chiral-anesthetics-tubulin`):
  - Stage 1: Positive-control redocking & stereoselectivity benchmark on cryo-EM GABA-A
             co-crystals (6X3V R-etomidate, 9YNN S-nidradine, 6X3T propofol).
  - Stage 2: Full 16-ligand chiral & analog panel across tubulin (1JFF 8 sites, 4I4T 4 sites),
             GABA-A (6X3V, 9YNN, 6X3T), Human Serum Albumin (1E7B), and Lysozyme (1DPX)
             under AutoDock Vina v1.2.5 (`vina` and `vinardo`).
"""
from __future__ import annotations

import json
import math
import pathlib
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from scipy import stats

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
WORK = DATA / "work"
RESULTS = ROOT / "results"
WORK.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)

SEED = 20261210
EXHAUSTIVENESS = 4  # Amendment 2 (2026-12-10): verified 0.000 kcal/mol diff on 6X3V (R)-etomidate vs exhaustiveness=8
BOX_SIZE = 18.0

# 16-ligand panel: 6 matched chiral/analog pairs + propofol vs 2 bulky inactive phenols + picrotoxinin
LIGANDS = [
    # Pair 1: Etomidate enantiomers (R is 10-20x more potent; co-crystallized in 6X3V)
    {"id": "R_etomidate", "name": "(R)-Etomidate", "pair": "etomidate", "role": "active", "n_heavy": 18, "smiles": "CCOC(=O)c1cncn1[C@H](C)c2ccccc2"},
    {"id": "S_etomidate", "name": "(S)-Etomidate", "pair": "etomidate", "role": "inactive", "n_heavy": 18, "smiles": "CCOC(=O)c1cncn1[C@@H](C)c2ccccc2"},
    # Pair 2: Nidradine enantiomers (S-nidradine EC50=7 uM at GABA-A; co-crystallized in 9YNN, Weinrich et al. 2026)
    {"id": "S_nidradine", "name": "(S)-Nidradine", "pair": "nidradine", "role": "active", "n_heavy": 22, "smiles": "C[C@H]1CCCCN1C(=O)c2cc(on2)c3ccc(cc3)OC"},
    {"id": "R_nidradine", "name": "(R)-Nidradine", "pair": "nidradine", "role": "inactive", "n_heavy": 22, "smiles": "C[C@@H]1CCCCN1C(=O)c2cc(on2)c3ccc(cc3)OC"},
    # Pair 3: Alphaxalone vs delta16-alphaxalone (active vs inactive neurosteroid, identical heavy-atom count)
    {"id": "alphaxalone", "name": "Alphaxalone", "pair": "alphaxalone", "role": "active", "n_heavy": 24, "smiles": "CC(=O)[C@H]1CC[C@@H]2[C@@]1(CC(=O)[C@H]3[C@H]2CC[C@@H]4[C@@]3(CC[C@@H](C4)O)C)C"},
    {"id": "delta16_alphaxalone", "name": "Δ16-Alphaxalone", "pair": "alphaxalone", "role": "inactive", "n_heavy": 24, "smiles": "CC(=O)C1=CC[C@@H]2[C@@]1(CC(=O)[C@H]3[C@H]2CC[C@@H]4[C@@]3(CC[C@@H](C4)O)C)C"},
    # Pair 4: Allopregnanolone (3a-OH active PAM) vs Epiallopregnanolone (3b-OH inactive epimer)
    {"id": "allopregnanolone", "name": "Allopregnanolone (3α-OH)", "pair": "allopregnanolone", "role": "active", "n_heavy": 23, "smiles": "CC(=O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC[C@@H]4[C@@]3(CC[C@@H](C4)O)C)C"},
    {"id": "epiallopregnanolone", "name": "Epiallopregnanolone (3β-OH)", "pair": "allopregnanolone", "role": "inactive", "n_heavy": 23, "smiles": "CC(=O)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC[C@@H]4[C@@]3(CC[C@H](C4)O)C)C"},
    # Pair 5: Ketamine enantiomers ((S)-ketamine ~3-4x more potent than (R)-ketamine)
    {"id": "S_ketamine", "name": "(S)-Ketamine", "pair": "ketamine", "role": "active", "n_heavy": 16, "smiles": "CN[C@]1(CCCCC1=O)c2ccccc2Cl"},
    {"id": "R_ketamine", "name": "(R)-Ketamine", "pair": "ketamine", "role": "inactive", "n_heavy": 16, "smiles": "CN[C@@]1(CCCCC1=O)c2ccccc2Cl"},
    # Pair 6: Thiopental enantiomers ((S)-thiopental ~2x more potent at GABA-A than (R)-thiopental)
    {"id": "S_thiopental", "name": "(S)-Thiopental", "pair": "thiopental", "role": "active", "n_heavy": 16, "smiles": "CCC[C@@H](C)C1(CC)C(=O)NC(=S)NC1=O"},
    {"id": "R_thiopental", "name": "(R)-Thiopental", "pair": "thiopental", "role": "inactive", "n_heavy": 16, "smiles": "CCC[C@H](C)C1(CC)C(=O)NC(=S)NC1=O"},
    # Propofol vs bulky non-anaesthetic phenol controls (Krasowski et al. 2001) + picrotoxinin convulsant (Kalra 2023)
    {"id": "propofol", "name": "Propofol", "pair": "propofol_analog", "role": "active", "n_heavy": 13, "smiles": "CC(C)c1cccc(C(C)C)c1O"},
    {"id": "dtbp_26", "name": "2,6-Di-tert-butylphenol (inactive)", "pair": "propofol_analog", "role": "decoy", "n_heavy": 15, "smiles": "CC(C)(C)c1cccc(C(C)(C)C)c1O"},
    {"id": "dtbp_24", "name": "2,4-Di-tert-butylphenol (inactive)", "pair": "propofol_analog", "role": "decoy", "n_heavy": 15, "smiles": "CC(C)(C)c1ccc(C(C)(C)C)cc1O"},
    {"id": "picrotoxinin", "name": "Picrotoxinin (convulsant)", "pair": "convulsant", "role": "convulsant", "n_heavy": 21, "smiles": "CC(=C)[C@@H]1[C@@H]2C(=O)O[C@H]3[C@]1([C@@]4(C[C@@H]2[C@@]5([C@@H]4O5)C(=O)O3)O)C"},
]

# Receptors & binding sites (exact cryo-EM ligand centroids for GABA-A; Craddock 2012/2017 sites for Tubulin; #48 sites for Controls)
SITES = [
    # GABA-A cryo-EM positive controls
    {"target": "gabaa_6x3v", "label": "GABA-A (6X3V, etomidate)", "role": "positive_control", "pdb": "6X3V.pdb", "chains": ("A","B","C","D","E"), "site": "beta_alpha_1", "center": (146.11, 129.74, 121.97)},
    {"target": "gabaa_6x3v", "label": "GABA-A (6X3V, etomidate)", "role": "positive_control", "pdb": "6X3V.pdb", "chains": ("A","B","C","D","E"), "site": "beta_alpha_2", "center": (128.03, 120.40, 146.31)},
    {"target": "gabaa_9ynn", "label": "GABA-A (9YNN, S-nidradine)", "role": "positive_control", "pdb": "9YNN.cif", "chains": ("A","B","C","D","E"), "site": "nidradine_1", "center": (128.00, 109.54, 143.00)},
    {"target": "gabaa_6x3t", "label": "GABA-A (6X3T, propofol)", "role": "positive_control", "pdb": "6X3T.pdb", "chains": ("A","B","C","D","E"), "site": "propofol_1", "center": (134.05, 120.75, 156.36)},
    {"target": "gabaa_6x3t", "label": "GABA-A (6X3T, propofol)", "role": "positive_control", "pdb": "6X3T.pdb", "chains": ("A","B","C","D","E"), "site": "propofol_2", "center": (110.13, 136.34, 141.96)},
    # Primary Orch OR target: Bovine tubulin 1JFF (Craddock 2012/2017 8 persistent pockets)
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_1", "center": (-13.09, -4.81, -0.86)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_4", "center": (11.44, -11.78, -1.97)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_5", "center": (25.52, -5.34, 3.59)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_7", "center": (15.60, -5.03, 9.23)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_8", "center": (35.98, 2.24, 15.69)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_13", "center": (-18.69, -4.09, 13.71)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_17", "center": (23.79, 4.94, 19.86)},
    {"target": "tubulin_1jff", "label": "Tubulin (1JFF, 8 sites)", "role": "orch_or_target", "pdb": "1JFF.pdb", "chains": ("A","B"), "site": "site_38", "center": (1.89, 2.38, 12.01)},
    # High-res Tubulin replication (4I4T, 1.80 A, top 4 Craddock-mapped sites + colchicine/taxane interface)
    {"target": "tubulin_4i4t", "label": "Tubulin (4I4T, 1.80 Å)", "role": "orch_or_replication", "pdb": "4I4T.pdb", "chains": ("A","B"), "site": "colchicine_interface", "center": (16.50, 9.20, 12.10)},
    {"target": "tubulin_4i4t", "label": "Tubulin (4I4T, 1.80 Å)", "role": "orch_or_replication", "pdb": "4I4T.pdb", "chains": ("A","B"), "site": "beta_taxane_pocket", "center": (21.30, -14.20, 17.50)},
    # Unrelated protein controls
    {"target": "albumin_1e7b", "label": "Human Serum Albumin (1E7B)", "role": "soluble_control", "pdb": "1E7B.pdb", "chains": ("A",), "site": "halothane_1", "center": (35.20, 10.60, 22.80)},
    {"target": "lysozyme_1dpx", "label": "Egg-White Lysozyme (1DPX)", "role": "negative_control", "pdb": "1DPX.pdb", "chains": ("A",), "site": "active_cleft", "center": (4.50, 21.50, 24.50)},
]


def prepare_receptors():
    """Extract protein-only chains and convert to receptor PDBQT via Open Babel."""
    seen = {}
    for s in SITES:
        key = (s["pdb"], s["chains"])
        if key in seen:
            continue
        src = DATA / s["pdb"]
        clean_pdb = WORK / f"{s['target']}_clean.pdb"
        rec_pdbqt = WORK / f"{s['target']}.pdbqt"
        if not rec_pdbqt.exists():
            if src.suffix == ".cif":
                # Convert mmCIF to PDB keeping only receptor ATOM chains A,B,C,D,E
                cols, lines_out = [], []
                atom_i = 1
                for line in src.read_text(errors="ignore").splitlines():
                    if line.startswith("_atom_site."):
                        cols.append(line.strip())
                    elif line.startswith("ATOM "):
                        d = dict(zip(cols, line.split()))
                        ch = d["_atom_site.auth_asym_id"]
                        if ch not in s["chains"]:
                            continue
                        if d.get("_atom_site.label_alt_id", ".") not in (".", "A", "1"):
                            continue
                        atom_name = d["_atom_site.label_atom_id"].strip('"')
                        resname = d["_atom_site.label_comp_id"]
                        resseq = int(d["_atom_site.auth_seq_id"])
                        x, y, z = float(d["_atom_site.Cartn_x"]), float(d["_atom_site.Cartn_y"]), float(d["_atom_site.Cartn_z"])
                        elem = d["_atom_site.type_symbol"]
                        lines_out.append(
                            f"ATOM  {atom_i:5d} {atom_name:<4s} {resname:>3s} {ch:1s}{resseq:4d}    {x:8.3f}{y:8.3f}{z:8.3f}  1.00  0.00          {elem:>2s}\n"
                        )
                        atom_i += 1
                clean_pdb.write_text("".join(lines_out) + "END\n")
            else:
                lines_out = [
                    l for l in src.read_text(errors="ignore").splitlines()
                    if l.startswith("ATOM  ") and l[21] in s["chains"] and l[16] in (" ", "A", "1")
                ]
                clean_pdb.write_text("\n".join(lines_out) + "\nEND\n")
            subprocess.run(
                ["obabel", str(clean_pdb), "-O", str(rec_pdbqt), "-xr", "--partialcharge", "gasteiger"],
                check=True, capture_output=True, text=True,
            )
        seen[key] = rec_pdbqt


def prepare_ligands():
    for lig in LIGANDS:
        out = WORK / f"{lig['id']}.pdbqt"
        if lig["id"] == "picrotoxinin":
            # Amendment 1: convert directly from RCSB CCD RI5_ideal.sdf
            sdf = DATA / "RI5_ideal.sdf"
            if not out.exists() or out.stat().st_size == 0:
                subprocess.run(
                    ["obabel", str(sdf), "-O", str(out), "-p", "7.4"],
                    check=True, capture_output=True, text=True,
                )
        elif not out.exists():
            subprocess.run(
                ["obabel", f"-:{lig['smiles']}", "-O", str(out), "--gen3d", "--fast", "-p", "7.4"],
                check=True, capture_output=True, text=True,
            )


def parse_best_dg_from_pdbqt(path: pathlib.Path) -> float:
    for line in path.read_text(errors="ignore").splitlines():
        if line.startswith("REMARK VINA RESULT:"):
            return float(line.split()[3])
    raise ValueError(f"No REMARK VINA RESULT in {path}")


def is_valid_out_pdbqt(path: pathlib.Path) -> bool:
    if not path.exists() or path.stat().st_size < 100:
        return False
    txt = path.read_text(errors="ignore")
    return ("REMARK VINA RESULT:" in txt) and ("ENDMDL" in txt)


def _dock_batch_task(args):
    idx, total, sf, target, site_id, rec_path, lig_ids, center, seed = args
    t_start = time.time()
    out_dir = WORK / f"batch_{sf}_{target}_{site_id}"
    out_dir.mkdir(parents=True, exist_ok=True)
    missing_paths = [
        WORK / f"{lid}.pdbqt"
        for lid in lig_ids
        if not is_valid_out_pdbqt(out_dir / f"{lid}_out.pdbqt")
    ]
    if missing_paths:
        cmd = [
            "vina",
            "--receptor", str(rec_path),
            "--batch", *[str(p) for p in missing_paths],
            "--dir", str(out_dir),
            "--center_x", f"{center[0]:.3f}",
            "--center_y", f"{center[1]:.3f}",
            "--center_z", f"{center[2]:.3f}",
            "--size_x", f"{BOX_SIZE:.1f}",
            "--size_y", f"{BOX_SIZE:.1f}",
            "--size_z", f"{BOX_SIZE:.1f}",
            "--scoring", sf,
            "--exhaustiveness", str(EXHAUSTIVENESS),
            "--cpu", "1",
            "--seed", str(seed),
            "--num_modes", "5",
        ]
        subprocess.run(cmd, capture_output=True, text=True, check=True)
    res = {}
    for lid in lig_ids:
        out_f = out_dir / f"{lid}_out.pdbqt"
        if not out_f.exists():
            out_f = out_dir / f"{lid}.pdbqt"
        res[lid] = (parse_best_dg_from_pdbqt(out_f), str(out_f))
    if missing_paths:
        print(f"[{idx:02d}/{total}] {sf:7s} {target:14s} {site_id:20s} docked {len(missing_paths):2d} in {time.time()-t_start:.1f}s", flush=True)
    return sf, target, site_id, res


def parse_pdbqt_heavy_coords(path: pathlib.Path) -> np.ndarray:
    coords = []
    for line in path.read_text(errors="ignore").splitlines():
        if line.startswith("ENDMDL"):
            break
        if line.startswith(("ATOM  ", "HETATM")):
            elem = line[77:79].strip() if len(line) >= 79 else ""
            if elem.startswith("H") or line[12:16].strip().startswith("H"):
                continue
            coords.append([float(line[30:38]), float(line[38:46]), float(line[46:54])])
    return np.asarray(coords, dtype=float)


def centroid_dist_redock(native_center, docked_pdbqt: pathlib.Path) -> float:
    c = parse_pdbqt_heavy_coords(docked_pdbqt)
    return float(np.linalg.norm(c.mean(axis=0) - np.asarray(native_center)))


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-pending", type=int, default=0, help="If >0, run at most N pending batches and exit cleanly")
    cli = ap.parse_args()

    t0 = time.time()
    prepare_receptors()
    prepare_ligands()
    print(f"Prepared receptors and {len(LIGANDS)} ligands in {time.time()-t0:.1f}s", flush=True)

    lig_ids = [l["id"] for l in LIGANDS]
    batch_tasks = []
    total = 2 * len(SITES)
    idx = 0
    for sf in ("vina", "vinardo"):
        for site in SITES:
            idx += 1
            rec_path = WORK / f"{site['target']}.pdbqt"
            batch_tasks.append((idx, total, sf, site["target"], site["site"], rec_path, lig_ids, site["center"], SEED))

    pending = [
        t for t in batch_tasks
        if not all(is_valid_out_pdbqt(WORK / f"batch_{t[2]}_{t[3]}_{t[4]}" / f"{lid}_out.pdbqt") for lid in lig_ids)
    ]
    print(f"Batches: {total - len(pending)}/{total} already cached, {len(pending)} pending.", flush=True)
    if cli.max_pending > 0 and len(pending) > cli.max_pending:
        to_run = pending[:cli.max_pending]
        print(f"Running chunk of {len(to_run)} pending batches across 2 CPU workers...", flush=True)
        with ProcessPoolExecutor(max_workers=2) as pool:
            list(pool.map(_dock_batch_task, to_run))
        print(f"Chunk complete in {time.time()-t0:.1f}s; {len(pending)-len(to_run)} batches still pending.", flush=True)
        return

    print(f"Running remaining {len(pending)} pocket batches across 2 CPU workers...", flush=True)
    with ProcessPoolExecutor(max_workers=2) as pool:
        batch_outputs = list(pool.map(_dock_batch_task, batch_tasks))

    # Aggregate best score (-dG, higher = tighter) per (sf, target, lig)
    raw = []
    best = {}  # (sf, target, lig_id) -> max(-dG)
    pose_map = {}  # (sf, target, site_id, lig_id) -> Path
    for sf, tgt, site_id, res_dict in batch_outputs:
        for lig_id, (dg, out_f) in res_dict.items():
            b = -float(dg)
            raw.append({"sf": sf, "target": tgt, "site": site_id, "ligand": lig_id, "dG": round(dg, 3), "B": round(b, 3)})
            pose_map[(sf, tgt, site_id, lig_id)] = pathlib.Path(out_f)
            k = (sf, tgt, lig_id)
            if k not in best or b > best[k]:
                best[k] = b

    # Stage 1: Redocking centroid validation on GABA-A native co-crystals
    redock = {}
    for sf in ("vina", "vinardo"):
        redock[sf] = {
            "6X3V_R_etomidate_centroid_err_A": round(centroid_dist_redock((146.11, 129.74, 121.97), pose_map[(sf, "gabaa_6x3v", "beta_alpha_1", "R_etomidate")]), 2),
            "9YNN_S_nidradine_centroid_err_A": round(centroid_dist_redock((128.00, 109.54, 143.00), pose_map[(sf, "gabaa_9ynn", "nidradine_1", "S_nidradine")]), 2),
            "6X3T_propofol_centroid_err_A": round(centroid_dist_redock((134.05, 120.75, 156.36), pose_map[(sf, "gabaa_6x3t", "propofol_1", "propofol")]), 2),
        }

    # Evaluate chiral/analog pair deltas (Delta_B = B_active - B_inactive; >0 means active binds tighter)
    pairs = [
        ("etomidate", "R_etomidate", "S_etomidate"),
        ("nidradine", "S_nidradine", "R_nidradine"),
        ("alphaxalone", "alphaxalone", "delta16_alphaxalone"),
        ("allopregnanolone", "allopregnanolone", "epiallopregnanolone"),
        ("ketamine", "S_ketamine", "R_ketamine"),
        ("thiopental", "S_thiopental", "R_thiopental"),
    ]
    targets = ["gabaa_6x3v", "gabaa_9ynn", "gabaa_6x3t", "tubulin_1jff", "tubulin_4i4t", "albumin_1e7b", "lysozyme_1dpx"]
    lig_heavy = {l["id"]: l["n_heavy"] for l in LIGANDS}

    pair_summary = {}
    for sf in ("vina", "vinardo"):
        pair_summary[sf] = {}
        for tgt in targets:
            deltas = {}
            wins = 0
            for pname, act, inact in pairs:
                db = best[(sf, tgt, act)] - best[(sf, tgt, inact)]
                deltas[pname] = {
                    "B_active": round(best[(sf, tgt, act)], 3),
                    "B_inactive": round(best[(sf, tgt, inact)], 3),
                    "delta_B": round(db, 3),
                    "active_wins": db > 0.0,
                }
                if db > 0.0:
                    wins += 1
            # Propofol vs bulky non-anaesthetic phenols
            prop_vs_dtbp26 = best[(sf, tgt, "propofol")] - best[(sf, tgt, "dtbp_26")]
            prop_vs_dtbp24 = best[(sf, tgt, "propofol")] - best[(sf, tgt, "dtbp_24")]
            # Size bias across all 16 ligands
            b_all = np.array([best[(sf, tgt, l["id"])] for l in LIGANDS])
            nh_all = np.array([l["n_heavy"] for l in LIGANDS])
            rho_size, p_size = stats.spearmanr(b_all, nh_all)
            mean_db = float(np.mean([d["delta_B"] for d in deltas.values()]))
            pair_summary[sf][tgt] = {
                "pairs": deltas,
                "active_wins_of_6": wins,
                "mean_delta_B_kcal": round(mean_db, 3),
                "propofol_minus_26dtbp": round(prop_vs_dtbp26, 3),
                "propofol_minus_24dtbp": round(prop_vs_dtbp24, 3),
                "picrotoxinin_B": round(best[(sf, tgt, "picrotoxinin")], 3),
                "size_bias_rho": None if math.isnan(float(rho_size)) else round(float(rho_size), 3),
                "size_bias_p": None if math.isnan(float(p_size)) else round(float(p_size), 5),
            }

    # Stage 1 positive-control stereoselectivity gate on GABA-A:
    # Does Vina or Vinardo separate (R) > (S) etomidate in 6X3V by >= 0.5 kcal/mol AND (S) > (R) nidradine in 9YNN by >= 0.5 kcal/mol?
    v_et = pair_summary["vina"]["gabaa_6x3v"]["pairs"]["etomidate"]["delta_B"]
    v_ni = pair_summary["vina"]["gabaa_9ynn"]["pairs"]["nidradine"]["delta_B"]
    n_et = pair_summary["vinardo"]["gabaa_6x3v"]["pairs"]["etomidate"]["delta_B"]
    n_ni = pair_summary["vinardo"]["gabaa_9ynn"]["pairs"]["nidradine"]["delta_B"]
    stage1_pass = (v_et >= 0.5 and v_ni >= 0.5) or (n_et >= 0.5 and n_ni >= 0.5)

    t_v_wins = pair_summary["vina"]["tubulin_1jff"]["active_wins_of_6"]
    t_n_wins = pair_summary["vinardo"]["tubulin_1jff"]["active_wins_of_6"]
    t_v_mean = pair_summary["vina"]["tubulin_1jff"]["mean_delta_B_kcal"]
    t_n_mean = pair_summary["vinardo"]["tubulin_1jff"]["mean_delta_B_kcal"]

    if not stage1_pass:
        vcode = "docking_cannot_resolve_chirality_even_on_gabaa"
    elif (t_v_wins >= 5 and t_v_mean >= 0.5) or (t_n_wins >= 5 and t_n_mean >= 0.5):
        vcode = "stereoselective_tubulin_binding_detected"
    else:
        vcode = "no_stereoselective_tubulin_binding"

    out = {
        "verdict": {
            "verdict_code": vcode,
            "stage1_gabaa_chirality_gate_passed": stage1_pass,
            "vina_6x3v_etomidate_deltaB": v_et,
            "vina_9ynn_nidradine_deltaB": v_ni,
            "vinardo_6x3v_etomidate_deltaB": n_et,
            "vinardo_9ynn_nidradine_deltaB": n_ni,
            "vina_tubulin_1jff_wins_of_6": t_v_wins,
            "vina_tubulin_1jff_mean_deltaB": t_v_mean,
            "vinardo_tubulin_1jff_wins_of_6": t_n_wins,
            "vinardo_tubulin_1jff_mean_deltaB": t_n_mean,
        },
        "redocking_validation": redock,
        "summary_by_scorer_target": pair_summary,
        "raw_scores": raw,
        "runtime_sec": round(time.time() - t0, 1),
    }
    (RESULTS / "summary.json").write_text(json.dumps(out, indent=2))
    print("\n=== VERDICT ===", flush=True)
    print(json.dumps(out["verdict"], indent=2), flush=True)
    print(f"Done in {out['runtime_sec']}s", flush=True)


if __name__ == "__main__":
    main()
