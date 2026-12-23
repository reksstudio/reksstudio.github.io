# naphthalene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-naphthalene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# naphthalene

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![naphthalene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_naphthalene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>3u</sub> 4.27 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.354 | +1.084 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.916 | +0.646 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.959 | +0.689 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.712** | **+0.442** | B<sub>3u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 5.354 | +1.084 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.889 | +0.619 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.923 | +0.653 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.744** | **+0.474** | B<sub>3u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 5.664 | +1.394 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 5.275 | +1.005 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.304 | +1.034 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **5.034** | **+0.764** | B<sub>3u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2u</sub> 4.90 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.886** | **−0.014** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.771 | −0.129 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.799 | −0.101 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.881 | −0.019 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.642 | −0.258 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.505 | −0.395 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.523 | −0.377 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-s2) | **4.691** | **−0.209** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.032 | +0.132 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.900** | **+0.000** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.866 | −0.034 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.918 | +0.018 | B<sub>2u</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2u</sub> 3.17 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.486 | +0.316 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 3.594 | +0.424 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.411 | +0.241 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.218** | **+0.048** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.585 | +0.415 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.707 | +0.537 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.502 | +0.332 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **3.266** | **+0.096** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.631 | +0.461 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 3.758 | +0.588 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.504 | +0.334 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **3.281** | **+0.111** | B<sub>2u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>3u</sub> 4.16 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t2) | **4.387** | **+0.227** | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.583 | +0.423 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.715 | +0.555 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.451 | +0.291 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.436** | **+0.276** | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.649 | +0.489 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.756 | +0.596 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t1) | 4.465 | +0.305 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.535** | **+0.375** | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 4.733 | +0.573 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.894 | +0.734 | B<sub>3u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 4.580 | +0.420 | B<sub>3u</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22_S1.py.txt)

(a, b)

![naphthalene, BH\&HLYP (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_S1_35A.svg)**b** 35A · 0.0000\
−0.0743 · π

![naphthalene, BH\&HLYP (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2635 · π

**S2**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22.py.txt)

(a, b)

![naphthalene, BH\&HLYP (2,2), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_35A.svg)**b** 35A · 0.0001\
−0.1033 · π

![naphthalene, BH\&HLYP (2,2), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_34A.svg)**a** 34A · 1.9999\
−0.2591 · π

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22_T2.py.txt)

(a, b)

![naphthalene, BH\&HLYP (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_T2_35A.svg)**b** 35A · 0.0000\
−0.1040 · π

![naphthalene, BH\&HLYP (2,2), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_22_T2_33A.svg)**a** 33A · 2.0000\
−0.2955 · π

### BH\&HLYP, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_44.py.txt)

(a, d)

![naphthalene, BH\&HLYP (4,4), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_36A.svg)**d** 36A · 0.0000\
−0.0858 · π

![naphthalene, BH\&HLYP (4,4), S1 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_33A.svg)**a** 33A · 2.0000\
−0.2931 · π

(b, c)

![naphthalene, BH\&HLYP (4,4), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_35A.svg)**c** 35A · 0.0000\
−0.1096 · π

![naphthalene, BH\&HLYP (4,4), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_34A.svg)**b** 34A · 2.0000\
−0.2642 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_44_S2.py.txt)

(a, d)

![naphthalene, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_S2_36A.svg)**d** 36A · 0.0000\
−0.0731 · π

![naphthalene, BH\&HLYP (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_S2_33A.svg)**a** 33A · 2.0000\
−0.2903 · π

(b, c)

![naphthalene, BH\&HLYP (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_S2_35A.svg)**c** 35A · 0.0001\
−0.0996 · π

![naphthalene, BH\&HLYP (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_44_S2_34A.svg)**b** 34A · 1.9999\
−0.2621 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_66.py.txt)

(a, f)

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0631 · π

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_32A.svg)**a** 32A · 2.0000\
−0.3410 · π

(b, e)

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_36A.svg)**e** 36A · 0.0000\
−0.0808 · π

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_33A.svg)**b** 33A · 2.0000\
−0.2953 · π

(c, d)

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_35A.svg)**d** 35A · 0.0001\
−0.1075 · π

![naphthalene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_66_34A.svg)**c** 34A · 1.9999\
−0.2631 · π

### BH\&HLYP, (8,8)

**S1**, **T1**, T2

SA: PPS1, OSS8 (d→f), OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_88.py.txt)

(a, h)

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_38A.svg)**h** 38A · 0.0000\
−0.0662 · π

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_31A.svg)**a** 31A · 2.0000\
−0.3941 · π

(b, g)

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_36A.svg)**g** 36A · 0.0000\
−0.1290 · π

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_32A.svg)**b** 32A · 2.0000\
−0.3465 · π

(c, f)

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_37A.svg)**f** 37A · 0.0000\
−0.1090 · π

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_33A.svg)**c** 33A · 2.0000\
−0.2998 · π

(d, e)

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_35A.svg)**e** 35A · 0.0001\
−0.1450 · π

![naphthalene, BH\&HLYP (8,8), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_34A.svg)**d** 34A · 1.9999\
−0.2712 · π

S2

SA: PPS2, OSS8 (d→f), OSS7 (c→e); triplet configurations T_PPS8 (d→f), T_PPS7 (c→e). Pairing scheme 1. [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_88_S2.py.txt)

(a, h)

![naphthalene, BH\&HLYP (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_38A.svg)**h** 38A · 0.0000\
−0.0658 · π

![naphthalene, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_31A.svg)**a** 31A · 2.0000\
−0.3899 · π

(b, g)

![naphthalene, BH\&HLYP (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_36A.svg)**g** 36A · 0.0000\
−0.1300 · π

![naphthalene, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_32A.svg)**b** 32A · 2.0000\
−0.3431 · π

(c, e)

![naphthalene, BH\&HLYP (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_35A.svg)**e** 35A · 0.0000\
−0.1359 · π

![naphthalene, BH\&HLYP (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_33A.svg)**c** 33A · 2.0000\
−0.2978 · π

(d, f)

![naphthalene, BH\&HLYP (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1003 · π

![naphthalene, BH\&HLYP (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/bh_88_S2_34A.svg)**d** 34A · 2.0000\
−0.2699 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22_S1.py.txt)

(a, b)

![naphthalene, M08-SO (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_S1_35A.svg)**b** 35A · 0.0000\
−0.0904 · π

![naphthalene, M08-SO (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_S1_34A.svg)**a** 34A · 2.0000\
−0.2797 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22_S2.py.txt)

(a, b)

![naphthalene, M08-SO (2,2), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_S2_35A.svg)**b** 35A · 0.0000\
−0.1233 · π

![naphthalene, M08-SO (2,2), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_S2_34A.svg)**a** 34A · 2.0000\
−0.2759 · π

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22.py.txt)

(a, b)

![naphthalene, M08-SO (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_35A.svg)**b** 35A · 0.0000\
−0.1200 · π

![naphthalene, M08-SO (2,2), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_22_33A.svg)**a** 33A · 2.0000\
−0.3109 · π

### M08-SO, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_44.py.txt)

(a, d)

![naphthalene, M08-SO (4,4), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1067 · π

![naphthalene, M08-SO (4,4), S1 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3103 · π

(b, c)

![naphthalene, M08-SO (4,4), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_35A.svg)**c** 35A · 0.0000\
−0.1292 · π

![naphthalene, M08-SO (4,4), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_34A.svg)**b** 34A · 2.0000\
−0.2813 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_44_S2.py.txt)

(a, d)

![naphthalene, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_S2_36A.svg)**d** 36A · 0.0000\
−0.0927 · π

![naphthalene, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_S2_33A.svg)**a** 33A · 2.0000\
−0.3070 · π

(b, c)

![naphthalene, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_S2_35A.svg)**c** 35A · 0.0000\
−0.1187 · π

![naphthalene, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_44_S2_34A.svg)**b** 34A · 2.0000\
−0.2790 · π

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_66.py.txt)

(a, f)

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_37A.svg)**f** 37A · 0.0000\
−0.0828 · π

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_32A.svg)**a** 32A · 2.0000\
−0.3570 · π

(b, e)

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_36A.svg)**e** 36A · 0.0000\
−0.0998 · π

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_33A.svg)**b** 33A · 2.0000\
−0.3118 · π

(c, d)

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_35A.svg)**d** 35A · 0.0000\
−0.1275 · π

![naphthalene, M08-SO (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_66_34A.svg)**c** 34A · 2.0000\
−0.2798 · π

### M08-SO, (8,8)

**S1**

SA: PPS1, OSS8 (d→f), OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88.py.txt)

(a, h)

![naphthalene, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_38A.svg)**h** 38A · 0.0000\
−0.0797 · π

![naphthalene, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_30A.svg)**a** 30A · 2.0000\
−0.4088 · π

(b, g)

![naphthalene, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_36A.svg)**g** 36A · 0.0000\
−0.1422 · π

![naphthalene, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_32A.svg)**b** 32A · 2.0000\
−0.3616 · π

(c, f)

![naphthalene, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_37A.svg)**f** 37A · 0.0000\
−0.1240 · π

![naphthalene, M08-SO (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_33A.svg)**c** 33A · 2.0000\
−0.3150 · π

(d, e)

![naphthalene, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_35A.svg)**e** 35A · 0.0000\
−0.1592 · π

![naphthalene, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_34A.svg)**d** 34A · 2.0000\
−0.2867 · π

**S2**

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88_S2.py.txt)

(a, h)

![naphthalene, M08-SO (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_38A.svg)**h** 38A · 0.0000\
−0.0808 · π

![naphthalene, M08-SO (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_29A.svg)**a** 29A · 2.0000\
−0.4137 · π

(b, g)

![naphthalene, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_36A.svg)**g** 36A · 0.0000\
−0.1359 · π

![naphthalene, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_32A.svg)**b** 32A · 2.0000\
−0.3641 · π

(c, f)

![naphthalene, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1254 · π

![naphthalene, M08-SO (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_33A.svg)**c** 33A · 2.0000\
−0.3228 · π

(d, e)

![naphthalene, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_35A.svg)**e** 35A · 0.0000\
−0.2213 · π

![naphthalene, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_S2_34A.svg)**d** 34A · 2.0000\
−0.2931 · π

**T1**, T2

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88_T1.py.txt)

(a, h)

![naphthalene, M08-SO (8,8), T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_38A.svg)**h** 38A · 0.0000\
−0.0825 · π

![naphthalene, M08-SO (8,8), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_29A.svg)**a** 29A · 2.0000\
−0.4094 · π

(b, g)

![naphthalene, M08-SO (8,8), T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_36A.svg)**g** 36A · 0.0000\
−0.1368 · π

![naphthalene, M08-SO (8,8), T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_32A.svg)**b** 32A · 2.0000\
−0.3589 · π

(c, f)

![naphthalene, M08-SO (8,8), T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_37A.svg)**f** 37A · 0.0000\
−0.1255 · π

![naphthalene, M08-SO (8,8), T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_33A.svg)**c** 33A · 2.0000\
−0.3198 · π

(d, e)

![naphthalene, M08-SO (8,8), T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_35A.svg)**e** 35A · 0.0000\
−0.1808 · π

![naphthalene, M08-SO (8,8), T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/m08_88_T1_34A.svg)**d** 34A · 2.0000\
−0.2941 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22_S1.py.txt)

(a, b)

![naphthalene, ωB97X (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_S1_35A.svg)**b** 35A · 0.0000\
−0.1139 · π

![naphthalene, ωB97X (2,2), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_S1_34A.svg)**a** 34A · 2.0000\
−0.3123 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22_S2.py.txt)

(a, b)

![naphthalene, ωB97X (2,2), S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_S2_35A.svg)**b** 35A · 0.0001\
−0.1461 · π

![naphthalene, ωB97X (2,2), S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_S2_34A.svg)**a** 34A · 1.9999\
−0.3071 · π

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22.py.txt)

(a, b)

![naphthalene, ωB97X (2,2), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_35A.svg)**b** 35A · 0.0000\
−0.1423 · π

![naphthalene, ωB97X (2,2), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_22_33A.svg)**a** 33A · 2.0000\
−0.3452 · π

### ωB97X, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_44_S1.py.txt)

(a, d)

![naphthalene, ωB97X (4,4), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_S1_36A.svg)**d** 36A · 0.0000\
−0.1305 · π

![naphthalene, ωB97X (4,4), S1 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_S1_33A.svg)**a** 33A · 2.0000\
−0.3432 · π

(b, c)

![naphthalene, ωB97X (4,4), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_S1_35A.svg)**c** 35A · 0.0000\
−0.1513 · π

![naphthalene, ωB97X (4,4), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_S1_34A.svg)**b** 34A · 2.0000\
−0.3137 · π

**S2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_44.py.txt)

(a, d)

![naphthalene, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_36A.svg)**d** 36A · 0.0000\
−0.1141 · π

![naphthalene, ωB97X (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_33A.svg)**a** 33A · 2.0000\
−0.3394 · π

(b, c)

![naphthalene, ωB97X (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_35A.svg)**c** 35A · 0.0000\
−0.1386 · π

![naphthalene, ωB97X (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_44_34A.svg)**b** 34A · 2.0000\
−0.3109 · π

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_66.py.txt)

(a, f)

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_37A.svg)**f** 37A · 0.0000\
−0.1007 · π

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_32A.svg)**a** 32A · 2.0000\
−0.3920 · π

(b, e)

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_36A.svg)**e** 36A · 0.0000\
−0.1202 · π

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_33A.svg)**b** 33A · 2.0000\
−0.3440 · π

(c, d)

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_35A.svg)**d** 35A · 0.0001\
−0.1501 · π

![naphthalene, ωB97X (6,6), S1 S2 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_66_34A.svg)**c** 34A · 1.9999\
−0.3101 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS8 (d→f), OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88.py.txt)

(a, h)

![naphthalene, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_38A.svg)**h** 38A · 0.0000\
−0.1045 · π

![naphthalene, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_29A.svg)**a** 29A · 2.0000\
−0.4451 · π

(b, g)

![naphthalene, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_36A.svg)**g** 36A · 0.0000\
−0.1690 · π

![naphthalene, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_32A.svg)**b** 32A · 2.0000\
−0.3971 · π

(c, f)

![naphthalene, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_37A.svg)**f** 37A · 0.0000\
−0.1502 · π

![naphthalene, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_33A.svg)**c** 33A · 2.0000\
−0.3483 · π

(d, e)

![naphthalene, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_35A.svg)**e** 35A · 0.0001\
−0.1853 · π

![naphthalene, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_34A.svg)**d** 34A · 1.9999\
−0.3194 · π

S2

SA: PPS1, OSS8 (d→f), OSS7 (c→e); triplet configurations T_PPS8 (d→f), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88_S2.py.txt)

(a, h)

![naphthalene, ωB97X (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_38A.svg)**h** 38A · 0.0000\
−0.1028 · π

![naphthalene, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_30A.svg)**a** 30A · 2.0000\
−0.4412 · π

(b, g)

![naphthalene, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_36A.svg)**g** 36A · 0.0000\
−0.1696 · π

![naphthalene, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_32A.svg)**b** 32A · 2.0000\
−0.3942 · π

(c, f)

![naphthalene, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_37A.svg)**f** 37A · 0.0000\
−0.1413 · π

![naphthalene, ωB97X (8,8), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_33A.svg)**c** 33A · 2.0000\
−0.3462 · π

(d, e)

![naphthalene, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_35A.svg)**e** 35A · 0.0001\
−0.1763 · π

![naphthalene, ωB97X (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_S2_34A.svg)**d** 34A · 1.9999\
−0.3184 · π

**T1**, T2

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88_T1.py.txt)

(a, h)

![naphthalene, ωB97X (8,8), T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_38A.svg)**h** 38A · 0.0000\
−0.1079 · π

![naphthalene, ωB97X (8,8), T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_29A.svg)**a** 29A · 2.0000\
−0.4469 · π

(b, g)

![naphthalene, ωB97X (8,8), T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_36A.svg)**g** 36A · 0.0000\
−0.1632 · π

![naphthalene, ωB97X (8,8), T1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_32A.svg)**b** 32A · 2.0000\
−0.3935 · π

(c, f)

![naphthalene, ωB97X (8,8), T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_37A.svg)**f** 37A · 0.0000\
−0.1516 · π

![naphthalene, ωB97X (8,8), T1 T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_33A.svg)**c** 33A · 2.0000\
−0.3532 · π

(d, e)

![naphthalene, ωB97X (8,8), T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_35A.svg)**e** 35A · 0.0001\
−0.2115 · π

![naphthalene, ωB97X (8,8), T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest5_naphthalene/wb_88_T1_34A.svg)**d** 34A · 1.9999\
−0.3275 · π

[← maleimide](https://reksstudio.github.io/main/results/quest/quest5-maleimide/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-naphthalene) · [nitroxyl →](https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/index.md)

## Linked files

[inputs/quest/quest5_naphthalene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22_S1.py.txt)

[inputs/quest/quest5_naphthalene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22.py.txt)

[inputs/quest/quest5_naphthalene_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_22_T2.py.txt)

[inputs/quest/quest5_naphthalene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_44.py.txt)

[inputs/quest/quest5_naphthalene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_44_S2.py.txt)

[inputs/quest/quest5_naphthalene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_66.py.txt)

[inputs/quest/quest5_naphthalene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_88.py.txt)

[inputs/quest/quest5_naphthalene_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_bh_88_S2.py.txt)

[inputs/quest/quest5_naphthalene_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22_S1.py.txt)

[inputs/quest/quest5_naphthalene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22_S2.py.txt)

[inputs/quest/quest5_naphthalene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_22.py.txt)

[inputs/quest/quest5_naphthalene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_44.py.txt)

[inputs/quest/quest5_naphthalene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_44_S2.py.txt)

[inputs/quest/quest5_naphthalene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_66.py.txt)

[inputs/quest/quest5_naphthalene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88.py.txt)

[inputs/quest/quest5_naphthalene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88_S2.py.txt)

[inputs/quest/quest5_naphthalene_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_m08_88_T1.py.txt)

[inputs/quest/quest5_naphthalene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22_S1.py.txt)

[inputs/quest/quest5_naphthalene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22_S2.py.txt)

[inputs/quest/quest5_naphthalene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_22.py.txt)

[inputs/quest/quest5_naphthalene_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_44_S1.py.txt)

[inputs/quest/quest5_naphthalene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_44.py.txt)

[inputs/quest/quest5_naphthalene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_66.py.txt)

[inputs/quest/quest5_naphthalene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88.py.txt)

[inputs/quest/quest5_naphthalene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88_S2.py.txt)

[inputs/quest/quest5_naphthalene_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_naphthalene_wb_88_T1.py.txt)
