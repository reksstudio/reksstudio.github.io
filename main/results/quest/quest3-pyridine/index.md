# pyridine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-pyridine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyridine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyridine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyridine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 4.95 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.908** | **−0.042** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.873 | −0.077 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 5.032 | +0.082 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.056 | +0.106 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.911** | **−0.039** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.902 | −0.048 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 5.075 | +0.125 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.012 | +0.062 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.904** | **−0.046** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.890 | −0.060 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 5.055 | +0.105 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.158 | +0.208 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 5.14 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.937 | +0.797 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 5.943 | +0.803 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.372** | **+0.232** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.546 | +0.406 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.936 | +0.796 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 5.867 | +0.727 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.419** | **+0.279** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.491 | +0.351 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.055 | +0.915 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.026 | +0.886 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.472** | **+0.332** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.557 | +0.417 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A<sub>1</sub> 4.30 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.699 | +0.399 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.599 | +0.299 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.261** | **−0.039** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.406 | +0.106 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.854 | +0.554 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.774 | +0.474 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t1) | **4.465** | **+0.165** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.573 | +0.273 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 4.774 | +0.474 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 4.689 | +0.389 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.389 | +0.089 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.381** | **+0.081** | A<sub>1</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>1</sub> 4.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.344 | −0.116 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.307 | −0.153 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t2) | **4.422** | **−0.038** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.362 | −0.098 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.481 | +0.021 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.472 | +0.012 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 4.609 | +0.149 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.452** | **−0.008** | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.389 | −0.071 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.369 | −0.091 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t2) | **4.492** | **+0.032** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.589 | +0.129 | B<sub>1</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22.py.txt)

(a, b)

![pyridine, BH\&HLYP (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.1506 · π

![pyridine, BH\&HLYP (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_19A.svg)**a** 19A · 2.0000\
−0.3663 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22_S2.py.txt)

(a, b)

![pyridine, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1100 · π

![pyridine, BH\&HLYP (2,2), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3215 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22_T1.py.txt)

(a, b)

![pyridine, BH\&HLYP (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_T1_22A.svg)**b** 22A · 0.0002\
−0.0989 · π

![pyridine, BH\&HLYP (2,2), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_22_T1_21A.svg)**a** 21A · 1.9998\
−0.3150 · π

### BH\&HLYP, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_44.py.txt)

(a, d)

![pyridine, BH\&HLYP (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_22A.svg)**d** 22A · 0.0000\
−0.1590 · π

![pyridine, BH\&HLYP (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_19A.svg)**a** 19A · 2.0000\
−0.3665 · σ

(b, c)

![pyridine, BH\&HLYP (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_23A.svg)**c** 23A · 0.0002\
−0.1460 · π

![pyridine, BH\&HLYP (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_21A.svg)**b** 21A · 1.9998\
−0.3244 · π

S2, T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_44_S2.py.txt)

(a, d)

![pyridine, BH\&HLYP (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_S2_22A.svg)**d** 22A · 0.0001\
−0.1099 · π

![pyridine, BH\&HLYP (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_S2_19A.svg)**a** 19A · 1.9999\
−0.3465 · π

(b, c)

![pyridine, BH\&HLYP (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_S2_23A.svg)**c** 23A · 0.0002\
−0.1058 · π

![pyridine, BH\&HLYP (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_44_S2_21A.svg)**b** 21A · 1.9998\
−0.3184 · π

### BH\&HLYP, (6,6)

S1, **T2**

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_66_T2.py.txt)

(a, f)

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_23A.svg)**f** 23A · 0.0000\
−0.1844 · π

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_19A.svg)**a** 19A · 2.0000\
−0.3691 · σ

(b, e)

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_24A.svg)**e** 24A · 0.0000\
−0.0532 · π

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_20A.svg)**b** 20A · 2.0000\
−0.3686 · π

(c, d)

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_22A.svg)**d** 22A · 0.0003\
−0.1918 · π

![pyridine, BH\&HLYP (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_T2_21A.svg)**c** 21A · 1.9997\
−0.3288 · π

**S2**, **T1**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_66.py.txt)

(a, f)

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.0595 · π

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_16A.svg)**a** 16A · 2.0000\
−0.4803 · π

(b, e)

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_23A.svg)**e** 23A · 0.0004\
−0.1568 · π

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_19A.svg)**b** 19A · 1.9996\
−0.3575 · π

(c, d)

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_22A.svg)**d** 22A · 0.0003\
−0.2067 · π

![pyridine, BH\&HLYP (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_66_20A.svg)**c** 20A · 1.9997\
−0.3349 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_88.py.txt)

(a, h)

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0654 · σ<sup>f</sup>

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_16A.svg)**a** 16A · 2.0000\
−0.5014 · σ

(b, g)

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_24A.svg)**g** 24A · 0.0000\
−0.1731 · π

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_20A.svg)**b** 20A · 2.0000\
−0.3804 · π

(c, f)

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_23A.svg)**f** 23A · 0.0000\
−0.2325 · π

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_19A.svg)**c** 19A · 2.0000\
−0.3863 · σ

(d, e)

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_22A.svg)**e** 22A · 0.0003\
−0.2878 · π

![pyridine, BH\&HLYP (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_21A.svg)**d** 21A · 1.9997\
−0.3399 · π

S2, T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_88_S2.py.txt)

(a, h)

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_24A.svg)**h** 24A · 0.0000\
−0.0701 · σ<sup>f</sup>

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_15A.svg)**a** 15A · 2.0000\
−0.5365 · σ

(b, g)

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_25A.svg)**g** 25A · 0.0000\
−0.0222 · π

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_17A.svg)**b** 17A · 2.0000\
−0.4899 · π

(c, f)

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_23A.svg)**f** 23A · 0.0002\
−0.1405 · π

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_19A.svg)**c** 19A · 1.9998\
−0.3733 · π

(d, e)

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_22A.svg)**e** 22A · 0.0003\
−0.1785 · π

![pyridine, BH\&HLYP (8,8), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/bh_88_S2_21A.svg)**d** 21A · 1.9997\
−0.3464 · π

### M08-SO, (2,2)

**S1**, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22.py.txt)

(a, b)

![pyridine, M08-SO (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1600 · π

![pyridine, M08-SO (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_19A.svg)**a** 19A · 2.0000\
−0.3623 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22_S2.py.txt)

(a, b)

![pyridine, M08-SO (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1249 · π

![pyridine, M08-SO (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3358 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22_T1.py.txt)

(a, b)

![pyridine, M08-SO (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_T1_22A.svg)**b** 22A · 0.0000\
−0.1196 · π

![pyridine, M08-SO (2,2), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_22_T1_21A.svg)**a** 21A · 2.0000\
−0.3311 · π

### M08-SO, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_44.py.txt)

(a, d)

![pyridine, M08-SO (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_22A.svg)**d** 22A · 0.0000\
−0.1687 · π

![pyridine, M08-SO (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_19A.svg)**a** 19A · 2.0000\
−0.3633 · σ

(b, c)

![pyridine, M08-SO (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_23A.svg)**c** 23A · 0.0000\
−0.1580 · π

![pyridine, M08-SO (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3388 · π

S2, T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_44_S2.py.txt)

(a, d)

![pyridine, M08-SO (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_S2_22A.svg)**d** 22A · 0.0000\
−0.1287 · π

![pyridine, M08-SO (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_S2_19A.svg)**a** 19A · 2.0000\
−0.3622 · π

(b, c)

![pyridine, M08-SO (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_S2_23A.svg)**c** 23A · 0.0000\
−0.1264 · π

![pyridine, M08-SO (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3343 · π

### M08-SO, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66_S1.py.txt)

(a, f)

![pyridine, M08-SO (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_23A.svg)**f** 23A · 0.0000\
−0.1946 · π

![pyridine, M08-SO (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_20A.svg)**a** 20A · 2.0000\
−0.3668 · σ

(b, e)

![pyridine, M08-SO (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_24A.svg)**e** 24A · 0.0000\
−0.0681 · π

![pyridine, M08-SO (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_19A.svg)**b** 19A · 2.0000\
−0.3822 · π

(c, d)

![pyridine, M08-SO (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_22A.svg)**d** 22A · 0.0000\
−0.2062 · π

![pyridine, M08-SO (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_S1_21A.svg)**c** 21A · 2.0000\
−0.3434 · π

**S2**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66.py.txt)

(a, f)

![pyridine, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.0738 · π

![pyridine, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_16A.svg)**a** 16A · 2.0000\
−0.4886 · π

(b, e)

![pyridine, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_23A.svg)**e** 23A · 0.0001\
−0.1617 · π

![pyridine, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_19A.svg)**b** 19A · 1.9999\
−0.3651 · π

(c, d)

![pyridine, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2169 · π

![pyridine, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_20A.svg)**c** 20A · 2.0000\
−0.3524 · π

**T1**

SA: PPS1, OSS6 (c→e), OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66_T1.py.txt)

(a, f)

![pyridine, M08-SO (6,6), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_24A.svg)**f** 24A · 0.0000\
−0.0746 · π

![pyridine, M08-SO (6,6), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_16A.svg)**a** 16A · 2.0000\
−0.4897 · π

(b, e)

![pyridine, M08-SO (6,6), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_22A.svg)**e** 22A · 0.0001\
−0.1667 · π

![pyridine, M08-SO (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_19A.svg)**b** 19A · 1.9999\
−0.3681 · π

(c, d)

![pyridine, M08-SO (6,6), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_23A.svg)**d** 23A · 0.0000\
−0.1498 · π

![pyridine, M08-SO (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_66_T1_21A.svg)**c** 21A · 2.0000\
−0.3385 · π

### M08-SO, (8,8)

S1, **T2**

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_88.py.txt)

(a, h)

![pyridine, M08-SO (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0767 · σ<sup>f</sup>

![pyridine, M08-SO (8,8), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_17A.svg)**a** 17A · 2.0000\
−0.5025 · σ

(b, g)

![pyridine, M08-SO (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_24A.svg)**g** 24A · 0.0000\
−0.1781 · π

![pyridine, M08-SO (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_19A.svg)**b** 19A · 2.0000\
−0.3928 · π

(c, f)

![pyridine, M08-SO (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_23A.svg)**f** 23A · 0.0000\
−0.2398 · π

![pyridine, M08-SO (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_20A.svg)**c** 20A · 2.0000\
−0.3834 · σ

(d, e)

![pyridine, M08-SO (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_22A.svg)**e** 22A · 0.0000\
−0.2927 · π

![pyridine, M08-SO (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_21A.svg)**d** 21A · 2.0000\
−0.3529 · π

S2, T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_88_S2.py.txt)

(a, h)

![pyridine, M08-SO (8,8), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_24A.svg)**h** 24A · 0.0000\
−0.0773 · σ<sup>f</sup>

![pyridine, M08-SO (8,8), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_15A.svg)**a** 15A · 2.0000\
−0.5353 · σ

(b, g)

![pyridine, M08-SO (8,8), S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_25A.svg)**g** 25A · 0.0000\
−0.0415 · π

![pyridine, M08-SO (8,8), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_17A.svg)**b** 17A · 2.0000\
−0.5041 · π

(c, f)

![pyridine, M08-SO (8,8), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_23A.svg)**f** 23A · 0.0000\
−0.1565 · π

![pyridine, M08-SO (8,8), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_19A.svg)**c** 19A · 2.0000\
−0.3866 · π

(d, e)

![pyridine, M08-SO (8,8), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_22A.svg)**e** 22A · 0.0000\
−0.1930 · π

![pyridine, M08-SO (8,8), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/m08_88_S2_21A.svg)**d** 21A · 2.0000\
−0.3603 · π

### ωB97X, (2,2)

**S1**, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22.py.txt)

(a, b)

![pyridine, ωB97X (2,2), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.1936 · π

![pyridine, ωB97X (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_19A.svg)**a** 19A · 2.0000\
−0.3959 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22_S2.py.txt)

(a, b)

![pyridine, ωB97X (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1542 · π

![pyridine, ωB97X (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3728 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22_T1.py.txt)

(a, b)

![pyridine, ωB97X (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_T1_22A.svg)**b** 22A · 0.0001\
−0.1492 · π

![pyridine, ωB97X (2,2), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_22_T1_21A.svg)**a** 21A · 1.9999\
−0.3656 · π

### ωB97X, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_44.py.txt)

(a, d)

![pyridine, ωB97X (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_22A.svg)**d** 22A · 0.0000\
−0.2009 · π

![pyridine, ωB97X (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_19A.svg)**a** 19A · 2.0000\
−0.3966 · σ

(b, c)

![pyridine, ωB97X (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_23A.svg)**c** 23A · 0.0001\
−0.1899 · π

![pyridine, ωB97X (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_21A.svg)**b** 21A · 1.9999\
−0.3752 · π

S2, T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_44_S2.py.txt)

(a, d)

![pyridine, ωB97X (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_S2_22A.svg)**d** 22A · 0.0001\
−0.1574 · π

![pyridine, ωB97X (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_S2_19A.svg)**a** 19A · 1.9999\
−0.3968 · π

(b, c)

![pyridine, ωB97X (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_S2_23A.svg)**c** 23A · 0.0001\
−0.1543 · π

![pyridine, ωB97X (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_44_S2_20A.svg)**b** 20A · 1.9999\
−0.3693 · π

### ωB97X, (6,6)

S1, **T2**

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_66_T2.py.txt)

(a, f)

![pyridine, ωB97X (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_23A.svg)**f** 23A · 0.0000\
−0.2243 · π

![pyridine, ωB97X (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_20A.svg)**a** 20A · 2.0000\
−0.3983 · σ

(b, e)

![pyridine, ωB97X (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_24A.svg)**e** 24A · 0.0000\
−0.0917 · π

![pyridine, ωB97X (6,6), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_19A.svg)**b** 19A · 2.0000\
−0.4160 · π

(c, d)

![pyridine, ωB97X (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_22A.svg)**d** 22A · 0.0001\
−0.2312 · π

![pyridine, ωB97X (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_T2_21A.svg)**c** 21A · 1.9999\
−0.3781 · π

**S2**, T1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_66.py.txt)

(a, f)

![pyridine, ωB97X (6,6), S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.0997 · π

![pyridine, ωB97X (6,6), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_16A.svg)**a** 16A · 2.0000\
−0.5293 · π

(b, e)

![pyridine, ωB97X (6,6), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_23A.svg)**e** 23A · 0.0002\
−0.1981 · π

![pyridine, ωB97X (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_19A.svg)**b** 19A · 1.9998\
−0.4049 · π

(c, d)

![pyridine, ωB97X (6,6), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_22A.svg)**d** 22A · 0.0001\
−0.2475 · π

![pyridine, ωB97X (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_66_20A.svg)**c** 20A · 1.9999\
−0.3833 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88_S1.py.txt)

(a, h)

![pyridine, ωB97X (8,8), S1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_25A.svg)**h** 25A · 0.0000\
−0.0813 · σ<sup>f</sup>

![pyridine, ωB97X (8,8), S1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_15A.svg)**a** 15A · 2.0000\
−0.5625 · σ

(b, g)

![pyridine, ωB97X (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_24A.svg)**g** 24A · 0.0000\
−0.2120 · π

![pyridine, ωB97X (8,8), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_19A.svg)**b** 19A · 2.0000\
−0.4276 · π

(c, f)

![pyridine, ωB97X (8,8), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_23A.svg)**f** 23A · 0.0000\
−0.2746 · π

![pyridine, ωB97X (8,8), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_20A.svg)**c** 20A · 2.0000\
−0.4185 · σ

(d, e)

![pyridine, ωB97X (8,8), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_22A.svg)**e** 22A · 0.0002\
−0.3603 · π

![pyridine, ωB97X (8,8), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S1_21A.svg)**d** 21A · 1.9998\
−0.3933 · π

S2

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88_S2.py.txt)

(a, h)

![pyridine, ωB97X (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0824 · σ<sup>f</sup>

![pyridine, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_15A.svg)**a** 15A · 2.0000\
−0.5685 · σ

(b, g)

![pyridine, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_24A.svg)**g** 24A · 0.0000\
−0.2223 · π

![pyridine, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_17A.svg)**b** 17A · 2.0000\
−0.5356 · π

(c, f)

![pyridine, ωB97X (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_23A.svg)**f** 23A · 0.0001\
−0.2473 · π

![pyridine, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_19A.svg)**c** 19A · 1.9999\
−0.4269 · π

(d, e)

![pyridine, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_22A.svg)**e** 22A · 0.0002\
−0.3780 · π

![pyridine, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_S2_20A.svg)**d** 20A · 1.9998\
−0.4058 · π

**T1**

SA: PPS1, OSS8 (d→f), OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88.py.txt)

(a, h)

![pyridine, ωB97X (8,8), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.0840 · σ<sup>f</sup>

![pyridine, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_15A.svg)**a** 15A · 2.0000\
−0.5579 · σ

(b, g)

![pyridine, ωB97X (8,8), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_24A.svg)**g** 24A · 0.0000\
−0.2247 · π

![pyridine, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_17A.svg)**b** 17A · 2.0000\
−0.5351 · π

(c, f)

![pyridine, ωB97X (8,8), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_22A.svg)**f** 22A · 0.0001\
−0.2449 · π

![pyridine, ωB97X (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_19A.svg)**c** 19A · 1.9999\
−0.4131 · π

(d, e)

![pyridine, ωB97X (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_23A.svg)**e** 23A · 0.0001\
−0.2393 · π

![pyridine, ωB97X (8,8), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridine/wb_88_21A.svg)**d** 21A · 1.9999\
−0.3868 · π

[← pyridazine](https://reksstudio.github.io/main/results/quest/quest3-pyridazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-pyridine) · [pyrimidine →](https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/index.md)

## Linked files

[inputs/quest/quest3_pyridine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22.py.txt)

[inputs/quest/quest3_pyridine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22_S2.py.txt)

[inputs/quest/quest3_pyridine_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_22_T1.py.txt)

[inputs/quest/quest3_pyridine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_44.py.txt)

[inputs/quest/quest3_pyridine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_44_S2.py.txt)

[inputs/quest/quest3_pyridine_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_66_T2.py.txt)

[inputs/quest/quest3_pyridine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_66.py.txt)

[inputs/quest/quest3_pyridine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_88.py.txt)

[inputs/quest/quest3_pyridine_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_bh_88_S2.py.txt)

[inputs/quest/quest3_pyridine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22.py.txt)

[inputs/quest/quest3_pyridine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22_S2.py.txt)

[inputs/quest/quest3_pyridine_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_22_T1.py.txt)

[inputs/quest/quest3_pyridine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_44.py.txt)

[inputs/quest/quest3_pyridine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_44_S2.py.txt)

[inputs/quest/quest3_pyridine_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66_S1.py.txt)

[inputs/quest/quest3_pyridine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66.py.txt)

[inputs/quest/quest3_pyridine_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_66_T1.py.txt)

[inputs/quest/quest3_pyridine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_88.py.txt)

[inputs/quest/quest3_pyridine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_m08_88_S2.py.txt)

[inputs/quest/quest3_pyridine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22.py.txt)

[inputs/quest/quest3_pyridine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22_S2.py.txt)

[inputs/quest/quest3_pyridine_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_22_T1.py.txt)

[inputs/quest/quest3_pyridine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_44.py.txt)

[inputs/quest/quest3_pyridine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_44_S2.py.txt)

[inputs/quest/quest3_pyridine_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_66_T2.py.txt)

[inputs/quest/quest3_pyridine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_66.py.txt)

[inputs/quest/quest3_pyridine_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88_S1.py.txt)

[inputs/quest/quest3_pyridine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88_S2.py.txt)

[inputs/quest/quest3_pyridine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridine_wb_88.py.txt)
