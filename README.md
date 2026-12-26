Copyright (c) 2026 Keven Crick · SPDX-License-Identifier: Apache-2.0

# Beyond the Character Bound: Integer Projections and Signed Young Actions for Permutation Codes

- **Author:** Keven Crick (`kevencrick@icloud.com`, ORCID `0009-0005-1705-5205`, Independent Researcher)
- **Version:** `1.0.1` (`2026-12-26`)
- **DOI:** [`10.5281/zenodo.25663180`](https://doi.org/10.5281/zenodo.25663180) (Concept DOI [`10.5281/zenodo.25662826`](https://doi.org/10.5281/zenodo.25662826))
- **License:** Apache-2.0

## Contribution Category

- **[x] Original Discovery:**
  - **Exact `S_6` Cayley Settlements & Full Isometry Classifications:** Establishes `A_C(6,4) = 18` exact (`74,880` labeled equidistant optimal codes partitioning into `5` left-right `S_6 x S_6` orbits and `3` full `(S_6 x S_6) rtimes C_2` isometry classes of stabilizer orders `24, 60, 72`) and `A_C(6,3) = 30` exact (Lean `<= 32` plus exhaustive size-`31` exclusion over `12,544` pinned even `16`-sets / `40` orbits; all `43,459,200` labeled optimal `30`-word codes partition into `114` left-right classes and `57` full `(S_6 x S_6) rtimes C_2` isometry classes with `0` inversion-fixed, split by parity as `15+15: 7`, `16+14: 1`, `17+13: 10`, `18+12: 39`).
  - **Sixteen Sharpened Cayley (`12`) & Hamming (`4`) Frontier Bounds:** Combines quadratic integer-projection cuts `(r - a)(r - a - 1) >= 0` on signed Young and wreath-product cosets, even-half parity compression for Cayley `d = 4`, uncovered-pair cross and hole inequalities (under distinct `d = 4` parity-half open-ball and `d = 3` full-`S_n` closed-ball normalizations), a non-circular exact rigidity cut (`196/3 not in Z`) at `A_C(8,4) <= 671`, and lifted `S_5` `878`-profile local Hamming cuts to certify:
    - Cayley `d = 3`: `A_C(6,3) = 30`, `A_C(7,3) <= 206`, `A_C(8,3) <= 1,289`, `A_C(9,3) <= 9,539`, `A_C(10,3) <= 75,164`, `A_C(11,3) <= 708,847` (compared strictly against exact sphere-packing `11!/56 = 712,800`), `A_C(12,3) <= 7,032,237`.
    - Cayley `d = 4`: `A_C(6,4) = 18`, `A_C(7,4) <= 104`, `A_C(8,4) <= 671`, `A_C(9,4) <= 4,849`, `A_C(10,4) <= 39,667`.
    - Hamming `d in {4, 5}`: `M(7,4) <= 504`, `M(8,4) <= 3,859`, `M(8,5) <= 892`, `M(9,4) <= 32,127` (with explicit open-literature caveat below).
  - **Explicit Lower Witnesses & Scoped `A_5`-Coset Collision Budget:** Verifies explicit Cayley lower witnesses `A_C(7,3) >= 126`, `A_C(7,4) >= 63`, and `A_C(8,4) >= 448`, and establishes a universal `A_5`-coset collision budget at `N = 671` (`X_5 <= 37,674`, `R <= 3,840`, `30 | R`) rejecting a `212`-root / `209`-tile marked-`S_4` population (`R = 63,024`) while explicitly not excluding `A_C(8,4) = 671` universally.
- **[x] Formalization (`63/63` Locked Dual-ISA Pure-`Init` Lean `4.37.0` Theorems + `3/3` Second-Generator Cross-Check):**
  - Covers `40` distinct exported `autocert-sdp-1` SDP/LP instances (`23` variable-size instances each certified twice from exact rational multipliers and from active-set-projected floating-point solver output = `46` theorems, plus `7 + 3 + 4 + 3 = 17` fixed-size Farkas refutations = `63` locked theorems; they are not `63` independent coding records).
  - Zero Mathlib (`packages = []`), zero `sorry`, zero custom axioms, zero `native_decide`, zero `Float`, zero compiler warnings, `#print axioms` strictly within `{Classical.choice, Quot.sound, propext}`, and bit-identical generated Lean file digests across `x86_64` and `aarch64` Linux (`0.17 s` to `9.55 s` per theorem).
- **[x] Independent Verification (Clean-Room Second Generators & Dual-ISA Exact-Python Replays):**
  - Every fixed-size refutation family is independently cross-checked by a clean-room second standard-library generator. On the three parity-reduced Cayley `d = 4` instances (`N = 105, 4850, 39668`), the two independent exports match as weighted row multisets with columns matched by cycle type; metadata, row order, and equality labels differ (`18/18` comparator controls + `3/3` zeroed-weight controls rejected, `3/3` dual-ISA Lean theorems bit-identical).
  - Complete `S_6` isometry classifications, finite supplemental censuses, lower witnesses, and the scoped `A_5`-coset collision budget are independently verified across both `x86_64` and `aarch64` Linux in pure-stdlib exact Python with fail-closed negative controls.
- **Compounding Leverage:** Unifies integer coset projections, signed Young/wreath stabilizers, parity-specific vs. full-group transposition-ball hole cuts, local `S_5` profile lifting, and a Mathlib-free Lean `4.37.0` certificate verifier (`autocert-sdp-1`) into a reusable template for metric coding bounds on finite groups and association schemes.

## Explicit Trust Boundary & Open-Literature Caveats

1. **Inside the Lean `4.37.0` Kernel (`63/63` locked + `3/3` second-generator cross-check):** Every exported `autocert-sdp-1` instance satisfies its `SDPCert.bound`, `int_bound`, or `SDPCert.infeasible` theorem over any linearly ordered commutative ring using core `Init` only, with standard axioms `{Classical.choice, Quot.sound, propext}` and bit-identical `x86_64 == aarch64` digests.
2. **Outside the Lean Kernel:** The written mathematical reductions from permutation codes to SDP/LP feasible points (Sections 2-4 of the manuscript, cross-checked by two independent generators on all fixed-size refutation families), three finite supplemental censuses (`878` `S_5` Hamming-4 local pair profiles, `12,544` pinned even `16`-sets, and `95,072` pinned even `15`-sets), and the exact-Python classification, witness, and `A_5`-coset scripts sit outside Lean and are verified by dual-ISA exact-Python replays.
3. **Open-Literature Caveats:**
   - Paywalled Table 2 of Smith & Montemanni (2012) and the paywalled PDF of Barta & Montemanni (2022) were not read directly; Hamming comparisons state no-hit in open literature.
   - Table 2 of Abiad et al. (`arXiv:2611.14819v1`) omits `n = 11`, so `A_C(11,3) <= 708,847` is compared strictly against the exact sphere-packing bound `11!/56 = 712,800`.

## Contents

- `latex/main.pdf` — Compiled 20-page manuscript (`0` LaTeX warnings, `0` overfull/underfull boxes, `0` Type-3 fonts, `0` embedded rasters).
- `latex/main.tex` and `latex/references.bib` — Complete LaTeX source with two native vector TikZ/pgfplots figures and `14` live-verified BibTeX entries (`1:1` citation parity).
- `repro/sdp-inputs/` — All exported `autocert-sdp-1` SDP/LP instance & exact-dual archives (`records_inputs.tar`, `r4_sdp_inputs.tar`, `r5_sdp_inputs.tar`, `a29_sdp_inputs.tar`).
- `repro/h5-witnesses/` — Explicit Cayley lower witnesses (`L73` `126` words, `L74` `63` words, `L84` `448` words), parity-reduced `d = 4` Farkas proofs (`proof74`, `proof94`, `proof104`), and standalone verifier (`verify.py`).
- `repro/h5-crosscheck/` — Both independent stdlib `H5` exporters (`export_h5.py`, `export_h5_gen2.py`) and multiset comparator (`verify_export.py`).
- `repro/lean/autocert-lean-src.tar` — Zero-Mathlib pure-`Init` Lean `4.37.0` SDP/LP certificate verifier (`AutoCertSDP.lean`, `AutoCertKernel.lean`, `autocert_sdp.py`).
- `repro/verify_all.py` and `repro/SHA256SUMS` — Offline standard-library verifier checking `repro/SHA256SUMS`, independently verifying all three Cayley lower witnesses (`L73`, `L74`, `L84`), running both independent `H5` generators + `verify_export.py` end-to-end (`A_C(7,4)<=104`, `A_C(9,4)<=4849`, `A_C(10,4)<=39667`), verifying all `.exact` instance bindings in `sdp-inputs/`, and inspecting the Lean `4.37.0` archive.
- `LICENSE`, `.zenodo.json`, `CITATION.cff`, and `SHA256SUMS` — Apache-2.0 license, release/citation metadata, and strict SHA-256 manifest.
