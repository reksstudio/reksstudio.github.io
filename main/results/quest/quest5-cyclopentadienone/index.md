# cyclopentadienone — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyclopentadienone

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyclopentadienone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_cyclopentadienone.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>2</sub> 2.94 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.732 | −0.208 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.038** | **+0.098** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.531 | +0.591 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.207 | +0.267 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.767 | −0.173 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **2.949** | **+0.009** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.373 | +0.433 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.074 | +0.134 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **2.803** | **−0.137** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 2.590 | −0.350 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.147 | +0.207 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 3.126 | +0.186 | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 3.58 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.185 | −0.395 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 3.623 | +0.043 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.849 | +0.269 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.562** | **−0.018** | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.111 | −0.469 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.531 | −0.049 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.726 | +0.146 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.596** | **+0.016** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.160 | −0.420 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.595** | **+0.015** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.780 | +0.200 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.616 | +0.036 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 2.29 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 2.034 | −0.256 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **2.264** | **−0.026** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 2.418 | +0.128 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 2.078 | −0.212 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 2.208 | −0.082 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 2.412 | +0.122 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 2.512 | +0.222 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **2.277** | **−0.013** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 2.172 | −0.118 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 2.375 | +0.085 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 2.450 | +0.160 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **2.228** | **−0.062** | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>2</sub> 2.65 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.346 | −0.304 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.648** | **−0.002** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.131 | +0.481 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 2.785 | +0.135 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.503 | −0.147 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **2.675** | **+0.025** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.105 | +0.455 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 2.777 | +0.127 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.419 | −0.231 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 2.227 | −0.423 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.747 | +0.097 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t2) | **2.712** | **+0.062** | A<sub>2</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_22.py.txt)

(a, b)

![cyclopentadienone, BH\&HLYP (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_22_22A.svg)**b** 22A · 0.0000\
−0.2305 · π

![cyclopentadienone, BH\&HLYP (2,2), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_22_20A.svg)**a** 20A · 2.0000\
−0.3676 · σ

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_22_S2.py.txt)

(a, b)

![cyclopentadienone, BH\&HLYP (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_22_S2_22A.svg)**b** 22A · 0.0001\
−0.1941 · π

![cyclopentadienone, BH\&HLYP (2,2), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_22_S2_21A.svg)**a** 21A · 1.9999\
−0.3085 · π

### BH\&HLYP, (4,4)

**S1**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_44.py.txt)

(a, d)

![cyclopentadienone, BH\&HLYP (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_22A.svg)**d** 22A · 0.0000\
−0.2515 · π

![cyclopentadienone, BH\&HLYP (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_20A.svg)**a** 20A · 2.0000\
−0.3635 · σ

(b, c)

![cyclopentadienone, BH\&HLYP (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_23A.svg)**c** 23A · 0.0000\
−0.0442 · π

![cyclopentadienone, BH\&HLYP (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_21A.svg)**b** 21A · 2.0000\
−0.3019 · π

S2, **T1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_44_T1.py.txt)

(a, d)

![cyclopentadienone, BH\&HLYP (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_T1_23A.svg)**d** 23A · 0.0000\
−0.0470 · π

![cyclopentadienone, BH\&HLYP (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_T1_19A.svg)**a** 19A · 2.0000\
−0.4009 · π

(b, c)

![cyclopentadienone, BH\&HLYP (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1936 · π

![cyclopentadienone, BH\&HLYP (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_44_T1_21A.svg)**b** 21A · 2.0000\
−0.3067 · π

### BH\&HLYP, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_66.py.txt)

(a, f)

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_22A.svg)**f** 22A · 0.0000\
−0.2148 · π

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_20A.svg)**a** 20A · 2.0000\
−0.3504 · σ

(b, e)

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_24A.svg)**e** 24A · 0.0000\
−0.0483 · π

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_19A.svg)**b** 19A · 2.0000\
−0.4107 · π

(c, d)

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_23A.svg)**d** 23A · 0.0000\
−0.0693 · π

![cyclopentadienone, BH\&HLYP (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_21A.svg)**c** 21A · 2.0000\
−0.3138 · π

S2, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_66_S2.py.txt)

(a, f)

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0491 · π

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_17A.svg)**a** 17A · 2.0000\
−0.4988 · π

(b, e)

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_23A.svg)**e** 23A · 0.0000\
−0.0503 · π

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_19A.svg)**b** 19A · 2.0000\
−0.4051 · π

(c, d)

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2025 · π

![cyclopentadienone, BH\&HLYP (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3066 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS7 (c→e); triplet configuration T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88_S1.py.txt)

(a, h)

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_23A.svg)**h** 23A · 0.0000\
−0.2291 · π

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_16A.svg)**a** 16A · 2.0000\
−0.5339 · π

(b, g)

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_24A.svg)**g** 24A · 0.0000\
−0.1847 · π

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_19A.svg)**b** 19A · 2.0000\
−0.4252 · π

(c, f)

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_25A.svg)**f** 25A · 0.0000\
−0.0910 · σ<sup>f</sup>

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_20A.svg)**c** 20A · 2.0000\
−0.4021 · σ

(d, e)

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_22A.svg)**e** 22A · 0.0000\
−0.2995 · π

![cyclopentadienone, BH\&HLYP (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_S1_21A.svg)**d** 21A · 2.0000\
−0.3106 · π

**S2**

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88.py.txt)

(a, h)

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_24A.svg)**h** 24A · 0.0000\
−0.2301 · π

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_17A.svg)**a** 17A · 2.0000\
−0.5008 · π

(b, g)

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_25A.svg)**g** 25A · 0.0000\
−0.0472 · σ<sup>f</sup>

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_18A.svg)**b** 18A · 2.0000\
−0.4822 · σ

(c, f)

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_23A.svg)**f** 23A · 0.0000\
−0.2564 · π

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_19A.svg)**c** 19A · 2.0000\
−0.4120 · π

(d, e)

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_22A.svg)**e** 22A · 0.0001\
−0.2657 · π

![cyclopentadienone, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_21A.svg)**d** 21A · 1.9999\
−0.3406 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88_T1.py.txt)

(a, h)

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_24A.svg)**h** 24A · 0.0000\
−0.2254 · π

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_17A.svg)**a** 17A · 2.0000\
−0.5120 · π

(b, g)

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_25A.svg)**g** 25A · 0.0000\
−0.0470 · σ<sup>f</sup>

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_18A.svg)**b** 18A · 2.0000\
−0.4883 · σ

(c, f)

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_23A.svg)**f** 23A · 0.0000\
−0.2559 · π

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_19A.svg)**c** 19A · 2.0000\
−0.4233 · π

(d, e)

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_22A.svg)**e** 22A · 0.0000\
−0.2959 · π

![cyclopentadienone, BH\&HLYP (8,8), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/bh_88_T1_21A.svg)**d** 21A · 2.0000\
−0.3402 · π

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_22.py.txt)

(a, b)

![cyclopentadienone, M08-SO (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_22_22A.svg)**b** 22A · 0.0000\
−0.2403 · π

![cyclopentadienone, M08-SO (2,2), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_22_20A.svg)**a** 20A · 2.0000\
−0.3697 · σ

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_22_S2.py.txt)

(a, b)

![cyclopentadienone, M08-SO (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.2107 · π

![cyclopentadienone, M08-SO (2,2), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3216 · π

### M08-SO, (4,4)

**S1**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_44.py.txt)

(a, d)

![cyclopentadienone, M08-SO (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_22A.svg)**d** 22A · 0.0000\
−0.2591 · π

![cyclopentadienone, M08-SO (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_20A.svg)**a** 20A · 2.0000\
−0.3688 · σ

(b, c)

![cyclopentadienone, M08-SO (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_23A.svg)**c** 23A · 0.0000\
−0.0634 · π

![cyclopentadienone, M08-SO (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3166 · π

S2, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_44_S2.py.txt)

(a, d)

![cyclopentadienone, M08-SO (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_S2_23A.svg)**d** 23A · 0.0000\
−0.0680 · π

![cyclopentadienone, M08-SO (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4158 · π

(b, c)

![cyclopentadienone, M08-SO (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2112 · π

![cyclopentadienone, M08-SO (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3217 · π

### M08-SO, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_66.py.txt)

(a, f)

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_22A.svg)**f** 22A · 0.0000\
−0.2275 · π

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_20A.svg)**a** 20A · 2.0000\
−0.3584 · σ

(b, e)

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_24A.svg)**e** 24A · 0.0000\
−0.0657 · π

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_19A.svg)**b** 19A · 2.0000\
−0.4233 · π

(c, d)

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_23A.svg)**d** 23A · 0.0000\
−0.0882 · π

![cyclopentadienone, M08-SO (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_21A.svg)**c** 21A · 2.0000\
−0.3284 · π

S2, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_66_S2.py.txt)

(a, f)

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0654 · π

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_17A.svg)**a** 17A · 2.0000\
−0.5119 · π

(b, e)

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_23A.svg)**e** 23A · 0.0000\
−0.0684 · π

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_19A.svg)**b** 19A · 2.0000\
−0.4169 · π

(c, d)

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2203 · π

![cyclopentadienone, M08-SO (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3194 · π

### M08-SO, (8,8)

S1, T2

SA: PPS1, OSS7 (c→e); triplet configuration T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_88_S1.py.txt)

(a, h)

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_23A.svg)**h** 23A · 0.0000\
−0.2384 · π

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_14A.svg)**a** 14A · 2.0000\
−0.5432 · π

(b, g)

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_24A.svg)**g** 24A · 0.0000\
−0.1937 · π

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_19A.svg)**b** 19A · 2.0000\
−0.4348 · π

(c, f)

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_25A.svg)**f** 25A · 0.0000\
−0.1021 · σ<sup>f</sup>

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_20A.svg)**c** 20A · 2.0000\
−0.4025 · σ

(d, e)

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_22A.svg)**e** 22A · 0.0000\
−0.3058 · π

![cyclopentadienone, M08-SO (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_S1_21A.svg)**d** 21A · 2.0000\
−0.3240 · π

**S2**, **T1**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_88.py.txt)

(a, h)

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_24A.svg)**h** 24A · 0.0000\
−0.2260 · π

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_17A.svg)**a** 17A · 2.0000\
−0.5240 · π

(b, g)

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_25A.svg)**g** 25A · 0.0000\
−0.0554 · σ<sup>f</sup>

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_18A.svg)**b** 18A · 2.0000\
−0.4863 · σ

(c, f)

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_23A.svg)**f** 23A · 0.0000\
−0.2574 · π

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_19A.svg)**c** 19A · 2.0000\
−0.4344 · π

(d, e)

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_22A.svg)**e** 22A · 0.0000\
−0.3034 · π

![cyclopentadienone, M08-SO (8,8), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/m08_88_21A.svg)**d** 21A · 2.0000\
−0.3510 · π

### ωB97X, (2,2)

**S1**, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_22.py.txt)

(a, b)

![cyclopentadienone, ωB97X (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_22_22A.svg)**b** 22A · 0.0000\
−0.2740 · π

![cyclopentadienone, ωB97X (2,2), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_22_20A.svg)**a** 20A · 2.0000\
−0.3954 · σ

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_22_S2.py.txt)

(a, b)

![cyclopentadienone, ωB97X (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.2439 · π

![cyclopentadienone, ωB97X (2,2), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3599 · π

### ωB97X, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_44_S1.py.txt)

(a, d)

![cyclopentadienone, ωB97X (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_S1_22A.svg)**d** 22A · 0.0000\
−0.2844 · π

![cyclopentadienone, ωB97X (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_S1_20A.svg)**a** 20A · 2.0000\
−0.3871

(b, c)

![cyclopentadienone, ωB97X (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_S1_23A.svg)**c** 23A · 0.0000\
−0.0879 · π

![cyclopentadienone, ωB97X (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_S1_21A.svg)**b** 21A · 2.0000\
−0.3617

**S2**, T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_44.py.txt)

(a, d)

![cyclopentadienone, ωB97X (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_23A.svg)**d** 23A · 0.0000\
−0.0944 · π

![cyclopentadienone, ωB97X (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_19A.svg)**a** 19A · 2.0000\
−0.4488 · π

(b, c)

![cyclopentadienone, ωB97X (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_22A.svg)**c** 22A · 0.0000\
−0.2419 · π

![cyclopentadienone, ωB97X (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_44_21A.svg)**b** 21A · 2.0000\
−0.3569 · π

### ωB97X, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_66.py.txt)

(a, f)

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_22A.svg)**f** 22A · 0.0000\
−0.3157 · π

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_20A.svg)**a** 20A · 2.0000\
−0.4203 · σ

(b, e)

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_23A.svg)**e** 23A · 0.0000\
−0.1869 · π

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_14A.svg)**b** 14A · 2.0000\
−0.5699 · π

(c, d)

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_24A.svg)**d** 24A · 0.0000\
−0.1033 · π

![cyclopentadienone, ωB97X (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_19A.svg)**c** 19A · 2.0000\
−0.4610 · π

S2, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_66_S2.py.txt)

(a, f)

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0860 · π

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_17A.svg)**a** 17A · 2.0000\
−0.5437 · π

(b, e)

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_23A.svg)**e** 23A · 0.0000\
−0.0928 · π

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_19A.svg)**b** 19A · 2.0000\
−0.4470 · π

(c, d)

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2517 · π

![cyclopentadienone, ωB97X (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3534 · π

### ωB97X, (8,8)

S1, **T2**

SA: PPS1, OSS7 (c→e); triplet configuration T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_88_T2.py.txt)

(a, h)

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_23A.svg)**h** 23A · 0.0000\
−0.2732 · π

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_14A.svg)**a** 14A · 2.0000\
−0.5766 · π

(b, g)

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_24A.svg)**g** 24A · 0.0000\
−0.2322 · π

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_19A.svg)**b** 19A · 2.0000\
−0.4679 · π

(c, f)

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_25A.svg)**f** 25A · 0.0000\
−0.1146 · σ<sup>f</sup>

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_20A.svg)**c** 20A · 2.0000\
−0.4292 · σ

(d, e)

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_22A.svg)**e** 22A · 0.0000\
−0.3388 · π

![cyclopentadienone, ωB97X (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_T2_21A.svg)**d** 21A · 2.0000\
−0.3614 · π

S2, **T1**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_88.py.txt)

(a, h)

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_24A.svg)**h** 24A · 0.0000\
−0.2660 · π

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_17A.svg)**a** 17A · 2.0000\
−0.5583 · π

(b, g)

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_25A.svg)**g** 25A · 0.0000\
−0.0590 · σ<sup>f</sup>

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_18A.svg)**b** 18A · 2.0000\
−0.5239 · σ

(c, f)

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_23A.svg)**f** 23A · 0.0000\
−0.2949 · π

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_19A.svg)**c** 19A · 2.0000\
−0.4682 · π

(d, e)

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_22A.svg)**e** 22A · 0.0000\
−0.3394 · π

![cyclopentadienone, ωB97X (8,8), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienone/wb_88_21A.svg)**d** 21A · 2.0000\
−0.3893 · π

[← cyclopentadienethione](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-cyclopentadienone) · [diazirine →](https://reksstudio.github.io/main/results/quest/quest5-diazirine/index.md)

## Linked files

[inputs/quest/quest5_cyclopentadienone_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_22.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_44.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_44_T1.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_66.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88_S1.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88.py.txt)

[inputs/quest/quest5_cyclopentadienone_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_bh_88_T1.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_22.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_44.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_44_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_66.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_88_S1.py.txt)

[inputs/quest/quest5_cyclopentadienone_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_m08_88.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_22.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_44_S1.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_44.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_66.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_88_T2.py.txt)

[inputs/quest/quest5_cyclopentadienone_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienone_wb_88.py.txt)
