# furofuran — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-furofuran/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# furofuran

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![furofuran: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_furofuran.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>u</sub> 5.434 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.189 | −0.245 | A<sub>u</sub> | π→R |
| | [**(4,4)**](#bh-44) | **5.426** | **−0.008** | A<sub>u</sub> | π→R |
| | [(6,6)](#bh-66-s1) | 5.447 | +0.013 | A<sub>u</sub> | π→R |
| | [(8,8)](#bh-88-s1) | 5.444 | +0.010 | A<sub>u</sub> | π→R |
| M08-SO | [(2,2)](#m08-22) | 5.322 | −0.112 | A<sub>u</sub> | π→R |
| | [**(4,4)**](#m08-44) | **5.466** | **+0.032** | A<sub>u</sub> | π→R |
| | [(6,6)](#m08-66-s1) | 5.396 | −0.038 | A<sub>u</sub> | π→R |
| | [(8,8)](#m08-88-s1) | 5.491 | +0.057 | A<sub>u</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **5.524** | **+0.090** | A<sub>u</sub> | π→R |
| | [(4,4)](#wb-44) | 5.704 | +0.269 | A<sub>u</sub> | π→R |
| | [(6,6)](#wb-66) | 5.542 | +0.108 | A<sub>u</sub> | π→R |
| | [(8,8)](#wb-88-s1) | 5.665 | +0.231 | A<sub>u</sub> | π→R |

### S2 {#s2}

TBE: B<sub>u</sub> 5.489 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.319 | −0.170 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 5.421 | −0.068 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.550** | **+0.061** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.558 | +0.069 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.152 | −0.337 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 5.265 | −0.224 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.317 | −0.172 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **5.548** | **+0.059** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-s2) | **5.505** | **+0.016** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.559 | +0.070 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 5.709 | +0.220 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.699 | +0.210 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>u</sub> 3.578 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.647 | +0.069 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 3.720 | +0.142 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 3.524 | −0.054 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.526** | **−0.052** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.843 | +0.265 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 3.935 | +0.357 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.687 | +0.109 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.578** | **+0.000** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.895 | +0.317 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 4.012 | +0.434 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.782 | +0.204 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.571** | **−0.007** | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>g</sub> 4.869 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 5.350 | +0.481 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 5.447 | +0.578 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t2) | **4.741** | **−0.128** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.736 | −0.133 | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.487 | +0.618 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 5.588 | +0.719 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.838** | **−0.031** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.819 | −0.050 | A<sub>g</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 5.673 | +0.804 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.787 | +0.918 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 5.030 | +0.161 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t2) | **4.905** | **+0.037** | A<sub>g</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22.py.txt)

(a, b)

![furofuran, BH\&HLYP (2,2), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_29A.svg)**b** 29A · 0.0000\
−0.0728 · σ<sup>f</sup>

![furofuran, BH\&HLYP (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_28A.svg)**a** 28A · 2.0000\
−0.2942 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22_S2.py.txt)

(a, b)

![furofuran, BH\&HLYP (2,2), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_S2_29A.svg)**b** 29A · 0.0001\
−0.0881 · π

![furofuran, BH\&HLYP (2,2), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_S2_28A.svg)**a** 28A · 1.9999\
−0.2599 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22_T2.py.txt)

(a, b)

![furofuran, BH\&HLYP (2,2), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_T2_29A.svg)**b** 29A · 0.0000\
−0.0382 · π

![furofuran, BH\&HLYP (2,2), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_22_T2_28A.svg)**a** 28A · 2.0000\
−0.2655 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44.py.txt)

(a, d)

![furofuran, BH\&HLYP (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_29A.svg)**d** 29A · 0.0000\
−0.1309 · π

![furofuran, BH\&HLYP (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_27A.svg)**a** 27A · 2.0000\
−0.3659 · π

(b, c)

![furofuran, BH\&HLYP (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_30A.svg)**c** 30A · 0.0000\
−0.0744 · σ<sup>f</sup>

![furofuran, BH\&HLYP (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_28A.svg)**b** 28A · 2.0000\
−0.2851 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44_S2.py.txt)

(a, d)

![furofuran, BH\&HLYP (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_S2_30A.svg)**d** 30A · 0.0000\
−0.0610 · π

![furofuran, BH\&HLYP (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_S2_27A.svg)**a** 27A · 2.0000\
−0.3383 · π

(b, c)

![furofuran, BH\&HLYP (4,4), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_S2_29A.svg)**c** 29A · 0.0001\
−0.1154 · π

![furofuran, BH\&HLYP (4,4), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_S2_28A.svg)**b** 28A · 1.9999\
−0.2689 · π

T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44_T1.py.txt)

(a, d)

![furofuran, BH\&HLYP (4,4), T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_T1_30A.svg)**d** 30A · 0.0000\
−0.0474 · π

![furofuran, BH\&HLYP (4,4), T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_T1_27A.svg)**a** 27A · 2.0000\
−0.3390 · π

(b, c)

![furofuran, BH\&HLYP (4,4), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_T1_29A.svg)**c** 29A · 0.0001\
−0.0952 · π

![furofuran, BH\&HLYP (4,4), T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_44_T1_28A.svg)**b** 28A · 1.9999\
−0.2665 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66_S1.py.txt)

(a, f)

![furofuran, BH\&HLYP (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_29A.svg)**f** 29A · 0.0000\
−0.0766 · σ<sup>f</sup>

![furofuran, BH\&HLYP (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_28A.svg)**a** 28A · 2.0000\
−0.2862 · π

(b, e)

![furofuran, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_30A.svg)**e** 30A · 0.0000\
−0.0516 · π

![furofuran, BH\&HLYP (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_26A.svg)**b** 26A · 2.0000\
−0.3831 · π

(c, d)

![furofuran, BH\&HLYP (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_31A.svg)**d** 31A · 0.0000\
−0.0492 · π

![furofuran, BH\&HLYP (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_S1_27A.svg)**c** 27A · 2.0000\
−0.3612 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configurations T_PPS18 (c→f), T_PPS16 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66.py.txt)

(a, f)

![furofuran, BH\&HLYP (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_30A.svg)**f** 30A · 0.0000\
−0.0619 · π

![furofuran, BH\&HLYP (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_26A.svg)**a** 26A · 2.0000\
−0.3696 · π

(b, e)

![furofuran, BH\&HLYP (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_31A.svg)**e** 31A · 0.0000\
−0.0196 · π

![furofuran, BH\&HLYP (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_27A.svg)**b** 27A · 2.0000\
−0.3427 · π

(c, d)

![furofuran, BH\&HLYP (6,6), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_29A.svg)**d** 29A · 0.0001\
−0.1003 · π

![furofuran, BH\&HLYP (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_28A.svg)**c** 28A · 1.9999\
−0.2702 · π

T1, **T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66_T2.py.txt)

(a, f)

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_30A.svg)**f** 30A · 0.0000\
−0.0644 · π

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_26A.svg)**a** 26A · 2.0000\
−0.3695 · π

(b, e)

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_31A.svg)**e** 31A · 0.0000\
−0.0203 · π

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_27A.svg)**b** 27A · 2.0000\
−0.3446 · π

(c, d)

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_29A.svg)**d** 29A · 0.0001\
−0.0981 · π

![furofuran, BH\&HLYP (6,6), T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_66_T2_28A.svg)**c** 28A · 1.9999\
−0.2707 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88_S1.py.txt)

(a, h)

![furofuran, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_32A.svg)**h** 32A · 0.0000\
−0.0749 · σ<sup>f</sup>

![furofuran, BH\&HLYP (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_25A.svg)**a** 25A · 2.0000\
−0.4651 · σ

(b, g)

![furofuran, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_29A.svg)**g** 29A · 0.0000\
−0.2296 · π

![furofuran, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_26A.svg)**b** 26A · 2.0000\
−0.3922 · π

(c, f)

![furofuran, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_30A.svg)**f** 30A · 0.0000\
−0.1943 · π

![furofuran, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_27A.svg)**c** 27A · 2.0000\
−0.3738 · π

(d, e)

![furofuran, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_31A.svg)**e** 31A · 0.0006\
−0.1905 · π

![furofuran, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S1_28A.svg)**d** 28A · 1.9994\
−0.3112 · π

S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88_S2.py.txt)

(a, h)

![furofuran, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_31A.svg)**h** 31A · 0.0000\
−0.0773 · σ<sup>f</sup>

![furofuran, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_25A.svg)**a** 25A · 2.0000\
−0.4567 · σ

(b, g)

![furofuran, BH\&HLYP (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_30A.svg)**g** 30A · 0.0000\
−0.0821 · π

![furofuran, BH\&HLYP (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_26A.svg)**b** 26A · 2.0000\
−0.3788 · π

(c, f)

![furofuran, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_32A.svg)**f** 32A · 0.0000\
−0.0331 · π

![furofuran, BH\&HLYP (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_27A.svg)**c** 27A · 2.0000\
−0.3579 · π

(d, e)

![furofuran, BH\&HLYP (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_29A.svg)**e** 29A · 0.0002\
−0.1075 · π

![furofuran, BH\&HLYP (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_S2_28A.svg)**d** 28A · 1.9998\
−0.2800 · π

**T1**, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88.py.txt)

(a, h)

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_31A.svg)**h** 31A · 0.0000\
−0.0789 · σ<sup>f</sup>

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_25A.svg)**a** 25A · 2.0000\
−0.4515 · σ

(b, g)

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_30A.svg)**g** 30A · 0.0000\
−0.0824 · π

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_26A.svg)**b** 26A · 2.0000\
−0.3747 · π

(c, f)

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_32A.svg)**f** 32A · 0.0000\
−0.0332 · π

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_27A.svg)**c** 27A · 2.0000\
−0.3537 · π

(d, e)

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_29A.svg)**e** 29A · 0.0002\
−0.1084 · π

![furofuran, BH\&HLYP (8,8), T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/bh_88_28A.svg)**d** 28A · 1.9998\
−0.2768 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22.py.txt)

(a, b)

![furofuran, M08-SO (2,2), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_29A.svg)**b** 29A · 0.0000\
−0.0817 · σ<sup>f</sup>

![furofuran, M08-SO (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_28A.svg)**a** 28A · 2.0000\
−0.3081 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22_S2.py.txt)

(a, b)

![furofuran, M08-SO (2,2), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_S2_29A.svg)**b** 29A · 0.0000\
−0.1049 · π

![furofuran, M08-SO (2,2), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_S2_28A.svg)**a** 28A · 2.0000\
−0.2756 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22_T2.py.txt)

(a, b)

![furofuran, M08-SO (2,2), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_T2_29A.svg)**b** 29A · 0.0000\
−0.0566 · π

![furofuran, M08-SO (2,2), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_22_T2_28A.svg)**a** 28A · 2.0000\
−0.2808 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44.py.txt)

(a, d)

![furofuran, M08-SO (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_30A.svg)**d** 30A · 0.0000\
−0.0848 · σ<sup>f</sup>

![furofuran, M08-SO (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_27A.svg)**a** 27A · 2.0000\
−0.3727 · π

(b, c)

![furofuran, M08-SO (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_29A.svg)**c** 29A · 0.0000\
−0.1425 · π

![furofuran, M08-SO (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_28A.svg)**b** 28A · 2.0000\
−0.3032 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44_S2.py.txt)

(a, d)

![furofuran, M08-SO (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_S2_30A.svg)**d** 30A · 0.0000\
−0.0766 · π

![furofuran, M08-SO (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_S2_27A.svg)**a** 27A · 2.0000\
−0.3492 · π

(b, c)

![furofuran, M08-SO (4,4), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_S2_29A.svg)**c** 29A · 0.0000\
−0.1310 · π

![furofuran, M08-SO (4,4), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_S2_28A.svg)**b** 28A · 2.0000\
−0.2846 · π

T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44_T1.py.txt)

(a, d)

![furofuran, M08-SO (4,4), T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_T1_30A.svg)**d** 30A · 0.0000\
−0.0659 · π

![furofuran, M08-SO (4,4), T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_T1_27A.svg)**a** 27A · 2.0000\
−0.3516 · π

(b, c)

![furofuran, M08-SO (4,4), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_T1_29A.svg)**c** 29A · 0.0000\
−0.1116 · π

![furofuran, M08-SO (4,4), T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_44_T1_28A.svg)**b** 28A · 2.0000\
−0.2815 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_66_S1.py.txt)

(a, f)

![furofuran, M08-SO (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_31A.svg)**f** 31A · 0.0000\
−0.0844 · σ<sup>f</sup>

![furofuran, M08-SO (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_28A.svg)**a** 28A · 2.0000\
−0.3196 · π

(b, e)

![furofuran, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_30A.svg)**e** 30A · 0.0000\
−0.2069 · π

![furofuran, M08-SO (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_26A.svg)**b** 26A · 2.0000\
−0.4185 · π

(c, d)

![furofuran, M08-SO (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_29A.svg)**d** 29A · 0.0000\
−0.2660 · π

![furofuran, M08-SO (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_S1_27A.svg)**c** 27A · 2.0000\
−0.3907 · π

S2, T1, **T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_66.py.txt)

(a, f)

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_30A.svg)**f** 30A · 0.0000\
−0.0821 · π

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_26A.svg)**a** 26A · 2.0000\
−0.3808 · π

(b, e)

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_31A.svg)**e** 31A · 0.0000\
−0.0385 · π

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_27A.svg)**b** 27A · 2.0000\
−0.3548 · π

(c, d)

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_29A.svg)**d** 29A · 0.0000\
−0.1132 · π

![furofuran, M08-SO (6,6), S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_66_28A.svg)**c** 28A · 2.0000\
−0.2844 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88_S1.py.txt)

(a, h)

![furofuran, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_32A.svg)**h** 32A · 0.0000\
−0.0842 · σ<sup>f</sup>

![furofuran, M08-SO (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_25A.svg)**a** 25A · 2.0000\
−0.4819 · σ

(b, g)

![furofuran, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_30A.svg)**g** 30A · 0.0000\
−0.2313 · π

![furofuran, M08-SO (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_26A.svg)**b** 26A · 2.0000\
−0.4220 · π

(c, f)

![furofuran, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_31A.svg)**f** 31A · 0.0000\
−0.1944 · π

![furofuran, M08-SO (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_27A.svg)**c** 27A · 2.0000\
−0.3996 · π

(d, e)

![furofuran, M08-SO (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_29A.svg)**e** 29A · 0.0001\
−0.2870 · π

![furofuran, M08-SO (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_S1_28A.svg)**d** 28A · 1.9999\
−0.3253 · π

**S2**, **T1**

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88.py.txt)

(a, h)

![furofuran, M08-SO (8,8), S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_32A.svg)**h** 32A · 0.0000\
−0.0833 · σ<sup>f</sup>

![furofuran, M08-SO (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_25A.svg)**a** 25A · 2.0000\
−0.4914 · σ

(b, g)

![furofuran, M08-SO (8,8), S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_30A.svg)**g** 30A · 0.0000\
−0.2309 · π

![furofuran, M08-SO (8,8), S2 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_26A.svg)**b** 26A · 2.0000\
−0.4271 · π

(c, f)

![furofuran, M08-SO (8,8), S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_31A.svg)**f** 31A · 0.0000\
−0.1952 · π

![furofuran, M08-SO (8,8), S2 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_27A.svg)**c** 27A · 2.0000\
−0.4054 · π

(d, e)

![furofuran, M08-SO (8,8), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_29A.svg)**e** 29A · 0.0001\
−0.2861 · π

![furofuran, M08-SO (8,8), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_28A.svg)**d** 28A · 1.9999\
−0.3326 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88_T2.py.txt)

(a, h)

![furofuran, M08-SO (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_31A.svg)**h** 31A · 0.0000\
−0.0899 · σ<sup>f</sup>

![furofuran, M08-SO (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_25A.svg)**a** 25A · 2.0000\
−0.4538 · σ

(b, g)

![furofuran, M08-SO (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_30A.svg)**g** 30A · 0.0000\
−0.1010 · π

![furofuran, M08-SO (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_26A.svg)**b** 26A · 2.0000\
−0.3877 · π

(c, f)

![furofuran, M08-SO (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_32A.svg)**f** 32A · 0.0000\
−0.0530 · π

![furofuran, M08-SO (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_27A.svg)**c** 27A · 2.0000\
−0.3654 · π

(d, e)

![furofuran, M08-SO (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_29A.svg)**e** 29A · 0.0000\
−0.1240 · π

![furofuran, M08-SO (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/m08_88_T2_28A.svg)**d** 28A · 2.0000\
−0.2912 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22.py.txt)

(a, b)

![furofuran, ωB97X (2,2), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_29A.svg)**b** 29A · 0.0000\
−0.0887 · σ<sup>f</sup>

![furofuran, ωB97X (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_28A.svg)**a** 28A · 2.0000\
−0.3555 · π

**S2**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22_S2.py.txt)

(a, b)

![furofuran, ωB97X (2,2), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_S2_29A.svg)**b** 29A · 0.0001\
−0.1279 · π

![furofuran, ωB97X (2,2), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_S2_28A.svg)**a** 28A · 1.9999\
−0.3099 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22_T2.py.txt)

(a, b)

![furofuran, ωB97X (2,2), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_T2_29A.svg)**b** 29A · 0.0000\
−0.0748 · π

![furofuran, ωB97X (2,2), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_22_T2_28A.svg)**a** 28A · 2.0000\
−0.3137 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_44.py.txt)

(a, d)

![furofuran, ωB97X (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_29A.svg)**d** 29A · 0.0000\
−0.1495 · π

![furofuran, ωB97X (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_27A.svg)**a** 27A · 2.0000\
−0.4201 · π

(b, c)

![furofuran, ωB97X (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_30A.svg)**c** 30A · 0.0000\
−0.0901 · σ<sup>f</sup>

![furofuran, ωB97X (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_28A.svg)**b** 28A · 2.0000\
−0.3501 · π

S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_44_S2.py.txt)

(a, d)

![furofuran, ωB97X (4,4), S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_S2_30A.svg)**d** 30A · 0.0000\
−0.0872 · π

![furofuran, ωB97X (4,4), S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_S2_27A.svg)**a** 27A · 2.0000\
−0.3806 · π

(b, c)

![furofuran, ωB97X (4,4), S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_S2_29A.svg)**c** 29A · 0.0001\
−0.1363 · π

![furofuran, ωB97X (4,4), S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_44_S2_28A.svg)**b** 28A · 1.9999\
−0.3135 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_66.py.txt)

(a, f)

![furofuran, ωB97X (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_31A.svg)**f** 31A · 0.0000\
−0.0909 · σ<sup>f</sup>

![furofuran, ωB97X (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_28A.svg)**a** 28A · 2.0000\
−0.3645 · π

(b, e)

![furofuran, ωB97X (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_30A.svg)**e** 30A · 0.0000\
−0.2385 · π

![furofuran, ωB97X (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_26A.svg)**b** 26A · 2.0000\
−0.4614 · π

(c, d)

![furofuran, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_29A.svg)**d** 29A · 0.0000\
−0.2992 · π

![furofuran, ωB97X (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_27A.svg)**c** 27A · 2.0000\
−0.4288 · π

S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_66_S2.py.txt)

(a, f)

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_30A.svg)**f** 30A · 0.0000\
−0.0991 · π

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_26A.svg)**a** 26A · 2.0000\
−0.4110 · π

(b, e)

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_31A.svg)**e** 31A · 0.0000\
−0.0503 · π

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_27A.svg)**b** 27A · 2.0000\
−0.3810 · π

(c, d)

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_29A.svg)**d** 29A · 0.0001\
−0.1357 · π

![furofuran, ωB97X (6,6), S2 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_66_S2_28A.svg)**c** 28A · 1.9999\
−0.3128 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_S1.py.txt)

(a, h)

![furofuran, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_32A.svg)**h** 32A · 0.0000\
−0.0904 · σ<sup>f</sup>

![furofuran, ωB97X (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_25A.svg)**a** 25A · 2.0000\
−0.5235 · σ

(b, g)

![furofuran, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_30A.svg)**g** 30A · 0.0000\
−0.2634 · π

![furofuran, ωB97X (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_26A.svg)**b** 26A · 2.0000\
−0.4634 · π

(c, f)

![furofuran, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_31A.svg)**f** 31A · 0.0000\
−0.2270 · π

![furofuran, ωB97X (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_27A.svg)**c** 27A · 2.0000\
−0.4368 · π

(d, e)

![furofuran, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_29A.svg)**e** 29A · 0.0002\
−0.3174 · π

![furofuran, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S1_28A.svg)**d** 28A · 1.9998\
−0.3690 · π

S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_S2.py.txt)

(a, h)

![furofuran, ωB97X (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_31A.svg)**h** 31A · 0.0000\
−0.0969 · σ<sup>f</sup>

![furofuran, ωB97X (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_25A.svg)**a** 25A · 2.0000\
−0.4811 · σ

(b, g)

![furofuran, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_30A.svg)**g** 30A · 0.0000\
−0.1211 · π

![furofuran, ωB97X (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_26A.svg)**b** 26A · 2.0000\
−0.4216 · π

(c, f)

![furofuran, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_32A.svg)**f** 32A · 0.0000\
−0.0741 · π

![furofuran, ωB97X (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_27A.svg)**c** 27A · 2.0000\
−0.3947 · π

(d, e)

![furofuran, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_29A.svg)**e** 29A · 0.0001\
−0.1490 · π

![furofuran, ωB97X (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_S2_28A.svg)**d** 28A · 1.9999\
−0.3237 · π

**T1**

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88.py.txt)

(a, h)

![furofuran, ωB97X (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_32A.svg)**h** 32A · 0.0000\
−0.0932 · σ<sup>f</sup>

![furofuran, ωB97X (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_25A.svg)**a** 25A · 2.0000\
−0.4990 · σ

(b, g)

![furofuran, ωB97X (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_29A.svg)**g** 29A · 0.0000\
−0.2687 · π

![furofuran, ωB97X (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_26A.svg)**b** 26A · 2.0000\
−0.4406 · π

(c, f)

![furofuran, ωB97X (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_30A.svg)**f** 30A · 0.0000\
−0.2324 · π

![furofuran, ωB97X (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_27A.svg)**c** 27A · 2.0000\
−0.4155 · π

(d, e)

![furofuran, ωB97X (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_31A.svg)**e** 31A · 0.0003\
−0.2292 · π

![furofuran, ωB97X (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_28A.svg)**d** 28A · 1.9997\
−0.3582 · π

**T2**

SA: PPS1, OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_T2.py.txt)

(a, h)

![furofuran, ωB97X (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_32A.svg)**h** 32A · 0.0000\
−0.0999 · σ<sup>f</sup>

![furofuran, ωB97X (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_25A.svg)**a** 25A · 2.0000\
−0.4827 · σ

(b, g)

![furofuran, ωB97X (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_31A.svg)**g** 31A · 0.0000\
−0.1492 · π

![furofuran, ωB97X (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_26A.svg)**b** 26A · 2.0000\
−0.4276 · π

(c, f)

![furofuran, ωB97X (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_30A.svg)**f** 30A · 0.0000\
−0.2235 · π

![furofuran, ωB97X (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_27A.svg)**c** 27A · 2.0000\
−0.4001 · π

(d, e)

![furofuran, ωB97X (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_29A.svg)**e** 29A · 0.0001\
−0.3167 · π

![furofuran, ωB97X (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_furofuran/wb_88_T2_28A.svg)**d** 28A · 1.9999\
−0.3388 · π

[← diketopyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-furofuran) · [phthalazine (QUEST7) →](https://reksstudio.github.io/main/results/quest/quest7-phthalazine/index.md)

## Linked files

[inputs/quest/quest7_furofuran_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22.py.txt)

[inputs/quest/quest7_furofuran_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22_S2.py.txt)

[inputs/quest/quest7_furofuran_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_22_T2.py.txt)

[inputs/quest/quest7_furofuran_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44.py.txt)

[inputs/quest/quest7_furofuran_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44_S2.py.txt)

[inputs/quest/quest7_furofuran_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_44_T1.py.txt)

[inputs/quest/quest7_furofuran_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66_S1.py.txt)

[inputs/quest/quest7_furofuran_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66.py.txt)

[inputs/quest/quest7_furofuran_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_66_T2.py.txt)

[inputs/quest/quest7_furofuran_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88_S1.py.txt)

[inputs/quest/quest7_furofuran_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88_S2.py.txt)

[inputs/quest/quest7_furofuran_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_bh_88.py.txt)

[inputs/quest/quest7_furofuran_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22.py.txt)

[inputs/quest/quest7_furofuran_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22_S2.py.txt)

[inputs/quest/quest7_furofuran_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_22_T2.py.txt)

[inputs/quest/quest7_furofuran_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44.py.txt)

[inputs/quest/quest7_furofuran_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44_S2.py.txt)

[inputs/quest/quest7_furofuran_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_44_T1.py.txt)

[inputs/quest/quest7_furofuran_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_66_S1.py.txt)

[inputs/quest/quest7_furofuran_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_66.py.txt)

[inputs/quest/quest7_furofuran_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88_S1.py.txt)

[inputs/quest/quest7_furofuran_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88.py.txt)

[inputs/quest/quest7_furofuran_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_m08_88_T2.py.txt)

[inputs/quest/quest7_furofuran_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22.py.txt)

[inputs/quest/quest7_furofuran_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22_S2.py.txt)

[inputs/quest/quest7_furofuran_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_22_T2.py.txt)

[inputs/quest/quest7_furofuran_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_44.py.txt)

[inputs/quest/quest7_furofuran_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_44_S2.py.txt)

[inputs/quest/quest7_furofuran_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_66.py.txt)

[inputs/quest/quest7_furofuran_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_66_S2.py.txt)

[inputs/quest/quest7_furofuran_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_S1.py.txt)

[inputs/quest/quest7_furofuran_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_S2.py.txt)

[inputs/quest/quest7_furofuran_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88.py.txt)

[inputs/quest/quest7_furofuran_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest7_furofuran_wb_88_T2.py.txt)
