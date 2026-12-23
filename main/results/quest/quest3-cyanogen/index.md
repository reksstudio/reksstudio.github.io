# cyanogen — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyanogen/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyanogen

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [Orbitals](#orbitals)

![cyanogen: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanogen.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: Σ<sub>u</sub><sup>−</sup> 6.39 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.833 | −0.557 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 6.141 | −0.249 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **6.387** | **−0.003** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 6.052 | −0.338 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 6.188 | −0.202 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 6.311 | −0.079 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 6.474 | +0.084 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **6.362** | **−0.027** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 6.098 | −0.292 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 6.392 | +0.002 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **6.391** | **+0.001** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 6.223 | −0.167 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: Δ<sub>u</sub> 6.66 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.833 | −0.827 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.956 | −0.704 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **6.207** | **−0.453** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.818 | −0.842 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 6.188 | −0.472 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 6.508 | −0.152 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **6.711** | **+0.051** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 6.122 | −0.538 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.098 | −0.562 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.200 | −0.460 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **6.620** | **−0.040** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.998 | −0.662 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: Σ<sub>u</sub><sup>+</sup> 4.91 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 5.217 | +0.307 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.075 | +0.165 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 5.145 | +0.235 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.838** | **−0.072** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 5.571 | +0.661 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.460 | +0.550 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.621 | +0.711 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **5.008** | **+0.098** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 5.438 | +0.528 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.298 | +0.388 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.487 | +0.577 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.897** | **−0.013** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |

<sup>a</sup> SSR irrep in the abelian subgroup, consistent with the TBE irrep by the correlation D<sub>∞h</sub> → D<sub>2h</sub>.

## Active orbitals

SA-REKS orbitals of the calculations in the tables, linear molecule: slice in a plane through the axis, turned per orbital to its largest lobe; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: symmetry about the molecular axis.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22.py.txt)

(a, b)

![cyanogen, BH\&HLYP (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_14A.svg)**b** 14A · 0.0000\
−0.2204 · π

![cyanogen, BH\&HLYP (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_12A.svg)**a** 12A · 2.0000\
−0.4452 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22_S2.py.txt)

(a, b)

![cyanogen, BH\&HLYP (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_S2_14A.svg)**b** 14A · 0.0000\
−0.2204 · π

![cyanogen, BH\&HLYP (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4452 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22_T1.py.txt)

(a, b)

![cyanogen, BH\&HLYP (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_T1_14A.svg)**b** 14A · 0.0003\
−0.1902 · π

![cyanogen, BH\&HLYP (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_22_T1_13A.svg)**a** 13A · 1.9997\
−0.4398 · π

### BH\&HLYP, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_44.py.txt)

(a, d)

![cyanogen, BH\&HLYP (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_44_15A.svg)**d** 15A · 0.0003\
−0.1943 · π

![cyanogen, BH\&HLYP (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_44_13A.svg)**a** 13A · 1.9997\
−0.4440 · π

(b, c)

![cyanogen, BH\&HLYP (4,4), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_44_14A.svg)**c** 14A · 0.0003\
−0.1943 · π

![cyanogen, BH\&HLYP (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_44_12A.svg)**b** 12A · 1.9997\
−0.4440 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS16 (a→d), OSS8 (b→f), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66.py.txt)

(a, f)

![cyanogen, BH\&HLYP (6,6), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_16A.svg)**f** 16A · 0.0000\
−0.0701 · σ

![cyanogen, BH\&HLYP (6,6), S1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_7A.svg)**a** 7A · 2.0000\
−0.8780 · σ

(b, e)

![cyanogen, BH\&HLYP (6,6), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_15A.svg)**e** 15A · 0.0004\
−0.2261 · π

![cyanogen, BH\&HLYP (6,6), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_13A.svg)**b** 13A · 1.9996\
−0.4664 · π

(c, d)

![cyanogen, BH\&HLYP (6,6), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_14A.svg)**d** 14A · 0.0004\
−0.2261 · π

![cyanogen, BH\&HLYP (6,6), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_12A.svg)**c** 12A · 1.9996\
−0.4664 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); weights: PPS1 0.900, each other 0.014. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66_S2.py.txt)

(a, f)

![cyanogen, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_16A.svg)**f** 16A · 0.0000\
−0.0798 · σ

![cyanogen, BH\&HLYP (6,6), S2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_7A.svg)**a** 7A · 2.0000\
−0.8543 · σ

(b, e)

![cyanogen, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_15A.svg)**e** 15A · 0.0003\
−0.2328 · π

![cyanogen, BH\&HLYP (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_12A.svg)**b** 12A · 1.9997\
−0.4343 · π

(c, d)

![cyanogen, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_14A.svg)**d** 14A · 0.0004\
−0.2456 · π

![cyanogen, BH\&HLYP (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_S2_13A.svg)**c** 13A · 1.9996\
−0.4335 · π

T1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66_T1.py.txt)

(a, f)

![cyanogen, BH\&HLYP (6,6), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_16A.svg)**f** 16A · 0.0000\
−0.1190 · σ

![cyanogen, BH\&HLYP (6,6), T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_7A.svg)**a** 7A · 2.0000\
−0.8724 · σ

(b, e)

![cyanogen, BH\&HLYP (6,6), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_15A.svg)**e** 15A · 0.0007\
−0.2562 · π

![cyanogen, BH\&HLYP (6,6), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_13A.svg)**b** 13A · 1.9993\
−0.4575 · π

(c, d)

![cyanogen, BH\&HLYP (6,6), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_14A.svg)**d** 14A · 0.0007\
−0.3027 · π

![cyanogen, BH\&HLYP (6,6), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_66_T1_12A.svg)**c** 12A · 1.9993\
−0.4621 · π

### BH\&HLYP, (8,8)

S1, S2, **T1**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_88.py.txt)

(a, h)

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_16A.svg)**h** 16A · 0.0000\
−0.0341 · π

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_9A.svg)**a** 9A · 2.0000\
−0.5395 · π

(b, g)

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_17A.svg)**g** 17A · 0.0000\
−0.0234 · π

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_10A.svg)**b** 10A · 2.0000\
−0.5333 · π

(c, f)

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_15A.svg)**f** 15A · 0.0003\
−0.2167 · π

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_12A.svg)**c** 12A · 1.9997\
−0.4550 · π

(d, e)

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_14A.svg)**e** 14A · 0.0004\
−0.2536 · π

![cyanogen, BH\&HLYP (8,8), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/bh_88_13A.svg)**d** 13A · 1.9996\
−0.4501 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22.py.txt)

(a, b)

![cyanogen, M08-SO (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_14A.svg)**b** 14A · 0.0000\
−0.2231 · π

![cyanogen, M08-SO (2,2), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_13A.svg)**a** 13A · 2.0000\
−0.4522 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22_S2.py.txt)

(a, b)

![cyanogen, M08-SO (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_S2_14A.svg)**b** 14A · 0.0000\
−0.2231 · π

![cyanogen, M08-SO (2,2), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_S2_13A.svg)**a** 13A · 2.0000\
−0.4522 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22_T1.py.txt)

(a, b)

![cyanogen, M08-SO (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_T1_14A.svg)**b** 14A · 0.0001\
−0.2000 · π

![cyanogen, M08-SO (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_22_T1_13A.svg)**a** 13A · 1.9999\
−0.4480 · π

### M08-SO, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_44.py.txt)

(a, d)

![cyanogen, M08-SO (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_44_15A.svg)**d** 15A · 0.0001\
−0.2046 · π

![cyanogen, M08-SO (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_44_13A.svg)**a** 13A · 1.9999\
−0.4533 · π

(b, c)

![cyanogen, M08-SO (4,4), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_44_14A.svg)**c** 14A · 0.0001\
−0.2046 · π

![cyanogen, M08-SO (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_44_12A.svg)**b** 12A · 1.9999\
−0.4533 · π

### M08-SO, (6,6)

S1, **S2**, T1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_66.py.txt)

(a, f)

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_16A.svg)**f** 16A · 0.0000\
−0.0846 · σ

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_7A.svg)**a** 7A · 2.0000\
−0.8534 · σ

(b, e)

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_15A.svg)**e** 15A · 0.0001\
−0.2326 · π

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_12A.svg)**b** 12A · 1.9999\
−0.4734 · π

(c, d)

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_14A.svg)**d** 14A · 0.0001\
−0.2500 · π

![cyanogen, M08-SO (6,6), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_66_13A.svg)**c** 13A · 1.9999\
−0.4716 · π

### M08-SO, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88.py.txt)

(a, h)

![cyanogen, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_16A.svg)**h** 16A · 0.0000\
−0.0490 · π

![cyanogen, M08-SO (8,8), S1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_8A.svg)**a** 8A · 2.0000\
−0.5479 · π

(b, g)

![cyanogen, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_17A.svg)**g** 17A · 0.0000\
−0.0403 · π

![cyanogen, M08-SO (8,8), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_9A.svg)**b** 9A · 2.0000\
−0.5418 · π

(c, f)

![cyanogen, M08-SO (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_15A.svg)**f** 15A · 0.0001\
−0.2244 · π

![cyanogen, M08-SO (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_12A.svg)**c** 12A · 1.9999\
−0.4627 · π

(d, e)

![cyanogen, M08-SO (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_14A.svg)**e** 14A · 0.0001\
−0.2615 · π

![cyanogen, M08-SO (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_13A.svg)**d** 13A · 1.9999\
−0.4587 · π

S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e); weights: PPS1 0.400, each other 0.050. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88_S2.py.txt)

(a, h)

![cyanogen, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_16A.svg)**h** 16A · 0.0000\
−0.0495 · π

![cyanogen, M08-SO (8,8), S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_8A.svg)**a** 8A · 2.0000\
−0.5393 · π

(b, g)

![cyanogen, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_17A.svg)**g** 17A · 0.0000\
−0.0404 · π

![cyanogen, M08-SO (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_9A.svg)**b** 9A · 2.0000\
−0.5362 · π

(c, f)

![cyanogen, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_15A.svg)**f** 15A · 0.0001\
−0.2283 · π

![cyanogen, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_12A.svg)**c** 12A · 1.9999\
−0.4545 · π

(d, e)

![cyanogen, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_14A.svg)**e** 14A · 0.0001\
−0.2549 · π

![cyanogen, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_S2_13A.svg)**d** 13A · 1.9999\
−0.4516 · π

**T1**

SA: PPS1, OSS3 (c→f), OSS4 (d→e), OSS7 (c→e), OSS8 (d→f); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88_T1.py.txt)

(a, h)

![cyanogen, M08-SO (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_17A.svg)**h** 17A · 0.0000\
−0.1054 · π

![cyanogen, M08-SO (8,8), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_9A.svg)**a** 9A · 2.0000\
−0.5345 · π

(b, g)

![cyanogen, M08-SO (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_16A.svg)**g** 16A · 0.0000\
−0.1054 · π

![cyanogen, M08-SO (8,8), T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_8A.svg)**b** 8A · 2.0000\
−0.5345 · π

(c, f)

![cyanogen, M08-SO (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_15A.svg)**f** 15A · 0.0001\
−0.2317 · π

![cyanogen, M08-SO (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_13A.svg)**c** 13A · 1.9999\
−0.4605 · π

(d, e)

![cyanogen, M08-SO (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_14A.svg)**e** 14A · 0.0001\
−0.2317 · π

![cyanogen, M08-SO (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/m08_88_T1_12A.svg)**d** 12A · 1.9999\
−0.4605 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22.py.txt)

(a, b)

![cyanogen, ωB97X (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_14A.svg)**b** 14A · 0.0000\
−0.2586 · π

![cyanogen, ωB97X (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_12A.svg)**a** 12A · 2.0000\
−0.4897 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22_S2.py.txt)

(a, b)

![cyanogen, ωB97X (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_S2_14A.svg)**b** 14A · 0.0000\
−0.2586 · π

![cyanogen, ωB97X (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4897 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22_T1.py.txt)

(a, b)

![cyanogen, ωB97X (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_T1_14A.svg)**b** 14A · 0.0001\
−0.2354 · π

![cyanogen, ωB97X (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_22_T1_13A.svg)**a** 13A · 1.9999\
−0.4835 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_44.py.txt)

(a, d)

![cyanogen, ωB97X (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_14A.svg)**d** 14A · 0.0001\
−0.2437 · π

![cyanogen, ωB97X (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_13A.svg)**a** 13A · 1.9999\
−0.4882 · π

(b, c)

![cyanogen, ωB97X (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_15A.svg)**c** 15A · 0.0001\
−0.2386 · π

![cyanogen, ωB97X (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_12A.svg)**b** 12A · 1.9999\
−0.4890 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_44_S2.py.txt)

(a, d)

![cyanogen, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_S2_15A.svg)**d** 15A · 0.0001\
−0.2394 · π

![cyanogen, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_S2_13A.svg)**a** 13A · 1.9999\
−0.4873 · π

(b, c)

![cyanogen, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_S2_14A.svg)**c** 14A · 0.0001\
−0.2394 · π

![cyanogen, ωB97X (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_44_S2_12A.svg)**b** 12A · 1.9999\
−0.4873 · π

### ωB97X, (6,6)

**S1**, **S2**, T1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_66.py.txt)

(a, f)

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_16A.svg)**f** 16A · 0.0000\
−0.1080 · σ

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_7A.svg)**a** 7A · 2.0000\
−0.8902 · σ

(b, e)

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_15A.svg)**e** 15A · 0.0001\
−0.2647 · π

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_12A.svg)**b** 12A · 1.9999\
−0.5024 · π

(c, d)

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_14A.svg)**d** 14A · 0.0001\
−0.2769 · π

![cyanogen, ωB97X (6,6), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_66_13A.svg)**c** 13A · 1.9999\
−0.5021 · π

### ωB97X, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_88_S1.py.txt)

(a, h)

![cyanogen, ωB97X (8,8), S1 S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_16A.svg)**h** 16A · 0.0000\
−0.0691 · π

![cyanogen, ωB97X (8,8), S1 S2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_8A.svg)**a** 8A · 2.0000\
−0.5780 · π

(b, g)

![cyanogen, ωB97X (8,8), S1 S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_17A.svg)**g** 17A · 0.0000\
−0.0585 · π

![cyanogen, ωB97X (8,8), S1 S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_9A.svg)**b** 9A · 2.0000\
−0.5746 · π

(c, f)

![cyanogen, ωB97X (8,8), S1 S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_15A.svg)**f** 15A · 0.0001\
−0.2574 · π

![cyanogen, ωB97X (8,8), S1 S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_12A.svg)**c** 12A · 1.9999\
−0.4902 · π

(d, e)

![cyanogen, ωB97X (8,8), S1 S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_14A.svg)**e** 14A · 0.0001\
−0.2853 · π

![cyanogen, ωB97X (8,8), S1 S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_S1_13A.svg)**d** 13A · 1.9999\
−0.4875 · π

**T1**

SA: PPS1, OSS1 (a→h), OSS2 (b→g), OSS3 (c→f), OSS4 (d→e), OSS7 (c→e), OSS8 (d→f); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_88.py.txt)

(a, h)

![cyanogen, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_17A.svg)**h** 17A · 0.0000\
−0.0805 · π

![cyanogen, ωB97X (8,8), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_9A.svg)**a** 9A · 2.0000\
−0.5715 · π

(b, g)

![cyanogen, ωB97X (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_16A.svg)**g** 16A · 0.0000\
−0.0805 · π

![cyanogen, ωB97X (8,8), T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_8A.svg)**b** 8A · 2.0000\
−0.5715 · π

(c, f)

![cyanogen, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_15A.svg)**f** 15A · 0.0002\
−0.2704 · π

![cyanogen, ωB97X (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_13A.svg)**c** 13A · 1.9998\
−0.4907 · π

(d, e)

![cyanogen, ωB97X (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_14A.svg)**e** 14A · 0.0002\
−0.2704 · π

![cyanogen, ωB97X (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanogen/wb_88_12A.svg)**d** 12A · 1.9998\
−0.4907 · π

[← cyanoformaldehyde](https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyanogen) · [cyclopentadiene →](https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/index.md)

## Linked files

[inputs/quest/quest3_cyanogen_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22.py.txt)

[inputs/quest/quest3_cyanogen_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22_S2.py.txt)

[inputs/quest/quest3_cyanogen_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_22_T1.py.txt)

[inputs/quest/quest3_cyanogen_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_44.py.txt)

[inputs/quest/quest3_cyanogen_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66.py.txt)

[inputs/quest/quest3_cyanogen_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66_S2.py.txt)

[inputs/quest/quest3_cyanogen_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_66_T1.py.txt)

[inputs/quest/quest3_cyanogen_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_bh_88.py.txt)

[inputs/quest/quest3_cyanogen_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22.py.txt)

[inputs/quest/quest3_cyanogen_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22_S2.py.txt)

[inputs/quest/quest3_cyanogen_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_22_T1.py.txt)

[inputs/quest/quest3_cyanogen_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_44.py.txt)

[inputs/quest/quest3_cyanogen_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_66.py.txt)

[inputs/quest/quest3_cyanogen_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88.py.txt)

[inputs/quest/quest3_cyanogen_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88_S2.py.txt)

[inputs/quest/quest3_cyanogen_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_m08_88_T1.py.txt)

[inputs/quest/quest3_cyanogen_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22.py.txt)

[inputs/quest/quest3_cyanogen_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22_S2.py.txt)

[inputs/quest/quest3_cyanogen_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_22_T1.py.txt)

[inputs/quest/quest3_cyanogen_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_44.py.txt)

[inputs/quest/quest3_cyanogen_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_44_S2.py.txt)

[inputs/quest/quest3_cyanogen_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_66.py.txt)

[inputs/quest/quest3_cyanogen_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_88_S1.py.txt)

[inputs/quest/quest3_cyanogen_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanogen_wb_88.py.txt)
