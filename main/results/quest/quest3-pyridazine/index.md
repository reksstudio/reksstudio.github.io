# pyridazine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-pyridazine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyridazine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyridazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyridazine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 3.83 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.884 | +0.054 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 3.781 | −0.049 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.833** | **+0.003** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.190 | +0.360 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.714 | −0.116 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.841** | **+0.011** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.717 | −0.113 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.900 | +0.070 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.698 | −0.132 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.808** | **−0.022** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.928 | +0.098 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.951 | +0.121 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 4.37 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.449 | +0.079 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.371** | **+0.001** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.507 | +0.137 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.843 | +0.473 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 4.279 | −0.091 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.305 | −0.065 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.397** | **+0.027** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.314 | −0.056 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.266 | −0.104 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.558 | +0.188 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.370** | **+0.000** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.289 | −0.081 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1</sub> 3.19 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.237 | +0.047 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **3.214** | **+0.024** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.108 | −0.082 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.534 | +0.344 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.167** | **−0.022** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.163 | −0.027 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.110 | −0.080 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.247 | +0.057 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.116 | −0.074 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.177** | **−0.013** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.283 | +0.093 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.270 | +0.080 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>2</sub> 4.11 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.223 | +0.113 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t2) | **4.065** | **−0.045** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.300 | +0.190 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.632 | +0.522 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **4.068** | **−0.042** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.000 | −0.110 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.204 | +0.094 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.066 | −0.044 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.032 | −0.078 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.185 | +0.075 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.157** | **+0.046** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.982 | −0.128 | A<sub>2</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_22.py.txt)

(a, b)

![pyridazine, BH\&HLYP (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.1791 · π

![pyridazine, BH\&HLYP (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_22_21A.svg)**a** 21A · 2.0000\
−0.3387 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_22_S2.py.txt)

(a, b)

![pyridazine, BH\&HLYP (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1322 · π

![pyridazine, BH\&HLYP (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3425 · σ

### BH\&HLYP, (4,4)

S1, **T2**

SA: PPS1, OSS4 (b→d), OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44_T2.py.txt)

(a, d)

![pyridazine, BH\&HLYP (4,4), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T2_23A.svg)**d** 23A · 0.0000\
−0.1361 · π

![pyridazine, BH\&HLYP (4,4), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T2_18A.svg)**a** 18A · 2.0000\
−0.4201 · σ

(b, c)

![pyridazine, BH\&HLYP (4,4), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T2_22A.svg)**c** 22A · 0.0000\
−0.1938 · π

![pyridazine, BH\&HLYP (4,4), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T2_21A.svg)**b** 21A · 2.0000\
−0.3390 · σ

**S2**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44.py.txt)

(a, d)

![pyridazine, BH\&HLYP (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_23A.svg)**d** 23A · 0.0000\
−0.1378 · π

![pyridazine, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_18A.svg)**a** 18A · 2.0000\
−0.4168 · σ

(b, c)

![pyridazine, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_22A.svg)**c** 22A · 0.0000\
−0.2358 · π

![pyridazine, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_20A.svg)**b** 20A · 2.0000\
−0.3540 · σ

**T1**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44_T1.py.txt)

(a, d)

![pyridazine, BH\&HLYP (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1376 · π

![pyridazine, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T1_18A.svg)**a** 18A · 2.0000\
−0.4189 · σ

(b, c)

![pyridazine, BH\&HLYP (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T1_22A.svg)**c** 22A · 0.0000\
−0.2354 · π

![pyridazine, BH\&HLYP (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_44_T1_21A.svg)**b** 21A · 2.0000\
−0.3519 · σ

### BH\&HLYP, (6,6)

**S1**, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_66.py.txt)

(a, f)

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.0493 · π

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_18A.svg)**a** 18A · 2.0000\
−0.4166 · σ

(b, e)

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_22A.svg)**e** 22A · 0.0000\
−0.2204 · π

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_21A.svg)**b** 21A · 2.0000\
−0.3544 · σ

(c, d)

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_23A.svg)**d** 23A · 0.0002\
−0.2133 · π

![pyridazine, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_19A.svg)**c** 19A · 1.9998\
−0.3679 · π

S2, T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_66_S2.py.txt)

(a, f)

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0594 · π

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_18A.svg)**a** 18A · 2.0000\
−0.4202 · σ

(b, e)

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1691 · π

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_21A.svg)**b** 21A · 2.0000\
−0.3568 · σ

(c, d)

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2611 · π

![pyridazine, BH\&HLYP (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_66_S2_19A.svg)**c** 19A · 2.0000\
−0.3673 · π

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_88.py.txt)

(a, h)

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0624 · σ<sup>f</sup>

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_22A.svg)**a** 22A · 2.0000\
−0.3769 · σ

(b, g)

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_24A.svg)**g** 24A · 0.0000\
−0.2117 · π

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_17A.svg)**b** 17A · 2.0000\
−0.4929 · π

(c, f)

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_20A.svg)**f** 20A · 0.0002\
−0.4150 · π

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_18A.svg)**c** 18A · 1.9998\
−0.4515 · π

(d, e)

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_23A.svg)**e** 23A · 0.0002\
−0.2300 · π

![pyridazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/bh_88_21A.svg)**d** 21A · 1.9998\
−0.3842 · π

### M08-SO, (2,2)

S1, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_22.py.txt)

(a, b)

![pyridazine, M08-SO (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1886 · π

![pyridazine, M08-SO (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_22_21A.svg)**a** 21A · 2.0000\
−0.3379 · σ

S2, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_22_T2.py.txt)

(a, b)

![pyridazine, M08-SO (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_22_T2_22A.svg)**b** 22A · 0.0000\
−0.1454 · π

![pyridazine, M08-SO (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_22_T2_21A.svg)**a** 21A · 2.0000\
−0.3420 · σ

### M08-SO, (4,4)

**S1**, S2, T1, T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_44.py.txt)

(a, d)

![pyridazine, M08-SO (4,4), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_44_23A.svg)**d** 23A · 0.0000\
−0.1506 · π

![pyridazine, M08-SO (4,4), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_44_18A.svg)**a** 18A · 2.0000\
−0.4151 · σ

(b, c)

![pyridazine, M08-SO (4,4), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_44_22A.svg)**c** 22A · 0.0000\
−0.2311 · π

![pyridazine, M08-SO (4,4), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3500 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_66_S1.py.txt)

(a, f)

![pyridazine, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_24A.svg)**f** 24A · 0.0000\
−0.0617 · π

![pyridazine, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_18A.svg)**a** 18A · 2.0000\
−0.4204 · σ

(b, e)

![pyridazine, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_22A.svg)**e** 22A · 0.0000\
−0.2251 · π

![pyridazine, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_21A.svg)**b** 21A · 2.0000\
−0.3509 · σ

(c, d)

![pyridazine, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_23A.svg)**d** 23A · 0.0000\
−0.2215 · π

![pyridazine, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_S1_19A.svg)**c** 19A · 2.0000\
−0.3809 · π

**S2**, T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_66.py.txt)

(a, f)

![pyridazine, M08-SO (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.0732 · π

![pyridazine, M08-SO (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_18A.svg)**a** 18A · 2.0000\
−0.4228 · σ

(b, e)

![pyridazine, M08-SO (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_23A.svg)**e** 23A · 0.0000\
−0.1800 · π

![pyridazine, M08-SO (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_21A.svg)**b** 21A · 2.0000\
−0.3533 · σ

(c, d)

![pyridazine, M08-SO (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2582 · π

![pyridazine, M08-SO (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_66_19A.svg)**c** 19A · 2.0000\
−0.3799 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_88.py.txt)

(a, h)

![pyridazine, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0748 · σ<sup>f</sup>

![pyridazine, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_18A.svg)**a** 18A · 2.0000\
−0.4248 · σ

(b, g)

![pyridazine, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_24A.svg)**g** 24A · 0.0000\
−0.1933 · π

![pyridazine, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_19A.svg)**b** 19A · 2.0000\
−0.4150 · π

(c, f)

![pyridazine, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_22A.svg)**f** 22A · 0.0000\
−0.3405 · π

![pyridazine, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_20A.svg)**c** 20A · 2.0000\
−0.3948 · π

(d, e)

![pyridazine, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_23A.svg)**e** 23A · 0.0000\
−0.2853 · π

![pyridazine, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_21A.svg)**d** 21A · 2.0000\
−0.3718 · σ

S2, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_88_S2.py.txt)

(a, h)

![pyridazine, M08-SO (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0752 · σ<sup>f</sup>

![pyridazine, M08-SO (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_18A.svg)**a** 18A · 2.0000\
−0.4286 · σ

(b, g)

![pyridazine, M08-SO (8,8), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_20A.svg)**g** 20A · 0.0000\
−0.3969 · π

![pyridazine, M08-SO (8,8), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_19A.svg)**b** 19A · 2.0000\
−0.4156 · π

(c, f)

![pyridazine, M08-SO (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_24A.svg)**f** 24A · 0.0000\
−0.2043 · π

![pyridazine, M08-SO (8,8), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_21A.svg)**c** 21A · 2.0000\
−0.3939 · π

(d, e)

![pyridazine, M08-SO (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_23A.svg)**e** 23A · 0.0000\
−0.2319 · π

![pyridazine, M08-SO (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/m08_88_S2_22A.svg)**d** 22A · 2.0000\
−0.3746 · σ

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_22.py.txt)

(a, b)

![pyridazine, ωB97X (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.2220 · π

![pyridazine, ωB97X (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_22_21A.svg)**a** 21A · 2.0000\
−0.3706 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_22_S2.py.txt)

(a, b)

![pyridazine, ωB97X (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1786 · π

![pyridazine, ωB97X (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3739 · σ

### ωB97X, (4,4)

**S1**, S2, **T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_44.py.txt)

(a, d)

![pyridazine, ωB97X (4,4), S1 S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_23A.svg)**d** 23A · 0.0001\
−0.2128 · π

![pyridazine, ωB97X (4,4), S1 S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_20A.svg)**a** 20A · 1.9999\
−0.4100 · π

(b, c)

![pyridazine, ωB97X (4,4), S1 S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_22A.svg)**c** 22A · 0.0000\
−0.2336 · π

![pyridazine, ωB97X (4,4), S1 S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_21A.svg)**b** 21A · 2.0000\
−0.3838 · σ

T2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_44_T2.py.txt)

(a, d)

![pyridazine, ωB97X (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_T2_23A.svg)**d** 23A · 0.0000\
−0.1832 · π

![pyridazine, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_T2_18A.svg)**a** 18A · 2.0000\
−0.4473 · σ

(b, c)

![pyridazine, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_T2_22A.svg)**c** 22A · 0.0000\
−0.2723 · π

![pyridazine, ωB97X (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_44_T2_21A.svg)**b** 21A · 2.0000\
−0.3779 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_66_S1.py.txt)

(a, f)

![pyridazine, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_22A.svg)**f** 22A · 0.0000\
−0.2547 · π

![pyridazine, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_21A.svg)**a** 21A · 2.0000\
−0.3748 · σ

(b, e)

![pyridazine, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_24A.svg)**e** 24A · 0.0000\
−0.1066 · π

![pyridazine, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_19A.svg)**b** 19A · 2.0000\
−0.4313 · π

(c, d)

![pyridazine, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_23A.svg)**d** 23A · 0.0001\
−0.2529 · π

![pyridazine, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_S1_20A.svg)**c** 20A · 1.9999\
−0.4149 · π

**S2**, **T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_66.py.txt)

(a, f)

![pyridazine, ωB97X (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.1043 · π

![pyridazine, ωB97X (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_18A.svg)**a** 18A · 2.0000\
−0.4568 · σ

(b, e)

![pyridazine, ωB97X (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_23A.svg)**e** 23A · 0.0000\
−0.2125 · π

![pyridazine, ωB97X (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_21A.svg)**b** 21A · 2.0000\
−0.3856 · σ

(c, d)

![pyridazine, ωB97X (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_22A.svg)**d** 22A · 0.0000\
−0.2844 · π

![pyridazine, ωB97X (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_66_19A.svg)**c** 19A · 2.0000\
−0.4142 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_88.py.txt)

(a, h)

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.0581 · σ<sup>f</sup>

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_18A.svg)**a** 18A · 2.0000\
−0.4627 · σ

(b, g)

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_22A.svg)**g** 22A · 0.0000\
−0.4035 · π

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_19A.svg)**b** 19A · 2.0000\
−0.4468 · π

(c, f)

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_24A.svg)**f** 24A · 0.0000\
−0.2092 · π

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_20A.svg)**c** 20A · 2.0000\
−0.4253 · π

(d, e)

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_23A.svg)**e** 23A · 0.0000\
−0.2542 · π

![pyridazine, ωB97X (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyridazine/wb_88_21A.svg)**d** 21A · 2.0000\
−0.4041 · σ

[← pyrazine](https://reksstudio.github.io/main/results/quest/quest3-pyrazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-pyridazine) · [pyridine →](https://reksstudio.github.io/main/results/quest/quest3-pyridine/index.md)

## Linked files

[inputs/quest/quest3_pyridazine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_22.py.txt)

[inputs/quest/quest3_pyridazine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_22_S2.py.txt)

[inputs/quest/quest3_pyridazine_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44_T2.py.txt)

[inputs/quest/quest3_pyridazine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44.py.txt)

[inputs/quest/quest3_pyridazine_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_44_T1.py.txt)

[inputs/quest/quest3_pyridazine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_66.py.txt)

[inputs/quest/quest3_pyridazine_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_66_S2.py.txt)

[inputs/quest/quest3_pyridazine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_bh_88.py.txt)

[inputs/quest/quest3_pyridazine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_22.py.txt)

[inputs/quest/quest3_pyridazine_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_22_T2.py.txt)

[inputs/quest/quest3_pyridazine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_44.py.txt)

[inputs/quest/quest3_pyridazine_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_66_S1.py.txt)

[inputs/quest/quest3_pyridazine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_66.py.txt)

[inputs/quest/quest3_pyridazine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_88.py.txt)

[inputs/quest/quest3_pyridazine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_m08_88_S2.py.txt)

[inputs/quest/quest3_pyridazine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_22.py.txt)

[inputs/quest/quest3_pyridazine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_22_S2.py.txt)

[inputs/quest/quest3_pyridazine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_44.py.txt)

[inputs/quest/quest3_pyridazine_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_44_T2.py.txt)

[inputs/quest/quest3_pyridazine_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_66_S1.py.txt)

[inputs/quest/quest3_pyridazine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_66.py.txt)

[inputs/quest/quest3_pyridazine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyridazine_wb_88.py.txt)
