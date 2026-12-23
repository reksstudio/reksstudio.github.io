# benzoquinone — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzoquinone

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![benzoquinone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_benzoquinone.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1g</sub> 2.82 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.269 | +0.449 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.767** | **−0.053** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.252 | +0.432 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.521 | +0.701 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.019 | +0.199 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **2.864** | **+0.044** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.974 | +0.154 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.209 | +0.389 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.217 | +0.397 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.826** | **+0.006** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.168 | +0.349 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.429 | +0.609 | B<sub>1g</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>u</sub> 2.96 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.394 | +0.434 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.936** | **−0.024** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.357 | +0.397 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.612 | +0.652 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.313 | +0.353 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **2.982** | **+0.022** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.244 | +0.284 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 3.482 | +0.522 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.457 | +0.497 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.056** | **+0.096** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.380 | +0.420 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.647 | +0.687 | A<sub>u</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1g</sub> 2.58 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.983 | +0.403 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.498** | **−0.082** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.957 | +0.377 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.202 | +0.622 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.909 | +0.329 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **2.572** | **−0.008** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.858 | +0.278 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.084 | +0.504 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.946 | +0.366 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **2.574** | **−0.006** | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.891 | +0.311 | B<sub>1g</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.132 | +0.552 | B<sub>1g</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>u</sub> 2.72 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.120 | +0.400 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.684** | **−0.036** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.065 | +0.345 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.292 | +0.572 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.144 | +0.424 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **2.780** | **+0.060** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.063 | +0.343 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 3.288 | +0.568 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.189 | +0.469 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.805** | **+0.085** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.097 | +0.377 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.337 | +0.617 | A<sub>u</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_22.py.txt)

(a, b)

![benzoquinone, BH\&HLYP (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_22_29A.svg)**b** 29A · 0.0000\
−0.2345 · π

![benzoquinone, BH\&HLYP (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_22_26A.svg)**a** 26A · 2.0000\
−0.3628 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_22_S2.py.txt)

(a, b)

![benzoquinone, BH\&HLYP (2,2), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_22_S2_29A.svg)**b** 29A · 0.0000\
−0.2372 · π

![benzoquinone, BH\&HLYP (2,2), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_22_S2_25A.svg)**a** 25A · 2.0000\
−0.3811 · σ

### BH\&HLYP, (4,4)

**S1**, **S2**, **T1**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_44.py.txt)

(a, d)

![benzoquinone, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_44_30A.svg)**d** 30A · 0.0000\
−0.1064 · π

![benzoquinone, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_44_26A.svg)**a** 26A · 2.0000\
−0.3778 · σ

(b, c)

![benzoquinone, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_44_29A.svg)**c** 29A · 0.0000\
−0.2444 · π

![benzoquinone, BH\&HLYP (4,4), S1 S2 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_44_27A.svg)**b** 27A · 2.0000\
−0.3627 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_66.py.txt)

(a, f)

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_29A.svg)**f** 29A · 0.0000\
−0.2628 · π

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_26A.svg)**a** 26A · 2.0000\
−0.3692 · σ

(b, e)

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_31A.svg)**e** 31A · 0.0000\
−0.1417 · π

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_23A.svg)**b** 23A · 2.0000\
−0.5000 · π

(c, d)

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_30A.svg)**d** 30A · 0.0000\
−0.1464 · π

![benzoquinone, BH\&HLYP (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_27A.svg)**c** 27A · 2.0000\
−0.3654 · π

S2, T2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_66_S2.py.txt)

(a, f)

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_29A.svg)**f** 29A · 0.0000\
−0.2666 · π

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_25A.svg)**a** 25A · 2.0000\
−0.3932 · σ

(b, e)

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_30A.svg)**e** 30A · 0.0000\
−0.1417 · π

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_23A.svg)**b** 23A · 2.0000\
−0.5057 · π

(c, d)

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_31A.svg)**d** 31A · 0.0000\
−0.1396 · π

![benzoquinone, BH\&HLYP (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_66_S2_27A.svg)**c** 27A · 2.0000\
−0.3634 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_88.py.txt)

(a, h)

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_32A.svg)**h** 32A · 0.0000\
−0.0396 · π

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_25A.svg)**a** 25A · 2.0000\
−0.3889 · π

(b, g)

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_31A.svg)**g** 31A · 0.0000\
−0.1861 · π

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_23A.svg)**b** 23A · 2.0000\
−0.5028 · π

(c, f)

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_29A.svg)**f** 29A · 0.0000\
−0.2729 · π

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_26A.svg)**c** 26A · 2.0000\
−0.3713 · σ

(d, e)

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_30A.svg)**e** 30A · 0.0001\
−0.1925 · π

![benzoquinone, BH\&HLYP (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_27A.svg)**d** 27A · 1.9999\
−0.3686 · π

S2, T2

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_88_S2.py.txt)

(a, h)

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0374 · π

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_25A.svg)**a** 25A · 2.0000\
−0.3966 · σ

(b, g)

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_31A.svg)**g** 31A · 0.0000\
−0.1855 · π

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_23A.svg)**b** 23A · 2.0000\
−0.5089 · π

(c, f)

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_29A.svg)**f** 29A · 0.0002\
−0.2767 · π

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_26A.svg)**c** 26A · 1.9998\
−0.3946 · π

(d, e)

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_30A.svg)**e** 30A · 0.0001\
−0.1901 · π

![benzoquinone, BH\&HLYP (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/bh_88_S2_27A.svg)**d** 27A · 1.9999\
−0.3666 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_22.py.txt)

(a, b)

![benzoquinone, M08-SO (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_22_29A.svg)**b** 29A · 0.0000\
−0.2467 · π

![benzoquinone, M08-SO (2,2), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_22_27A.svg)**a** 27A · 2.0000\
−0.3668 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_22_S2.py.txt)

(a, b)

![benzoquinone, M08-SO (2,2), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_22_S2_29A.svg)**b** 29A · 0.0000\
−0.2496 · π

![benzoquinone, M08-SO (2,2), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_22_S2_26A.svg)**a** 26A · 2.0000\
−0.3869 · σ

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44.py.txt)

(a, d)

![benzoquinone, M08-SO (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_30A.svg)**d** 30A · 0.0000\
−0.1278 · π

![benzoquinone, M08-SO (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_26A.svg)**a** 26A · 2.0000\
−0.3803 · σ

(b, c)

![benzoquinone, M08-SO (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_29A.svg)**c** 29A · 0.0000\
−0.2688 · π

![benzoquinone, M08-SO (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_27A.svg)**b** 27A · 2.0000\
−0.3742 · σ

**S2**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44_S2.py.txt)

(a, d)

![benzoquinone, M08-SO (4,4), S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_S2_30A.svg)**d** 30A · 0.0000\
−0.1222 · π

![benzoquinone, M08-SO (4,4), S2 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_S2_26A.svg)**a** 26A · 2.0000\
−0.3841 · σ

(b, c)

![benzoquinone, M08-SO (4,4), S2 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_S2_29A.svg)**c** 29A · 0.0000\
−0.2564 · π

![benzoquinone, M08-SO (4,4), S2 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_S2_28A.svg)**b** 28A · 2.0000\
−0.3666 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44_T2.py.txt)

(a, d)

![benzoquinone, M08-SO (4,4), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_T2_30A.svg)**d** 30A · 0.0000\
−0.1211 · π

![benzoquinone, M08-SO (4,4), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_T2_26A.svg)**a** 26A · 2.0000\
−0.3867 · σ

(b, c)

![benzoquinone, M08-SO (4,4), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_T2_29A.svg)**c** 29A · 0.0000\
−0.2545 · π

![benzoquinone, M08-SO (4,4), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_44_T2_28A.svg)**b** 28A · 2.0000\
−0.3616 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_66.py.txt)

(a, f)

![benzoquinone, M08-SO (6,6), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_29A.svg)**f** 29A · 0.0000\
−0.2722 · π

![benzoquinone, M08-SO (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_27A.svg)**a** 27A · 2.0000\
−0.3719 · σ

(b, e)

![benzoquinone, M08-SO (6,6), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_31A.svg)**e** 31A · 0.0000\
−0.1531 · π

![benzoquinone, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_23A.svg)**b** 23A · 2.0000\
−0.5112 · π

(c, d)

![benzoquinone, M08-SO (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_30A.svg)**d** 30A · 0.0000\
−0.1589 · π

![benzoquinone, M08-SO (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_26A.svg)**c** 26A · 2.0000\
−0.3790 · π

S2, T2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_66_S2.py.txt)

(a, f)

![benzoquinone, M08-SO (6,6), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_29A.svg)**f** 29A · 0.0000\
−0.2765 · π

![benzoquinone, M08-SO (6,6), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_25A.svg)**a** 25A · 2.0000\
−0.3975 · σ

(b, e)

![benzoquinone, M08-SO (6,6), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_30A.svg)**e** 30A · 0.0000\
−0.1536 · π

![benzoquinone, M08-SO (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_22A.svg)**b** 22A · 2.0000\
−0.5170 · π

(c, d)

![benzoquinone, M08-SO (6,6), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_31A.svg)**d** 31A · 0.0000\
−0.1529 · π

![benzoquinone, M08-SO (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_66_S2_27A.svg)**c** 27A · 2.0000\
−0.3771 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_88.py.txt)

(a, h)

![benzoquinone, M08-SO (8,8), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_32A.svg)**h** 32A · 0.0000\
−0.0554 · π

![benzoquinone, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_25A.svg)**a** 25A · 2.0000\
−0.4029 · π

(b, g)

![benzoquinone, M08-SO (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_31A.svg)**g** 31A · 0.0000\
−0.1968 · π

![benzoquinone, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_23A.svg)**b** 23A · 2.0000\
−0.5139 · π

(c, f)

![benzoquinone, M08-SO (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_29A.svg)**f** 29A · 0.0000\
−0.2820 · π

![benzoquinone, M08-SO (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_27A.svg)**c** 27A · 2.0000\
−0.3744 · σ

(d, e)

![benzoquinone, M08-SO (8,8), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_30A.svg)**e** 30A · 0.0000\
−0.2082 · π

![benzoquinone, M08-SO (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_26A.svg)**d** 26A · 2.0000\
−0.3822 · π

S2, T2

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_88_S2.py.txt)

(a, h)

![benzoquinone, M08-SO (8,8), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0534 · π

![benzoquinone, M08-SO (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_25A.svg)**a** 25A · 2.0000\
−0.4088 · π

(b, g)

![benzoquinone, M08-SO (8,8), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_31A.svg)**g** 31A · 0.0000\
−0.1972 · π

![benzoquinone, M08-SO (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_22A.svg)**b** 22A · 2.0000\
−0.5199 · π

(c, f)

![benzoquinone, M08-SO (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_29A.svg)**f** 29A · 0.0000\
−0.2864 · π

![benzoquinone, M08-SO (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_26A.svg)**c** 26A · 2.0000\
−0.4009 · σ

(d, e)

![benzoquinone, M08-SO (8,8), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_30A.svg)**e** 30A · 0.0000\
−0.2062 · π

![benzoquinone, M08-SO (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/m08_88_S2_27A.svg)**d** 27A · 2.0000\
−0.3803 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_22.py.txt)

(a, b)

![benzoquinone, ωB97X (2,2), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_22_29A.svg)**b** 29A · 0.0000\
−0.2750 · π

![benzoquinone, ωB97X (2,2), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_22_27A.svg)**a** 27A · 2.0000\
−0.3921 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_22_S2.py.txt)

(a, b)

![benzoquinone, ωB97X (2,2), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_22_S2_29A.svg)**b** 29A · 0.0000\
−0.2778 · π

![benzoquinone, ωB97X (2,2), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_22_S2_26A.svg)**a** 26A · 2.0000\
−0.4090 · σ

### ωB97X, (4,4)

**S1**, **S2**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_44.py.txt)

(a, d)

![benzoquinone, ωB97X (4,4), S1 S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_30A.svg)**d** 30A · 0.0000\
−0.1492 · π

![benzoquinone, ωB97X (4,4), S1 S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_26A.svg)**a** 26A · 2.0000\
−0.4093 · σ

(b, c)

![benzoquinone, ωB97X (4,4), S1 S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_29A.svg)**c** 29A · 0.0000\
−0.2846 · π

![benzoquinone, ωB97X (4,4), S1 S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_28A.svg)**b** 28A · 2.0000\
−0.3869 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_44_T1.py.txt)

(a, d)

![benzoquinone, ωB97X (4,4), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_T1_30A.svg)**d** 30A · 0.0000\
−0.1504 · π

![benzoquinone, ωB97X (4,4), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_T1_26A.svg)**a** 26A · 2.0000\
−0.4067 · σ

(b, c)

![benzoquinone, ωB97X (4,4), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_T1_29A.svg)**c** 29A · 0.0000\
−0.2862 · π

![benzoquinone, ωB97X (4,4), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_44_T1_28A.svg)**b** 28A · 2.0000\
−0.3917 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_66.py.txt)

(a, f)

![benzoquinone, ωB97X (6,6), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_29A.svg)**f** 29A · 0.0000\
−0.3015 · π

![benzoquinone, ωB97X (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_27A.svg)**a** 27A · 2.0000\
−0.3984 · σ

(b, e)

![benzoquinone, ωB97X (6,6), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_31A.svg)**e** 31A · 0.0000\
−0.1794 · π

![benzoquinone, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_23A.svg)**b** 23A · 2.0000\
−0.5406 · π

(c, d)

![benzoquinone, ωB97X (6,6), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_30A.svg)**d** 30A · 0.0000\
−0.1894 · π

![benzoquinone, ωB97X (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_25A.svg)**c** 25A · 2.0000\
−0.4160 · π

S2, T2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_66_S2.py.txt)

(a, f)

![benzoquinone, ωB97X (6,6), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_29A.svg)**f** 29A · 0.0000\
−0.3053 · π

![benzoquinone, ωB97X (6,6), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_25A.svg)**a** 25A · 2.0000\
−0.4199 · σ

(b, e)

![benzoquinone, ωB97X (6,6), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_31A.svg)**e** 31A · 0.0000\
−0.1798 · π

![benzoquinone, ωB97X (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_22A.svg)**b** 22A · 2.0000\
−0.5461 · π

(c, d)

![benzoquinone, ωB97X (6,6), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_30A.svg)**d** 30A · 0.0000\
−0.1826 · π

![benzoquinone, ωB97X (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_66_S2_27A.svg)**c** 27A · 2.0000\
−0.4142 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_88.py.txt)

(a, h)

![benzoquinone, ωB97X (8,8), S1 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_32A.svg)**h** 32A · 0.0000\
−0.0779 · π

![benzoquinone, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_25A.svg)**a** 25A · 2.0000\
−0.4319 · π

(b, g)

![benzoquinone, ωB97X (8,8), S1 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_31A.svg)**g** 31A · 0.0000\
−0.2211 · π

![benzoquinone, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_22A.svg)**b** 22A · 2.0000\
−0.5431 · π

(c, f)

![benzoquinone, ωB97X (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_29A.svg)**f** 29A · 0.0000\
−0.3089 · π

![benzoquinone, ωB97X (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_27A.svg)**c** 27A · 2.0000\
−0.4009 · σ

(d, e)

![benzoquinone, ωB97X (8,8), S1 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_30A.svg)**e** 30A · 0.0000\
−0.2325 · π

![benzoquinone, ωB97X (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_26A.svg)**d** 26A · 2.0000\
−0.4181 · π

S2, T2

SA: PPS1, OSS57 (a→f); triplet configuration T_PPS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_88_S2.py.txt)

(a, h)

![benzoquinone, ωB97X (8,8), S2 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0754 · π

![benzoquinone, ωB97X (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_26A.svg)**a** 26A · 2.0000\
−0.4232 · σ

(b, g)

![benzoquinone, ωB97X (8,8), S2 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_31A.svg)**g** 31A · 0.0000\
−0.2203 · π

![benzoquinone, ωB97X (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_22A.svg)**b** 22A · 2.0000\
−0.5487 · π

(c, f)

![benzoquinone, ωB97X (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_29A.svg)**f** 29A · 0.0002\
−0.3126 · π

![benzoquinone, ωB97X (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_25A.svg)**c** 25A · 1.9998\
−0.4383 · π

(d, e)

![benzoquinone, ωB97X (8,8), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_30A.svg)**e** 30A · 0.0000\
−0.2298 · π

![benzoquinone, ωB97X (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_benzoquinone/wb_88_S2_27A.svg)**d** 27A · 2.0000\
−0.4162 · π

[← azanaphthalene](https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-benzoquinone) · [cyclopentadienethione →](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/index.md)

## Linked files

[inputs/quest/quest5_benzoquinone_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_22.py.txt)

[inputs/quest/quest5_benzoquinone_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_22_S2.py.txt)

[inputs/quest/quest5_benzoquinone_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_44.py.txt)

[inputs/quest/quest5_benzoquinone_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_66.py.txt)

[inputs/quest/quest5_benzoquinone_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_66_S2.py.txt)

[inputs/quest/quest5_benzoquinone_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_88.py.txt)

[inputs/quest/quest5_benzoquinone_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_bh_88_S2.py.txt)

[inputs/quest/quest5_benzoquinone_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_22.py.txt)

[inputs/quest/quest5_benzoquinone_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_22_S2.py.txt)

[inputs/quest/quest5_benzoquinone_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44.py.txt)

[inputs/quest/quest5_benzoquinone_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44_S2.py.txt)

[inputs/quest/quest5_benzoquinone_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_44_T2.py.txt)

[inputs/quest/quest5_benzoquinone_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_66.py.txt)

[inputs/quest/quest5_benzoquinone_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_66_S2.py.txt)

[inputs/quest/quest5_benzoquinone_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_88.py.txt)

[inputs/quest/quest5_benzoquinone_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_m08_88_S2.py.txt)

[inputs/quest/quest5_benzoquinone_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_22.py.txt)

[inputs/quest/quest5_benzoquinone_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_22_S2.py.txt)

[inputs/quest/quest5_benzoquinone_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_44.py.txt)

[inputs/quest/quest5_benzoquinone_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_44_T1.py.txt)

[inputs/quest/quest5_benzoquinone_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_66.py.txt)

[inputs/quest/quest5_benzoquinone_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_66_S2.py.txt)

[inputs/quest/quest5_benzoquinone_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_88.py.txt)

[inputs/quest/quest5_benzoquinone_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_benzoquinone_wb_88_S2.py.txt)
