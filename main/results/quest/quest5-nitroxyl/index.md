# nitroxyl — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# nitroxyl

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![nitroxyl: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_nitroxyl.svg)

Computed geometry: explicit hydrogens, no bond orders.

* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 1.74 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.427 | −0.313 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **1.930** | **+0.190** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.025 | +0.285 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 2.068 | +0.328 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 1.530 | −0.210 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **1.766** | **+0.026** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 1.897 | +0.157 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 1.929 | +0.189 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 1.442 | −0.298 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **1.709** | **−0.031** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 1.829 | +0.089 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 1.857 | +0.117 | A′′ | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A′ 4.33 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.576 | +0.246 | A′ | 2(n→π<sup>\*</sup>) |
| | [**(4,4)**](#bh-44-s2) | **4.244** | **−0.087** | A′ | 2(n→π<sup>\*</sup>) |
| | [(6,6)](#bh-66) | 4.755 | +0.425 | A′ | 2(n→π<sup>\*</sup>) |
| | [(8,8)](#bh-88-s1) | 4.944 | +0.614 | A′ | 2(n→π<sup>\*</sup>) |
| M08-SO | [**(2,2)**](#m08-22) | **4.355** | **+0.025** | A′ | 2(n→π<sup>\*</sup>) |
| | [(4,4)](#m08-44) | 4.624 | +0.294 | A′ | 2(n→π<sup>\*</sup>) |
| | [(6,6)](#m08-66) | 4.558 | +0.228 | A′ | 2(n→π<sup>\*</sup>) |
| | [(8,8)](#m08-88) | 4.698 | +0.368 | A′ | 2(n→π<sup>\*</sup>) |
| ωB97X | [**(2,2)**](#wb-22) | **4.446** | **+0.116** | A′ | 2(n→π<sup>\*</sup>) |
| | [(4,4)](#wb-44) | 4.674 | +0.344 | A′ | 2(n→π<sup>\*</sup>) |
| | [(6,6)](#wb-66) | 4.643 | +0.313 | A′ | 2(n→π<sup>\*</sup>) |
| | [(8,8)](#wb-88) | 4.800 | +0.470 | A′ | 2(n→π<sup>\*</sup>) |

### T1 {#t1}

TBE: A′′ 0.88 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 0.582 | −0.298 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **1.016** | **+0.136** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 1.192 | +0.312 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 1.220 | +0.340 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **0.794** | **−0.086** | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 0.975 | +0.095 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 1.167 | +0.287 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 1.169 | +0.289 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 0.633 | −0.247 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **0.853** | **−0.027** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 1.044 | +0.164 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 1.030 | +0.150 | A′′ | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A′ 5.61 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 5.062 | −0.548 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 5.265 | −0.345 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 5.407 | −0.203 | A′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.515** | **−0.095** | A′ | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **5.641** | **+0.031** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.705 | +0.095 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.804 | +0.194 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 5.928 | +0.318 | A′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 5.494 | −0.116 | A′ | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **5.624** | **+0.014** | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.689 | +0.079 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 5.819 | +0.209 | A′ | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22.py.txt)

(a, b)

![nitroxyl, BH\&HLYP (2,2), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_9A.svg)**b** 9A · 0.0002\
−0.2876 · π

![nitroxyl, BH\&HLYP (2,2), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_8A.svg)**a** 8A · 1.9998\
−0.3482 · σ

S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22_S2.py.txt)

(a, b)

![nitroxyl, BH\&HLYP (2,2), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_S2_9A.svg)**b** 9A · 0.0002\
−0.2930 · π

![nitroxyl, BH\&HLYP (2,2), S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_S2_8A.svg)**a** 8A · 1.9998\
−0.3547 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22_T2.py.txt)

(a, b)

![nitroxyl, BH\&HLYP (2,2), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_T2_9A.svg)**b** 9A · 0.0084\
−0.2461 · π

![nitroxyl, BH\&HLYP (2,2), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_22_T2_7A.svg)**a** 7A · 1.9916\
−0.5384 · π

### BH\&HLYP, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44.py.txt)

(a, d)

![nitroxyl, BH\&HLYP (4,4), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_10A.svg)**d** 10A · 0.0000\
−0.1194 · σ

![nitroxyl, BH\&HLYP (4,4), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_7A.svg)**a** 7A · 2.0000\
−0.5774 · π

(b, c)

![nitroxyl, BH\&HLYP (4,4), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_9A.svg)**c** 9A · 0.0003\
−0.3533 · π

![nitroxyl, BH\&HLYP (4,4), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_8A.svg)**b** 8A · 1.9997\
−0.4193 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44_S2.py.txt)

(a, d)

![nitroxyl, BH\&HLYP (4,4), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_S2_10A.svg)**d** 10A · 0.0000\
−0.0720 · σ<sup>f</sup>

![nitroxyl, BH\&HLYP (4,4), S2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_S2_7A.svg)**a** 7A · 2.0000\
−0.6361 · σ

(b, c)

![nitroxyl, BH\&HLYP (4,4), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_S2_9A.svg)**c** 9A · 0.0002\
−0.3740 · π

![nitroxyl, BH\&HLYP (4,4), S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_S2_8A.svg)**b** 8A · 1.9998\
−0.4480 · σ

T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44_T2.py.txt)

(a, d)

![nitroxyl, BH\&HLYP (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_T2_10A.svg)**d** 10A · 0.0000\
−0.1233 · σ

![nitroxyl, BH\&HLYP (4,4), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_T2_7A.svg)**a** 7A · 2.0000\
−0.5735 · π

(b, c)

![nitroxyl, BH\&HLYP (4,4), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_T2_8A.svg)**c** 8A · 0.0001\
−0.4022 · π

![nitroxyl, BH\&HLYP (4,4), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_44_T2_9A.svg)**b** 9A · 1.9999\
−0.3807 · σ

### BH\&HLYP, (6,6)

S1, S2, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_66.py.txt)

(a, f)

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_11A.svg)**f** 11A · 0.0000\
−0.0994 · σ

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_6A.svg)**a** 6A · 2.0000\
−0.6431 · σ

(b, e)

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_10A.svg)**e** 10A · 0.0000\
−0.1331 · σ<sup>f</sup>

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_7A.svg)**b** 7A · 2.0000\
−0.6250 · π

(c, d)

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_9A.svg)**d** 9A · 0.0002\
−0.3267 · π

![nitroxyl, BH\&HLYP (6,6), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_8A.svg)**c** 8A · 1.9998\
−0.4234 · σ

T2

SA: PPS1, OSS11 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_66_T2.py.txt)

(a, f)

![nitroxyl, BH\&HLYP (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_10A.svg)**f** 10A · 0.0000\
−0.1654 · σ

![nitroxyl, BH\&HLYP (6,6), T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_6A.svg)**a** 6A · 2.0000\
−0.6048 · σ

(b, e)

![nitroxyl, BH\&HLYP (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_11A.svg)**e** 11A · 0.0000\
−0.1416 · σ

![nitroxyl, BH\&HLYP (6,6), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_7A.svg)**b** 7A · 2.0000\
−0.5820 · π

(c, d)

![nitroxyl, BH\&HLYP (6,6), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_9A.svg)**d** 9A · 0.0002\
−0.3551 · π

![nitroxyl, BH\&HLYP (6,6), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_66_T2_8A.svg)**c** 8A · 1.9998\
−0.3822 · σ

### BH\&HLYP, (8,8)

S1, S2, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_88_S1.py.txt)

(a, h)

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_12A.svg)**h** 12A · 0.0000\
−0.1191 · σ<sup>f</sup>

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_5A.svg)**a** 5A · 2.0000\
−0.6898 · σ

(b, g)

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_10A.svg)**g** 10A · 0.0000\
−0.3125 · σ

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_6A.svg)**b** 6A · 2.0000\
−0.6011 · σ

(c, f)

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_9A.svg)**f** 9A · 0.0410\
−0.4171 · π

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_7A.svg)**c** 7A · 1.9590\
−0.5862 · π

(d, e)

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_11A.svg)**e** 11A · 0.0000\
−0.2564 · σ

![nitroxyl, BH\&HLYP (8,8), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_S1_8A.svg)**d** 8A · 2.0000\
−0.4219 · σ

**T2**

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_88.py.txt)

(a, h)

![nitroxyl, BH\&HLYP (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_12A.svg)**h** 12A · 0.0000\
−0.1197 · σ<sup>f</sup>

![nitroxyl, BH\&HLYP (8,8), T2, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_5A.svg)**a** 5A · 2.0000\
−0.7254 · σ

(b, g)

![nitroxyl, BH\&HLYP (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_10A.svg)**g** 10A · 0.0000\
−0.3117 · σ

![nitroxyl, BH\&HLYP (8,8), T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_6A.svg)**b** 6A · 2.0000\
−0.6368 · σ

(c, f)

![nitroxyl, BH\&HLYP (8,8), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_8A.svg)**f** 8A · 0.0146\
−0.4046 · π

![nitroxyl, BH\&HLYP (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_7A.svg)**c** 7A · 1.9854\
−0.6072 · π

(d, e)

![nitroxyl, BH\&HLYP (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_11A.svg)**e** 11A · 0.0000\
−0.2527 · σ

![nitroxyl, BH\&HLYP (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/bh_88_9A.svg)**d** 9A · 2.0000\
−0.4008 · σ

### M08-SO, (2,2)

S1, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22_T1.py.txt)

(a, b)

![nitroxyl, M08-SO (2,2), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_T1_9A.svg)**b** 9A · 0.0001\
−0.2869 · π

![nitroxyl, M08-SO (2,2), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_T1_8A.svg)**a** 8A · 1.9999\
−0.3501 · σ

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22.py.txt)

(a, b)

![nitroxyl, M08-SO (2,2), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_9A.svg)**b** 9A · 0.0001\
−0.2925 · π

![nitroxyl, M08-SO (2,2), S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_8A.svg)**a** 8A · 1.9999\
−0.3555 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22_T2.py.txt)

(a, b)

![nitroxyl, M08-SO (2,2), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_T2_9A.svg)**b** 9A · 0.0020\
−0.2610 · π

![nitroxyl, M08-SO (2,2), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_22_T2_7A.svg)**a** 7A · 1.9980\
−0.5515 · π

### M08-SO, (4,4)

**S1**, S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_44.py.txt)

(a, d)

![nitroxyl, M08-SO (4,4), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_44_10A.svg)**d** 10A · 0.0000\
−0.1255 · σ<sup>f</sup>

![nitroxyl, M08-SO (4,4), S1 S2 T1 T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_44_7A.svg)**a** 7A · 2.0000\
−0.5846

(b, c)

![nitroxyl, M08-SO (4,4), S1 S2 T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_44_9A.svg)**c** 9A · 0.0001\
−0.3511 · π

![nitroxyl, M08-SO (4,4), S1 S2 T1 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_44_8A.svg)**b** 8A · 1.9999\
−0.4217 · σ

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_66.py.txt)

(a, f)

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_11A.svg)**f** 11A · 0.0000\
−0.1007 · σ<sup>f</sup>

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_6A.svg)**a** 6A · 2.0000\
−0.6443 · σ

(b, e)

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_10A.svg)**e** 10A · 0.0000\
−0.1400 · σ<sup>f</sup>

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_7A.svg)**b** 7A · 2.0000\
−0.6343 · π

(c, d)

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_9A.svg)**d** 9A · 0.0001\
−0.3314 · π

![nitroxyl, M08-SO (6,6), S1 S2 T1 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_66_8A.svg)**c** 8A · 1.9999\
−0.4257 · σ

### M08-SO, (8,8)

S1, S2, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_88.py.txt)

(a, h)

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_12A.svg)**h** 12A · 0.0000\
−0.1291 · σ<sup>f</sup>

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_5A.svg)**a** 5A · 2.0000\
−0.6965 · σ

(b, g)

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_10A.svg)**g** 10A · 0.0000\
−0.3091 · σ

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_6A.svg)**b** 6A · 2.0000\
−0.6040 · σ

(c, f)

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_9A.svg)**f** 9A · 0.0044\
−0.4148 · π

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_7A.svg)**c** 7A · 1.9956\
−0.5927 · π

(d, e)

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_11A.svg)**e** 11A · 0.0000\
−0.2634 · σ

![nitroxyl, M08-SO (8,8), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_8A.svg)**d** 8A · 2.0000\
−0.4205 · σ

T2

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_88_T2.py.txt)

(a, h)

![nitroxyl, M08-SO (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_12A.svg)**h** 12A · 0.0000\
−0.1299 · σ<sup>f</sup>

![nitroxyl, M08-SO (8,8), T2, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_5A.svg)**a** 5A · 2.0000\
−0.7060 · σ

(b, g)

![nitroxyl, M08-SO (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_10A.svg)**g** 10A · 0.0000\
−0.3077 · σ

![nitroxyl, M08-SO (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_7A.svg)**b** 7A · 2.0000\
−0.6118 · σ

(c, f)

![nitroxyl, M08-SO (8,8), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_8A.svg)**f** 8A · 0.0040\
−0.3951 · π

![nitroxyl, M08-SO (8,8), T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_6A.svg)**c** 6A · 1.9960\
−0.6268 · π

(d, e)

![nitroxyl, M08-SO (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_11A.svg)**e** 11A · 0.0000\
−0.2610 · σ

![nitroxyl, M08-SO (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/m08_88_T2_9A.svg)**d** 9A · 2.0000\
−0.3844 · σ

### ωB97X, (2,2)

S1, **S2**, T1

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_22.py.txt)

(a, b)

![nitroxyl, ωB97X (2,2), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_22_9A.svg)**b** 9A · 0.0001\
−0.3198 · π

![nitroxyl, ωB97X (2,2), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_22_8A.svg)**a** 8A · 1.9999\
−0.3811 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_22_T2.py.txt)

(a, b)

![nitroxyl, ωB97X (2,2), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_22_T2_9A.svg)**b** 9A · 0.0021\
−0.3008 · π

![nitroxyl, ωB97X (2,2), T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_22_T2_6A.svg)**a** 6A · 1.9979\
−0.5862 · π

### ωB97X, (4,4)

**S1**, S2, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_44.py.txt)

(a, d)

![nitroxyl, ωB97X (4,4), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_10A.svg)**d** 10A · 0.0000\
−0.1535 · σ

![nitroxyl, ωB97X (4,4), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_7A.svg)**a** 7A · 2.0000\
−0.6138 · π

(b, c)

![nitroxyl, ωB97X (4,4), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_9A.svg)**c** 9A · 0.0002\
−0.3780 · π

![nitroxyl, ωB97X (4,4), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_8A.svg)**b** 8A · 1.9998\
−0.4446 · σ

**T2**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_44_T2.py.txt)

(a, d)

![nitroxyl, ωB97X (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_T2_10A.svg)**d** 10A · 0.0000\
−0.1584 · σ

![nitroxyl, ωB97X (4,4), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_T2_7A.svg)**a** 7A · 2.0000\
−0.6096 · π

(b, c)

![nitroxyl, ωB97X (4,4), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_T2_8A.svg)**c** 8A · 0.0001\
−0.4253 · π

![nitroxyl, ωB97X (4,4), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_44_T2_9A.svg)**b** 9A · 1.9999\
−0.4081 · σ

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_66.py.txt)

(a, f)

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_11A.svg)**f** 11A · 0.0000\
−0.1370 · σ

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_6A.svg)**a** 6A · 2.0000\
−0.6644 · σ

(b, e)

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_10A.svg)**e** 10A · 0.0000\
−0.1585 · σ<sup>f</sup>

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_7A.svg)**b** 7A · 2.0000\
−0.6636 · π

(c, d)

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_9A.svg)**d** 9A · 0.0001\
−0.3642 · π

![nitroxyl, ωB97X (6,6), S1 S2 T1 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_66_8A.svg)**c** 8A · 1.9999\
−0.4477 · σ

### ωB97X, (8,8)

S1, S2, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_88.py.txt)

(a, h)

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_12A.svg)**h** 12A · 0.0000\
−0.1551 · σ<sup>f</sup>

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_5A.svg)**a** 5A · 2.0000\
−0.7227 · σ

(b, g)

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_10A.svg)**g** 10A · 0.0000\
−0.3354 · σ

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_6A.svg)**b** 6A · 2.0000\
−0.6311 · σ

(c, f)

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_9A.svg)**f** 9A · 0.0036\
−0.4406 · π

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_7A.svg)**c** 7A · 1.9964\
−0.6187 · π

(d, e)

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_11A.svg)**e** 11A · 0.0000\
−0.3031 · σ

![nitroxyl, ωB97X (8,8), S1 S2 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_8A.svg)**d** 8A · 2.0000\
−0.4454 · σ

T2

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_88_T2.py.txt)

(a, h)

![nitroxyl, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_12A.svg)**h** 12A · 0.0000\
−0.1556 · σ<sup>f</sup>

![nitroxyl, ωB97X (8,8), T2, orbital 5A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_5A.svg)**a** 5A · 2.0000\
−0.7300 · σ

(b, g)

![nitroxyl, ωB97X (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_10A.svg)**g** 10A · 0.0000\
−0.3327 · σ

![nitroxyl, ωB97X (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_7A.svg)**b** 7A · 2.0000\
−0.6355 · σ

(c, f)

![nitroxyl, ωB97X (8,8), T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_8A.svg)**f** 8A · 0.0036\
−0.4304 · π

![nitroxyl, ωB97X (8,8), T2, orbital 6A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_6A.svg)**c** 6A · 1.9964\
−0.6581 · π

(d, e)

![nitroxyl, ωB97X (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_11A.svg)**e** 11A · 0.0000\
−0.3006 · σ

![nitroxyl, ωB97X (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_nitroxyl/wb_88_T2_9A.svg)**d** 9A · 2.0000\
−0.4070 · σ

[← naphthalene](https://reksstudio.github.io/main/results/quest/quest5-naphthalene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-nitroxyl) · [octatetraene →](https://reksstudio.github.io/main/results/quest/quest5-octatetraene/index.md)

## Linked files

[inputs/quest/quest5_nitroxyl_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22.py.txt)

[inputs/quest/quest5_nitroxyl_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22_S2.py.txt)

[inputs/quest/quest5_nitroxyl_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_22_T2.py.txt)

[inputs/quest/quest5_nitroxyl_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44.py.txt)

[inputs/quest/quest5_nitroxyl_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44_S2.py.txt)

[inputs/quest/quest5_nitroxyl_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_44_T2.py.txt)

[inputs/quest/quest5_nitroxyl_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_66.py.txt)

[inputs/quest/quest5_nitroxyl_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_66_T2.py.txt)

[inputs/quest/quest5_nitroxyl_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_88_S1.py.txt)

[inputs/quest/quest5_nitroxyl_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_bh_88.py.txt)

[inputs/quest/quest5_nitroxyl_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22_T1.py.txt)

[inputs/quest/quest5_nitroxyl_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22.py.txt)

[inputs/quest/quest5_nitroxyl_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_22_T2.py.txt)

[inputs/quest/quest5_nitroxyl_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_44.py.txt)

[inputs/quest/quest5_nitroxyl_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_66.py.txt)

[inputs/quest/quest5_nitroxyl_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_88.py.txt)

[inputs/quest/quest5_nitroxyl_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_m08_88_T2.py.txt)

[inputs/quest/quest5_nitroxyl_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_22.py.txt)

[inputs/quest/quest5_nitroxyl_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_22_T2.py.txt)

[inputs/quest/quest5_nitroxyl_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_44.py.txt)

[inputs/quest/quest5_nitroxyl_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_44_T2.py.txt)

[inputs/quest/quest5_nitroxyl_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_66.py.txt)

[inputs/quest/quest5_nitroxyl_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_88.py.txt)

[inputs/quest/quest5_nitroxyl_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_nitroxyl_wb_88_T2.py.txt)
