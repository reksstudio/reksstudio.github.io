# pyrimidine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyrimidine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyrimidine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrimidine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 4.44 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.695 | +0.255 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.530 | +0.090 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.419** | **−0.021** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.959 | +0.519 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.578 | +0.138 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.421** | **−0.019** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.371 | −0.069 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.162 | +0.722 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.615 | +0.175 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.461** | **+0.021** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 4.350 | −0.090 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.812 | +0.372 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 4.85 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.088 | +0.238 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.877** | **+0.027** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.812 | −0.038 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.262 | +0.412 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.985 | +0.135 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **4.803** | **−0.047** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.776 | −0.074 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.012 | +0.162 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.010 | +0.160 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **4.819** | **−0.031** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.762 | −0.088 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.146 | +0.296 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1</sub> 4.09 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.403 | +0.313 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **4.133** | **+0.043** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.961 | −0.129 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.614 | +0.524 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.366 | +0.276 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.171 | +0.081 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.009** | **−0.081** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.890 | +0.800 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.328 | +0.238 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **4.119** | **+0.029** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.901 | −0.189 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.477 | +0.387 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 4.51 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 4.939 | +0.429 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 4.853 | +0.343 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t2) | **4.503** | **−0.007** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 4.794 | +0.284 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.070 | +0.560 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 5.061 | +0.551 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t2) | **4.662** | **+0.152** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.924 | +0.414 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 5.010 | +0.500 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.947 | +0.437 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.568** | **+0.058** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 4.767 | +0.257 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22.py.txt)

(a, b)

![pyrimidine, BH\&HLYP (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.1529 · π

![pyrimidine, BH\&HLYP (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_20A.svg)**a** 20A · 2.0000\
−0.3496 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22_S2.py.txt)

(a, b)

![pyrimidine, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1351 · π

![pyrimidine, BH\&HLYP (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3525 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22_T2.py.txt)

(a, b)

![pyrimidine, BH\&HLYP (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_T2_22A.svg)**b** 22A · 0.0001\
−0.1190 · π

![pyrimidine, BH\&HLYP (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_22_T2_20A.svg)**a** 20A · 1.9999\
−0.3447 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_S1.py.txt)

(a, d)

![pyrimidine, BH\&HLYP (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_S1_23A.svg)**d** 23A · 0.0000\
−0.1353 · π

![pyrimidine, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_S1_18A.svg)**a** 18A · 2.0000\
−0.4048 · σ

(b, c)

![pyrimidine, BH\&HLYP (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_S1_22A.svg)**c** 22A · 0.0000\
−0.1516 · π

![pyrimidine, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_S1_20A.svg)**b** 20A · 2.0000\
−0.3523 · σ

**S2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44.py.txt)

(a, d)

![pyrimidine, BH\&HLYP (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_23A.svg)**d** 23A · 0.0000\
−0.1437 · π

![pyrimidine, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_18A.svg)**a** 18A · 2.0000\
−0.3995 · σ

(b, c)

![pyrimidine, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_22A.svg)**c** 22A · 0.0000\
−0.1760 · π

![pyrimidine, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_20A.svg)**b** 20A · 2.0000\
−0.3690 · σ

**T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_T1.py.txt)

(a, d)

![pyrimidine, BH\&HLYP (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1634 · π

![pyrimidine, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T1_18A.svg)**a** 18A · 2.0000\
−0.4055 · σ

(b, c)

![pyrimidine, BH\&HLYP (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1635 · π

![pyrimidine, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T1_20A.svg)**b** 20A · 2.0000\
−0.3616 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_T2.py.txt)

(a, d)

![pyrimidine, BH\&HLYP (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T2_22A.svg)**d** 22A · 0.0001\
−0.1294 · π

![pyrimidine, BH\&HLYP (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T2_19A.svg)**a** 19A · 1.9999\
−0.3805 · π

(b, c)

![pyrimidine, BH\&HLYP (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T2_23A.svg)**c** 23A · 0.0001\
−0.1278 · π

![pyrimidine, BH\&HLYP (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_44_T2_20A.svg)**b** 20A · 1.9999\
−0.3473 · π

### BH\&HLYP, (6,6)

**S1**, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66.py.txt)

(a, f)

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.0675 · π

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_18A.svg)**a** 18A · 2.0000\
−0.4080 · σ

(b, e)

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_23A.svg)**e** 23A · 0.0000\
−0.1860 · π

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_20A.svg)**b** 20A · 2.0000\
−0.3630 · σ

(c, d)

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_22A.svg)**d** 22A · 0.0000\
−0.2134 · π

![pyrimidine, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_21A.svg)**c** 21A · 2.0000\
−0.3597 · π

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66_S2.py.txt)

(a, f)

![pyrimidine, BH\&HLYP (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0671 · π

![pyrimidine, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_18A.svg)**a** 18A · 2.0000\
−0.4089 · σ

(b, e)

![pyrimidine, BH\&HLYP (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1696 · π

![pyrimidine, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_20A.svg)**b** 20A · 2.0000\
−0.3655 · σ

(c, d)

![pyrimidine, BH\&HLYP (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2285 · π

![pyrimidine, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3596 · π

**T2**

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66_T2.py.txt)

(a, f)

![pyrimidine, BH\&HLYP (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_24A.svg)**f** 24A · 0.0000\
−0.0858 · π

![pyrimidine, BH\&HLYP (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_15A.svg)**a** 15A · 2.0000\
−0.5155 · π

(b, e)

![pyrimidine, BH\&HLYP (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_22A.svg)**e** 22A · 0.0002\
−0.2605 · π

![pyrimidine, BH\&HLYP (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_18A.svg)**b** 18A · 1.9998\
−0.3992 · π

(c, d)

![pyrimidine, BH\&HLYP (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_23A.svg)**d** 23A · 0.0000\
−0.1554 · π

![pyrimidine, BH\&HLYP (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_66_T2_20A.svg)**c** 20A · 2.0000\
−0.3582 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88.py.txt)

(a, h)

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0844 · σ<sup>f</sup>

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_17A.svg)**a** 17A · 2.0000\
−0.5110 · σ

(b, g)

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_24A.svg)**g** 24A · 0.0000\
−0.1771 · π

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_19A.svg)**b** 19A · 2.0000\
−0.4136 · π

(c, f)

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_22A.svg)**f** 22A · 0.0000\
−0.3181 · π

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_21A.svg)**c** 21A · 2.0000\
−0.3710 · π

(d, e)

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_23A.svg)**e** 23A · 0.0000\
−0.2398 · π

![pyrimidine, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_20A.svg)**d** 20A · 2.0000\
−0.3742 · σ

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88_S2.py.txt)

(a, h)

![pyrimidine, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0850 · σ<sup>f</sup>

![pyrimidine, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_17A.svg)**a** 17A · 2.0000\
−0.5090 · σ

(b, g)

![pyrimidine, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_22A.svg)**g** 22A · 0.0002\
−0.3495 · π

![pyrimidine, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_19A.svg)**b** 19A · 1.9998\
−0.4189 · π

(c, f)

![pyrimidine, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_24A.svg)**f** 24A · 0.0000\
−0.1737 · π

![pyrimidine, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_21A.svg)**c** 21A · 2.0000\
−0.3701 · π

(d, e)

![pyrimidine, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_23A.svg)**e** 23A · 0.0000\
−0.2168 · π

![pyrimidine, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_S2_20A.svg)**d** 20A · 2.0000\
−0.3763 · σ

T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88_T2.py.txt)

(a, h)

![pyrimidine, BH\&HLYP (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_24A.svg)**h** 24A · 0.0000\
−0.0712 · σ<sup>f</sup>

![pyrimidine, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_15A.svg)**a** 15A · 2.0000\
−0.5398 · σ

(b, g)

![pyrimidine, BH\&HLYP (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_25A.svg)**g** 25A · 0.0000\
−0.0659 · π

![pyrimidine, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_17A.svg)**b** 17A · 2.0000\
−0.5380 · π

(c, f)

![pyrimidine, BH\&HLYP (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_23A.svg)**f** 23A · 0.0001\
−0.1653 · π

![pyrimidine, BH\&HLYP (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_19A.svg)**c** 19A · 1.9999\
−0.4163 · π

(d, e)

![pyrimidine, BH\&HLYP (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_22A.svg)**e** 22A · 0.0001\
−0.2347 · π

![pyrimidine, BH\&HLYP (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/bh_88_T2_20A.svg)**d** 20A · 1.9999\
−0.3827 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22.py.txt)

(a, b)

![pyrimidine, M08-SO (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1650 · π

![pyrimidine, M08-SO (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_21A.svg)**a** 21A · 2.0000\
−0.3524 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22_S2.py.txt)

(a, b)

![pyrimidine, M08-SO (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1468 · π

![pyrimidine, M08-SO (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3546 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22_T2.py.txt)

(a, b)

![pyrimidine, M08-SO (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_T2_22A.svg)**b** 22A · 0.0000\
−0.1385 · π

![pyrimidine, M08-SO (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_22_T2_20A.svg)**a** 20A · 2.0000\
−0.3601 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44.py.txt)

(a, d)

![pyrimidine, M08-SO (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_23A.svg)**d** 23A · 0.0000\
−0.1484 · π

![pyrimidine, M08-SO (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_19A.svg)**a** 19A · 2.0000\
−0.4048 · σ

(b, c)

![pyrimidine, M08-SO (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_22A.svg)**c** 22A · 0.0000\
−0.1634 · π

![pyrimidine, M08-SO (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3548 · σ

**S2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_S2.py.txt)

(a, d)

![pyrimidine, M08-SO (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1542 · π

![pyrimidine, M08-SO (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4007 · σ

(b, c)

![pyrimidine, M08-SO (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_S2_22A.svg)**c** 22A · 0.0000\
−0.1858 · π

![pyrimidine, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_S2_20A.svg)**b** 20A · 2.0000\
−0.3679 · σ

T1

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_T1.py.txt)

(a, d)

![pyrimidine, M08-SO (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1707 · π

![pyrimidine, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T1_18A.svg)**a** 18A · 2.0000\
−0.4115 · σ

(b, c)

![pyrimidine, M08-SO (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1720 · π

![pyrimidine, M08-SO (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T1_21A.svg)**b** 21A · 2.0000\
−0.3523 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_T2.py.txt)

(a, d)

![pyrimidine, M08-SO (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T2_22A.svg)**d** 22A · 0.0000\
−0.1476 · π

![pyrimidine, M08-SO (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T2_18A.svg)**a** 18A · 2.0000\
−0.3953 · π

(b, c)

![pyrimidine, M08-SO (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T2_23A.svg)**c** 23A · 0.0000\
−0.1470 · π

![pyrimidine, M08-SO (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3627 · π

### M08-SO, (6,6)

S1, **T1**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66.py.txt)

(a, f)

![pyrimidine, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.0789 · π

![pyrimidine, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_19A.svg)**a** 19A · 2.0000\
−0.4073 · σ

(b, e)

![pyrimidine, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_23A.svg)**e** 23A · 0.0000\
−0.1977 · π

![pyrimidine, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_21A.svg)**b** 21A · 2.0000\
−0.3640 · σ

(c, d)

![pyrimidine, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2248 · π

![pyrimidine, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_20A.svg)**c** 20A · 2.0000\
−0.3738 · π

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66_S2.py.txt)

(a, f)

![pyrimidine, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0795 · π

![pyrimidine, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_19A.svg)**a** 19A · 2.0000\
−0.4082 · σ

(b, e)

![pyrimidine, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1811 · π

![pyrimidine, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_21A.svg)**b** 21A · 2.0000\
−0.3661 · σ

(c, d)

![pyrimidine, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2387 · π

![pyrimidine, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_S2_20A.svg)**c** 20A · 2.0000\
−0.3734 · π

**T2**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66_T2.py.txt)

(a, f)

![pyrimidine, M08-SO (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_24A.svg)**f** 24A · 0.0000\
−0.0986 · π

![pyrimidine, M08-SO (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_15A.svg)**a** 15A · 2.0000\
−0.5229 · π

(b, e)

![pyrimidine, M08-SO (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_22A.svg)**e** 22A · 0.0000\
−0.2680 · π

![pyrimidine, M08-SO (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_18A.svg)**b** 18A · 2.0000\
−0.4079 · π

(c, d)

![pyrimidine, M08-SO (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_23A.svg)**d** 23A · 0.0000\
−0.1688 · π

![pyrimidine, M08-SO (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_66_T2_20A.svg)**c** 20A · 2.0000\
−0.3775 · π

### M08-SO, (8,8)

S1, S2, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_88.py.txt)

(a, h)

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0790 · σ<sup>f</sup>

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_16A.svg)**a** 16A · 2.0000\
−0.5284 · σ

(b, g)

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_20A.svg)**g** 20A · 0.0000\
−0.3858 · π

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_18A.svg)**b** 18A · 2.0000\
−0.4332 · π

(c, f)

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_24A.svg)**f** 24A · 0.0000\
−0.2077 · π

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_21A.svg)**c** 21A · 2.0000\
−0.3815 · π

(d, e)

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_23A.svg)**e** 23A · 0.0000\
−0.2290 · π

![pyrimidine, M08-SO (8,8), S1 S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_22A.svg)**d** 22A · 2.0000\
−0.3809 · σ

T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_88_T2.py.txt)

(a, h)

![pyrimidine, M08-SO (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_25A.svg)**h** 25A · 0.0000\
−0.0784 · σ<sup>f</sup>

![pyrimidine, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_16A.svg)**a** 16A · 2.0000\
−0.5381 · σ

(b, g)

![pyrimidine, M08-SO (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_24A.svg)**g** 24A · 0.0000\
−0.0811 · π

![pyrimidine, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_15A.svg)**b** 15A · 2.0000\
−0.5505 · π

(c, f)

![pyrimidine, M08-SO (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_23A.svg)**f** 23A · 0.0000\
−0.1818 · π

![pyrimidine, M08-SO (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_19A.svg)**c** 19A · 2.0000\
−0.4296 · π

(d, e)

![pyrimidine, M08-SO (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_22A.svg)**e** 22A · 0.0000\
−0.2496 · π

![pyrimidine, M08-SO (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/m08_88_T2_20A.svg)**d** 20A · 2.0000\
−0.3962 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22.py.txt)

(a, b)

![pyrimidine, ωB97X (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.1983 · π

![pyrimidine, ωB97X (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_21A.svg)**a** 21A · 2.0000\
−0.3830 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22_S2.py.txt)

(a, b)

![pyrimidine, ωB97X (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1804 · π

![pyrimidine, ωB97X (2,2), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3855 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22_T2.py.txt)

(a, b)

![pyrimidine, ωB97X (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_T2_22A.svg)**b** 22A · 0.0000\
−0.1698 · π

![pyrimidine, ωB97X (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_22_T2_20A.svg)**a** 20A · 2.0000\
−0.3956 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44.py.txt)

(a, d)

![pyrimidine, ωB97X (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_23A.svg)**d** 23A · 0.0000\
−0.1802 · π

![pyrimidine, ωB97X (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_19A.svg)**a** 19A · 2.0000\
−0.4380 · σ

(b, c)

![pyrimidine, ωB97X (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_22A.svg)**c** 22A · 0.0000\
−0.1962 · π

![pyrimidine, ωB97X (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_21A.svg)**b** 21A · 2.0000\
−0.3865 · σ

**S2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_S2.py.txt)

(a, d)

![pyrimidine, ωB97X (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1878 · π

![pyrimidine, ωB97X (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4339 · σ

(b, c)

![pyrimidine, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2174 · π

![pyrimidine, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_S2_20A.svg)**b** 20A · 2.0000\
−0.4001 · σ

**T1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_T1.py.txt)

(a, d)

![pyrimidine, ωB97X (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T1_23A.svg)**d** 23A · 0.0000\
−0.2030 · π

![pyrimidine, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T1_18A.svg)**a** 18A · 2.0000\
−0.4452 · σ

(b, c)

![pyrimidine, ωB97X (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T1_22A.svg)**c** 22A · 0.0000\
−0.2052 · π

![pyrimidine, ωB97X (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T1_21A.svg)**b** 21A · 2.0000\
−0.3844 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_T2.py.txt)

(a, d)

![pyrimidine, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T2_22A.svg)**d** 22A · 0.0000\
−0.1791 · π

![pyrimidine, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T2_18A.svg)**a** 18A · 2.0000\
−0.4297 · π

(b, c)

![pyrimidine, ωB97X (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T2_23A.svg)**c** 23A · 0.0000\
−0.1771 · π

![pyrimidine, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3988 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66_S1.py.txt)

(a, f)

![pyrimidine, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_24A.svg)**f** 24A · 0.0000\
−0.1057 · π

![pyrimidine, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_18A.svg)**a** 18A · 2.0000\
−0.4404 · σ

(b, e)

![pyrimidine, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_23A.svg)**e** 23A · 0.0000\
−0.2274 · π

![pyrimidine, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_21A.svg)**b** 21A · 2.0000\
−0.3943 · σ

(c, d)

![pyrimidine, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_22A.svg)**d** 22A · 0.0000\
−0.2503 · π

![pyrimidine, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S1_20A.svg)**c** 20A · 2.0000\
−0.4086 · π

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66_S2.py.txt)

(a, f)

![pyrimidine, ωB97X (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1044 · π

![pyrimidine, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_18A.svg)**a** 18A · 2.0000\
−0.4413 · σ

(b, e)

![pyrimidine, ωB97X (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_23A.svg)**e** 23A · 0.0000\
−0.2121 · π

![pyrimidine, ωB97X (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_21A.svg)**b** 21A · 2.0000\
−0.3965 · σ

(c, d)

![pyrimidine, ωB97X (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2639 · π

![pyrimidine, ωB97X (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_S2_20A.svg)**c** 20A · 2.0000\
−0.4077 · π

**T2**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66.py.txt)

(a, f)

![pyrimidine, ωB97X (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.1256 · π

![pyrimidine, ωB97X (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_15A.svg)**a** 15A · 2.0000\
−0.5583 · π

(b, e)

![pyrimidine, ωB97X (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_22A.svg)**e** 22A · 0.0001\
−0.2960 · π

![pyrimidine, ωB97X (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_18A.svg)**b** 18A · 1.9999\
−0.4417 · π

(c, d)

![pyrimidine, ωB97X (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_23A.svg)**d** 23A · 0.0001\
−0.2014 · π

![pyrimidine, ωB97X (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_66_20A.svg)**c** 20A · 1.9999\
−0.4125 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88.py.txt)

(a, h)

![pyrimidine, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.1017 · σ<sup>f</sup>

![pyrimidine, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_17A.svg)**a** 17A · 2.0000\
−0.5505 · σ

(b, g)

![pyrimidine, ωB97X (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_24A.svg)**g** 24A · 0.0000\
−0.2216 · π

![pyrimidine, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_18A.svg)**b** 18A · 2.0000\
−0.4576 · π

(c, f)

![pyrimidine, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_22A.svg)**f** 22A · 0.0000\
−0.3649 · π

![pyrimidine, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_20A.svg)**c** 20A · 2.0000\
−0.4210 · π

(d, e)

![pyrimidine, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_23A.svg)**e** 23A · 0.0000\
−0.2833 · π

![pyrimidine, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_21A.svg)**d** 21A · 2.0000\
−0.4079 · σ

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88_S2.py.txt)

(a, h)

![pyrimidine, ωB97X (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_25A.svg)**h** 25A · 0.0000\
−0.1055 · σ<sup>f</sup>

![pyrimidine, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_17A.svg)**a** 17A · 2.0000\
−0.5466 · σ

(b, g)

![pyrimidine, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_22A.svg)**g** 22A · 0.0001\
−0.3900 · π

![pyrimidine, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_18A.svg)**b** 18A · 1.9999\
−0.4638 · π

(c, f)

![pyrimidine, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_24A.svg)**f** 24A · 0.0000\
−0.2175 · π

![pyrimidine, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_20A.svg)**c** 20A · 2.0000\
−0.4191 · π

(d, e)

![pyrimidine, ωB97X (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_23A.svg)**e** 23A · 0.0000\
−0.2601 · π

![pyrimidine, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_S2_21A.svg)**d** 21A · 2.0000\
−0.4098 · σ

T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88_T2.py.txt)

(a, h)

![pyrimidine, ωB97X (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_25A.svg)**h** 25A · 0.0000\
−0.0863 · σ<sup>f</sup>

![pyrimidine, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_16A.svg)**a** 16A · 2.0000\
−0.5679 · σ

(b, g)

![pyrimidine, ωB97X (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_24A.svg)**g** 24A · 0.0000\
−0.0945 · π

![pyrimidine, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_15A.svg)**b** 15A · 2.0000\
−0.5858 · π

(c, f)

![pyrimidine, ωB97X (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_23A.svg)**f** 23A · 0.0000\
−0.2144 · π

![pyrimidine, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_18A.svg)**c** 18A · 2.0000\
−0.4611 · π

(d, e)

![pyrimidine, ωB97X (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_22A.svg)**e** 22A · 0.0000\
−0.2738 · π

![pyrimidine, ωB97X (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrimidine/wb_88_T2_20A.svg)**d** 20A · 2.0000\
−0.4298 · π

[← pyridine](https://reksstudio.github.io/main/results/quest/quest3-pyridine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-pyrimidine) · [pyrrole →](https://reksstudio.github.io/main/results/quest/quest3-pyrrole/index.md)

## Linked files

[inputs/quest/quest3_pyrimidine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22.py.txt)

[inputs/quest/quest3_pyrimidine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22_S2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_22_T2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_S1.py.txt)

[inputs/quest/quest3_pyrimidine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44.py.txt)

[inputs/quest/quest3_pyrimidine_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_T1.py.txt)

[inputs/quest/quest3_pyrimidine_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_44_T2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66.py.txt)

[inputs/quest/quest3_pyrimidine_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66_S2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_66_T2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88.py.txt)

[inputs/quest/quest3_pyrimidine_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88_S2.py.txt)

[inputs/quest/quest3_pyrimidine_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_bh_88_T2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22.py.txt)

[inputs/quest/quest3_pyrimidine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22_S2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_22_T2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44.py.txt)

[inputs/quest/quest3_pyrimidine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_S2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_T1.py.txt)

[inputs/quest/quest3_pyrimidine_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_44_T2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66.py.txt)

[inputs/quest/quest3_pyrimidine_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66_S2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_66_T2.py.txt)

[inputs/quest/quest3_pyrimidine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_88.py.txt)

[inputs/quest/quest3_pyrimidine_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_m08_88_T2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22.py.txt)

[inputs/quest/quest3_pyrimidine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22_S2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_22_T2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44.py.txt)

[inputs/quest/quest3_pyrimidine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_S2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_T1.py.txt)

[inputs/quest/quest3_pyrimidine_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_44_T2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66_S1.py.txt)

[inputs/quest/quest3_pyrimidine_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66_S2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_66.py.txt)

[inputs/quest/quest3_pyrimidine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88.py.txt)

[inputs/quest/quest3_pyrimidine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88_S2.py.txt)

[inputs/quest/quest3_pyrimidine_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrimidine_wb_88_T2.py.txt)
