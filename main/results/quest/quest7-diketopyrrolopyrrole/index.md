# diketopyrrolopyrrole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# diketopyrrolopyrrole

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![diketopyrrolopyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_diketopyrrolopyrrole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>u</sub> 3.568 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.717 | +0.149 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.625** | **+0.057** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.760 | +0.192 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.790 | +0.222 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.557** | **−0.011** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 3.487 | −0.081 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.609 | +0.041 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.604 | +0.036 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.820 | +0.252 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.727** | **+0.159** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.872 | +0.304 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.903 | +0.335 | B<sub>u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>u</sub> 3.899 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.294 | +0.395 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **3.815** | **−0.084** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.444 | +0.545 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.391 | +0.492 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.164 | +0.265 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.771** | **−0.128** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.285 | +0.386 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.240 | +0.341 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.351 | +0.452 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **3.867** | **−0.032** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.488 | +0.589 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.429 | +0.530 | A<sub>u</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>u</sub> 1.927 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.972 | +0.045 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **1.931** | **+0.004** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 1.952 | +0.025 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 1.953 | +0.026 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.017 | +0.090 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **1.942** | **+0.014** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 2.001 | +0.074 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 1.994 | +0.067 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.013 | +0.086 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **1.937** | **+0.010** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.013 | +0.086 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 1.974 | +0.047 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>g</sub> 3.743 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 3.862 | +0.119 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.757** | **+0.014** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 3.679 | −0.064 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.895 | +0.152 | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 3.837 | +0.094 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 3.756 | +0.014 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **3.739** | **−0.004** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.852 | +0.109 | A<sub>g</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 3.871 | +0.128 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **3.760** | **+0.017** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.888 | +0.145 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.865 | +0.122 | A<sub>g</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22.py.txt)

(a, b)

![diketopyrrolopyrrole, BH\&HLYP (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_36A.svg)**b** 36A · 0.0033\
−0.1572 · π

![diketopyrrolopyrrole, BH\&HLYP (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_35A.svg)**a** 35A · 1.9967\
−0.2659 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22_S2.py.txt)

(a, b)

![diketopyrrolopyrrole, BH\&HLYP (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_S2_36A.svg)**b** 36A · 0.0000\
−0.1722 · π

![diketopyrrolopyrrole, BH\&HLYP (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3578 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22_T2.py.txt)

(a, b)

![diketopyrrolopyrrole, BH\&HLYP (2,2), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_T2_36A.svg)**b** 36A · 0.0000\
−0.1775 · π

![diketopyrrolopyrrole, BH\&HLYP (2,2), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_22_T2_33A.svg)**a** 33A · 2.0000\
−0.3495 · π

### BH\&HLYP, (4,4)

**S1**, **T1**, **T2**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_44.py.txt)

(a, d)

![diketopyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_36A.svg)**d** 36A · 0.0000\
−0.1715 · π

![diketopyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_34A.svg)**a** 34A · 2.0000\
−0.3444 · π

(b, c)

![diketopyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_37A.svg)**c** 37A · 0.0000\
−0.0957 · π

![diketopyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_35A.svg)**b** 35A · 2.0000\
−0.2701 · π

**S2**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_44_S2.py.txt)

(a, d)

![diketopyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_S2_37A.svg)**d** 37A · 0.0000\
−0.0956 · π

![diketopyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_S2_32A.svg)**a** 32A · 2.0000\
−0.3762 · σ

(b, c)

![diketopyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_S2_36A.svg)**c** 36A · 0.0000\
−0.2018 · π

![diketopyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_44_S2_33A.svg)**b** 33A · 2.0000\
−0.3704 · σ

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66.py.txt)

(a, f)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_38A.svg)**f** 38A · 0.0000\
−0.0675 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_30A.svg)**a** 30A · 2.0000\
−0.4309 · π

(b, e)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_36A.svg)**e** 36A · 0.0000\
−0.1831 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_34A.svg)**b** 34A · 2.0000\
−0.3477 · π

(c, d)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_37A.svg)**d** 37A · 0.0000\
−0.1725 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_35A.svg)**c** 35A · 2.0000\
−0.2794 · π

S2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_S2.py.txt)

(a, f)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_36A.svg)**f** 36A · 0.0000\
−0.1980 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_32A.svg)**a** 32A · 2.0000\
−0.3706 · σ

(b, e)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_38A.svg)**e** 38A · 0.0000\
−0.0562 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_30A.svg)**b** 30A · 2.0000\
−0.4417 · π

(c, d)

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1584 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_S2_35A.svg)**c** 35A · 2.0000\
−0.2803 · π

T1

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T1.py.txt)

(a, f)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_38A.svg)**f** 38A · 0.0000\
−0.0666 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_30A.svg)**a** 30A · 2.0000\
−0.4254 · π

(b, e)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_36A.svg)**e** 36A · 0.0000\
−0.1845 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_34A.svg)**b** 34A · 2.0000\
−0.3445 · π

(c, d)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_37A.svg)**d** 37A · 0.0000\
−0.1716 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T1_35A.svg)**c** 35A · 2.0000\
−0.2825 · π

T2

SA: PPS1, OSS2 (b→e); triplet configuration T_PPS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T2.py.txt)

(a, f)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_38A.svg)**f** 38A · 0.0000\
−0.0648 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_30A.svg)**a** 30A · 2.0000\
−0.4239 · π

(b, e)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_36A.svg)**e** 36A · 0.0000\
−0.1988 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_33A.svg)**b** 33A · 2.0000\
−0.3617 · π

(c, d)

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_37A.svg)**d** 37A · 0.0000\
−0.1697 · π

![diketopyrrolopyrrole, BH\&HLYP (6,6), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_66_T2_35A.svg)**c** 35A · 2.0000\
−0.2798 · π

### BH\&HLYP, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_88.py.txt)

(a, h)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_39A.svg)**h** 39A · 0.0000\
−0.0345 · π<sup>f</sup>

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_30A.svg)**a** 30A · 2.0000\
−0.4500 · π

(b, g)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_36A.svg)**g** 36A · 0.0000\
−0.1773 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_31A.svg)**b** 31A · 2.0000\
−0.4422 · π

(c, f)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_38A.svg)**f** 38A · 0.0000\
−0.0610 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_34A.svg)**c** 34A · 2.0000\
−0.3626 · π

(d, e)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_37A.svg)**e** 37A · 0.0000\
−0.1675 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_35A.svg)**d** 35A · 2.0000\
−0.2920 · π

S2

SA: PPS1, OSS25 (a→g); triplet configuration T_PPS25 (a→g). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_88_S2.py.txt)

(a, h)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_39A.svg)**h** 39A · 0.0000\
−0.0487 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_32A.svg)**a** 32A · 2.0000\
−0.3696 · σ

(b, g)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_36A.svg)**g** 36A · 0.0000\
−0.2025 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4429 · π

(c, f)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_38A.svg)**f** 38A · 0.0000\
−0.0857 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_34A.svg)**c** 34A · 2.0000\
−0.3442 · π

(d, e)

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_37A.svg)**e** 37A · 0.0000\
−0.1797 · π

![diketopyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/bh_88_S2_35A.svg)**d** 35A · 2.0000\
−0.2845 · π

### M08-SO, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22.py.txt)

(a, b)

![diketopyrrolopyrrole, M08-SO (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_36A.svg)**b** 36A · 0.0017\
−0.1713 · π

![diketopyrrolopyrrole, M08-SO (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_35A.svg)**a** 35A · 1.9983\
−0.2792 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22_S2.py.txt)

(a, b)

![diketopyrrolopyrrole, M08-SO (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_S2_36A.svg)**b** 36A · 0.0000\
−0.1867 · π

![diketopyrrolopyrrole, M08-SO (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3646 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22_T2.py.txt)

(a, b)

![diketopyrrolopyrrole, M08-SO (2,2), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_T2_36A.svg)**b** 36A · 0.0000\
−0.1898 · π

![diketopyrrolopyrrole, M08-SO (2,2), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_22_T2_33A.svg)**a** 33A · 2.0000\
−0.3591 · π

### M08-SO, (4,4)

S1, **T1**, T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_44_T1.py.txt)

(a, d)

![diketopyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_T1_36A.svg)**d** 36A · 0.0000\
−0.1881 · π

![diketopyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_T1_34A.svg)**a** 34A · 2.0000\
−0.3545 · π

(b, c)

![diketopyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_T1_37A.svg)**c** 37A · 0.0000\
−0.1132 · π

![diketopyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_T1_35A.svg)**b** 35A · 2.0000\
−0.2876 · π

**S2**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_44.py.txt)

(a, d)

![diketopyrrolopyrrole, M08-SO (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_37A.svg)**d** 37A · 0.0000\
−0.1114 · π

![diketopyrrolopyrrole, M08-SO (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_32A.svg)**a** 32A · 2.0000\
−0.3842 · σ

(b, c)

![diketopyrrolopyrrole, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_36A.svg)**c** 36A · 0.0000\
−0.2138 · π

![diketopyrrolopyrrole, M08-SO (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_44_33A.svg)**b** 33A · 2.0000\
−0.3746 · σ

### M08-SO, (6,6)

S1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S1.py.txt)

(a, f)

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_38A.svg)**f** 38A · 0.0000\
−0.0824 · π

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_30A.svg)**a** 30A · 2.0000\
−0.4424 · π

(b, e)

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_36A.svg)**e** 36A · 0.0000\
−0.1976 · π

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_34A.svg)**b** 34A · 2.0000\
−0.3599 · π

(c, d)

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_37A.svg)**d** 37A · 0.0000\
−0.1861 · π

![diketopyrrolopyrrole, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S1_35A.svg)**c** 35A · 2.0000\
−0.2919 · π

S2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S2.py.txt)

(a, f)

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_36A.svg)**f** 36A · 0.0000\
−0.2110 · π

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_33A.svg)**a** 33A · 2.0000\
−0.3762 · σ

(b, e)

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_38A.svg)**e** 38A · 0.0000\
−0.0729 · π

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_30A.svg)**b** 30A · 2.0000\
−0.4533 · π

(c, d)

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1719 · π

![diketopyrrolopyrrole, M08-SO (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_S2_35A.svg)**c** 35A · 2.0000\
−0.2932 · π

T1

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_T1.py.txt)

(a, f)

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_38A.svg)**f** 38A · 0.0000\
−0.0818 · π

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_30A.svg)**a** 30A · 2.0000\
−0.4378 · π

(b, e)

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_36A.svg)**e** 36A · 0.0000\
−0.1980 · π

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_34A.svg)**b** 34A · 2.0000\
−0.3570 · π

(c, d)

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_37A.svg)**d** 37A · 0.0000\
−0.1855 · π

![diketopyrrolopyrrole, M08-SO (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_T1_35A.svg)**c** 35A · 2.0000\
−0.2949 · π

**T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66.py.txt)

(a, f)

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_38A.svg)**f** 38A · 0.0000\
−0.0799 · π

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_30A.svg)**a** 30A · 2.0000\
−0.4411 · π

(b, e)

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_36A.svg)**e** 36A · 0.0000\
−0.2192 · π

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_33A.svg)**b** 33A · 2.0000\
−0.3676 · π

(c, d)

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_37A.svg)**d** 37A · 0.0000\
−0.1843 · π

![diketopyrrolopyrrole, M08-SO (6,6), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_66_35A.svg)**c** 35A · 2.0000\
−0.2962 · π

### M08-SO, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_88.py.txt)

(a, h)

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_37A.svg)**h** 37A · 0.0000\
−0.1364 · π

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_30A.svg)**a** 30A · 2.0000\
−0.4559 · π

(b, g)

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_36A.svg)**g** 36A · 0.0000\
−0.1910 · π

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_31A.svg)**b** 31A · 2.0000\
−0.4470 · π

(c, f)

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_38A.svg)**f** 38A · 0.0000\
−0.0719 · π

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_34A.svg)**c** 34A · 2.0000\
−0.3654 · π

(d, e)

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_39A.svg)**e** 39A · 0.0000\
−0.0537 · π

![diketopyrrolopyrrole, M08-SO (8,8), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_35A.svg)**d** 35A · 2.0000\
−0.2961 · π

S2

SA: PPS1, OSS25 (a→g); triplet configuration T_PPS25 (a→g). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_88_S2.py.txt)

(a, h)

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_39A.svg)**h** 39A · 0.0000\
−0.0650 · π

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_32A.svg)**a** 32A · 2.0000\
−0.3754 · σ

(b, g)

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_36A.svg)**g** 36A · 0.0000\
−0.2151 · π

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4540 · π

(c, f)

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_38A.svg)**f** 38A · 0.0000\
−0.0993 · π

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_34A.svg)**c** 34A · 2.0000\
−0.3561 · π

(d, e)

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_37A.svg)**e** 37A · 0.0000\
−0.1917 · π

![diketopyrrolopyrrole, M08-SO (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/m08_88_S2_35A.svg)**d** 35A · 2.0000\
−0.2973 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22.py.txt)

(a, b)

![diketopyrrolopyrrole, ωB97X (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_36A.svg)**b** 36A · 0.0038\
−0.1973 · π

![diketopyrrolopyrrole, ωB97X (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_35A.svg)**a** 35A · 1.9962\
−0.3099 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22_S2.py.txt)

(a, b)

![diketopyrrolopyrrole, ωB97X (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_S2_36A.svg)**b** 36A · 0.0000\
−0.2143 · π

![diketopyrrolopyrrole, ωB97X (2,2), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_S2_33A.svg)**a** 33A · 2.0000\
−0.3892 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22_T2.py.txt)

(a, b)

![diketopyrrolopyrrole, ωB97X (2,2), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_T2_36A.svg)**b** 36A · 0.0000\
−0.2200 · π

![diketopyrrolopyrrole, ωB97X (2,2), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_22_T2_32A.svg)**a** 32A · 2.0000\
−0.3930 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44.py.txt)

(a, d)

![diketopyrrolopyrrole, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_36A.svg)**d** 36A · 0.0000\
−0.2130 · π

![diketopyrrolopyrrole, ωB97X (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_33A.svg)**a** 33A · 2.0000\
−0.3887 · π

(b, c)

![diketopyrrolopyrrole, ωB97X (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_37A.svg)**c** 37A · 0.0000\
−0.1385 · π

![diketopyrrolopyrrole, ωB97X (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_35A.svg)**b** 35A · 2.0000\
−0.3148 · π

**S2**

SA: PPS1, OSS1 (a→d), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_S2.py.txt)

(a, d)

![diketopyrrolopyrrole, ωB97X (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_S2_37A.svg)**d** 37A · 0.0000\
−0.1291 · π

![diketopyrrolopyrrole, ωB97X (4,4), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_S2_32A.svg)**a** 32A · 2.0000\
−0.4114 · σ

(b, c)

![diketopyrrolopyrrole, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_S2_36A.svg)**c** 36A · 0.0000\
−0.2419 · π

![diketopyrrolopyrrole, ωB97X (4,4), S2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_S2_33A.svg)**b** 33A · 2.0000\
−0.3889 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T1.py.txt)

(a, d)

![diketopyrrolopyrrole, ωB97X (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T1_36A.svg)**d** 36A · 0.0000\
−0.2168 · π

![diketopyrrolopyrrole, ωB97X (4,4), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T1_33A.svg)**a** 33A · 2.0000\
−0.3873 · π

(b, c)

![diketopyrrolopyrrole, ωB97X (4,4), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T1_37A.svg)**c** 37A · 0.0000\
−0.1387 · π

![diketopyrrolopyrrole, ωB97X (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T1_35A.svg)**b** 35A · 2.0000\
−0.3186 · π

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T2.py.txt)

(a, d)

![diketopyrrolopyrrole, ωB97X (4,4), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T2_37A.svg)**d** 37A · 0.0000\
−0.1390 · π

![diketopyrrolopyrrole, ωB97X (4,4), T2, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T2_33A.svg)**a** 33A · 2.0000\
−0.3879 · π

(b, c)

![diketopyrrolopyrrole, ωB97X (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T2_36A.svg)**c** 36A · 0.0034\
−0.2140 · π

![diketopyrrolopyrrole, ωB97X (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_44_T2_35A.svg)**b** 35A · 1.9966\
−0.3158 · π

### ωB97X, (6,6)

S1, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_66.py.txt)

(a, f)

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_38A.svg)**f** 38A · 0.0000\
−0.0347 · π

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_31A.svg)**a** 31A · 2.0000\
−0.4652 · π

(b, e)

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_36A.svg)**e** 36A · 0.0000\
−0.2115 · π

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_34A.svg)**b** 34A · 2.0000\
−0.3860 · π

(c, d)

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_37A.svg)**d** 37A · 0.0000\
−0.1582 · π

![diketopyrrolopyrrole, ωB97X (6,6), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_35A.svg)**c** 35A · 2.0000\
−0.3135 · π

S2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_66_S2.py.txt)

(a, f)

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_36A.svg)**f** 36A · 0.0000\
−0.2373 · π

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_32A.svg)**a** 32A · 2.0000\
−0.3997 · σ

(b, e)

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_38A.svg)**e** 38A · 0.0000\
−0.0923 · π

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_30A.svg)**b** 30A · 2.0000\
−0.4818 · π

(c, d)

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1961 · π

![diketopyrrolopyrrole, ωB97X (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_66_S2_35A.svg)**c** 35A · 2.0000\
−0.3240 · π

### ωB97X, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_88.py.txt)

(a, h)

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_39A.svg)**h** 39A · 0.0000\
−0.0097 · π

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_30A.svg)**a** 30A · 2.0000\
−0.4755 · π

(b, g)

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_36A.svg)**g** 36A · 0.0000\
−0.2113 · π

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_31A.svg)**b** 31A · 2.0000\
−0.4659 · π

(c, f)

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_38A.svg)**f** 38A · 0.0000\
−0.0490 · π

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_34A.svg)**c** 34A · 2.0000\
−0.3883 · π

(d, e)

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_37A.svg)**e** 37A · 0.0000\
−0.1690 · π

![diketopyrrolopyrrole, ωB97X (8,8), S1 T1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_35A.svg)**d** 35A · 2.0000\
−0.3169 · π

S2

SA: PPS1, OSS25 (a→g); triplet configuration T_PPS25 (a→g). [Input](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_88_S2.py.txt)

(a, h)

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_39A.svg)**h** 39A · 0.0000\
−0.0865 · π

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_32A.svg)**a** 32A · 2.0000\
−0.3996 · σ

(b, g)

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_36A.svg)**g** 36A · 0.0000\
−0.2425 · π

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_30A.svg)**b** 30A · 2.0000\
−0.4818 · π

(c, f)

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_38A.svg)**f** 38A · 0.0000\
−0.1220 · π

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_34A.svg)**c** 34A · 2.0000\
−0.3879 · π

(d, e)

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_37A.svg)**e** 37A · 0.0000\
−0.2155 · π

![diketopyrrolopyrrole, ωB97X (8,8), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest7_diketopyrrolopyrrole/wb_88_S2_35A.svg)**d** 35A · 2.0000\
−0.3277 · π

[← benzoxadiazole](https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-diketopyrrolopyrrole) · [furofuran →](https://reksstudio.github.io/main/results/quest/quest7-furofuran/index.md)

## Linked files

[inputs/quest/quest7_diketopyrrolopyrrole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_22_T2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_44.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_44_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T1.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_66_T2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_88.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_bh_88_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_22_T2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_44_T1.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_44.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S1.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66_T1.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_66.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_88.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_m08_88_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_22_T2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T1.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_44_T2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_66.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_66_S2.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_88.py.txt)

[inputs/quest/quest7_diketopyrrolopyrrole_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_diketopyrrolopyrrole_wb_88_S2.py.txt)
