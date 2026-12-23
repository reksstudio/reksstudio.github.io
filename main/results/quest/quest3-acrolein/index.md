# acrolein — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-acrolein/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# acrolein

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![acrolein: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_acrolein.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 3.78 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.522 | −0.258 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.846** | **+0.066** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.424 | +0.644 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.595 | −0.185 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.652 | −0.128 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.697** | **−0.083** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.326 | +0.546 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.666 | −0.114 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.675 | −0.105 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 4.171 | +0.391 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.381 | +0.601 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.857** | **+0.077** | A′′ | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A′ 6.69 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **6.658** | **−0.032** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 6.597 | −0.093 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 6.529 | −0.161 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.969 | +0.279 | A′ | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 6.421 | −0.269 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 6.899 | +0.209 | A′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **6.790** | **+0.100** | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 6.805 | +0.115 | A′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.637 | −0.053 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 6.543 | −0.147 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 6.408 | −0.282 | A′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **6.681** | **−0.009** | A′ | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′′ 3.51 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.124 | −0.386 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.429** | **−0.081** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.974 | +0.464 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.171 | −0.339 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.387 | −0.123 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.425** | **−0.085** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.045 | +0.535 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.363 | −0.147 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.276 | −0.234 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 3.780 | +0.270 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.947 | +0.437 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **3.536** | **+0.026** | A′′ | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A′ 3.94 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 3.848 | −0.092 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 3.950 | +0.010 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.468 | −0.472 | A′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.947** | **+0.007** | A′ | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.906 | −0.034 | A′ | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **3.949** | **+0.009** | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.791 | −0.149 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.043 | +0.103 | A′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 3.970 | +0.030 | A′ | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.928** | **−0.012** | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.612 | −0.328 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 3.958 | +0.018 | A′ | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22_S1.py.txt)

(a, b)

![acrolein, BH\&HLYP (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_S1_16A.svg)**b** 16A · 0.0000\
−0.2016 · π

![acrolein, BH\&HLYP (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_S1_14A.svg)**a** 14A · 2.0000\
−0.3756 · σ

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22.py.txt)

(a, b)

![acrolein, BH\&HLYP (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_16A.svg)**b** 16A · 0.0017\
−0.1757 · π

![acrolein, BH\&HLYP (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_14A.svg)**a** 14A · 1.9983\
−0.3748 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22_T2.py.txt)

(a, b)

![acrolein, BH\&HLYP (2,2), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_T2_16A.svg)**b** 16A · 0.0009\
−0.1598 · π

![acrolein, BH\&HLYP (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_22_T2_14A.svg)**a** 14A · 1.9991\
−0.3621 · π

### BH\&HLYP, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44.py.txt)

(a, d)

![acrolein, BH\&HLYP (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_17A.svg)**d** 17A · 0.0001\
−0.0998 · π

![acrolein, BH\&HLYP (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_15A.svg)**a** 15A · 1.9999\
−0.3584 · π

(b, c)

![acrolein, BH\&HLYP (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_16A.svg)**c** 16A · 0.0000\
−0.2143 · π

![acrolein, BH\&HLYP (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_14A.svg)**b** 14A · 2.0000\
−0.3795 · σ

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44_S2.py.txt)

(a, d)

![acrolein, BH\&HLYP (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_S2_17A.svg)**d** 17A · 0.0000\
−0.0757 · π

![acrolein, BH\&HLYP (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_S2_13A.svg)**a** 13A · 2.0000\
−0.4662 · π

(b, c)

![acrolein, BH\&HLYP (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_S2_16A.svg)**c** 16A · 0.0004\
−0.1752 · π

![acrolein, BH\&HLYP (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_S2_14A.svg)**b** 14A · 1.9996\
−0.3841 · π

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44_T2.py.txt)

(a, d)

![acrolein, BH\&HLYP (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_T2_17A.svg)**d** 17A · 0.0000\
−0.0760 · π

![acrolein, BH\&HLYP (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_T2_13A.svg)**a** 13A · 2.0000\
−0.4668 · π

(b, c)

![acrolein, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_T2_16A.svg)**c** 16A · 0.0002\
−0.1688 · π

![acrolein, BH\&HLYP (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_44_T2_14A.svg)**b** 14A · 1.9998\
−0.3840 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_66.py.txt)

(a, f)

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_16A.svg)**f** 16A · 0.0000\
−0.3131 · π

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_14A.svg)**a** 14A · 2.0000\
−0.4103 · σ

(b, e)

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_18A.svg)**e** 18A · 0.0000\
−0.0771 · σ<sup>f</sup>

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_12A.svg)**b** 12A · 2.0000\
−0.5067 · π

(c, d)

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_17A.svg)**d** 17A · 0.0000\
−0.2358 · π

![acrolein, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_15A.svg)**c** 15A · 2.0000\
−0.4012 · π

S2, T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_66_S2.py.txt)

(a, f)

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_18A.svg)**f** 18A · 0.0000\
−0.0693 · σ<sup>f</sup>

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_10A.svg)**a** 10A · 2.0000\
−0.5838 · σ

(b, e)

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_16A.svg)**e** 16A · 0.0000\
−0.2899 · π

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_12A.svg)**b** 12A · 2.0000\
−0.5025 · π

(c, d)

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_17A.svg)**d** 17A · 0.0007\
−0.2436 · π

![acrolein, BH\&HLYP (6,6), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_66_S2_15A.svg)**c** 15A · 1.9993\
−0.3892 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88_S1.py.txt)

(a, h)

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_19A.svg)**h** 19A · 0.0000\
−0.0974 · σ<sup>f</sup>

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_11A.svg)**a** 11A · 2.0000\
−0.5693 · σ

(b, g)

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_18A.svg)**g** 18A · 0.0000\
−0.1526 · σ

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_13A.svg)**b** 13A · 2.0000\
−0.5085 · σ

(c, f)

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_16A.svg)**f** 16A · 0.0003\
−0.3341 · π

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_15A.svg)**c** 15A · 1.9997\
−0.3951 · π

(d, e)

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_17A.svg)**e** 17A · 0.0000\
−0.2970 · π

![acrolein, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S1_14A.svg)**d** 14A · 2.0000\
−0.4101 · σ

S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88_S2.py.txt)

(a, h)

![acrolein, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.0863 · σ<sup>f</sup>

![acrolein, BH\&HLYP (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_9A.svg)**a** 9A · 2.0000\
−0.6087 · σ

(b, g)

![acrolein, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_19A.svg)**g** 19A · 0.0000\
−0.0846 · σ<sup>f</sup>

![acrolein, BH\&HLYP (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_10A.svg)**b** 10A · 2.0000\
−0.6081 · σ

(c, f)

![acrolein, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_17A.svg)**f** 17A · 0.0000\
−0.1327 · π

![acrolein, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_13A.svg)**c** 13A · 2.0000\
−0.5048 · π

(d, e)

![acrolein, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_16A.svg)**e** 16A · 0.0007\
−0.2045 · π

![acrolein, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_S2_14A.svg)**d** 14A · 1.9993\
−0.4137 · π

**T2**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88.py.txt)

(a, h)

![acrolein, BH\&HLYP (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_18A.svg)**h** 18A · 0.0000\
−0.0863 · σ<sup>f</sup>

![acrolein, BH\&HLYP (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_9A.svg)**a** 9A · 2.0000\
−0.6145 · σ

(b, g)

![acrolein, BH\&HLYP (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_19A.svg)**g** 19A · 0.0000\
−0.0845 · σ<sup>f</sup>

![acrolein, BH\&HLYP (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_10A.svg)**b** 10A · 2.0000\
−0.6123 · σ

(c, f)

![acrolein, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_17A.svg)**f** 17A · 0.0000\
−0.1308 · π

![acrolein, BH\&HLYP (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_13A.svg)**c** 13A · 2.0000\
−0.5099 · π

(d, e)

![acrolein, BH\&HLYP (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_16A.svg)**e** 16A · 0.0005\
−0.2086 · π

![acrolein, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/bh_88_15A.svg)**d** 15A · 1.9995\
−0.4135 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_22.py.txt)

(a, b)

![acrolein, M08-SO (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_22_16A.svg)**b** 16A · 0.0000\
−0.2098 · π

![acrolein, M08-SO (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_22_14A.svg)**a** 14A · 2.0000\
−0.3769 · σ

S2, T2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_22_S2.py.txt)

(a, b)

![acrolein, M08-SO (2,2), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_22_S2_16A.svg)**b** 16A · 0.0007\
−0.1901 · π

![acrolein, M08-SO (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_22_S2_14A.svg)**a** 14A · 1.9993\
−0.3864 · π

### M08-SO, (4,4)

**S1**, **T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44.py.txt)

(a, d)

![acrolein, M08-SO (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_17A.svg)**d** 17A · 0.0000\
−0.1489 · π

![acrolein, M08-SO (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_14A.svg)**a** 14A · 2.0000\
−0.3817 · π

(b, c)

![acrolein, M08-SO (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_16A.svg)**c** 16A · 0.0000\
−0.2258 · π

![acrolein, M08-SO (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_15A.svg)**b** 15A · 2.0000\
−0.3778 · σ

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44_S2.py.txt)

(a, d)

![acrolein, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_S2_17A.svg)**d** 17A · 0.0001\
−0.1304 · π

![acrolein, M08-SO (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_S2_14A.svg)**a** 14A · 1.9999\
−0.3768 · π

(b, c)

![acrolein, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_S2_16A.svg)**c** 16A · 0.0000\
−0.2107 · π

![acrolein, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_S2_15A.svg)**b** 15A · 2.0000\
−0.3758 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44_T2.py.txt)

(a, d)

![acrolein, M08-SO (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_T2_17A.svg)**d** 17A · 0.0000\
−0.0943 · π

![acrolein, M08-SO (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_T2_13A.svg)**a** 13A · 2.0000\
−0.4796 · π

(b, c)

![acrolein, M08-SO (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_T2_16A.svg)**c** 16A · 0.0001\
−0.1905 · π

![acrolein, M08-SO (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_44_T2_14A.svg)**b** 14A · 1.9999\
−0.3955 · π

### M08-SO, (6,6)

S1, **S2**, T1, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_66.py.txt)

(a, f)

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_16A.svg)**f** 16A · 0.0000\
−0.3159 · π

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_14A.svg)**a** 14A · 2.0000\
−0.4128 · σ

(b, e)

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_18A.svg)**e** 18A · 0.0000\
−0.0854 · σ<sup>f</sup>

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_12A.svg)**b** 12A · 2.0000\
−0.5184 · π

(c, d)

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_17A.svg)**d** 17A · 0.0000\
−0.2428 · π

![acrolein, M08-SO (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_66_15A.svg)**c** 15A · 2.0000\
−0.4074 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_88_S1.py.txt)

(a, h)

![acrolein, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_19A.svg)**h** 19A · 0.0000\
−0.1060 · σ<sup>f</sup>

![acrolein, M08-SO (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_11A.svg)**a** 11A · 2.0000\
−0.5659 · σ

(b, g)

![acrolein, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_18A.svg)**g** 18A · 0.0000\
−0.1650 · σ

![acrolein, M08-SO (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_13A.svg)**b** 13A · 2.0000\
−0.5091 · σ

(c, f)

![acrolein, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_16A.svg)**f** 16A · 0.0001\
−0.3359 · π

![acrolein, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_15A.svg)**c** 15A · 1.9999\
−0.4064 · π

(d, e)

![acrolein, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_17A.svg)**e** 17A · 0.0000\
−0.3006 · π

![acrolein, M08-SO (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_S1_14A.svg)**d** 14A · 2.0000\
−0.4099 · σ

S2, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_88.py.txt)

(a, h)

![acrolein, M08-SO (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_18A.svg)**h** 18A · 0.0000\
−0.1073 · σ<sup>f</sup>

![acrolein, M08-SO (8,8), S2 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_9A.svg)**a** 9A · 2.0000\
−0.6148 · σ

(b, g)

![acrolein, M08-SO (8,8), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_19A.svg)**g** 19A · 0.0000\
−0.0919 · σ<sup>f</sup>

![acrolein, M08-SO (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_10A.svg)**b** 10A · 2.0000\
−0.6123 · σ

(c, f)

![acrolein, M08-SO (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_17A.svg)**f** 17A · 0.0000\
−0.1498 · π

![acrolein, M08-SO (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_12A.svg)**c** 12A · 2.0000\
−0.5237 · π

(d, e)

![acrolein, M08-SO (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_16A.svg)**e** 16A · 0.0002\
−0.2226 · π

![acrolein, M08-SO (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/m08_88_15A.svg)**d** 15A · 1.9998\
−0.4233 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22.py.txt)

(a, b)

![acrolein, ωB97X (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_16A.svg)**b** 16A · 0.0000\
−0.2419 · π

![acrolein, ωB97X (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_14A.svg)**a** 14A · 2.0000\
−0.4022 · σ

S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22_S2.py.txt)

(a, b)

![acrolein, ωB97X (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_S2_16A.svg)**b** 16A · 0.0011\
−0.2232 · π

![acrolein, ωB97X (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_S2_14A.svg)**a** 14A · 1.9989\
−0.4232 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22_T2.py.txt)

(a, b)

![acrolein, ωB97X (2,2), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_T2_16A.svg)**b** 16A · 0.0007\
−0.2084 · π

![acrolein, ωB97X (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_22_T2_14A.svg)**a** 14A · 1.9993\
−0.4113 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_44_S1.py.txt)

(a, d)

![acrolein, ωB97X (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_S1_17A.svg)**d** 17A · 0.0001\
−0.1600 · π

![acrolein, ωB97X (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_S1_14A.svg)**a** 14A · 1.9999\
−0.4123 · π

(b, c)

![acrolein, ωB97X (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_S1_16A.svg)**c** 16A · 0.0000\
−0.2402 · π

![acrolein, ωB97X (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_S1_15A.svg)**b** 15A · 2.0000\
−0.3991 · σ

S2, **T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_44.py.txt)

(a, d)

![acrolein, ωB97X (4,4), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_17A.svg)**d** 17A · 0.0000\
−0.1206 · π

![acrolein, ωB97X (4,4), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_12A.svg)**a** 12A · 2.0000\
−0.5134 · π

(b, c)

![acrolein, ωB97X (4,4), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_16A.svg)**c** 16A · 0.0002\
−0.2249 · π

![acrolein, ωB97X (4,4), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_44_14A.svg)**b** 14A · 1.9998\
−0.4269 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_66.py.txt)

(a, f)

![acrolein, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_16A.svg)**f** 16A · 0.0000\
−0.3503 · π

![acrolein, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_14A.svg)**a** 14A · 2.0000\
−0.4426 · σ

(b, e)

![acrolein, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_18A.svg)**e** 18A · 0.0000\
−0.0833 · σ<sup>f</sup>

![acrolein, ωB97X (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_12A.svg)**b** 12A · 2.0000\
−0.5542 · π

(c, d)

![acrolein, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_17A.svg)**d** 17A · 0.0000\
−0.2862 · π

![acrolein, ωB97X (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_15A.svg)**c** 15A · 2.0000\
−0.4425 · π

S2, T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_66_S2.py.txt)

(a, f)

![acrolein, ωB97X (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_18A.svg)**f** 18A · 0.0000\
−0.1192 · σ<sup>f</sup>

![acrolein, ωB97X (6,6), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_13A.svg)**a** 13A · 2.0000\
−0.5334 · σ

(b, e)

![acrolein, ωB97X (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_16A.svg)**e** 16A · 0.0000\
−0.2948 · π

![acrolein, ωB97X (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_12A.svg)**b** 12A · 2.0000\
−0.5414 · π

(c, d)

![acrolein, ωB97X (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_17A.svg)**d** 17A · 0.0004\
−0.2839 · π

![acrolein, ωB97X (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_66_S2_14A.svg)**c** 14A · 1.9996\
−0.4348 · π

### ωB97X, (8,8)

**S1**, **S2**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS85 (a→e), T_PPS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_88.py.txt)

(a, h)

![acrolein, ωB97X (8,8), S1 S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_19A.svg)**h** 19A · 0.0000\
−0.1125 · σ<sup>f</sup>

![acrolein, ωB97X (8,8), S1 S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_14A.svg)**a** 14A · 2.0000\
−0.4457 · σ

(b, g)

![acrolein, ωB97X (8,8), S1 S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_18A.svg)**g** 18A · 0.0000\
−0.1134 · σ<sup>f</sup>

![acrolein, ωB97X (8,8), S1 S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_13A.svg)**b** 13A · 2.0000\
−0.5167 · σ

(c, f)

![acrolein, ωB97X (8,8), S1 S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_17A.svg)**f** 17A · 0.0000\
−0.1825 · π

![acrolein, ωB97X (8,8), S1 S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_12A.svg)**c** 12A · 2.0000\
−0.5490 · π

(d, e)

![acrolein, ωB97X (8,8), S1 S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_16A.svg)**e** 16A · 0.0003\
−0.2404 · π

![acrolein, ωB97X (8,8), S1 S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_15A.svg)**d** 15A · 1.9997\
−0.4445 · π

**T1**, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_88_T1.py.txt)

(a, h)

![acrolein, ωB97X (8,8), T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_19A.svg)**h** 19A · 0.0000\
−0.1108 · σ<sup>f</sup>

![acrolein, ωB97X (8,8), T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_15A.svg)**a** 15A · 2.0000\
−0.4487 · σ

(b, g)

![acrolein, ωB97X (8,8), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_18A.svg)**g** 18A · 0.0000\
−0.1162 · σ<sup>f</sup>

![acrolein, ωB97X (8,8), T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_13A.svg)**b** 13A · 2.0000\
−0.5253 · σ

(c, f)

![acrolein, ωB97X (8,8), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_17A.svg)**f** 17A · 0.0000\
−0.1800 · π

![acrolein, ωB97X (8,8), T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_12A.svg)**c** 12A · 2.0000\
−0.5566 · π

(d, e)

![acrolein, ωB97X (8,8), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_16A.svg)**e** 16A · 0.0003\
−0.2497 · π

![acrolein, ωB97X (8,8), T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acrolein/wb_88_T1_14A.svg)**d** 14A · 1.9997\
−0.4521 · π

[← acetone](https://reksstudio.github.io/main/results/quest/quest3-acetone/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-acrolein) · [benzene →](https://reksstudio.github.io/main/results/quest/quest3-benzene/index.md)

## Linked files

[inputs/quest/quest3_acrolein_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22_S1.py.txt)

[inputs/quest/quest3_acrolein_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22.py.txt)

[inputs/quest/quest3_acrolein_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_22_T2.py.txt)

[inputs/quest/quest3_acrolein_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44.py.txt)

[inputs/quest/quest3_acrolein_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44_S2.py.txt)

[inputs/quest/quest3_acrolein_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_44_T2.py.txt)

[inputs/quest/quest3_acrolein_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_66.py.txt)

[inputs/quest/quest3_acrolein_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_66_S2.py.txt)

[inputs/quest/quest3_acrolein_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88_S1.py.txt)

[inputs/quest/quest3_acrolein_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88_S2.py.txt)

[inputs/quest/quest3_acrolein_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_bh_88.py.txt)

[inputs/quest/quest3_acrolein_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_22.py.txt)

[inputs/quest/quest3_acrolein_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_22_S2.py.txt)

[inputs/quest/quest3_acrolein_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44.py.txt)

[inputs/quest/quest3_acrolein_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44_S2.py.txt)

[inputs/quest/quest3_acrolein_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_44_T2.py.txt)

[inputs/quest/quest3_acrolein_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_66.py.txt)

[inputs/quest/quest3_acrolein_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_88_S1.py.txt)

[inputs/quest/quest3_acrolein_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_m08_88.py.txt)

[inputs/quest/quest3_acrolein_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22.py.txt)

[inputs/quest/quest3_acrolein_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22_S2.py.txt)

[inputs/quest/quest3_acrolein_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_22_T2.py.txt)

[inputs/quest/quest3_acrolein_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_44_S1.py.txt)

[inputs/quest/quest3_acrolein_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_44.py.txt)

[inputs/quest/quest3_acrolein_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_66.py.txt)

[inputs/quest/quest3_acrolein_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_66_S2.py.txt)

[inputs/quest/quest3_acrolein_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_88.py.txt)

[inputs/quest/quest3_acrolein_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_acrolein_wb_88_T1.py.txt)
