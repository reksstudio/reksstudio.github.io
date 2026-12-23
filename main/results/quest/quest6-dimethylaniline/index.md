# dimethylaniline — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# dimethylaniline

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![dimethylaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dimethylaniline.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 20° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: B<sub>2</sub> 4.39 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.936 | +0.546 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.23 |
| | [(4,4)](#bh-44) | 5.061 | +0.671 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.21 |
| | [**(6,6)**](#bh-66) | **4.596** | **+0.206** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.19 |
| | [(8,8)](#bh-88) | 4.686 | +0.296 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.18 |
| M08-SO | [(2,2)](#m08-22) | 4.786 | +0.396 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.24 |
| | [(4,4)](#m08-44) | 4.900 | +0.510 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.20 |
| | [**(6,6)**](#m08-66) | **4.514** | **+0.124** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.20 |
| | [(8,8)](#m08-88) | 4.526 | +0.136 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.16 |
| ωB97X | [(2,2)](#wb-22) | 4.973 | +0.583 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.24 |
| | [(4,4)](#wb-44) | 5.116 | +0.726 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.21 |
| | [**(6,6)**](#wb-66) | **4.608** | **+0.218** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.18 |
| | [(8,8)](#wb-88) | 4.684 | +0.294 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.16 |

### S2 {#s2}

TBE: A<sub>1</sub> 5.40 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.719 | +0.319 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.13 |
| | [(4,4)](#bh-44) | 5.542 | +0.142 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [**(6,6)**](#bh-66-s2) | **5.382** | **−0.018** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.15 |
| | [(8,8)](#bh-88-s2) | 5.456 | +0.056 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.15 |
| M08-SO | [(2,2)](#m08-22-s2) | 5.498 | +0.098 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| | [(4,4)](#m08-44-s2) | 5.348 | −0.052 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [**(6,6)**](#m08-66) | **5.395** | **−0.005** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [(8,8)](#m08-88-s2) | 5.264 | −0.136 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| ωB97X | [(2,2)](#wb-22-s2) | 5.801 | +0.401 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [(4,4)](#wb-44) | 5.583 | +0.183 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| | [**(6,6)**](#wb-66-s2) | **5.459** | **+0.059** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.13 |
| | [(8,8)](#wb-88-s2) | 5.512 | +0.112 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_22.py.txt)

(a, b)

![dimethylaniline, BH\&HLYP (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_22_34A.svg)**b** 34A · 0.0000\
−0.0609 · π

![dimethylaniline, BH\&HLYP (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_22_33A.svg)**a** 33A · 2.0000\
−0.2411 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_22_S2.py.txt)

(a, b)

![dimethylaniline, BH\&HLYP (2,2), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_22_S2_34A.svg)**b** 34A · 0.0000\
−0.0476 · π

![dimethylaniline, BH\&HLYP (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_22_S2_33A.svg)**a** 33A · 2.0000\
−0.2380 · π

### BH\&HLYP, (4,4)

S1, S2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_44.py.txt)

(a, d)

![dimethylaniline, BH\&HLYP (4,4), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_44_34A.svg)**d** 34A · 0.0001\
−0.0676 · π

![dimethylaniline, BH\&HLYP (4,4), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_44_32A.svg)**a** 32A · 1.9999\
−0.2877 · π

(b, c)

![dimethylaniline, BH\&HLYP (4,4), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_44_35A.svg)**c** 35A · 0.0000\
−0.0540 · π

![dimethylaniline, BH\&HLYP (4,4), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_44_33A.svg)**b** 33A · 2.0000\
−0.2410 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_66.py.txt)

(a, f)

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_34A.svg)**f** 34A · 0.0000\
−0.1441 · π

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_31A.svg)**a** 31A · 2.0000\
−0.3624 · π

(b, e)

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_35A.svg)**e** 35A · 0.0001\
−0.0912 · π

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_32A.svg)**b** 32A · 1.9999\
−0.2902 · π

(c, d)

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_38A.svg)**d** 38A · 0.0000\
0.0131 · π

![dimethylaniline, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_33A.svg)**c** 33A · 2.0000\
−0.2578 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_66_S2.py.txt)

(a, f)

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_35A.svg)**f** 35A · 0.0000\
−0.0650 · π

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_31A.svg)**a** 31A · 2.0000\
−0.3556 · π

(b, e)

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_34A.svg)**e** 34A · 0.0001\
−0.0732 · π

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_32A.svg)**b** 32A · 1.9999\
−0.2900 · π

(c, d)

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_45A.svg)**d** 45A · 0.0000\
0.0475 · π

![dimethylaniline, BH\&HLYP (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_66_S2_33A.svg)**c** 33A · 2.0000\
−0.2453 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_88.py.txt)

(a, h)

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_36A.svg)**h** 36A · 0.0000\
−0.0498 · π<sup>f</sup>

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_23A.svg)**a** 23A · 2.0000\
−0.5080 · π

(b, g)

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_34A.svg)**g** 34A · 0.0000\
−0.1807 · π

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_31A.svg)**b** 31A · 2.0000\
−0.3818 · π

(c, f)

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_35A.svg)**f** 35A · 0.0001\
−0.1069 · π

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_32A.svg)**c** 32A · 1.9999\
−0.2973 · π

(d, e)

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_37A.svg)**e** 37A · 0.0000\
−0.0434 · π

![dimethylaniline, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_33A.svg)**d** 33A · 2.0000\
−0.2680 · π

S2

SA: PPS1, OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_88_S2.py.txt)

(a, h)

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_36A.svg)**h** 36A · 0.0000\
−0.0481 · π<sup>f</sup>

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_25A.svg)**a** 25A · 2.0000\
−0.5104 · π

(b, g)

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_35A.svg)**g** 35A · 0.0000\
−0.1045 · π

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_31A.svg)**b** 31A · 2.0000\
−0.3890 · π

(c, f)

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_34A.svg)**f** 34A · 0.0002\
−0.2241 · π

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_32A.svg)**c** 32A · 1.9998\
−0.3120 · π

(d, e)

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_37A.svg)**e** 37A · 0.0000\
−0.0398 · π

![dimethylaniline, BH\&HLYP (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/bh_88_S2_33A.svg)**d** 33A · 2.0000\
−0.2648 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_22.py.txt)

(a, b)

![dimethylaniline, M08-SO (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_22_34A.svg)**b** 34A · 0.0000\
−0.0773 · π

![dimethylaniline, M08-SO (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_22_33A.svg)**a** 33A · 2.0000\
−0.2556 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_22_S2.py.txt)

(a, b)

![dimethylaniline, M08-SO (2,2), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_22_S2_34A.svg)**b** 34A · 0.0000\
−0.0659 · π

![dimethylaniline, M08-SO (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_22_S2_33A.svg)**a** 33A · 2.0000\
−0.2532 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_44.py.txt)

(a, d)

![dimethylaniline, M08-SO (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_34A.svg)**d** 34A · 0.0000\
−0.0886 · π

![dimethylaniline, M08-SO (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_32A.svg)**a** 32A · 2.0000\
−0.3044 · π

(b, c)

![dimethylaniline, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_35A.svg)**c** 35A · 0.0000\
−0.0727 · π

![dimethylaniline, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_33A.svg)**b** 33A · 2.0000\
−0.2563 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_44_S2.py.txt)

(a, d)

![dimethylaniline, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_S2_34A.svg)**d** 34A · 0.0000\
−0.1048 · π

![dimethylaniline, M08-SO (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_S2_32A.svg)**a** 32A · 2.0000\
−0.3100 · π

(b, c)

![dimethylaniline, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_S2_35A.svg)**c** 35A · 0.0000\
−0.0737 · π

![dimethylaniline, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_44_S2_33A.svg)**b** 33A · 2.0000\
−0.2587 · π

### M08-SO, (6,6)

**S1**, **S2**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_66.py.txt)

(a, f)

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_34A.svg)**f** 34A · 0.0000\
−0.1694 · π

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_31A.svg)**a** 31A · 2.0000\
−0.3764 · π

(b, e)

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_35A.svg)**e** 35A · 0.0000\
−0.1093 · π

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_32A.svg)**b** 32A · 2.0000\
−0.3060 · π

(c, d)

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_40A.svg)**d** 40A · 0.0000\
−0.0093 · π

![dimethylaniline, M08-SO (6,6), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_66_33A.svg)**c** 33A · 2.0000\
−0.2719 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_88.py.txt)

(a, h)

![dimethylaniline, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_36A.svg)**h** 36A · 0.0000\
−0.0589 · π<sup>f</sup>

![dimethylaniline, M08-SO (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_23A.svg)**a** 23A · 2.0000\
−0.5119 · π

(b, g)

![dimethylaniline, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_34A.svg)**g** 34A · 0.0000\
−0.1964 · π

![dimethylaniline, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_31A.svg)**b** 31A · 2.0000\
−0.3979 · π

(c, f)

![dimethylaniline, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_35A.svg)**f** 35A · 0.0000\
−0.1199 · π

![dimethylaniline, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_32A.svg)**c** 32A · 2.0000\
−0.3121 · π

(d, e)

![dimethylaniline, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_37A.svg)**e** 37A · 0.0000\
−0.0462 · π

![dimethylaniline, M08-SO (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_33A.svg)**d** 33A · 2.0000\
−0.2800 · π

S2

SA: PPS1, OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_88_S2.py.txt)

(a, h)

![dimethylaniline, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_36A.svg)**h** 36A · 0.0000\
−0.0574 · π<sup>f</sup>

![dimethylaniline, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_24A.svg)**a** 24A · 2.0000\
−0.5108 · π

(b, g)

![dimethylaniline, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_35A.svg)**g** 35A · 0.0000\
−0.1150 · π

![dimethylaniline, M08-SO (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4100 · π

(c, f)

![dimethylaniline, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_34A.svg)**f** 34A · 0.0000\
−0.2169 · π

![dimethylaniline, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_32A.svg)**c** 32A · 2.0000\
−0.3265 · π

(d, e)

![dimethylaniline, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_37A.svg)**e** 37A · 0.0000\
−0.0480 · π

![dimethylaniline, M08-SO (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/m08_88_S2_33A.svg)**d** 33A · 2.0000\
−0.2767 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_22.py.txt)

(a, b)

![dimethylaniline, ωB97X (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_22_34A.svg)**b** 34A · 0.0000\
−0.1056 · π

![dimethylaniline, ωB97X (2,2), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_22_33A.svg)**a** 33A · 2.0000\
−0.2868 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_22_S2.py.txt)

(a, b)

![dimethylaniline, ωB97X (2,2), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_22_S2_34A.svg)**b** 34A · 0.0000\
−0.0923 · π

![dimethylaniline, ωB97X (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_22_S2_33A.svg)**a** 33A · 2.0000\
−0.2837 · π

### ωB97X, (4,4)

S1, S2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_44.py.txt)

(a, d)

![dimethylaniline, ωB97X (4,4), S1 S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_44_34A.svg)**d** 34A · 0.0001\
−0.1142 · π

![dimethylaniline, ωB97X (4,4), S1 S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_44_32A.svg)**a** 32A · 1.9999\
−0.3381 · π

(b, c)

![dimethylaniline, ωB97X (4,4), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_44_35A.svg)**c** 35A · 0.0000\
−0.0970 · π

![dimethylaniline, ωB97X (4,4), S1 S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_44_33A.svg)**b** 33A · 2.0000\
−0.2870 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_66.py.txt)

(a, f)

![dimethylaniline, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_34A.svg)**f** 34A · 0.0000\
−0.1747 · π

![dimethylaniline, ωB97X (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_31A.svg)**a** 31A · 2.0000\
−0.4116 · π

(b, e)

![dimethylaniline, ωB97X (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_35A.svg)**e** 35A · 0.0001\
−0.1344 · π

![dimethylaniline, ωB97X (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_32A.svg)**b** 32A · 1.9999\
−0.3393 · π

(c, d)

![dimethylaniline, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_36A.svg)**d** 36A · 0.0000\
−0.0224 · π

![dimethylaniline, ωB97X (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_33A.svg)**c** 33A · 2.0000\
−0.3005 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_66_S2.py.txt)

(a, f)

![dimethylaniline, ωB97X (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_35A.svg)**f** 35A · 0.0000\
−0.1061 · π

![dimethylaniline, ωB97X (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_31A.svg)**a** 31A · 2.0000\
−0.3982 · π

(b, e)

![dimethylaniline, ωB97X (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_34A.svg)**e** 34A · 0.0001\
−0.1174 · π

![dimethylaniline, ωB97X (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_32A.svg)**b** 32A · 1.9999\
−0.3366 · π

(c, d)

![dimethylaniline, ωB97X (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_36A.svg)**d** 36A · 0.0000\
0.0243 · π

![dimethylaniline, ωB97X (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_66_S2_33A.svg)**c** 33A · 2.0000\
−0.2866 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_88.py.txt)

(a, h)

![dimethylaniline, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_37A.svg)**h** 37A · 0.0000\
−0.0597 · π<sup>f</sup>

![dimethylaniline, ωB97X (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_23A.svg)**a** 23A · 2.0000\
−0.5478 · π

(b, g)

![dimethylaniline, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_34A.svg)**g** 34A · 0.0000\
−0.2248 · π

![dimethylaniline, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_31A.svg)**b** 31A · 2.0000\
−0.4323 · π

(c, f)

![dimethylaniline, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_35A.svg)**f** 35A · 0.0001\
−0.1501 · π

![dimethylaniline, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_32A.svg)**c** 32A · 1.9999\
−0.3456 · π

(d, e)

![dimethylaniline, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_36A.svg)**e** 36A · 0.0000\
−0.0752 · π

![dimethylaniline, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_33A.svg)**d** 33A · 2.0000\
−0.3117 · π

S2

SA: PPS1, OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_88_S2.py.txt)

(a, h)

![dimethylaniline, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_37A.svg)**h** 37A · 0.0000\
−0.0602 · π<sup>f</sup>

![dimethylaniline, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_24A.svg)**a** 24A · 2.0000\
−0.5471 · π

(b, g)

![dimethylaniline, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_35A.svg)**g** 35A · 0.0000\
−0.1427 · π

![dimethylaniline, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4448 · π

(c, f)

![dimethylaniline, ωB97X (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_34A.svg)**f** 34A · 0.0001\
−0.2451 · π

![dimethylaniline, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_32A.svg)**c** 32A · 1.9999\
−0.3603 · π

(d, e)

![dimethylaniline, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_36A.svg)**e** 36A · 0.0000\
−0.0762 · π

![dimethylaniline, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dimethylaniline/wb_88_S2_33A.svg)**d** 33A · 2.0000\
−0.3080 · π

[← benzothiadiazole (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-dimethylaniline) · [dipeptide →](https://reksstudio.github.io/main/results/quest/quest6-dipeptide/index.md)

## Linked files

[inputs/quest/quest6_dimethylaniline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_22.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_22_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_44.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_66.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_66_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_88.py.txt)

[inputs/quest/quest6_dimethylaniline_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_bh_88_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_22.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_22_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_44.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_44_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_66.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_88.py.txt)

[inputs/quest/quest6_dimethylaniline_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_m08_88_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_22.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_22_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_44.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_66.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_66_S2.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_88.py.txt)

[inputs/quest/quest6_dimethylaniline_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest6_dimethylaniline_wb_88_S2.py.txt)
