# triazine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-triazine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# triazine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![triazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_triazine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>1</sub>′′ 4.72 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.941 | +0.221 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.772** | **+0.053** | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 4.963 | +0.243 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.944 | +0.224 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.875 | +0.155 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.739** | **+0.019** | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.794 | +0.074 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.152 | +0.432 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.870 | +0.150 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.808** | **+0.088** | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.833 | +0.113 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.073 | +0.353 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub>′′ 4.75 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.007 | +0.257 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.812 | +0.062 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.767** | **+0.017** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.254 | +0.504 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.909 | +0.159 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **4.731** | **−0.019** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.841 | +0.091 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.367 | +0.617 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.919 | +0.169 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **4.736** | **−0.014** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.830 | +0.080 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.194 | +0.444 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: A<sub>2</sub>′′ 4.33 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.472 | +0.142 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.508 | +0.178 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.336** | **+0.006** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.796 | +0.466 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.666 | +0.336 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **4.479** | **+0.149** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.489 | +0.159 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.076 | +0.746 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.626 | +0.296 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **4.436** | **+0.106** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.439 | +0.109 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.823 | +0.493 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: E′′ 4.51 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 4.708 | +0.198 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.553** | **+0.043** | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 4.667 | +0.157 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.557 | +0.047 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.693 | +0.183 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.534** | **+0.024** | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.560 | +0.050 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.940 | +0.430 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 4.626 | +0.116 | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.606 | +0.096 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.547** | **+0.037** | B<sub>1</sub><sup>a</sup> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.904 | +0.394 | A<sub>2</sub><sup>a</sup> | n→π<sup>\*</sup> |

<sup>a</sup> SSR irrep in the abelian subgroup, consistent with the TBE irrep by the correlation D<sub>3h</sub> → C<sub>2v</sub>.

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22.py.txt)

(a, b)

![triazine, BH\&HLYP (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.1619 · π

![triazine, BH\&HLYP (2,2), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_20A.svg)**a** 20A · 2.0000\
−0.3777 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_S2.py.txt)

(a, b)

![triazine, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1634 · π

![triazine, BH\&HLYP (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3758 · σ

T1

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_T1.py.txt)

(a, b)

![triazine, BH\&HLYP (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_T1_22A.svg)**b** 22A · 0.0000\
−0.1706 · π

![triazine, BH\&HLYP (2,2), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_T1_20A.svg)**a** 20A · 2.0000\
−0.3901 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_T2.py.txt)

(a, b)

![triazine, BH\&HLYP (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_T2_22A.svg)**b** 22A · 0.0000\
−0.1634 · π

![triazine, BH\&HLYP (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_22_T2_20A.svg)**a** 20A · 2.0000\
−0.3758 · σ

### BH\&HLYP, (4,4)

**S1**, **T2**

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_44.py.txt)

(a, d)

![triazine, BH\&HLYP (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_22A.svg)**d** 22A · 0.0000\
−0.1785 · π

![triazine, BH\&HLYP (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_20A.svg)**a** 20A · 2.0000\
−0.3906 · σ

(b, c)

![triazine, BH\&HLYP (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_23A.svg)**c** 23A · 0.0000\
−0.1690 · π

![triazine, BH\&HLYP (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_21A.svg)**b** 21A · 2.0000\
−0.3646 · σ

S2, T1

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_44_S2.py.txt)

(a, d)

![triazine, BH\&HLYP (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1692 · π

![triazine, BH\&HLYP (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_S2_20A.svg)**a** 20A · 2.0000\
−0.3876 · σ

(b, c)

![triazine, BH\&HLYP (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_S2_22A.svg)**c** 22A · 0.0000\
−0.1824 · π

![triazine, BH\&HLYP (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3639 · σ

### BH\&HLYP, (6,6)

S1, T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_66_S1.py.txt)

(a, f)

![triazine, BH\&HLYP (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_24A.svg)**f** 24A · 0.0000\
−0.1029 · π

![triazine, BH\&HLYP (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_21A.svg)**a** 21A · 2.0000\
−0.3671 · σ

(b, e)

![triazine, BH\&HLYP (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_23A.svg)**e** 23A · 0.0000\
−0.1916 · π

![triazine, BH\&HLYP (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_20A.svg)**b** 20A · 2.0000\
−0.3885 · σ

(c, d)

![triazine, BH\&HLYP (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_22A.svg)**d** 22A · 0.0002\
−0.2489 · π

![triazine, BH\&HLYP (6,6), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_S1_18A.svg)**c** 18A · 1.9998\
−0.4244 · π

**S2**, **T1**

SA: PPS1, OSS2 (b→e); triplet configuration T_PPS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_66.py.txt)

(a, f)

![triazine, BH\&HLYP (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.1086 · π

![triazine, BH\&HLYP (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_21A.svg)**a** 21A · 2.0000\
−0.3676 · σ

(b, e)

![triazine, BH\&HLYP (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_23A.svg)**e** 23A · 0.0000\
−0.1859 · π

![triazine, BH\&HLYP (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_20A.svg)**b** 20A · 2.0000\
−0.3957 · σ

(c, d)

![triazine, BH\&HLYP (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_22A.svg)**d** 22A · 0.0002\
−0.2585 · π

![triazine, BH\&HLYP (6,6), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_66_18A.svg)**c** 18A · 1.9998\
−0.4082 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_88.py.txt)

(a, h)

![triazine, BH\&HLYP (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0862 · σ<sup>f</sup>

![triazine, BH\&HLYP (8,8), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_17A.svg)**a** 17A · 2.0000\
−0.5052 · σ

(b, g)

![triazine, BH\&HLYP (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_22A.svg)**g** 22A · 0.0002\
−0.3673 · π

![triazine, BH\&HLYP (8,8), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_18A.svg)**b** 18A · 1.9998\
−0.4397 · π

(c, f)

![triazine, BH\&HLYP (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_24A.svg)**f** 24A · 0.0000\
−0.2217 · π

![triazine, BH\&HLYP (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_19A.svg)**c** 19A · 2.0000\
−0.4227 · π

(d, e)

![triazine, BH\&HLYP (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_23A.svg)**e** 23A · 0.0000\
−0.2442 · π

![triazine, BH\&HLYP (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_20A.svg)**d** 20A · 2.0000\
−0.4088 · σ

S2, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_88_S2.py.txt)

(a, h)

![triazine, BH\&HLYP (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0688 · σ<sup>f</sup>

![triazine, BH\&HLYP (8,8), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_16A.svg)**a** 16A · 2.0000\
−0.5343 · σ

(b, g)

![triazine, BH\&HLYP (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_24A.svg)**g** 24A · 0.0000\
−0.2317 · π

![triazine, BH\&HLYP (8,8), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_18A.svg)**b** 18A · 2.0000\
−0.4355 · π

(c, f)

![triazine, BH\&HLYP (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_22A.svg)**f** 22A · 0.0002\
−0.3600 · π

![triazine, BH\&HLYP (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_19A.svg)**c** 19A · 1.9998\
−0.4275 · π

(d, e)

![triazine, BH\&HLYP (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_23A.svg)**e** 23A · 0.0000\
−0.2636 · π

![triazine, BH\&HLYP (8,8), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/bh_88_S2_20A.svg)**d** 20A · 2.0000\
−0.4070 · σ

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_22.py.txt)

(a, b)

![triazine, M08-SO (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1723 · π

![triazine, M08-SO (2,2), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_22_20A.svg)**a** 20A · 2.0000\
−0.3791 · σ

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_22_S2.py.txt)

(a, b)

![triazine, M08-SO (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1752 · π

![triazine, M08-SO (2,2), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3778 · σ

### M08-SO, (4,4)

**S1**, **T2**

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_44.py.txt)

(a, d)

![triazine, M08-SO (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_22A.svg)**d** 22A · 0.0000\
−0.1880 · π

![triazine, M08-SO (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_20A.svg)**a** 20A · 2.0000\
−0.3896 · σ

(b, c)

![triazine, M08-SO (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_23A.svg)**c** 23A · 0.0000\
−0.1790 · π

![triazine, M08-SO (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3677 · σ

**S2**, **T1**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_44_S2.py.txt)

(a, d)

![triazine, M08-SO (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1805 · π

![triazine, M08-SO (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_S2_20A.svg)**a** 20A · 2.0000\
−0.3873 · σ

(b, c)

![triazine, M08-SO (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_S2_22A.svg)**c** 22A · 0.0000\
−0.1924 · π

![triazine, M08-SO (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3684 · σ

### M08-SO, (6,6)

S1, T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_66.py.txt)

(a, f)

![triazine, M08-SO (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.1106 · π

![triazine, M08-SO (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_21A.svg)**a** 21A · 2.0000\
−0.3707 · σ

(b, e)

![triazine, M08-SO (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_23A.svg)**e** 23A · 0.0000\
−0.2017 · π

![triazine, M08-SO (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_20A.svg)**b** 20A · 2.0000\
−0.3900 · σ

(c, d)

![triazine, M08-SO (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2576 · π

![triazine, M08-SO (6,6), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_18A.svg)**c** 18A · 2.0000\
−0.4360 · π

S2, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_66_S2.py.txt)

(a, f)

![triazine, M08-SO (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1162 · π

![triazine, M08-SO (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_21A.svg)**a** 21A · 2.0000\
−0.3779 · σ

(b, e)

![triazine, M08-SO (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_23A.svg)**e** 23A · 0.0000\
−0.2006 · π

![triazine, M08-SO (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_20A.svg)**b** 20A · 2.0000\
−0.3849 · σ

(c, d)

![triazine, M08-SO (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2660 · π

![triazine, M08-SO (6,6), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_66_S2_18A.svg)**c** 18A · 2.0000\
−0.4275 · π

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_88.py.txt)

(a, h)

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0785 · σ<sup>f</sup>

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_16A.svg)**a** 16A · 2.0000\
−0.5322 · σ

(b, g)

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_22A.svg)**g** 22A · 0.0000\
−0.3552 · π

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_18A.svg)**b** 18A · 2.0000\
−0.4467 · π

(c, f)

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_24A.svg)**f** 24A · 0.0000\
−0.2157 · π

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_19A.svg)**c** 19A · 2.0000\
−0.4429 · π

(d, e)

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_23A.svg)**e** 23A · 0.0000\
−0.2594 · π

![triazine, M08-SO (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/m08_88_20A.svg)**d** 20A · 2.0000\
−0.4021 · σ

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22.py.txt)

(a, b)

![triazine, ωB97X (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.2072 · π

![triazine, ωB97X (2,2), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_20A.svg)**a** 20A · 2.0000\
−0.4104 · σ

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22_S2.py.txt)

(a, b)

![triazine, ωB97X (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.2097 · π

![triazine, ωB97X (2,2), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_S2_20A.svg)**a** 20A · 2.0000\
−0.4085 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22_T2.py.txt)

(a, b)

![triazine, ωB97X (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_T2_22A.svg)**b** 22A · 0.0000\
−0.2097 · π

![triazine, ωB97X (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_22_T2_20A.svg)**a** 20A · 2.0000\
−0.4085 · σ

### ωB97X, (4,4)

**S1**, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_44.py.txt)

(a, d)

![triazine, ωB97X (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_23A.svg)**d** 23A · 0.0000\
−0.2131 · π

![triazine, ωB97X (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_21A.svg)**a** 21A · 2.0000\
−0.3940 · σ

(b, c)

![triazine, ωB97X (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_22A.svg)**c** 22A · 0.0000\
−0.2198 · π

![triazine, ωB97X (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_20A.svg)**b** 20A · 2.0000\
−0.4182 · σ

**S2**, **T1**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_44_S2.py.txt)

(a, d)

![triazine, ωB97X (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_S2_23A.svg)**d** 23A · 0.0000\
−0.2144 · π

![triazine, ωB97X (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_S2_20A.svg)**a** 20A · 2.0000\
−0.4188 · σ

(b, c)

![triazine, ωB97X (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2240 · π

![triazine, ωB97X (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3984 · σ

### ωB97X, (6,6)

S1, **T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_66.py.txt)

(a, f)

![triazine, ωB97X (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.1391 · π

![triazine, ωB97X (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_21A.svg)**a** 21A · 2.0000\
−0.4007 · σ

(b, e)

![triazine, ωB97X (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_23A.svg)**e** 23A · 0.0000\
−0.2337 · π

![triazine, ωB97X (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_20A.svg)**b** 20A · 2.0000\
−0.4199 · σ

(c, d)

![triazine, ωB97X (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_22A.svg)**d** 22A · 0.0001\
−0.2862 · π

![triazine, ωB97X (6,6), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_18A.svg)**c** 18A · 1.9999\
−0.4687 · π

S2, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_66_S2.py.txt)

(a, f)

![triazine, ωB97X (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1433 · π

![triazine, ωB97X (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_21A.svg)**a** 21A · 2.0000\
−0.4072 · σ

(b, e)

![triazine, ωB97X (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_23A.svg)**e** 23A · 0.0000\
−0.2338 · π

![triazine, ωB97X (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_20A.svg)**b** 20A · 2.0000\
−0.4163 · σ

(c, d)

![triazine, ωB97X (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_22A.svg)**d** 22A · 0.0001\
−0.2946 · π

![triazine, ωB97X (6,6), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_66_S2_18A.svg)**c** 18A · 1.9999\
−0.4603 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_88.py.txt)

(a, h)

![triazine, ωB97X (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.1153 · σ<sup>f</sup>

![triazine, ωB97X (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_20A.svg)**a** 20A · 2.0000\
−0.4316 · σ

(b, g)

![triazine, ωB97X (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_24A.svg)**g** 24A · 0.0000\
−0.2599 · π

![triazine, ωB97X (8,8), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_14A.svg)**b** 14A · 2.0000\
−0.6092 · π

(c, f)

![triazine, ωB97X (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_22A.svg)**f** 22A · 0.0001\
−0.4086 · π

![triazine, ωB97X (8,8), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_18A.svg)**c** 18A · 1.9999\
−0.4808 · π

(d, e)

![triazine, ωB97X (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_23A.svg)**e** 23A · 0.0000\
−0.2907 · π

![triazine, ωB97X (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_19A.svg)**d** 19A · 2.0000\
−0.4665 · π

S2, T1

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_88_S2.py.txt)

(a, h)

![triazine, ωB97X (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_25A.svg)**h** 25A · 0.0000\
−0.1156 · σ<sup>f</sup>

![triazine, ωB97X (8,8), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_20A.svg)**a** 20A · 2.0000\
−0.4315 · σ

(b, g)

![triazine, ωB97X (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_24A.svg)**g** 24A · 0.0000\
−0.2583 · π

![triazine, ωB97X (8,8), S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_14A.svg)**b** 14A · 2.0000\
−0.6092 · π

(c, f)

![triazine, ωB97X (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_23A.svg)**f** 23A · 0.0001\
−0.3003 · π

![triazine, ωB97X (8,8), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_18A.svg)**c** 18A · 1.9999\
−0.4750 · π

(d, e)

![triazine, ωB97X (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_22A.svg)**e** 22A · 0.0001\
−0.3977 · π

![triazine, ωB97X (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_triazine/wb_88_S2_19A.svg)**d** 19A · 1.9999\
−0.4720 · π

[← thiopropynal](https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-triazine) · [azanaphthalene →](https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/index.md)

## Linked files

[inputs/quest/quest3_triazine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22.py.txt)

[inputs/quest/quest3_triazine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_S2.py.txt)

[inputs/quest/quest3_triazine_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_T1.py.txt)

[inputs/quest/quest3_triazine_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_22_T2.py.txt)

[inputs/quest/quest3_triazine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_44.py.txt)

[inputs/quest/quest3_triazine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_44_S2.py.txt)

[inputs/quest/quest3_triazine_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_66_S1.py.txt)

[inputs/quest/quest3_triazine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_66.py.txt)

[inputs/quest/quest3_triazine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_88.py.txt)

[inputs/quest/quest3_triazine_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_bh_88_S2.py.txt)

[inputs/quest/quest3_triazine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_22.py.txt)

[inputs/quest/quest3_triazine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_22_S2.py.txt)

[inputs/quest/quest3_triazine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_44.py.txt)

[inputs/quest/quest3_triazine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_44_S2.py.txt)

[inputs/quest/quest3_triazine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_66.py.txt)

[inputs/quest/quest3_triazine_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_66_S2.py.txt)

[inputs/quest/quest3_triazine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_m08_88.py.txt)

[inputs/quest/quest3_triazine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22.py.txt)

[inputs/quest/quest3_triazine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22_S2.py.txt)

[inputs/quest/quest3_triazine_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_22_T2.py.txt)

[inputs/quest/quest3_triazine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_44.py.txt)

[inputs/quest/quest3_triazine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_44_S2.py.txt)

[inputs/quest/quest3_triazine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_66.py.txt)

[inputs/quest/quest3_triazine_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_66_S2.py.txt)

[inputs/quest/quest3_triazine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_88.py.txt)

[inputs/quest/quest3_triazine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_triazine_wb_88_S2.py.txt)
