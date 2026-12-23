# pyrrolopyrrole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyrrolopyrrole

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyrrolopyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_pyrrolopyrrole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>u</sub> 4.536 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.258 | −0.278 | A<sub>u</sub> | π→R |
| | [**(4,4)**](#bh-44) | **4.492** | **−0.044** | A<sub>u</sub> | π→R |
| | [(6,6)](#bh-66) | 4.445 | −0.091 | A<sub>u</sub> | π→R |
| | [(8,8)](#bh-88) | 4.438 | −0.098 | A<sub>u</sub> | π→R |
| M08-SO | [(2,2)](#m08-22) | 4.414 | −0.122 | A<sub>u</sub> | π→R |
| | [(4,4)](#m08-44-s1) | 4.637 | +0.101 | A<sub>u</sub> | π→R |
| | [(6,6)](#m08-66) | 4.599 | +0.063 | A<sub>u</sub> | π→R |
| | [**(8,8)**](#m08-88) | **4.591** | **+0.055** | A<sub>u</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **4.637** | **+0.101** | A<sub>u</sub> | π→R |
| | [(4,4)](#wb-44) | 4.981 | +0.446 | A<sub>u</sub> | π→R |
| | [(6,6)](#wb-66-s1) | 4.784 | +0.248 | A<sub>u</sub> | π→R |
| | [(8,8)](#wb-88) | 4.808 | +0.272 | A<sub>u</sub> | π→R |

### S2 {#s2}

TBE: B<sub>g</sub> 4.739 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.370 | −0.369 | B<sub>g</sub> | π→R |
| | [**(4,4)**](#bh-44-s2) | **4.645** | **−0.094** | B<sub>g</sub> | π→R |
| | [(6,6)](#bh-66-s2) | 4.380 | −0.359 | B<sub>g</sub> | π→R |
| | [(8,8)](#bh-88-s2) | 4.573 | −0.166 | B<sub>g</sub> | π→R |
| M08-SO | [(2,2)](#m08-22-s2) | 4.583 | −0.156 | B<sub>g</sub> | π→R |
| | [**(4,4)**](#m08-44) | **4.739** | **+0.000** | B<sub>g</sub> | π→R |
| | [(6,6)](#m08-66-s2) | 4.580 | −0.159 | B<sub>g</sub> | π→R |
| | [(8,8)](#m08-88-s2) | 4.784 | +0.045 | B<sub>g</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22-s2) | **4.775** | **+0.036** | B<sub>g</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 5.095 | +0.356 | B<sub>g</sub> | π→R |
| | [(6,6)](#wb-66-s2) | 4.817 | +0.078 | B<sub>g</sub> | π→R |
| | [(8,8)](#wb-88-s2) | 4.976 | +0.237 | B<sub>g</sub> | π→R |

### T1 {#t1}

TBE: B<sub>u</sub> 3.841 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **3.849** | **+0.008** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 3.869 | +0.028 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 3.869 | +0.028 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 3.826 | −0.015 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.116 | +0.275 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 4.051 | +0.210 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 3.946 | +0.105 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **3.935** | **+0.094** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 4.181 | +0.340 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.090 | +0.249 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **3.942** | **+0.101** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 4.071 | +0.230 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>u</sub> 4.524 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.251 | −0.273 | A<sub>u</sub> | π→R |
| | [**(4,4)**](#bh-44) | **4.483** | **−0.041** | A<sub>u</sub> | π→R |
| | [(6,6)](#bh-66) | 4.439 | −0.085 | A<sub>u</sub> | π→R |
| | [(8,8)](#bh-88) | 4.422 | −0.102 | A<sub>u</sub> | π→R |
| M08-SO | [(2,2)](#m08-22) | 4.409 | −0.115 | A<sub>u</sub> | π→R |
| | [(4,4)](#m08-44-s1) | 4.630 | +0.106 | A<sub>u</sub> | π→R |
| | [(6,6)](#m08-66-t2) | 4.453 | −0.071 | A<sub>u</sub> | π→R |
| | [**(8,8)**](#m08-88) | **4.578** | **+0.054** | A<sub>u</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **4.661** | **+0.137** | A<sub>u</sub> | π→R |
| | [(4,4)](#wb-44) | 5.007 | +0.483 | A<sub>u</sub> | π→R |
| | [(6,6)](#wb-66-s1) | 4.804 | +0.280 | A<sub>u</sub> | π→R |
| | [(8,8)](#wb-88) | 4.820 | +0.296 | A<sub>u</sub> | π→R |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22_S1.py.txt)

(a, b)

![pyrrolopyrrole, BH\&HLYP (2,2), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_S1_29A.svg)**b** 29A · 0.0000\
−0.0725 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (2,2), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_S1_28A.svg)**a** 28A · 2.0000\
−0.2621 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22_S2.py.txt)

(a, b)

![pyrrolopyrrole, BH\&HLYP (2,2), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_S2_29A.svg)**b** 29A · 0.0000\
−0.0663 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (2,2), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_S2_28A.svg)**a** 28A · 2.0000\
−0.2639 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22.py.txt)

(a, b)

![pyrrolopyrrole, BH\&HLYP (2,2), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_29A.svg)**b** 29A · 0.0001\
−0.0571 · π

![pyrrolopyrrole, BH\&HLYP (2,2), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_22_28A.svg)**a** 28A · 1.9999\
−0.2362 · π

### BH\&HLYP, (4,4)

**S1**, T1, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_44.py.txt)

(a, d)

![pyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_30A.svg)**d** 30A · 0.0000\
−0.0751 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_28A.svg)**a** 28A · 2.0000\
−0.2662 · π

(b, c)

![pyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_29A.svg)**c** 29A · 0.0000\
−0.0894 · π

![pyrrolopyrrole, BH\&HLYP (4,4), S1 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_27A.svg)**b** 27A · 2.0000\
−0.2839 · π

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_44_S2.py.txt)

(a, d)

![pyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_S2_29A.svg)**d** 29A · 0.0000\
−0.0904 · π

![pyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_S2_27A.svg)**a** 27A · 2.0000\
−0.2805 · π

(b, c)

![pyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_S2_30A.svg)**c** 30A · 0.0000\
−0.0688 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (4,4), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_44_S2_28A.svg)**b** 28A · 2.0000\
−0.2720 · π

### BH\&HLYP, (6,6)

S1, T2

SA: PPS1, OSS12 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66.py.txt)

(a, f)

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_31A.svg)**f** 31A · 0.0000\
−0.0760 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_24A.svg)**a** 24A · 2.0000\
−0.4826 · π

(b, e)

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_30A.svg)**e** 30A · 0.0000\
−0.0971 · π

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_27A.svg)**b** 27A · 2.0000\
−0.3102 · π

(c, d)

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_29A.svg)**d** 29A · 0.0002\
−0.1986 · π

![pyrrolopyrrole, BH\&HLYP (6,6), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_28A.svg)**c** 28A · 1.9998\
−0.2736 · π

S2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66_S2.py.txt)

(a, f)

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_31A.svg)**f** 31A · 0.0000\
−0.0672 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_28A.svg)**a** 28A · 2.0000\
−0.2750 · π

(b, e)

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_29A.svg)**e** 29A · 0.0000\
−0.1405 · π

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_26A.svg)**b** 26A · 2.0000\
−0.3714 · π

(c, d)

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_30A.svg)**d** 30A · 0.0000\
−0.1273 · π

![pyrrolopyrrole, BH\&HLYP (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_S2_27A.svg)**c** 27A · 2.0000\
−0.3147 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66_T1.py.txt)

(a, f)

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_30A.svg)**f** 30A · 0.0000\
−0.0434 · π

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_26A.svg)**a** 26A · 2.0000\
−0.3418 · π

(b, e)

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_31A.svg)**e** 31A · 0.0000\
−0.0142 · π

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_27A.svg)**b** 27A · 2.0000\
−0.2836 · π

(c, d)

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_29A.svg)**d** 29A · 0.0001\
−0.0619 · π

![pyrrolopyrrole, BH\&HLYP (6,6), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_66_T1_28A.svg)**c** 28A · 1.9999\
−0.2479 · π

### BH\&HLYP, (8,8)

S1, T2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88.py.txt)

(a, h)

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_32A.svg)**h** 32A · 0.0000\
−0.0755 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_24A.svg)**a** 24A · 2.0000\
−0.4853 · π

(b, g)

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_30A.svg)**g** 30A · 0.0000\
−0.1772 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_26A.svg)**b** 26A · 2.0000\
−0.3705 · π

(c, f)

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_31A.svg)**f** 31A · 0.0000\
−0.1308 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_27A.svg)**c** 27A · 2.0000\
−0.3146 · π

(d, e)

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_29A.svg)**e** 29A · 0.0002\
−0.2399 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_28A.svg)**d** 28A · 1.9998\
−0.2795 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88_S2.py.txt)

(a, h)

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0702 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_24A.svg)**a** 24A · 2.0000\
−0.4858 · π

(b, g)

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_30A.svg)**g** 30A · 0.0000\
−0.1805 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_26A.svg)**b** 26A · 2.0000\
−0.3727 · π

(c, f)

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_31A.svg)**f** 31A · 0.0000\
−0.1344 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_27A.svg)**c** 27A · 2.0000\
−0.3157 · π

(d, e)

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_29A.svg)**e** 29A · 0.0002\
−0.2421 · π

![pyrrolopyrrole, BH\&HLYP (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_S2_28A.svg)**d** 28A · 1.9998\
−0.2807 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88_T1.py.txt)

(a, h)

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_32A.svg)**h** 32A · 0.0000\
−0.0494 · σ<sup>f</sup>

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_23A.svg)**a** 23A · 2.0000\
−0.4701 · σ

(b, g)

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_29A.svg)**g** 29A · 0.0000\
−0.1925 · π

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_26A.svg)**b** 26A · 2.0000\
−0.3432 · π

(c, f)

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_30A.svg)**f** 30A · 0.0000\
−0.1492 · π

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_27A.svg)**c** 27A · 2.0000\
−0.2887 · π

(d, e)

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_31A.svg)**e** 31A · 0.0000\
−0.1233 · π

![pyrrolopyrrole, BH\&HLYP (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/bh_88_T1_28A.svg)**d** 28A · 2.0000\
−0.2573 · π

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22.py.txt)

(a, b)

![pyrrolopyrrole, M08-SO (2,2), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_29A.svg)**b** 29A · 0.0000\
−0.0820 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (2,2), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_28A.svg)**a** 28A · 2.0000\
−0.2763 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22_S2.py.txt)

(a, b)

![pyrrolopyrrole, M08-SO (2,2), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_S2_29A.svg)**b** 29A · 0.0000\
−0.0728 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (2,2), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_S2_28A.svg)**a** 28A · 2.0000\
−0.2782 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22_T1.py.txt)

(a, b)

![pyrrolopyrrole, M08-SO (2,2), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_T1_29A.svg)**b** 29A · 0.0000\
−0.0662 · π

![pyrrolopyrrole, M08-SO (2,2), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_22_T1_28A.svg)**a** 28A · 2.0000\
−0.2458 · π

### M08-SO, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_44_S1.py.txt)

(a, d)

![pyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_S1_30A.svg)**d** 30A · 0.0000\
−0.0848 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_S1_28A.svg)**a** 28A · 2.0000\
−0.2805 · π

(b, c)

![pyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_S1_29A.svg)**c** 29A · 0.0000\
−0.1056 · π

![pyrrolopyrrole, M08-SO (4,4), S1 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_S1_27A.svg)**b** 27A · 2.0000\
−0.2984 · π

**S2**

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_44.py.txt)

(a, d)

![pyrrolopyrrole, M08-SO (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_30A.svg)**d** 30A · 0.0000\
−0.0754 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_27A.svg)**a** 27A · 2.0000\
−0.3064 · π

(b, c)

![pyrrolopyrrole, M08-SO (4,4), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_29A.svg)**c** 29A · 0.0000\
−0.1036 · π

![pyrrolopyrrole, M08-SO (4,4), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_44_28A.svg)**b** 28A · 2.0000\
−0.2743 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS12 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66.py.txt)

(a, f)

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_31A.svg)**f** 31A · 0.0000\
−0.0857 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_24A.svg)**a** 24A · 2.0000\
−0.4925 · π

(b, e)

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_30A.svg)**e** 30A · 0.0000\
−0.1122 · π

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_27A.svg)**b** 27A · 2.0000\
−0.3233 · π

(c, d)

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_29A.svg)**d** 29A · 0.0000\
−0.2087 · π

![pyrrolopyrrole, M08-SO (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_28A.svg)**c** 28A · 2.0000\
−0.2864 · π

S2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_S2.py.txt)

(a, f)

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_31A.svg)**f** 31A · 0.0000\
−0.0739 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_28A.svg)**a** 28A · 2.0000\
−0.2884 · π

(b, e)

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_29A.svg)**e** 29A · 0.0000\
−0.1537 · π

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_26A.svg)**b** 26A · 2.0000\
−0.3843 · π

(c, d)

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_30A.svg)**d** 30A · 0.0000\
−0.1416 · π

![pyrrolopyrrole, M08-SO (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_S2_27A.svg)**c** 27A · 2.0000\
−0.3288 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_T1.py.txt)

(a, f)

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_30A.svg)**f** 30A · 0.0000\
−0.0613 · π

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_26A.svg)**a** 26A · 2.0000\
−0.3541 · π

(b, e)

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_33A.svg)**e** 33A · 0.0000\
−0.0318 · π

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_27A.svg)**b** 27A · 2.0000\
−0.2957 · π

(c, d)

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_29A.svg)**d** 29A · 0.0000\
−0.0811 · π

![pyrrolopyrrole, M08-SO (6,6), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T1_28A.svg)**c** 28A · 2.0000\
−0.2662 · π

T2

SA: PPS1, OSS12 (c→f); triplet configuration T_PPS12 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_T2.py.txt)

(a, f)

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_31A.svg)**f** 31A · 0.0000\
−0.0843 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_24A.svg)**a** 24A · 2.0000\
−0.4979 · π

(b, e)

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_30A.svg)**e** 30A · 0.0000\
−0.1111 · π

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_27A.svg)**b** 27A · 2.0000\
−0.3300 · π

(c, d)

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_29A.svg)**d** 29A · 0.0000\
−0.2070 · π

![pyrrolopyrrole, M08-SO (6,6), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_66_T2_28A.svg)**c** 28A · 2.0000\
−0.2945 · π

### M08-SO, (8,8)

**S1**, **T2**

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88.py.txt)

(a, h)

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_32A.svg)**h** 32A · 0.0000\
−0.0855 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_24A.svg)**a** 24A · 2.0000\
−0.4954 · π

(b, g)

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_30A.svg)**g** 30A · 0.0000\
−0.1878 · π

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_26A.svg)**b** 26A · 2.0000\
−0.3822 · π

(c, f)

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_31A.svg)**f** 31A · 0.0000\
−0.1433 · π

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_27A.svg)**c** 27A · 2.0000\
−0.3279 · π

(d, e)

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_29A.svg)**e** 29A · 0.0000\
−0.2479 · π

![pyrrolopyrrole, M08-SO (8,8), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_28A.svg)**d** 28A · 2.0000\
−0.2920 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88_S2.py.txt)

(a, h)

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0766 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_24A.svg)**a** 24A · 2.0000\
−0.4964 · π

(b, g)

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_30A.svg)**g** 30A · 0.0000\
−0.1919 · π

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_26A.svg)**b** 26A · 2.0000\
−0.3849 · π

(c, f)

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_31A.svg)**f** 31A · 0.0000\
−0.1478 · π

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_27A.svg)**c** 27A · 2.0000\
−0.3291 · π

(d, e)

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_29A.svg)**e** 29A · 0.0000\
−0.2507 · π

![pyrrolopyrrole, M08-SO (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_S2_28A.svg)**d** 28A · 2.0000\
−0.2935 · π

**T1**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88_T1.py.txt)

(a, h)

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_32A.svg)**h** 32A · 0.0000\
−0.0576 · σ<sup>f</sup>

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_23A.svg)**a** 23A · 2.0000\
−0.4688 · σ

(b, g)

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_29A.svg)**g** 29A · 0.0000\
−0.1946 · π

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_26A.svg)**b** 26A · 2.0000\
−0.3540 · π

(c, f)

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_30A.svg)**f** 30A · 0.0000\
−0.1519 · π

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_27A.svg)**c** 27A · 2.0000\
−0.3011 · π

(d, e)

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_31A.svg)**e** 31A · 0.0000\
−0.1341 · π

![pyrrolopyrrole, M08-SO (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/m08_88_T1_28A.svg)**d** 28A · 2.0000\
−0.2702 · π

### ωB97X, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22.py.txt)

(a, b)

![pyrrolopyrrole, ωB97X (2,2), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_29A.svg)**b** 29A · 0.0000\
−0.0855 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (2,2), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_28A.svg)**a** 28A · 2.0000\
−0.3237 · π

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22_S2.py.txt)

(a, b)

![pyrrolopyrrole, ωB97X (2,2), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_S2_29A.svg)**b** 29A · 0.0000\
−0.0790 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (2,2), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_S2_28A.svg)**a** 28A · 2.0000\
−0.3264 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22_T1.py.txt)

(a, b)

![pyrrolopyrrole, ωB97X (2,2), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_T1_29A.svg)**b** 29A · 0.0000\
−0.0857 · π

![pyrrolopyrrole, ωB97X (2,2), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_22_T1_28A.svg)**a** 28A · 2.0000\
−0.2784 · π

### ωB97X, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_44.py.txt)

(a, d)

![pyrrolopyrrole, ωB97X (4,4), S1 T1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_30A.svg)**d** 30A · 0.0000\
−0.0886 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (4,4), S1 T1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_28A.svg)**a** 28A · 2.0000\
−0.3087 · π

(b, c)

![pyrrolopyrrole, ωB97X (4,4), S1 T1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_29A.svg)**c** 29A · 0.0000\
−0.1312 · π

![pyrrolopyrrole, ωB97X (4,4), S1 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_27A.svg)**b** 27A · 2.0000\
−0.3385 · π

S2

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_44_S2.py.txt)

(a, d)

![pyrrolopyrrole, ωB97X (4,4), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_S2_30A.svg)**d** 30A · 0.0000\
−0.0819 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_S2_27A.svg)**a** 27A · 2.0000\
−0.3392 · π

(b, c)

![pyrrolopyrrole, ωB97X (4,4), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_S2_29A.svg)**c** 29A · 0.0000\
−0.1273 · π

![pyrrolopyrrole, ωB97X (4,4), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_44_S2_28A.svg)**b** 28A · 2.0000\
−0.3101 · π

### ωB97X, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66_S1.py.txt)

(a, f)

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_31A.svg)**f** 31A · 0.0000\
−0.0869 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_28A.svg)**a** 28A · 2.0000\
−0.3218 · π

(b, e)

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_29A.svg)**e** 29A · 0.0000\
−0.1731 · π

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_26A.svg)**b** 26A · 2.0000\
−0.4190 · π

(c, d)

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_30A.svg)**d** 30A · 0.0000\
−0.1687 · π

![pyrrolopyrrole, ωB97X (6,6), S1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S1_27A.svg)**c** 27A · 2.0000\
−0.3614 · π

S2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66_S2.py.txt)

(a, f)

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_31A.svg)**f** 31A · 0.0000\
−0.0795 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_28A.svg)**a** 28A · 2.0000\
−0.3333 · π

(b, e)

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_29A.svg)**e** 29A · 0.0000\
−0.1766 · π

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_26A.svg)**b** 26A · 2.0000\
−0.4301 · π

(c, d)

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_30A.svg)**d** 30A · 0.0000\
−0.1722 · π

![pyrrolopyrrole, ωB97X (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_S2_27A.svg)**c** 27A · 2.0000\
−0.3720 · π

**T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66.py.txt)

(a, f)

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_29A.svg)**f** 29A · 0.0000\
−0.1372 · π

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_26A.svg)**a** 26A · 2.0000\
−0.3772 · π

(b, e)

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_31A.svg)**e** 31A · 0.0000\
−0.0922 · π

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_27A.svg)**b** 27A · 2.0000\
−0.3227 · π

(c, d)

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_30A.svg)**d** 30A · 0.0001\
−0.1161 · π

![pyrrolopyrrole, ωB97X (6,6), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_66_28A.svg)**c** 28A · 1.9999\
−0.2923 · π

### ωB97X, (8,8)

S1, T2

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88.py.txt)

(a, h)

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_32A.svg)**h** 32A · 0.0000\
−0.0876 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_24A.svg)**a** 24A · 2.0000\
−0.5356 · π

(b, g)

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_30A.svg)**g** 30A · 0.0000\
−0.2200 · π

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_26A.svg)**b** 26A · 2.0000\
−0.4267 · π

(c, f)

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_31A.svg)**f** 31A · 0.0000\
−0.1754 · π

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_27A.svg)**c** 27A · 2.0000\
−0.3684 · π

(d, e)

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_29A.svg)**e** 29A · 0.0001\
−0.2813 · π

![pyrrolopyrrole, ωB97X (8,8), S1 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_28A.svg)**d** 28A · 1.9999\
−0.3357 · π

S2

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88_S2.py.txt)

(a, h)

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_32A.svg)**h** 32A · 0.0000\
−0.0817 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_24A.svg)**a** 24A · 2.0000\
−0.5369 · π

(b, g)

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_30A.svg)**g** 30A · 0.0000\
−0.2246 · π

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_26A.svg)**b** 26A · 2.0000\
−0.4303 · π

(c, f)

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_31A.svg)**f** 31A · 0.0000\
−0.1804 · π

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_27A.svg)**c** 27A · 2.0000\
−0.3702 · π

(d, e)

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_29A.svg)**e** 29A · 0.0001\
−0.2847 · π

![pyrrolopyrrole, ωB97X (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_S2_28A.svg)**d** 28A · 1.9999\
−0.3376 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88_T1.py.txt)

(a, h)

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_32A.svg)**h** 32A · 0.0000\
−0.0585 · σ<sup>f</sup>

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_23A.svg)**a** 23A · 2.0000\
−0.5038 · σ

(b, g)

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_29A.svg)**g** 29A · 0.0000\
−0.2390 · π

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_26A.svg)**b** 26A · 2.0000\
−0.3910 · π

(c, f)

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_30A.svg)**f** 30A · 0.0000\
−0.1979 · π

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_27A.svg)**c** 27A · 2.0000\
−0.3340 · π

(d, e)

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_31A.svg)**e** 31A · 0.0000\
−0.1670 · π

![pyrrolopyrrole, ωB97X (8,8), T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest7_pyrrolopyrrole/wb_88_T1_28A.svg)**d** 28A · 2.0000\
−0.3060 · π

[← phthalazine (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-phthalazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-pyrrolopyrrole) · [quinoxaline (QUEST7) →](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md)

## Linked files

[inputs/quest/quest7_pyrrolopyrrole_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22_S1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_22.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_44.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_44_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_66_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_bh_88_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_22_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_44_S1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_44.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_66_T2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_m08_88_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_22_T1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_44.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_44_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66_S1.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_66.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88_S2.py.txt)

[inputs/quest/quest7_pyrrolopyrrole_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest7_pyrrolopyrrole_wb_88_T1.py.txt)
