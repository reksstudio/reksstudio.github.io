# pyrrole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-pyrrole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyrrole

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrrole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>2</sub> 5.24 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **5.246** | **+0.006** | A<sub>2</sub> | π→R |
| | [(4,4)](#bh-44) | 4.586 | −0.654 | A<sub>2</sub> | π→R |
| | [(6,6)](#bh-66) | 7.207 | +1.967 | A<sub>2</sub> | π→R |
| | [(8,8)](#bh-88) | 7.178 | +1.938 | A<sub>2</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22) | **5.240** | **+0.000** | A<sub>2</sub> | π→R |
| | [(4,4)](#m08-44) | 4.732 | −0.508 | A<sub>2</sub> | π→R |
| | [(6,6)](#m08-66) | 7.419 | +2.179 | A<sub>2</sub> | π→R |
| | [(8,8)](#m08-88) | 7.361 | +2.121 | A<sub>2</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **5.213** | **−0.027** | A<sub>2</sub> | π→R |
| | [(4,4)](#wb-44) | 5.409 | +0.169 | A<sub>2</sub> | π→R |
| | [(6,6)](#wb-66) | 7.762 | +2.522 | A<sub>2</sub> | π→R |
| | [(8,8)](#wb-88) | 7.663 | +2.423 | A<sub>2</sub> | π→R |

### S2 {#s2}

TBE: A<sub>2</sub> 6.00 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-s2) | **6.007** | **+0.007** | A<sub>2</sub> | π→R |
| | [(4,4)](#bh-44) | 6.252 | +0.252 | A<sub>2</sub> | π→R |
| | [(6,6)](#bh-66-s2) | 5.765 | −0.235 | A<sub>2</sub> | π→R |
| | [(8,8)](#bh-88) | 7.695 | +1.695 | A<sub>2</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22-s2) | **6.000** | **+0.000** | A<sub>2</sub> | π→R |
| | [(4,4)](#m08-44) | 6.310 | +0.310 | A<sub>2</sub> | π→R |
| | [(6,6)](#m08-66-s2) | 5.880 | −0.120 | A<sub>2</sub> | π→R |
| | [(8,8)](#m08-88) | 7.865 | +1.865 | A<sub>2</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22-s2) | **5.988** | **−0.012** | A<sub>2</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 6.636 | +0.636 | A<sub>2</sub> | π→R |
| | [(6,6)](#wb-66-s2) | 6.204 | +0.204 | A<sub>2</sub> | π→R |
| | [(8,8)](#wb-88) | 8.204 | +2.204 | A<sub>2</sub> | π→R |

### T1 {#t1}

TBE: B<sub>2</sub> 4.51 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t1) | **4.562** | **+0.052** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 4.691 | +0.181 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.622 | +0.112 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.657 | +0.147 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **4.597** | **+0.087** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.907 | +0.397 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.820 | +0.310 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.847 | +0.337 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t1) | **4.569** | **+0.059** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.886 | +0.376 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.827 | +0.317 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.856 | +0.346 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>2</sub> 5.21 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **5.231** | **+0.021** | A<sub>2</sub> | π→R |
| | [(4,4)](#bh-44) | 4.569 | −0.641 | A<sub>2</sub> | π→R |
| | [(6,6)](#bh-66) | 7.210 | +2.000 | A<sub>2</sub> | π→R |
| | [(8,8)](#bh-88) | 7.176 | +1.966 | A<sub>2</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22) | **5.205** | **−0.005** | A<sub>2</sub> | π→R |
| | [(4,4)](#m08-44) | 4.690 | −0.520 | A<sub>2</sub> | π→R |
| | [(6,6)](#m08-66) | 7.426 | +2.216 | A<sub>2</sub> | π→R |
| | [(8,8)](#m08-88) | 7.359 | +2.149 | A<sub>2</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **5.232** | **+0.022** | A<sub>2</sub> | π→R |
| | [(4,4)](#wb-44-t2) | 5.054 | −0.156 | A<sub>2</sub> | π→R |
| | [(6,6)](#wb-66) | 7.766 | +2.556 | A<sub>2</sub> | π→R |
| | [(8,8)](#wb-88) | 7.659 | +2.449 | A<sub>2</sub> | π→R |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.550, each other 0.225. [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22.py.txt)

(a, b)

![pyrrole, BH\&HLYP (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_19A.svg)**b** 19A · 0.0000\
−0.0847 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_18A.svg)**a** 18A · 2.0000\
−0.2824 · π

**S2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.580, each other 0.210. [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22_S2.py.txt)

(a, b)

![pyrrole, BH\&HLYP (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0636 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_S2_18A.svg)**a** 18A · 2.0000\
−0.2827 · π

**T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22_T1.py.txt)

(a, b)

![pyrrole, BH\&HLYP (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_T1_19A.svg)**b** 19A · 0.0000\
−0.0585 · π

![pyrrole, BH\&HLYP (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_22_T1_18A.svg)**a** 18A · 2.0000\
−0.2706 · π

### BH\&HLYP, (4,4)

S1, S2, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_44.py.txt)

(a, d)

![pyrrole, BH\&HLYP (4,4), S1 S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_20A.svg)**d** 20A · 0.0000\
−0.0674 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (4,4), S1 S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_17A.svg)**a** 17A · 2.0000\
−0.3911 · π

(b, c)

![pyrrole, BH\&HLYP (4,4), S1 S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_19A.svg)**c** 19A · 0.0000\
−0.0987 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (4,4), S1 S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_18A.svg)**b** 18A · 2.0000\
−0.3486 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_44_T1.py.txt)

(a, d)

![pyrrole, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_T1_20A.svg)**d** 20A · 0.0000\
−0.0245 · π

![pyrrole, BH\&HLYP (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_T1_17A.svg)**a** 17A · 2.0000\
−0.3133 · π

(b, c)

![pyrrole, BH\&HLYP (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_T1_19A.svg)**c** 19A · 0.0000\
−0.0598 · π

![pyrrole, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_44_T1_18A.svg)**b** 18A · 2.0000\
−0.2756 · π

### BH\&HLYP, (6,6)

S1, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_66.py.txt)

(a, f)

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_20A.svg)**f** 20A · 0.0000\
−0.0652 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_16A.svg)**a** 16A · 2.0000\
−0.4851 · σ

(b, e)

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_21A.svg)**e** 21A · 0.0000\
−0.0576 · π

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_17A.svg)**b** 17A · 2.0000\
−0.3438 · π

(c, d)

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_19A.svg)**d** 19A · 0.0001\
−0.0796 · π

![pyrrole, BH\&HLYP (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_18A.svg)**c** 18A · 1.9999\
−0.2988 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_66_S2.py.txt)

(a, f)

![pyrrole, BH\&HLYP (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_19A.svg)**f** 19A · 0.0000\
−0.2529 · π

![pyrrole, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_16A.svg)**a** 16A · 2.0000\
−0.5126 · σ

(b, e)

![pyrrole, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_20A.svg)**e** 20A · 0.0000\
−0.2378 · π

![pyrrole, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3688 · π

(c, d)

![pyrrole, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_21A.svg)**d** 21A · 0.0000\
−0.0650 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3293 · π

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_88.py.txt)

(a, h)

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_21A.svg)**h** 21A · 0.0000\
−0.0688 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_14A.svg)**a** 14A · 2.0000\
−0.5246 · σ

(b, g)

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_22A.svg)**g** 22A · 0.0000\
−0.0621 · σ<sup>f</sup>

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_15A.svg)**b** 15A · 2.0000\
−0.5245 · σ

(c, f)

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_19A.svg)**f** 19A · 0.0000\
−0.0932 · π

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_17A.svg)**c** 17A · 2.0000\
−0.3529 · π

(d, e)

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_20A.svg)**e** 20A · 0.0001\
−0.0923 · π

![pyrrole, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/bh_88_18A.svg)**d** 18A · 1.9999\
−0.3054 · π

### M08-SO, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.440, each other 0.280. [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22.py.txt)

(a, b)

![pyrrole, M08-SO (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_19A.svg)**b** 19A · 0.0000\
−0.0920 · σ<sup>f</sup>

![pyrrole, M08-SO (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_18A.svg)**a** 18A · 2.0000\
−0.3069 · π

**S2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.500, each other 0.250. [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22_S2.py.txt)

(a, b)

![pyrrole, M08-SO (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0724 · σ<sup>f</sup>

![pyrrole, M08-SO (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3045 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22_T1.py.txt)

(a, b)

![pyrrole, M08-SO (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_T1_19A.svg)**b** 19A · 0.0000\
−0.0840 · π

![pyrrole, M08-SO (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_22_T1_18A.svg)**a** 18A · 2.0000\
−0.2901 · π

### M08-SO, (4,4)

S1, S2, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_44.py.txt)

(a, d)

![pyrrole, M08-SO (4,4), S1 S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_20A.svg)**d** 20A · 0.0000\
−0.0750 · σ<sup>f</sup>

![pyrrole, M08-SO (4,4), S1 S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_17A.svg)**a** 17A · 2.0000\
−0.4028 · π

(b, c)

![pyrrole, M08-SO (4,4), S1 S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_19A.svg)**c** 19A · 0.0000\
−0.1067 · σ<sup>f</sup>

![pyrrole, M08-SO (4,4), S1 S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3628 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_44_T1.py.txt)

(a, d)

![pyrrole, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_T1_20A.svg)**d** 20A · 0.0000\
−0.0447 · π

![pyrrole, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_T1_17A.svg)**a** 17A · 2.0000\
−0.3250 · π

(b, c)

![pyrrole, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_T1_19A.svg)**c** 19A · 0.0000\
−0.0782 · π

![pyrrole, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_44_T1_18A.svg)**b** 18A · 2.0000\
−0.2898 · π

### M08-SO, (6,6)

S1, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_66.py.txt)

(a, f)

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_21A.svg)**f** 21A · 0.0000\
−0.0732 · σ<sup>f</sup>

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_16A.svg)**a** 16A · 2.0000\
−0.4859 · σ

(b, e)

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_20A.svg)**e** 20A · 0.0000\
−0.0781 · π

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_17A.svg)**b** 17A · 2.0000\
−0.3559 · π

(c, d)

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_19A.svg)**d** 19A · 0.0000\
−0.0965 · π

![pyrrole, M08-SO (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_18A.svg)**c** 18A · 2.0000\
−0.3134 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_66_S2.py.txt)

(a, f)

![pyrrole, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_19A.svg)**f** 19A · 0.0000\
−0.2571 · π

![pyrrole, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_16A.svg)**a** 16A · 2.0000\
−0.5121 · σ

(b, e)

![pyrrole, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_20A.svg)**e** 20A · 0.0000\
−0.2484 · π

![pyrrole, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3810 · π

(c, d)

![pyrrole, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_21A.svg)**d** 21A · 0.0000\
−0.0742 · σ<sup>f</sup>

![pyrrole, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3396 · π

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_88.py.txt)

(a, h)

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_21A.svg)**h** 21A · 0.0000\
−0.0798 · σ<sup>f</sup>

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_14A.svg)**a** 14A · 2.0000\
−0.5271 · σ

(b, g)

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_22A.svg)**g** 22A · 0.0000\
−0.0685 · σ<sup>f</sup>

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_15A.svg)**b** 15A · 2.0000\
−0.5231 · σ

(c, f)

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_19A.svg)**f** 19A · 0.0000\
−0.1132 · π

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_17A.svg)**c** 17A · 2.0000\
−0.3654 · π

(d, e)

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_20A.svg)**e** 20A · 0.0000\
−0.1086 · π

![pyrrole, M08-SO (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/m08_88_18A.svg)**d** 18A · 2.0000\
−0.3196 · π

### ωB97X, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22.py.txt)

(a, b)

![pyrrole, ωB97X (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_19A.svg)**b** 19A · 0.0000\
−0.1075 · σ<sup>f</sup>

![pyrrole, ωB97X (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_18A.svg)**a** 18A · 2.0000\
−0.3606 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22_S2.py.txt)

(a, b)

![pyrrole, ωB97X (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0778 · σ<sup>f</sup>

![pyrrole, ωB97X (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3687 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22_T1.py.txt)

(a, b)

![pyrrole, ωB97X (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_T1_19A.svg)**b** 19A · 0.0001\
−0.1120 · π

![pyrrole, ωB97X (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_22_T1_18A.svg)**a** 18A · 1.9999\
−0.3254 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44.py.txt)

(a, d)

![pyrrole, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_20A.svg)**d** 20A · 0.0000\
−0.0927 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_17A.svg)**a** 17A · 2.0000\
−0.4203 · π

(b, c)

![pyrrole, ωB97X (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_19A.svg)**c** 19A · 0.0000\
−0.1713 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_18A.svg)**b** 18A · 2.0000\
−0.3835 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_S2.py.txt)

(a, d)

![pyrrole, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0836 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_S2_17A.svg)**a** 17A · 2.0000\
−0.4430 · π

(b, c)

![pyrrole, ωB97X (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_S2_19A.svg)**c** 19A · 0.0000\
−0.1231 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_S2_18A.svg)**b** 18A · 2.0000\
−0.4040 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_T1.py.txt)

(a, d)

![pyrrole, ωB97X (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T1_20A.svg)**d** 20A · 0.0000\
−0.0672 · π

![pyrrole, ωB97X (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T1_17A.svg)**a** 17A · 2.0000\
−0.3561 · π

(b, c)

![pyrrole, ωB97X (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T1_19A.svg)**c** 19A · 0.0000\
−0.1030 · π

![pyrrole, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3214 · π

T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_T2.py.txt)

(a, d)

![pyrrole, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T2_20A.svg)**d** 20A · 0.0000\
−0.1150 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T2_17A.svg)**a** 17A · 2.0000\
−0.4100 · π

(b, c)

![pyrrole, ωB97X (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T2_19A.svg)**c** 19A · 0.0000\
−0.1337 · σ<sup>f</sup>

![pyrrole, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_44_T2_18A.svg)**b** 18A · 2.0000\
−0.3792 · π

### ωB97X, (6,6)

S1, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_66.py.txt)

(a, f)

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_21A.svg)**f** 21A · 0.0000\
−0.0794 · σ<sup>f</sup>

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_16A.svg)**a** 16A · 2.0000\
−0.5193 · σ

(b, e)

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_20A.svg)**e** 20A · 0.0000\
−0.1059 · π

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_17A.svg)**b** 17A · 2.0000\
−0.3918 · π

(c, d)

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_19A.svg)**d** 19A · 0.0000\
−0.1252 · π

![pyrrole, ωB97X (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_18A.svg)**c** 18A · 2.0000\
−0.3489 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_66_S2.py.txt)

(a, f)

![pyrrole, ωB97X (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_19A.svg)**f** 19A · 0.0000\
−0.2997 · π

![pyrrole, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_16A.svg)**a** 16A · 2.0000\
−0.5525 · σ

(b, e)

![pyrrole, ωB97X (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_20A.svg)**e** 20A · 0.0000\
−0.2862 · π

![pyrrole, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_17A.svg)**b** 17A · 2.0000\
−0.4191 · π

(c, d)

![pyrrole, ωB97X (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_21A.svg)**d** 21A · 0.0000\
−0.0799 · σ<sup>f</sup>

![pyrrole, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3801 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_88.py.txt)

(a, h)

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_22A.svg)**h** 22A · 0.0000\
−0.0831 · σ<sup>f</sup>

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_15A.svg)**a** 15A · 2.0000\
−0.5557 · σ

(b, g)

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_21A.svg)**g** 21A · 0.0000\
−0.0866 · σ<sup>f</sup>

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_14A.svg)**b** 14A · 2.0000\
−0.5628 · σ

(c, f)

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_19A.svg)**f** 19A · 0.0000\
−0.1444 · π

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_17A.svg)**c** 17A · 2.0000\
−0.4016 · π

(d, e)

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_20A.svg)**e** 20A · 0.0000\
−0.1380 · π

![pyrrole, ωB97X (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrrole/wb_88_18A.svg)**d** 18A · 2.0000\
−0.3560 · π

[← pyrimidine](https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-pyrrole) · [tetrazine →](https://reksstudio.github.io/main/results/quest/quest3-tetrazine/index.md)

## Linked files

[inputs/quest/quest3_pyrrole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22.py.txt)

[inputs/quest/quest3_pyrrole_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22_S2.py.txt)

[inputs/quest/quest3_pyrrole_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_22_T1.py.txt)

[inputs/quest/quest3_pyrrole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_44.py.txt)

[inputs/quest/quest3_pyrrole_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_44_T1.py.txt)

[inputs/quest/quest3_pyrrole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_66.py.txt)

[inputs/quest/quest3_pyrrole_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_66_S2.py.txt)

[inputs/quest/quest3_pyrrole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_bh_88.py.txt)

[inputs/quest/quest3_pyrrole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22.py.txt)

[inputs/quest/quest3_pyrrole_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22_S2.py.txt)

[inputs/quest/quest3_pyrrole_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_22_T1.py.txt)

[inputs/quest/quest3_pyrrole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_44.py.txt)

[inputs/quest/quest3_pyrrole_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_44_T1.py.txt)

[inputs/quest/quest3_pyrrole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_66.py.txt)

[inputs/quest/quest3_pyrrole_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_66_S2.py.txt)

[inputs/quest/quest3_pyrrole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_m08_88.py.txt)

[inputs/quest/quest3_pyrrole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22.py.txt)

[inputs/quest/quest3_pyrrole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22_S2.py.txt)

[inputs/quest/quest3_pyrrole_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_22_T1.py.txt)

[inputs/quest/quest3_pyrrole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44.py.txt)

[inputs/quest/quest3_pyrrole_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_S2.py.txt)

[inputs/quest/quest3_pyrrole_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_T1.py.txt)

[inputs/quest/quest3_pyrrole_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_44_T2.py.txt)

[inputs/quest/quest3_pyrrole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_66.py.txt)

[inputs/quest/quest3_pyrrole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_66_S2.py.txt)

[inputs/quest/quest3_pyrrole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrrole_wb_88.py.txt)
