# Ethylene photochemistry: MECI, torsion barrier, surface hopping — REKS Studio

HTML: <https://reksstudio.github.io/main/results/c2h4-photochemistry/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# Ethylene photochemistry: MECI, torsion barrier, surface hopping

S0/S1 minimum-energy conical intersection, the S0 torsion transition state by three methods, and an FSSH trajectory of C<sub>2</sub>H<sub>4</sub>, all from SSR gradients and couplings.

Reference class: workflow demonstration

S0/S1 MECI 4.919 eV above the S0 minimum (residual gap 1.15·10<sup>−5</sup> E<sub>h</sub>); S0 torsion barrier 0.10688 E<sub>h</sub> = 2.908 eV.

[S0/S1 MECI](#meci) · [S0 torsion transition state](#ts) · [FSSH trajectory](#trajectory)

## S0/S1 MECI

4.919 eV above the S0 minimum, residual gap 1.15·10<sup>−5</sup> E<sub>h</sub>; R<sub>CC</sub> 1.376 Å, twist 90.0°, one CH<sub>2</sub> pyramidalized by 77.5°.

![Ethylene at the S0/S1 conical intersection: C–C 1.376 Å, the CH2 groups twisted by 90°, one CH2 plane at 77.5° to the C–C axis.](https://reksstudio.github.io/figures/main/c2h4_meci.svg)

S0/S1 MECI of C<sub>2</sub>H<sub>4</sub>.

| Quantity | Value |
| - | - |
| E(S0) | −78.3478948 E<sub>h</sub> |
| E(S1) | −78.3478833 E<sub>h</sub> |
| E(S0) above the S0 minimum | 0.1807563 E<sub>h</sub> = 4.919 eV |
| R<sub>CC</sub> | 1.376 Å |
| Twist | 90.0° |
| Pyramidalization | 77.5° and 0.0° |

Twist: angle between the H–H lines of the two CH<sub>2</sub> groups seen along C–C. Pyramidalization: angle between the C–C axis and the plane of a CH<sub>2</sub>.

### Setup

Method: SSR(2,2) BH\&HLYP/6-31G(d), exact integrals (`scf_type pk`)

Search: DL-FIND, gradient projection with the coupling vector, 23 points. Start: 90° twist, one CH<sub>2</sub> pyramidalized, mirror-symmetric; no Hessian on the seam

Input: [meci_c2h4.py](https://reksstudio.github.io/inputs/meci_c2h4.py.txt), [reks_meci.py](https://reksstudio.github.io/inputs/reks_meci.py.txt), [first_c2h4_90.py (seed)](https://reksstudio.github.io/inputs/first_c2h4_90.py.txt)

**Provenance:** Psi4 d651cd634.

## S0 torsion transition state

Barrier 0.10688 E<sub>h</sub> = 2.908 eV by NEB, dimer and P-RFO; R<sub>CC</sub> 1.452 Å, twist 90.0°.

![Ethylene at the S0 torsion transition state: C–C 1.452 Å, two planar CH2 groups twisted by 90°.](https://reksstudio.github.io/figures/main/c2h4_ts.svg)

S0 torsion transition state of C<sub>2</sub>H<sub>4</sub>, P-RFO.

| Method | E(TS) / E<sub>h</sub> | Barrier / E<sub>h</sub> | Gradients |
| - | - | - | - |
| NEB | −78.4217718 | 0.1068793 | 292 |
| dimer | −78.4217701 | 0.1068810 | 28 |
| P-RFO | −78.4217719 | 0.1068792 | 29 |

Barrier: from the planar S0 minimum, −78.5286511 E<sub>h</sub>, R<sub>CC</sub> 1.322 Å, no zero-point energy. The Hessian at the dimer and P-RFO end points has one negative eigenvalue; its 37 gradients are not in the table. P-RFO: 24 of the 29 gradients build the starting Hessian.

### Setup

Method: SSR(2,2) BH\&HLYP/6-31G(d), exact integrals (`scf_type pk`)

Search: DL-FIND. NEB: 9 images, the climbing image included, ends frozen at twists of 0° and 180°, started through 90°. Dimer and P-RFO: from a twist of 81°, near the transition state

Input: [ts_c2h4.py (dimer, P-RFO)](https://reksstudio.github.io/inputs/ts_c2h4.py.txt), [reks_dlfind.py](https://reksstudio.github.io/inputs/reks_dlfind.py.txt), [neb_c2h4.py](https://reksstudio.github.io/inputs/neb_c2h4.py.txt), [reks_neb.py](https://reksstudio.github.io/inputs/reks_neb.py.txt), [first_c2h4_90.py (seed)](https://reksstudio.github.io/inputs/first_c2h4_90.py.txt)

**Provenance:** Psi4 d651cd634.

## FSSH trajectory

100 fs from S1, 400 steps of 0.25 fs: S1 → S2 at 37.75 and 80.25 fs, back at 39.25 and 87.25 fs, no hop to S0.

[Check the trajectory](https://reksstudio.github.io/manual/dynamics/index.md#check-trajectory) · [Cost of one dynamics step](https://reksstudio.github.io/main/cost/index.md#dynamics-step)

### Setup

Method: SSR(2,2) BH\&HLYP/6-31G(d), density-fitted integrals (`scf_type df`)

Dynamics: PyUNIxMD, one trajectory, states S0, S1 and S2, couplings of every pair. Start: optimized S0 geometry, velocities drawn at 300 K

Input: [md_c2h4.py](https://reksstudio.github.io/inputs/md_c2h4.py.txt), [reks_unixmd.py](https://reksstudio.github.io/inputs/reks_unixmd.py.txt), [opt_c2h4.py (geometry, seed)](https://reksstudio.github.io/inputs/opt_c2h4.py.txt)

**Provenance:** Psi4 b0c2d45a7.

**Scope:** No reference MECI or barrier compared. Gradients, NACs and SSR dynamics are capabilities of the method lineage ([History](https://reksstudio.github.io/main/history/index.md#grown)); here they are run with REKS Studio's implementation.

## Run, ask, cite

* Manual: [worked inputs and checks](https://reksstudio.github.io/manual/dynamics/index.md#dynamics-inputs)
* [Manual: Start](https://reksstudio.github.io/manual/index.md#overview) · [Install](https://reksstudio.github.io/docs/index.md#install) · [Cite](https://reksstudio.github.io/docs/index.md#cite) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
* [Back to the Results index](https://reksstudio.github.io/main/results/index.md#row-c2h4-photochemistry)

Other results: [Dissociation](https://reksstudio.github.io/main/results/dissociation/index.md) · [QUEST](https://reksstudio.github.io/main/results/quest/index.md) · [Large molecules](https://reksstudio.github.io/main/results/large-molecules/index.md) · [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md)

## Linked files

[inputs/meci_c2h4.py](https://reksstudio.github.io/inputs/meci_c2h4.py.txt)

[inputs/reks_meci.py](https://reksstudio.github.io/inputs/reks_meci.py.txt)

[inputs/first_c2h4_90.py](https://reksstudio.github.io/inputs/first_c2h4_90.py.txt)

[inputs/ts_c2h4.py](https://reksstudio.github.io/inputs/ts_c2h4.py.txt)

[inputs/reks_dlfind.py](https://reksstudio.github.io/inputs/reks_dlfind.py.txt)

[inputs/neb_c2h4.py](https://reksstudio.github.io/inputs/neb_c2h4.py.txt)

[inputs/reks_neb.py](https://reksstudio.github.io/inputs/reks_neb.py.txt)

[inputs/md_c2h4.py](https://reksstudio.github.io/inputs/md_c2h4.py.txt)

[inputs/reks_unixmd.py](https://reksstudio.github.io/inputs/reks_unixmd.py.txt)

[inputs/opt_c2h4.py](https://reksstudio.github.io/inputs/opt_c2h4.py.txt)
