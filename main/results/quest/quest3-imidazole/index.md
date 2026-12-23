# imidazole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-imidazole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# imidazole

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![imidazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_imidazole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A′′ 5.71 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.299 | −0.411 | A′′ | π→R |
| | [**(4,4)**](#bh-44) | **5.687** | **−0.023** | A′′ | π→R |
| | [(6,6)](#bh-66) | 6.745 | +1.035 | A′′ | π→R |
| | [(8,8)](#bh-88) | 5.767 | +0.057 | A′′ | π→R |
| M08-SO | [(2,2)](#m08-22-s1) | 5.485 | −0.225 | A′′ | π→R |
| | [**(4,4)**](#m08-44) | **5.704** | **−0.006** | A′′ | π→R |
| | [(6,6)](#m08-66) | 6.966 | +1.256 | A′′ | π→R |
| | [(8,8)](#m08-88) | 6.166 | +0.456 | A′′ | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **5.636** | **−0.074** | A′′ | π→R |
| | [(4,4)](#wb-44) | 5.890 | +0.180 | A′′ | π→R |
| | [(6,6)](#wb-66) | 7.350 | +1.640 | A′′ | π→R |
| | [(8,8)](#wb-88) | 6.408 | +0.698 | A′′ | π→R |

### S2 {#s2}

TBE: A′ 6.41 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 6.619 | +0.209 | A′ | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **6.400** | **−0.010** | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 6.543 | +0.133 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.737 | +0.327 | A′ | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **6.395** | **−0.015** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 6.249 | −0.161 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 6.443 | +0.033 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 6.597 | +0.187 | A′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.670 | +0.260 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.341 | −0.069 | A′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **6.392** | **−0.018** | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 6.621 | +0.211 | A′ | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′ 4.73 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.729** | **−0.002** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 4.835 | +0.105 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.819 | +0.089 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.745 | +0.014 | A′ | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **4.804** | **+0.074** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.999 | +0.269 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.009 | +0.279 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.044 | +0.314 | A′ | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t1) | **4.752** | **+0.022** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.967 | +0.237 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.998 | +0.268 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.053 | +0.323 | A′ | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A′′ 5.66 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.284 | −0.376 | A′′ | π→R |
| | [**(4,4)**](#bh-44) | **5.666** | **+0.006** | A′′ | π→R |
| | [(6,6)](#bh-66) | 6.714 | +1.054 | A′′ | π→R |
| | [(8,8)](#bh-88) | 5.748 | +0.088 | A′′ | π→R |
| M08-SO | [(2,2)](#m08-22-s1) | 5.448 | −0.212 | A′′ | π→R |
| | [**(4,4)**](#m08-44) | **5.666** | **+0.006** | A′′ | π→R |
| | [(6,6)](#m08-66) | 6.939 | +1.279 | A′′ | π→R |
| | [(8,8)](#m08-88) | 6.105 | +0.445 | A′′ | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **5.654** | **−0.006** | A′′ | π→R |
| | [(4,4)](#wb-44) | 5.908 | +0.248 | A′′ | π→R |
| | [(6,6)](#wb-66) | 7.366 | +1.706 | A′′ | π→R |
| | [(8,8)](#wb-88) | 6.455 | +0.795 | A′′ | π→R |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_22_S1.py.txt)

(a, b)

![imidazole, BH\&HLYP (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_22_S1_19A.svg)**b** 19A · 0.0000\
−0.0900 · σ<sup>f</sup>

![imidazole, BH\&HLYP (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_22_S1_18A.svg)**a** 18A · 2.0000\
−0.3337 · π

S2, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_22.py.txt)

(a, b)

![imidazole, BH\&HLYP (2,2), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_22_19A.svg)**b** 19A · 0.0000\
−0.0715 · π

![imidazole, BH\&HLYP (2,2), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_22_18A.svg)**a** 18A · 2.0000\
−0.2928 · π

### BH\&HLYP, (4,4)

**S1**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); weights: PPS1 0.310, each other 0.230. [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44.py.txt)

(a, d)

![imidazole, BH\&HLYP (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_19A.svg)**d** 19A · 0.0001\
−0.1195 · π

![imidazole, BH\&HLYP (4,4), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_18A.svg)**a** 18A · 1.9999\
−0.3358 · π

(b, c)

![imidazole, BH\&HLYP (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_20A.svg)**c** 20A · 0.0000\
−0.0932 · σ<sup>f</sup>

![imidazole, BH\&HLYP (4,4), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_17A.svg)**b** 17A · 2.0000\
−0.3697 · π

**S2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44_S2.py.txt)

(a, d)

![imidazole, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0497 · π

![imidazole, BH\&HLYP (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_S2_17A.svg)**a** 17A · 2.0000\
−0.3467 · π

(b, c)

![imidazole, BH\&HLYP (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_S2_19A.svg)**c** 19A · 0.0000\
−0.0750 · π

![imidazole, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3164 · π

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44_T1.py.txt)

(a, d)

![imidazole, BH\&HLYP (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_T1_19A.svg)**d** 19A · 0.0000\
−0.1182 · π

![imidazole, BH\&HLYP (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_T1_16A.svg)**a** 16A · 2.0000\
−0.3801 · σ

(b, c)

![imidazole, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_T1_20A.svg)**c** 20A · 0.0001\
−0.0721 · π

![imidazole, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_44_T1_18A.svg)**b** 18A · 1.9999\
−0.2892 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_66.py.txt)

(a, f)

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_21A.svg)**f** 21A · 0.0000\
−0.0669 · σ<sup>f</sup>

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_11A.svg)**a** 11A · 2.0000\
−0.6885 · σ

(b, e)

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_20A.svg)**e** 20A · 0.0000\
−0.0718 · π

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_17A.svg)**b** 17A · 2.0000\
−0.3804 · π

(c, d)

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_19A.svg)**d** 19A · 0.0001\
−0.0979 · π

![imidazole, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_66_18A.svg)**c** 18A · 1.9999\
−0.3218 · π

### BH\&HLYP, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS24 (d→g), T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_88.py.txt)

(a, h)

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_22A.svg)**h** 22A · 0.0000\
−0.0777 · σ<sup>f</sup>

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_16A.svg)**a** 16A · 2.0000\
−0.4980 · σ

(b, g)

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_21A.svg)**g** 21A · 0.0000\
−0.0999 · σ<sup>f</sup>

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_11A.svg)**b** 11A · 2.0000\
−0.6173 · σ

(c, f)

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_19A.svg)**f** 19A · 0.0000\
−0.1075 · π

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_17A.svg)**c** 17A · 2.0000\
−0.4032 · π

(d, e)

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_20A.svg)**e** 20A · 0.0000\
−0.1058 · π

![imidazole, BH\&HLYP (8,8), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_18A.svg)**d** 18A · 2.0000\
−0.3325 · π

S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_88_S2.py.txt)

(a, h)

![imidazole, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_22A.svg)**h** 22A · 0.0000\
−0.0794 · σ<sup>f</sup>

![imidazole, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_16A.svg)**a** 16A · 2.0000\
−0.4889 · σ

(b, g)

![imidazole, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_21A.svg)**g** 21A · 0.0000\
−0.1040 · σ<sup>f</sup>

![imidazole, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_11A.svg)**b** 11A · 2.0000\
−0.6080 · σ

(c, f)

![imidazole, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_19A.svg)**f** 19A · 0.0000\
−0.1088 · π

![imidazole, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_17A.svg)**c** 17A · 2.0000\
−0.3927 · π

(d, e)

![imidazole, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_20A.svg)**e** 20A · 0.0001\
−0.1069 · π

![imidazole, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/bh_88_S2_18A.svg)**d** 18A · 1.9999\
−0.3278 · π

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22_S1.py.txt)

(a, b)

![imidazole, M08-SO (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_S1_19A.svg)**b** 19A · 0.0000\
−0.0974 · σ<sup>f</sup>

![imidazole, M08-SO (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_S1_18A.svg)**a** 18A · 2.0000\
−0.3449 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22.py.txt)

(a, b)

![imidazole, M08-SO (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_19A.svg)**b** 19A · 0.0000\
−0.0895 · π

![imidazole, M08-SO (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_18A.svg)**a** 18A · 2.0000\
−0.3054 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22_T1.py.txt)

(a, b)

![imidazole, M08-SO (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_T1_19A.svg)**b** 19A · 0.0000\
−0.0976 · π

![imidazole, M08-SO (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_22_T1_18A.svg)**a** 18A · 2.0000\
−0.3126 · π

### M08-SO, (4,4)

**S1**, **T2**

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44.py.txt)

(a, d)

![imidazole, M08-SO (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_20A.svg)**d** 20A · 0.0000\
−0.1008 · σ<sup>f</sup>

![imidazole, M08-SO (4,4), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_17A.svg)**a** 17A · 2.0000\
−0.4010 · π

(b, c)

![imidazole, M08-SO (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_19A.svg)**c** 19A · 0.0000\
−0.1384 · π

![imidazole, M08-SO (4,4), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3390 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44_S2.py.txt)

(a, d)

![imidazole, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0660 · π

![imidazole, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_S2_17A.svg)**a** 17A · 2.0000\
−0.3566 · π

(b, c)

![imidazole, M08-SO (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_S2_19A.svg)**c** 19A · 0.0000\
−0.0936 · π

![imidazole, M08-SO (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3287 · π

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44_T1.py.txt)

(a, d)

![imidazole, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_T1_19A.svg)**d** 19A · 0.0000\
−0.1277 · π

![imidazole, M08-SO (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_T1_16A.svg)**a** 16A · 2.0000\
−0.3811 · σ

(b, c)

![imidazole, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_T1_20A.svg)**c** 20A · 0.0000\
−0.0914 · π

![imidazole, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3035 · π

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_66.py.txt)

(a, f)

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_21A.svg)**f** 21A · 0.0000\
−0.0751 · σ<sup>f</sup>

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_11A.svg)**a** 11A · 2.0000\
−0.6886 · σ

(b, e)

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_20A.svg)**e** 20A · 0.0000\
−0.0922 · π

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_17A.svg)**b** 17A · 2.0000\
−0.3928 · π

(c, d)

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_19A.svg)**d** 19A · 0.0000\
−0.1160 · π

![imidazole, M08-SO (6,6), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_66_18A.svg)**c** 18A · 2.0000\
−0.3372 · π

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_88.py.txt)

(a, h)

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_22A.svg)**h** 22A · 0.0000\
−0.0878 · σ<sup>f</sup>

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_16A.svg)**a** 16A · 2.0000\
−0.4897 · σ

(b, g)

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_21A.svg)**g** 21A · 0.0000\
−0.1128 · σ<sup>f</sup>

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_11A.svg)**b** 11A · 2.0000\
−0.6117 · σ

(c, f)

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_19A.svg)**f** 19A · 0.0000\
−0.1289 · π

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_17A.svg)**c** 17A · 2.0000\
−0.4044 · π

(d, e)

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_20A.svg)**e** 20A · 0.0000\
−0.1226 · π

![imidazole, M08-SO (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/m08_88_18A.svg)**d** 18A · 2.0000\
−0.3418 · π

### ωB97X, (2,2)

**S1**, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22.py.txt)

(a, b)

![imidazole, ωB97X (2,2), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_19A.svg)**b** 19A · 0.0000\
−0.1156 · σ<sup>f</sup>

![imidazole, ωB97X (2,2), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_18A.svg)**a** 18A · 2.0000\
−0.3856 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22_S2.py.txt)

(a, b)

![imidazole, ωB97X (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_S2_19A.svg)**b** 19A · 0.0000\
−0.1170 · π

![imidazole, ωB97X (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3409 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22_T1.py.txt)

(a, b)

![imidazole, ωB97X (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_T1_19A.svg)**b** 19A · 0.0001\
−0.1275 · π

![imidazole, ωB97X (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_22_T1_18A.svg)**a** 18A · 1.9999\
−0.3485 · π

### ωB97X, (4,4)

S1, T2

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44.py.txt)

(a, d)

![imidazole, ωB97X (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_20A.svg)**d** 20A · 0.0000\
−0.1187 · σ<sup>f</sup>

![imidazole, ωB97X (4,4), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_17A.svg)**a** 17A · 2.0000\
−0.4351 · π

(b, c)

![imidazole, ωB97X (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_19A.svg)**c** 19A · 0.0000\
−0.1705 · π

![imidazole, ωB97X (4,4), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_18A.svg)**b** 18A · 2.0000\
−0.3785 · π

S2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44_S2.py.txt)

(a, d)

![imidazole, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0904 · π

![imidazole, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_S2_17A.svg)**a** 17A · 2.0000\
−0.3856 · π

(b, c)

![imidazole, ωB97X (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_S2_19A.svg)**c** 19A · 0.0000\
−0.1211 · π

![imidazole, ωB97X (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3613 · π

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44_T1.py.txt)

(a, d)

![imidazole, ωB97X (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_T1_19A.svg)**d** 19A · 0.0000\
−0.1566 · π

![imidazole, ωB97X (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_T1_16A.svg)**a** 16A · 2.0000\
−0.4106 · σ

(b, c)

![imidazole, ωB97X (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_T1_20A.svg)**c** 20A · 0.0001\
−0.1187 · π

![imidazole, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_44_T1_18A.svg)**b** 18A · 1.9999\
−0.3382 · π

### ωB97X, (6,6)

S1, **S2**, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_66.py.txt)

(a, f)

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_21A.svg)**f** 21A · 0.0000\
−0.0809 · σ<sup>f</sup>

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_11A.svg)**a** 11A · 2.0000\
−0.7210 · σ

(b, e)

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_20A.svg)**e** 20A · 0.0000\
−0.1204 · π

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_16A.svg)**b** 16A · 2.0000\
−0.4243 · π

(c, d)

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_19A.svg)**d** 19A · 0.0000\
−0.1448 · π

![imidazole, ωB97X (6,6), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_66_18A.svg)**c** 18A · 2.0000\
−0.3737 · π

### ωB97X, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_88.py.txt)

(a, h)

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_22A.svg)**h** 22A · 0.0000\
−0.0993 · σ<sup>f</sup>

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_16A.svg)**a** 16A · 2.0000\
−0.5182 · σ

(b, g)

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_21A.svg)**g** 21A · 0.0000\
−0.1275 · σ<sup>f</sup>

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_11A.svg)**b** 11A · 2.0000\
−0.6471 · σ

(c, f)

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_19A.svg)**f** 19A · 0.0000\
−0.1600 · π

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_17A.svg)**c** 17A · 2.0000\
−0.4365 · π

(d, e)

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_20A.svg)**e** 20A · 0.0000\
−0.1530 · π

![imidazole, ωB97X (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_imidazole/wb_88_18A.svg)**d** 18A · 2.0000\
−0.3797 · π

[← glyoxal](https://reksstudio.github.io/main/results/quest/quest3-glyoxal/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-imidazole) · [isobutene →](https://reksstudio.github.io/main/results/quest/quest3-isobutene/index.md)

## Linked files

[inputs/quest/quest3_imidazole_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_22_S1.py.txt)

[inputs/quest/quest3_imidazole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_22.py.txt)

[inputs/quest/quest3_imidazole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44.py.txt)

[inputs/quest/quest3_imidazole_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44_S2.py.txt)

[inputs/quest/quest3_imidazole_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_44_T1.py.txt)

[inputs/quest/quest3_imidazole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_66.py.txt)

[inputs/quest/quest3_imidazole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_88.py.txt)

[inputs/quest/quest3_imidazole_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_bh_88_S2.py.txt)

[inputs/quest/quest3_imidazole_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22_S1.py.txt)

[inputs/quest/quest3_imidazole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22.py.txt)

[inputs/quest/quest3_imidazole_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_22_T1.py.txt)

[inputs/quest/quest3_imidazole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44.py.txt)

[inputs/quest/quest3_imidazole_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44_S2.py.txt)

[inputs/quest/quest3_imidazole_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_44_T1.py.txt)

[inputs/quest/quest3_imidazole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_66.py.txt)

[inputs/quest/quest3_imidazole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_m08_88.py.txt)

[inputs/quest/quest3_imidazole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22.py.txt)

[inputs/quest/quest3_imidazole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22_S2.py.txt)

[inputs/quest/quest3_imidazole_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_22_T1.py.txt)

[inputs/quest/quest3_imidazole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44.py.txt)

[inputs/quest/quest3_imidazole_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44_S2.py.txt)

[inputs/quest/quest3_imidazole_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_44_T1.py.txt)

[inputs/quest/quest3_imidazole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_66.py.txt)

[inputs/quest/quest3_imidazole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_imidazole_wb_88.py.txt)
