# phthalazine (QUEST7) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-phthalazine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# phthalazine

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[phthalazine in QUEST6](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md): S1 and S2.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![phthalazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_phthalazine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>2</sub> 3.898 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.987 | +0.089 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.896** | **−0.002** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.299 | +0.401 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.186 | +0.288 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.789 | −0.109 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.801** | **−0.097** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.327 | +0.429 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.026 | +0.128 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **3.829** | **−0.070** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.774 | −0.124 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.501 | +0.603 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.022 | +0.124 | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>1</sub> 4.302 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.420 | +0.118 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **4.322** | **+0.020** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.471 | +0.169 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.700 | +0.398 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.204 | −0.098 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.252** | **−0.050** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.737 | +0.435 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.553 | +0.251 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.234 | −0.068 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.290** | **−0.012** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.837 | +0.535 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.504 | +0.202 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 3.43 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 3.798 | +0.368 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 3.817 | +0.387 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 3.678 | +0.248 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-t1) | **3.431** | **+0.001** | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 3.905 | +0.475 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.878 | +0.448 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 3.780 | +0.350 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **3.485** | **+0.055** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 3.924 | +0.494 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.083 | +0.653 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 3.776 | +0.346 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **3.509** | **+0.079** | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>2</sub> 3.626 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.744 | +0.118 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.514** | **−0.112** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.964 | +0.338 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.988 | +0.362 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.577** | **−0.049** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.494 | −0.132 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.155 | +0.529 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.845 | +0.219 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **3.586** | **−0.040** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.411 | −0.215 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.282 | +0.656 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.826 | +0.200 | A<sub>2</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22.py.txt)

(a, b)

![phthalazine, BH\&HLYP (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_35A.svg)**b** 35A · 0.0000\
−0.1516 · π

![phthalazine, BH\&HLYP (2,2), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_32A.svg)**a** 32A · 2.0000\
−0.3445 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22_S2.py.txt)

(a, b)

![phthalazine, BH\&HLYP (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1566 · π

![phthalazine, BH\&HLYP (2,2), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_S2_32A.svg)**a** 32A · 2.0000\
−0.3420 · σ

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22_T1.py.txt)

(a, b)

![phthalazine, BH\&HLYP (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1316 · π

![phthalazine, BH\&HLYP (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_22_T1_34A.svg)**a** 34A · 2.0000\
−0.2997 · π

### BH\&HLYP, (4,4)

**S1**, **T2**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44.py.txt)

(a, d)

![phthalazine, BH\&HLYP (4,4), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_35A.svg)**d** 35A · 0.0000\
−0.2156 · π

![phthalazine, BH\&HLYP (4,4), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_30A.svg)**a** 30A · 2.0000\
−0.4027 · σ

(b, c)

![phthalazine, BH\&HLYP (4,4), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_36A.svg)**c** 36A · 0.0000\
−0.1622 · π

![phthalazine, BH\&HLYP (4,4), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_32A.svg)**b** 32A · 2.0000\
−0.3572 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); weights: PPS1 0.330, each other 0.168. [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44_S2.py.txt)

(a, d)

![phthalazine, BH\&HLYP (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_S2_35A.svg)**d** 35A · 0.0000\
−0.1617 · π

![phthalazine, BH\&HLYP (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_S2_30A.svg)**a** 30A · 2.0000\
−0.3931 · σ

(b, c)

![phthalazine, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_S2_36A.svg)**c** 36A · 0.0000\
−0.1616 · π

![phthalazine, BH\&HLYP (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_S2_32A.svg)**b** 32A · 2.0000\
−0.3374 · σ

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44_T1.py.txt)

(a, d)

![phthalazine, BH\&HLYP (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_T1_35A.svg)**d** 35A · 0.0000\
−0.1629 · π

![phthalazine, BH\&HLYP (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_T1_33A.svg)**a** 33A · 2.0000\
−0.3294

(b, c)

![phthalazine, BH\&HLYP (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_T1_36A.svg)**c** 36A · 0.0000\
−0.1369 · π

![phthalazine, BH\&HLYP (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_44_T1_34A.svg)**b** 34A · 2.0000\
−0.3049

### BH\&HLYP, (6,6)

S1, S2, T2

SA: PPS1, OSS1 (a→f), OSS2 (b→e), OSS7 (a→e), OSS8 (b→f), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_66.py.txt)

(a, f)

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_35A.svg)**f** 35A · 0.0000\
−0.1658 · π

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_30A.svg)**a** 30A · 2.0000\
−0.3970 · σ

(b, e)

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_36A.svg)**e** 36A · 0.0000\
−0.1614 · π

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_32A.svg)**b** 32A · 2.0000\
−0.3422 · σ

(c, d)

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_37A.svg)**d** 37A · 0.0000\
−0.0834 · π

![phthalazine, BH\&HLYP (6,6), S1 S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_34A.svg)**c** 34A · 2.0000\
−0.3030 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_66_T1.py.txt)

(a, f)

![phthalazine, BH\&HLYP (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_37A.svg)**f** 37A · 0.0000\
−0.0816 · π

![phthalazine, BH\&HLYP (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_31A.svg)**a** 31A · 2.0000\
−0.3726 · π

(b, e)

![phthalazine, BH\&HLYP (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_36A.svg)**e** 36A · 0.0000\
−0.1194 · π

![phthalazine, BH\&HLYP (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_32A.svg)**b** 32A · 2.0000\
−0.3367 · π

(c, d)

![phthalazine, BH\&HLYP (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_35A.svg)**d** 35A · 0.0000\
−0.1352 · π

![phthalazine, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_66_T1_34A.svg)**c** 34A · 2.0000\
−0.3024 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88.py.txt)

(a, h)

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_38A.svg)**h** 38A · 0.0000\
−0.1156 · π

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_32A.svg)**a** 32A · 2.0000\
−0.3493 · σ

(b, g)

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_37A.svg)**g** 37A · 0.0000\
−0.1339 · π

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_31A.svg)**b** 31A · 2.0000\
−0.3846 · π

(c, f)

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_35A.svg)**f** 35A · 0.0000\
−0.2146 · π

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_33A.svg)**c** 33A · 2.0000\
−0.3489 · π

(d, e)

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_36A.svg)**e** 36A · 0.0000\
−0.1896 · π

![phthalazine, BH\&HLYP (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_34A.svg)**d** 34A · 2.0000\
−0.3179 · π

S2

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88_S2.py.txt)

(a, h)

![phthalazine, BH\&HLYP (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_38A.svg)**h** 38A · 0.0000\
−0.0947 · π

![phthalazine, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_32A.svg)**a** 32A · 2.0000\
−0.3580 · σ

(b, g)

![phthalazine, BH\&HLYP (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_37A.svg)**g** 37A · 0.0000\
−0.1358 · π

![phthalazine, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_31A.svg)**b** 31A · 2.0000\
−0.3817 · π

(c, f)

![phthalazine, BH\&HLYP (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_36A.svg)**f** 36A · 0.0000\
−0.1818 · π

![phthalazine, BH\&HLYP (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_33A.svg)**c** 33A · 2.0000\
−0.3422 · π

(d, e)

![phthalazine, BH\&HLYP (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_35A.svg)**e** 35A · 0.0001\
−0.2283 · π

![phthalazine, BH\&HLYP (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_S2_34A.svg)**d** 34A · 1.9999\
−0.3127 · π

**T1**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88_T1.py.txt)

(a, h)

![phthalazine, BH\&HLYP (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1162 · π

![phthalazine, BH\&HLYP (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_28A.svg)**a** 28A · 2.0000\
−0.4547 · π

(b, g)

![phthalazine, BH\&HLYP (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_37A.svg)**g** 37A · 0.0000\
−0.1448 · π

![phthalazine, BH\&HLYP (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_30A.svg)**b** 30A · 2.0000\
−0.3818 · π

(c, f)

![phthalazine, BH\&HLYP (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_35A.svg)**f** 35A · 0.0000\
−0.2250 · π

![phthalazine, BH\&HLYP (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_32A.svg)**c** 32A · 2.0000\
−0.3552 · π

(d, e)

![phthalazine, BH\&HLYP (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_36A.svg)**e** 36A · 0.0000\
−0.1715 · π

![phthalazine, BH\&HLYP (8,8), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/bh_88_T1_34A.svg)**d** 34A · 2.0000\
−0.3163 · π

### M08-SO, (2,2)

S1, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22.py.txt)

(a, b)

![phthalazine, M08-SO (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1662 · π

![phthalazine, M08-SO (2,2), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_33A.svg)**a** 33A · 2.0000\
−0.3441 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22_S2.py.txt)

(a, b)

![phthalazine, M08-SO (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1691 · π

![phthalazine, M08-SO (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3416 · σ

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22_T1.py.txt)

(a, b)

![phthalazine, M08-SO (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1511 · π

![phthalazine, M08-SO (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_22_T1_34A.svg)**a** 34A · 2.0000\
−0.3161 · π

### M08-SO, (4,4)

**S1**, **S2**, T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_44.py.txt)

(a, d)

![phthalazine, M08-SO (4,4), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_35A.svg)**d** 35A · 0.0000\
−0.2125 · π

![phthalazine, M08-SO (4,4), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_30A.svg)**a** 30A · 2.0000\
−0.4014 · σ

(b, c)

![phthalazine, M08-SO (4,4), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_36A.svg)**c** 36A · 0.0000\
−0.1748 · π

![phthalazine, M08-SO (4,4), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_32A.svg)**b** 32A · 2.0000\
−0.3529 · σ

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_44_S2.py.txt)

(a, d)

![phthalazine, M08-SO (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_S2_35A.svg)**d** 35A · 0.0000\
−0.1734 · π

![phthalazine, M08-SO (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_S2_33A.svg)**a** 33A · 2.0000\
−0.3322

(b, c)

![phthalazine, M08-SO (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_S2_36A.svg)**c** 36A · 0.0000\
−0.1553 · π

![phthalazine, M08-SO (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_44_S2_34A.svg)**b** 34A · 2.0000\
−0.3199

### M08-SO, (6,6)

S1, S2, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_66.py.txt)

(a, f)

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_36A.svg)**f** 36A · 0.0000\
−0.1522 · π

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_33A.svg)**a** 33A · 2.0000\
−0.3310 · σ

(b, e)

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_37A.svg)**e** 37A · 0.0000\
−0.0965 · π

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_31A.svg)**b** 31A · 2.0000\
−0.3853 · π

(c, d)

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_35A.svg)**d** 35A · 0.0000\
−0.1622 · π

![phthalazine, M08-SO (6,6), S1 S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_34A.svg)**c** 34A · 2.0000\
−0.3214 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_66_T1.py.txt)

(a, f)

![phthalazine, M08-SO (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_37A.svg)**f** 37A · 0.0000\
−0.1014 · π

![phthalazine, M08-SO (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_30A.svg)**a** 30A · 2.0000\
−0.3883 · π

(b, e)

![phthalazine, M08-SO (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_36A.svg)**e** 36A · 0.0000\
−0.1369 · π

![phthalazine, M08-SO (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_32A.svg)**b** 32A · 2.0000\
−0.3524 · π

(c, d)

![phthalazine, M08-SO (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_35A.svg)**d** 35A · 0.0000\
−0.1547 · π

![phthalazine, M08-SO (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_66_T1_34A.svg)**c** 34A · 2.0000\
−0.3186 · π

### M08-SO, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88.py.txt)

(a, h)

![phthalazine, M08-SO (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_38A.svg)**h** 38A · 0.0000\
−0.1241 · π

![phthalazine, M08-SO (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_33A.svg)**a** 33A · 2.0000\
−0.3483 · σ

(b, g)

![phthalazine, M08-SO (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_37A.svg)**g** 37A · 0.0000\
−0.1474 · π

![phthalazine, M08-SO (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_31A.svg)**b** 31A · 2.0000\
−0.3980 · π

(c, f)

![phthalazine, M08-SO (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_35A.svg)**f** 35A · 0.0000\
−0.2240 · π

![phthalazine, M08-SO (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_32A.svg)**c** 32A · 2.0000\
−0.3655 · π

(d, e)

![phthalazine, M08-SO (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_36A.svg)**e** 36A · 0.0000\
−0.2009 · π

![phthalazine, M08-SO (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_34A.svg)**d** 34A · 2.0000\
−0.3320 · π

S2

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88_S2.py.txt)

(a, h)

![phthalazine, M08-SO (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_38A.svg)**h** 38A · 0.0000\
−0.1077 · π

![phthalazine, M08-SO (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_33A.svg)**a** 33A · 2.0000\
−0.3475 · σ

(b, g)

![phthalazine, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_37A.svg)**g** 37A · 0.0000\
−0.1473 · π

![phthalazine, M08-SO (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_31A.svg)**b** 31A · 2.0000\
−0.3991 · π

(c, f)

![phthalazine, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_36A.svg)**f** 36A · 0.0000\
−0.2006 · π

![phthalazine, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_32A.svg)**c** 32A · 2.0000\
−0.3649 · π

(d, e)

![phthalazine, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_35A.svg)**e** 35A · 0.0000\
−0.2382 · π

![phthalazine, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_S2_34A.svg)**d** 34A · 2.0000\
−0.3314 · π

**T1**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88_T1.py.txt)

(a, h)

![phthalazine, M08-SO (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1239 · π

![phthalazine, M08-SO (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_28A.svg)**a** 28A · 2.0000\
−0.4628 · π

(b, g)

![phthalazine, M08-SO (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_37A.svg)**g** 37A · 0.0000\
−0.1574 · π

![phthalazine, M08-SO (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_30A.svg)**b** 30A · 2.0000\
−0.3906 · π

(c, f)

![phthalazine, M08-SO (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_35A.svg)**f** 35A · 0.0000\
−0.2346 · π

![phthalazine, M08-SO (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_32A.svg)**c** 32A · 2.0000\
−0.3654 · π

(d, e)

![phthalazine, M08-SO (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_36A.svg)**e** 36A · 0.0000\
−0.1820 · π

![phthalazine, M08-SO (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/m08_88_T1_33A.svg)**d** 33A · 2.0000\
−0.3326 · π

### ωB97X, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22.py.txt)

(a, b)

![phthalazine, ωB97X (2,2), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_35A.svg)**b** 35A · 0.0000\
−0.1963 · π

![phthalazine, ωB97X (2,2), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_33A.svg)**a** 33A · 2.0000\
−0.3767 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22_S2.py.txt)

(a, b)

![phthalazine, ωB97X (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1992 · π

![phthalazine, ωB97X (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3742 · σ

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22_T1.py.txt)

(a, b)

![phthalazine, ωB97X (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_T1_35A.svg)**b** 35A · 0.0000\
−0.1762 · π

![phthalazine, ωB97X (2,2), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_22_T1_34A.svg)**a** 34A · 2.0000\
−0.3486 · π

### ωB97X, (4,4)

S1, **S2**, T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_44.py.txt)

(a, d)

![phthalazine, ωB97X (4,4), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_35A.svg)**d** 35A · 0.0000\
−0.2474 · π

![phthalazine, ωB97X (4,4), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_30A.svg)**a** 30A · 2.0000\
−0.4366 · σ

(b, c)

![phthalazine, ωB97X (4,4), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_36A.svg)**c** 36A · 0.0000\
−0.2053 · π

![phthalazine, ωB97X (4,4), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_32A.svg)**b** 32A · 2.0000\
−0.3873 · σ

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_44_T1.py.txt)

(a, d)

![phthalazine, ωB97X (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_T1_35A.svg)**d** 35A · 0.0000\
−0.2098 · π

![phthalazine, ωB97X (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_T1_33A.svg)**a** 33A · 2.0000\
−0.3634 · σ

(b, c)

![phthalazine, ωB97X (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_T1_36A.svg)**c** 36A · 0.0000\
−0.1787 · π

![phthalazine, ωB97X (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_44_T1_34A.svg)**b** 34A · 2.0000\
−0.3502 · π

### ωB97X, (6,6)

S1, S2, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_66.py.txt)

(a, f)

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_36A.svg)**f** 36A · 0.0000\
−0.1888 · π

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_33A.svg)**a** 33A · 2.0000\
−0.3641 · σ

(b, e)

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_37A.svg)**e** 37A · 0.0000\
−0.1130 · π

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_30A.svg)**b** 30A · 2.0000\
−0.4274 · π

(c, d)

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_35A.svg)**d** 35A · 0.0000\
−0.1892 · π

![phthalazine, ωB97X (6,6), S1 S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_32A.svg)**c** 32A · 2.0000\
−0.3865 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_66_T1.py.txt)

(a, f)

![phthalazine, ωB97X (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_37A.svg)**f** 37A · 0.0000\
−0.1212 · π

![phthalazine, ωB97X (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_30A.svg)**a** 30A · 2.0000\
−0.4237 · π

(b, e)

![phthalazine, ωB97X (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_36A.svg)**e** 36A · 0.0000\
−0.1602 · π

![phthalazine, ωB97X (6,6), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_32A.svg)**b** 32A · 2.0000\
−0.3853 · π

(c, d)

![phthalazine, ωB97X (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_35A.svg)**d** 35A · 0.0000\
−0.1791 · π

![phthalazine, ωB97X (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_66_T1_34A.svg)**c** 34A · 2.0000\
−0.3495 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88.py.txt)

(a, h)

![phthalazine, ωB97X (8,8), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_38A.svg)**h** 38A · 0.0000\
−0.1505 · π

![phthalazine, ωB97X (8,8), S1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_33A.svg)**a** 33A · 2.0000\
−0.3808 · σ

(b, g)

![phthalazine, ωB97X (8,8), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_37A.svg)**g** 37A · 0.0000\
−0.1762 · π

![phthalazine, ωB97X (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_31A.svg)**b** 31A · 2.0000\
−0.4351 · π

(c, f)

![phthalazine, ωB97X (8,8), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_35A.svg)**f** 35A · 0.0000\
−0.2563 · π

![phthalazine, ωB97X (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_32A.svg)**c** 32A · 2.0000\
−0.3991 · π

(d, e)

![phthalazine, ωB97X (8,8), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_36A.svg)**e** 36A · 0.0000\
−0.2328 · π

![phthalazine, ωB97X (8,8), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_34A.svg)**d** 34A · 2.0000\
−0.3643 · π

S2

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88_S2.py.txt)

(a, h)

![phthalazine, ωB97X (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_38A.svg)**h** 38A · 0.0000\
−0.1335 · π

![phthalazine, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_33A.svg)**a** 33A · 2.0000\
−0.3891 · σ

(b, g)

![phthalazine, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_37A.svg)**g** 37A · 0.0000\
−0.1774 · π

![phthalazine, ωB97X (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_31A.svg)**b** 31A · 2.0000\
−0.4331 · π

(c, f)

![phthalazine, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_36A.svg)**f** 36A · 0.0000\
−0.2224 · π

![phthalazine, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_32A.svg)**c** 32A · 2.0000\
−0.3924 · π

(d, e)

![phthalazine, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_35A.svg)**e** 35A · 0.0000\
−0.2695 · π

![phthalazine, ωB97X (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_S2_34A.svg)**d** 34A · 2.0000\
−0.3599 · π

**T1**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88_T1.py.txt)

(a, h)

![phthalazine, ωB97X (8,8), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1526 · π

![phthalazine, ωB97X (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_28A.svg)**a** 28A · 2.0000\
−0.4996 · π

(b, g)

![phthalazine, ωB97X (8,8), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_37A.svg)**g** 37A · 0.0000\
−0.1862 · π

![phthalazine, ωB97X (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_30A.svg)**b** 30A · 2.0000\
−0.4255 · π

(c, f)

![phthalazine, ωB97X (8,8), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_35A.svg)**f** 35A · 0.0000\
−0.2669 · π

![phthalazine, ωB97X (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_32A.svg)**c** 32A · 2.0000\
−0.4002 · π

(d, e)

![phthalazine, ωB97X (8,8), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_36A.svg)**e** 36A · 0.0000\
−0.2101 · π

![phthalazine, ωB97X (8,8), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_phthalazine/wb_88_T1_33A.svg)**d** 33A · 2.0000\
−0.3658 · π

[← furofuran](https://reksstudio.github.io/main/results/quest/quest7-furofuran/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-phthalazine) · [pyrrolopyrrole →](https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/index.md)

## Linked files

[inputs/quest/quest6_phthalazine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22.py.txt)

[inputs/quest/quest6_phthalazine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22_S2.py.txt)

[inputs/quest/quest6_phthalazine_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_22_T1.py.txt)

[inputs/quest/quest6_phthalazine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44.py.txt)

[inputs/quest/quest6_phthalazine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44_S2.py.txt)

[inputs/quest/quest6_phthalazine_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_44_T1.py.txt)

[inputs/quest/quest6_phthalazine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_66.py.txt)

[inputs/quest/quest6_phthalazine_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_66_T1.py.txt)

[inputs/quest/quest6_phthalazine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88.py.txt)

[inputs/quest/quest6_phthalazine_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88_S2.py.txt)

[inputs/quest/quest6_phthalazine_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_bh_88_T1.py.txt)

[inputs/quest/quest6_phthalazine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22.py.txt)

[inputs/quest/quest6_phthalazine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22_S2.py.txt)

[inputs/quest/quest6_phthalazine_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_22_T1.py.txt)

[inputs/quest/quest6_phthalazine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_44.py.txt)

[inputs/quest/quest6_phthalazine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_44_S2.py.txt)

[inputs/quest/quest6_phthalazine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_66.py.txt)

[inputs/quest/quest6_phthalazine_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_66_T1.py.txt)

[inputs/quest/quest6_phthalazine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88.py.txt)

[inputs/quest/quest6_phthalazine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88_S2.py.txt)

[inputs/quest/quest6_phthalazine_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_m08_88_T1.py.txt)

[inputs/quest/quest6_phthalazine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22.py.txt)

[inputs/quest/quest6_phthalazine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22_S2.py.txt)

[inputs/quest/quest6_phthalazine_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_22_T1.py.txt)

[inputs/quest/quest6_phthalazine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_44.py.txt)

[inputs/quest/quest6_phthalazine_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_44_T1.py.txt)

[inputs/quest/quest6_phthalazine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_66.py.txt)

[inputs/quest/quest6_phthalazine_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_66_T1.py.txt)

[inputs/quest/quest6_phthalazine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88.py.txt)

[inputs/quest/quest6_phthalazine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88_S2.py.txt)

[inputs/quest/quest6_phthalazine_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest6_phthalazine_wb_88_T1.py.txt)
