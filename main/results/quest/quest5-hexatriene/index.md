# hexatriene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-hexatriene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# hexatriene

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![hexatriene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_hexatriene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>u</sub> 5.37 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.797 | −0.573 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.888 | −0.482 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.981 | −0.389 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.145** | **−0.225** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.608 | −0.762 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.727 | −0.643 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.858 | −0.512 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.925** | **−0.445** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.119 | −0.251 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.217 | −0.153 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.370** | **+0.000** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.403 | +0.033 | B<sub>u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>g</sub> 5.62 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 6.866 | +1.246 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.688 | +0.068 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(6,6)](#bh-66) | 5.770 | +0.150 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.576** | **−0.044** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| M08-SO | [(2,2)](#m08-22-s2) | 6.700 | +1.080 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.637 | +0.017 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(6,6)](#m08-66-s2) | 5.561 | −0.059 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [**(8,8)**](#m08-88) | **5.616** | **−0.004** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| ωB97X | [(2,2)](#wb-22-s2) | 7.134 | +1.514 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **5.617** | **−0.003** | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(6,6)](#wb-66-t2) | 5.585 | −0.035 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |
| | [(8,8)](#wb-88) | 5.745 | +0.125 | A<sub>g</sub> | 2(π→π<sup>\*</sup>) |

### T1 {#t1}

TBE: B<sub>u</sub> 2.73 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.930 | +0.200 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 2.799 | +0.069 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.744 | +0.014 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-t1) | **2.736** | **+0.006** | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.079 | +0.349 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 2.944 | +0.214 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **2.785** | **+0.055** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.855 | +0.125 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.098 | +0.368 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 3.031 | +0.301 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **2.834** | **+0.104** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.933 | +0.203 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>g</sub> 4.36 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.374 | +1.014 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.302** | **−0.058** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.239 | −0.122 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 4.186 | −0.174 | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.509 | +1.149 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.414** | **+0.054** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 4.293 | −0.067 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.247 | −0.113 | A<sub>g</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.766 | +1.406 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.661 | +0.301 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t2) | **4.393** | **+0.032** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.552 | +0.192 | A<sub>g</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_22.py.txt)

(a, b)

![hexatriene, BH\&HLYP (2,2), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_22_23A.svg)**b** 23A · 0.0009\
−0.1159 · π

![hexatriene, BH\&HLYP (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_22_22A.svg)**a** 22A · 1.9991\
−0.2606 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_22_S2.py.txt)

(a, b)

![hexatriene, BH\&HLYP (2,2), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_22_S2_23A.svg)**b** 23A · 0.0000\
−0.1173 · π

![hexatriene, BH\&HLYP (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3516 · π

### BH\&HLYP, (4,4)

S1, S2, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_44.py.txt)

(a, d)

![hexatriene, BH\&HLYP (4,4), S1 S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_24A.svg)**d** 24A · 0.0000\
−0.0584 · π

![hexatriene, BH\&HLYP (4,4), S1 S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_21A.svg)**a** 21A · 2.0000\
−0.3521 · π

(b, c)

![hexatriene, BH\&HLYP (4,4), S1 S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_23A.svg)**c** 23A · 0.0003\
−0.1417 · π

![hexatriene, BH\&HLYP (4,4), S1 S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_22A.svg)**b** 22A · 1.9997\
−0.2684 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_44_T1.py.txt)

(a, d)

![hexatriene, BH\&HLYP (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_T1_24A.svg)**d** 24A · 0.0000\
−0.0439 · π

![hexatriene, BH\&HLYP (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3515 · π

(b, c)

![hexatriene, BH\&HLYP (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_T1_23A.svg)**c** 23A · 0.0005\
−0.1218 · π

![hexatriene, BH\&HLYP (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_44_T1_22A.svg)**b** 22A · 1.9995\
−0.2656 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_66.py.txt)

(a, f)

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_25A.svg)**f** 25A · 0.0000\
−0.0522 · π

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_20A.svg)**a** 20A · 2.0000\
−0.4135 · π

(b, e)

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_24A.svg)**e** 24A · 0.0000\
−0.0588 · π

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_21A.svg)**b** 21A · 2.0000\
−0.3546 · π

(c, d)

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_23A.svg)**d** 23A · 0.0011\
−0.1277 · π

![hexatriene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_66_22A.svg)**c** 22A · 1.9989\
−0.2711 · π

### BH\&HLYP, (8,8)

**S1**, **S2**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_88.py.txt)

(a, h)

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_26A.svg)**h** 26A · 0.0000\
−0.0685 · σ<sup>f</sup>

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_16A.svg)**a** 16A · 2.0000\
−0.4952 · σ

(b, g)

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_25A.svg)**g** 25A · 0.0000\
−0.1763 · π

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_20A.svg)**b** 20A · 2.0000\
−0.4286 · π

(c, f)

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_23A.svg)**f** 23A · 0.0000\
−0.2458 · π

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_21A.svg)**c** 21A · 2.0000\
−0.3683 · π

(d, e)

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_24A.svg)**e** 24A · 0.0006\
−0.1971 · π

![hexatriene, BH\&HLYP (8,8), S1 S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_22A.svg)**d** 22A · 1.9994\
−0.2904 · π

**T1**, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_88_T1.py.txt)

(a, h)

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_25A.svg)**h** 25A · 0.0000\
−0.0689 · σ<sup>f</sup>

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_16A.svg)**a** 16A · 2.0000\
−0.5005 · σ

(b, g)

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_26A.svg)**g** 26A · 0.0000\
−0.0659 · π

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_20A.svg)**b** 20A · 2.0000\
−0.4214 · π

(c, f)

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_24A.svg)**f** 24A · 0.0000\
−0.0823 · π

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_21A.svg)**c** 21A · 2.0000\
−0.3634 · π

(d, e)

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_23A.svg)**e** 23A · 0.0015\
−0.1398 · π

![hexatriene, BH\&HLYP (8,8), T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/bh_88_T1_22A.svg)**d** 22A · 1.9985\
−0.2801 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_22.py.txt)

(a, b)

![hexatriene, M08-SO (2,2), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_22_23A.svg)**b** 23A · 0.0002\
−0.1334 · π

![hexatriene, M08-SO (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_22_22A.svg)**a** 22A · 1.9998\
−0.2765 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_22_S2.py.txt)

(a, b)

![hexatriene, M08-SO (2,2), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_22_S2_23A.svg)**b** 23A · 0.0000\
−0.1347 · π

![hexatriene, M08-SO (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3662 · π

### M08-SO, (4,4)

S1, S2, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_44.py.txt)

(a, d)

![hexatriene, M08-SO (4,4), S1 S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_24A.svg)**d** 24A · 0.0000\
−0.0769 · π

![hexatriene, M08-SO (4,4), S1 S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_21A.svg)**a** 21A · 2.0000\
−0.3666 · π

(b, c)

![hexatriene, M08-SO (4,4), S1 S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_23A.svg)**c** 23A · 0.0001\
−0.1576 · π

![hexatriene, M08-SO (4,4), S1 S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_22A.svg)**b** 22A · 1.9999\
−0.2839 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_44_T1.py.txt)

(a, d)

![hexatriene, M08-SO (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_T1_24A.svg)**d** 24A · 0.0000\
−0.0618 · π

![hexatriene, M08-SO (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3651 · π

(b, c)

![hexatriene, M08-SO (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_T1_23A.svg)**c** 23A · 0.0001\
−0.1402 · π

![hexatriene, M08-SO (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_44_T1_22A.svg)**b** 22A · 1.9999\
−0.2806 · π

### M08-SO, (6,6)

S1, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66.py.txt)

(a, f)

![hexatriene, M08-SO (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_25A.svg)**f** 25A · 0.0000\
−0.1168 · π

![hexatriene, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_19A.svg)**a** 19A · 2.0000\
−0.4275 · π

(b, e)

![hexatriene, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_24A.svg)**e** 24A · 0.0000\
−0.1617 · π

![hexatriene, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_21A.svg)**b** 21A · 2.0000\
−0.3674 · π

(c, d)

![hexatriene, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_23A.svg)**d** 23A · 0.0003\
−0.1689 · π

![hexatriene, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_22A.svg)**c** 22A · 1.9997\
−0.2939 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66_S2.py.txt)

(a, f)

![hexatriene, M08-SO (6,6), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_25A.svg)**f** 25A · 0.0000\
−0.1163 · π

![hexatriene, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_19A.svg)**a** 19A · 2.0000\
−0.4327 · π

(b, e)

![hexatriene, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_24A.svg)**e** 24A · 0.0000\
−0.1613 · π

![hexatriene, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_21A.svg)**b** 21A · 2.0000\
−0.3717 · π

(c, d)

![hexatriene, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_23A.svg)**d** 23A · 0.0001\
−0.1758 · π

![hexatriene, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_S2_22A.svg)**c** 22A · 1.9999\
−0.2912 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66_T2.py.txt)

(a, f)

![hexatriene, M08-SO (6,6), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_25A.svg)**f** 25A · 0.0000\
−0.0691 · π

![hexatriene, M08-SO (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_20A.svg)**a** 20A · 2.0000\
−0.4270 · π

(b, e)

![hexatriene, M08-SO (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_24A.svg)**e** 24A · 0.0000\
−0.0762 · π

![hexatriene, M08-SO (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_21A.svg)**b** 21A · 2.0000\
−0.3686 · π

(c, d)

![hexatriene, M08-SO (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_23A.svg)**d** 23A · 0.0002\
−0.1472 · π

![hexatriene, M08-SO (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_66_T2_22A.svg)**c** 22A · 1.9998\
−0.2860 · π

### M08-SO, (8,8)

**S1**, **S2**, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_88.py.txt)

(a, h)

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_26A.svg)**h** 26A · 0.0000\
−0.0789 · σ<sup>f</sup>

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_16A.svg)**a** 16A · 2.0000\
−0.4915 · σ

(b, g)

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_25A.svg)**g** 25A · 0.0000\
−0.1879 · π

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_19A.svg)**b** 19A · 2.0000\
−0.4406 · π

(c, f)

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_23A.svg)**f** 23A · 0.0000\
−0.2531 · π

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_21A.svg)**c** 21A · 2.0000\
−0.3809 · π

(d, e)

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_24A.svg)**e** 24A · 0.0002\
−0.2112 · π

![hexatriene, M08-SO (8,8), S1 S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_22A.svg)**d** 22A · 1.9998\
−0.3043 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_88_T2.py.txt)

(a, h)

![hexatriene, M08-SO (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_26A.svg)**h** 26A · 0.0000\
−0.0773 · σ<sup>f</sup>

![hexatriene, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_16A.svg)**a** 16A · 2.0000\
−0.4996 · σ

(b, g)

![hexatriene, M08-SO (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_25A.svg)**g** 25A · 0.0000\
−0.0847 · π

![hexatriene, M08-SO (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_20A.svg)**b** 20A · 2.0000\
−0.4354 · π

(c, f)

![hexatriene, M08-SO (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_24A.svg)**f** 24A · 0.0000\
−0.1003 · π

![hexatriene, M08-SO (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_21A.svg)**c** 21A · 2.0000\
−0.3780 · π

(d, e)

![hexatriene, M08-SO (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_23A.svg)**e** 23A · 0.0003\
−0.1566 · π

![hexatriene, M08-SO (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/m08_88_T2_22A.svg)**d** 22A · 1.9997\
−0.2949 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_22.py.txt)

(a, b)

![hexatriene, ωB97X (2,2), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_22_23A.svg)**b** 23A · 0.0010\
−0.1565 · π

![hexatriene, ωB97X (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_22_22A.svg)**a** 22A · 1.9990\
−0.3102 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_22_S2.py.txt)

(a, b)

![hexatriene, ωB97X (2,2), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_22_S2_23A.svg)**b** 23A · 0.0000\
−0.1599 · π

![hexatriene, ωB97X (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_22_S2_21A.svg)**a** 21A · 2.0000\
−0.4050 · π

### ωB97X, (4,4)

S1, **S2**, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_44.py.txt)

(a, d)

![hexatriene, ωB97X (4,4), S1 S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_24A.svg)**d** 24A · 0.0000\
−0.0961 · π

![hexatriene, ωB97X (4,4), S1 S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_21A.svg)**a** 21A · 2.0000\
−0.4020 · π

(b, c)

![hexatriene, ωB97X (4,4), S1 S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_23A.svg)**c** 23A · 0.0002\
−0.1840 · π

![hexatriene, ωB97X (4,4), S1 S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_22A.svg)**b** 22A · 1.9998\
−0.3149 · π

T1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_44_T1.py.txt)

(a, d)

![hexatriene, ωB97X (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_T1_24A.svg)**d** 24A · 0.0000\
−0.0756 · π

![hexatriene, ωB97X (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3995 · π

(b, c)

![hexatriene, ωB97X (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_T1_23A.svg)**c** 23A · 0.0004\
−0.1637 · π

![hexatriene, ωB97X (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_44_T1_22A.svg)**b** 22A · 1.9996\
−0.3101 · π

### ωB97X, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_66.py.txt)

(a, f)

![hexatriene, ωB97X (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_25A.svg)**f** 25A · 0.0000\
−0.1440 · π

![hexatriene, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_19A.svg)**a** 19A · 2.0000\
−0.4657 · π

(b, e)

![hexatriene, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_24A.svg)**e** 24A · 0.0000\
−0.1925 · π

![hexatriene, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_21A.svg)**b** 21A · 2.0000\
−0.4030 · π

(c, d)

![hexatriene, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_23A.svg)**d** 23A · 0.0013\
−0.1957 · π

![hexatriene, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_22A.svg)**c** 22A · 1.9987\
−0.3279 · π

S2, **T2**

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_66_T2.py.txt)

(a, f)

![hexatriene, ωB97X (6,6), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_25A.svg)**f** 25A · 0.0000\
−0.1431 · π

![hexatriene, ωB97X (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_19A.svg)**a** 19A · 2.0000\
−0.4716 · π

(b, e)

![hexatriene, ωB97X (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_24A.svg)**e** 24A · 0.0000\
−0.1928 · π

![hexatriene, ωB97X (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_21A.svg)**b** 21A · 2.0000\
−0.4070 · π

(c, d)

![hexatriene, ωB97X (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_23A.svg)**d** 23A · 0.0004\
−0.2022 · π

![hexatriene, ωB97X (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_66_T2_22A.svg)**c** 22A · 1.9996\
−0.3241 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_88.py.txt)

(a, h)

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_26A.svg)**h** 26A · 0.0000\
−0.0848 · σ<sup>f</sup>

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_16A.svg)**a** 16A · 2.0000\
−0.5356 · σ

(b, g)

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_25A.svg)**g** 25A · 0.0000\
−0.1014 · π

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_20A.svg)**b** 20A · 2.0000\
−0.4762 · π

(c, f)

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_24A.svg)**f** 24A · 0.0000\
−0.1181 · π

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_21A.svg)**c** 21A · 2.0000\
−0.4157 · π

(d, e)

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_23A.svg)**e** 23A · 0.0011\
−0.1814 · π

![hexatriene, ωB97X (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_hexatriene/wb_88_22A.svg)**d** 22A · 1.9989\
−0.3258 · π

[← diazirine](https://reksstudio.github.io/main/results/quest/quest5-diazirine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-hexatriene) · [maleimide →](https://reksstudio.github.io/main/results/quest/quest5-maleimide/index.md)

## Linked files

[inputs/quest/quest5_hexatriene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_22.py.txt)

[inputs/quest/quest5_hexatriene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_22_S2.py.txt)

[inputs/quest/quest5_hexatriene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_44.py.txt)

[inputs/quest/quest5_hexatriene_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_44_T1.py.txt)

[inputs/quest/quest5_hexatriene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_66.py.txt)

[inputs/quest/quest5_hexatriene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_88.py.txt)

[inputs/quest/quest5_hexatriene_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_bh_88_T1.py.txt)

[inputs/quest/quest5_hexatriene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_22.py.txt)

[inputs/quest/quest5_hexatriene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_22_S2.py.txt)

[inputs/quest/quest5_hexatriene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_44.py.txt)

[inputs/quest/quest5_hexatriene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_44_T1.py.txt)

[inputs/quest/quest5_hexatriene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66.py.txt)

[inputs/quest/quest5_hexatriene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66_S2.py.txt)

[inputs/quest/quest5_hexatriene_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_66_T2.py.txt)

[inputs/quest/quest5_hexatriene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_88.py.txt)

[inputs/quest/quest5_hexatriene_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_m08_88_T2.py.txt)

[inputs/quest/quest5_hexatriene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_22.py.txt)

[inputs/quest/quest5_hexatriene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_22_S2.py.txt)

[inputs/quest/quest5_hexatriene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_44.py.txt)

[inputs/quest/quest5_hexatriene_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_44_T1.py.txt)

[inputs/quest/quest5_hexatriene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_66.py.txt)

[inputs/quest/quest5_hexatriene_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_66_T2.py.txt)

[inputs/quest/quest5_hexatriene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_hexatriene_wb_88.py.txt)
