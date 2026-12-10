# Data Manifest — `chiral-anesthetics-tubulin` (Issue #151)

All atomic structures come from the RCSB Protein Data Bank (`https://files.rcsb.org/download/`), released under **CC0 1.0 Universal Public Domain Dedication**, retrieved on **2026-12-10**. Large structure files live in `data/` (gitignored).

| File | Protein / Complex | Role | URL | Retrieval Date | Licence | SHA-256 |
|---|---|---|---|---|---|---|
| `6X3V.pdb` | Human `GABA_A` α1β2γ2 + GABA + `(R)`-etomidate (`V8D`, Kim et al. 2020, 3.5 Å cryo-EM) | Stage 1 positive-control chirality benchmark | https://files.rcsb.org/download/6X3V.pdb | 2026-12-10 | CC0 1.0 | `871a4a393f3a7b495de6c5413c814242210af6605f4ae580470529c7d2efb23a` |
| `9YNN.cif` | Human `GABA_A` α1β2γ2 + GABA + `(S)`-nidradine (`A1CYU`, Marinas/Hibbs/Weinrich 2026, 2.9 Å cryo-EM) | Stage 1 positive-control chirality benchmark | https://files.rcsb.org/download/9YNN.cif | 2026-12-10 | CC0 1.0 | `bd0f815ffa8df0ece413aed3b5388adbb0d09c2d0a89157abdd748cd075ca09c` |
| `6X3T.pdb` | Human `GABA_A` α1β2γ2 + GABA + propofol (`PFL`, Kim et al. 2020, cryo-EM) | Stage 1 positive-control propofol/decoy benchmark | https://files.rcsb.org/download/6X3T.pdb | 2026-12-10 | CC0 1.0 | `a28d55a230662ffb08a4207b8f82f511409017ea888480bbb9bbb75465c9ac19` |
| `1JFF.pdb` | Bovine αβ-tubulin heterodimer (Löwe et al. 2001) | Primary Orch OR target (8 Craddock sites) | https://files.rcsb.org/download/1JFF.pdb | 2026-12-10 | CC0 1.0 | `8fcc2ee63f39ee86e7854128e9b2251bedc78e4cc552ab6ac6180c3a0b9e6798` |
| `4I4T.pdb` | Bovine αβ-tubulin (`1.80 Å`, Prota et al. 2013) | High-res tubulin replication (colchicine & taxane sites) | https://files.rcsb.org/download/4I4T.pdb | 2026-12-10 | CC0 1.0 | `b9ddfc0829b183e5b09b5ff0ff3a6a0deced432109e9104ee631140abee4b964` |
| `1E7B.pdb` | Human Serum Albumin + halothane (Bhattacharya et al. 2000) | Non-conscious anaesthetic-binding soluble control | https://files.rcsb.org/download/1E7B.pdb | 2026-12-10 | CC0 1.0 | `4cea6a1ab2bf589e4311906c6837170d1fa2307b2933ee8b683b00737b0d8565` |
| `1DPX.pdb` | Hen Egg-White Lysozyme (Weiss et al. 2000) | Unrelated negative control protein | https://files.rcsb.org/download/1DPX.pdb | 2026-12-10 | CC0 1.0 | `00582ec39810fe609df85ae65a3c7a61af3b9b39a0472a72caf194918a5c7ef3` |

Canonical isomeric SMILES for `(R)`-etomidate (`V8D`) and `(S)`-nidradine (`A1CYU`) were retrieved directly from RCSB Chemical Component Dictionary REST API (`https://data.rcsb.org/rest/v1/core/chemcomp/{V8D,A1CYU}`) on 2026-12-10.
