# furan — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-furan/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# furan

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![furan: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_furan.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>2</sub> 6.09 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **6.091** | **+0.001** | A<sub>2</sub> | π→R |
| | [(4,4)](#bh-44-s1) | 5.717 | −0.373 | A<sub>2</sub> | π→R |
| | [(6,6)](#bh-66) | 9.066 | +2.976 | A<sub>2</sub> | π→R |
| | [(8,8)](#bh-88) | 6.016 | −0.074 | A<sub>2</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22) | **6.098** | **+0.008** | A<sub>2</sub> | π→R |
| | [(4,4)](#m08-44-s1) | 5.864 | −0.226 | A<sub>2</sub> | π→R |
| | [(6,6)](#m08-66-s1) | 6.079 | −0.011 | A<sub>2</sub> | π→R |
| | [(8,8)](#m08-88-s1) | 5.852 | −0.238 | A<sub>2</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **6.121** | **+0.031** | A<sub>2</sub> | π→R |
| | [(4,4)](#wb-44) | 6.179 | +0.089 | A<sub>2</sub> | π→R |
| | [(6,6)](#wb-66-s1) | 6.400 | +0.310 | A<sub>2</sub> | π→R |
| | [(8,8)](#wb-88) | 6.172 | +0.082 | A<sub>2</sub> | π→R |

### S2 {#s2}

TBE: B<sub>2</sub> 6.37 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-s2) | **6.354** | **−0.016** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 6.456 | +0.086 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 6.608 | +0.238 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.841 | +0.471 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.970 | −0.400 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 6.210 | −0.160 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 6.336 | −0.034 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **6.382** | **+0.012** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-s2) | **6.295** | **−0.075** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.470 | +0.100 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 6.556 | +0.186 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 6.583 | +0.213 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 4.20 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t1) | **4.212** | **+0.012** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.288 | +0.088 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.264 | +0.064 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.298 | +0.098 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.395 | +0.195 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.224** | **+0.024** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.481 | +0.281 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.461 | +0.261 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-s2) | **4.284** | **+0.084** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 4.513 | +0.313 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.488 | +0.288 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 4.470 | +0.270 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 5.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 5.932 | +0.472 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **5.404** | **−0.056** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 5.367 | −0.093 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.530 | +0.070 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.993 | +0.533 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 5.586 | +0.126 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.544** | **+0.084** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.695 | +0.235 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 6.011 | +0.551 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.537 | +0.077 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.518** | **+0.058** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t1) | 5.617 | +0.157 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.600, each other 0.200. [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22.py.txt)

(a, b)

![furan, BH\&HLYP (2,2), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_19A.svg)**b** 19A · 0.0000\
−0.0835 · σ<sup>f</sup>

![furan, BH\&HLYP (2,2), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_18A.svg)**a** 18A · 2.0000\
−0.3005 · π

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_S2.py.txt)

(a, b)

![furan, BH\&HLYP (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_S2_19A.svg)**b** 19A · 0.0003\
−0.0980 · π

![furan, BH\&HLYP (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_S2_18A.svg)**a** 18A · 1.9997\
−0.2961 · π

**T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_T1.py.txt)

(a, b)

![furan, BH\&HLYP (2,2), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_T1_19A.svg)**b** 19A · 0.0001\
−0.0869 · π

![furan, BH\&HLYP (2,2), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_T1_18A.svg)**a** 18A · 1.9999\
−0.2879 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_T2.py.txt)

(a, b)

![furan, BH\&HLYP (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_T2_19A.svg)**b** 19A · 0.0000\
−0.0857 · π

![furan, BH\&HLYP (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_22_T2_17A.svg)**a** 17A · 2.0000\
−0.3547 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_44_S1.py.txt)

(a, d)

![furan, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_S1_20A.svg)**d** 20A · 0.0000\
−0.0829 · σ<sup>f</sup>

![furan, BH\&HLYP (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_S1_17A.svg)**a** 17A · 2.0000\
−0.4039 · π

(b, c)

![furan, BH\&HLYP (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_S1_19A.svg)**c** 19A · 0.0005\
−0.2503 · π

![furan, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_S1_18A.svg)**b** 18A · 1.9995\
−0.3407 · π

S2, T1, **T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_44.py.txt)

(a, d)

![furan, BH\&HLYP (4,4), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_20A.svg)**d** 20A · 0.0000\
−0.0379 · π

![furan, BH\&HLYP (4,4), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_17A.svg)**a** 17A · 2.0000\
−0.3536 · π

(b, c)

![furan, BH\&HLYP (4,4), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_19A.svg)**c** 19A · 0.0001\
−0.0897 · π

![furan, BH\&HLYP (4,4), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_44_18A.svg)**b** 18A · 1.9999\
−0.2929 · π

### BH\&HLYP, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_66.py.txt)

(a, f)

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_21A.svg)**f** 21A · 0.0000\
−0.0477 · σ<sup>f</sup>

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_11A.svg)**a** 11A · 2.0000\
−0.6689 · σ

(b, e)

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_20A.svg)**e** 20A · 0.0000\
−0.0712 · π

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_17A.svg)**b** 17A · 2.0000\
−0.3855 · π

(c, d)

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_19A.svg)**d** 19A · 0.0002\
−0.1143 · π

![furan, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_66_18A.svg)**c** 18A · 1.9998\
−0.3185 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_88.py.txt)

(a, h)

![furan, BH\&HLYP (8,8), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_21A.svg)**h** 21A · 0.0000\
−0.0911 · σ<sup>f</sup>

![furan, BH\&HLYP (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_15A.svg)**a** 15A · 2.0000\
−0.5378 · σ

(b, g)

![furan, BH\&HLYP (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_22A.svg)**g** 22A · 0.0000\
−0.0784 · σ<sup>f</sup>

![furan, BH\&HLYP (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_11A.svg)**b** 11A · 2.0000\
−0.7039 · σ

(c, f)

![furan, BH\&HLYP (8,8), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_20A.svg)**f** 20A · 0.0000\
−0.2706 · π

![furan, BH\&HLYP (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_17A.svg)**c** 17A · 2.0000\
−0.4239 · π

(d, e)

![furan, BH\&HLYP (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_19A.svg)**e** 19A · 0.0005\
−0.3385 · π

![furan, BH\&HLYP (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_18A.svg)**d** 18A · 1.9995\
−0.3556 · π

S2, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_88_S2.py.txt)

(a, h)

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_21A.svg)**h** 21A · 0.0000\
−0.1153 · σ<sup>f</sup>

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_15A.svg)**a** 15A · 2.0000\
−0.4980 · σ

(b, g)

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_22A.svg)**g** 22A · 0.0000\
−0.0667 · σ<sup>f</sup>

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_11A.svg)**b** 11A · 2.0000\
−0.6626 · σ

(c, f)

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_19A.svg)**f** 19A · 0.0000\
−0.2591 · π

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_17A.svg)**c** 17A · 2.0000\
−0.3842 · π

(d, e)

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_20A.svg)**e** 20A · 0.0002\
−0.1701 · π

![furan, BH\&HLYP (8,8), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/bh_88_S2_18A.svg)**d** 18A · 1.9998\
−0.3189 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.500, each other 0.250. [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22.py.txt)

(a, b)

![furan, M08-SO (2,2), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_19A.svg)**b** 19A · 0.0000\
−0.0918 · σ<sup>f</sup>

![furan, M08-SO (2,2), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_18A.svg)**a** 18A · 2.0000\
−0.3230 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22_S2.py.txt)

(a, b)

![furan, M08-SO (2,2), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_S2_19A.svg)**b** 19A · 0.0000\
−0.1050 · π

![furan, M08-SO (2,2), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3016 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22_T2.py.txt)

(a, b)

![furan, M08-SO (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_T2_19A.svg)**b** 19A · 0.0000\
−0.1001 · π

![furan, M08-SO (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_22_T2_17A.svg)**a** 17A · 2.0000\
−0.3657 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44_S1.py.txt)

(a, d)

![furan, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S1_20A.svg)**d** 20A · 0.0000\
−0.0924 · σ<sup>f</sup>

![furan, M08-SO (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S1_17A.svg)**a** 17A · 2.0000\
−0.4155 · π

(b, c)

![furan, M08-SO (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S1_19A.svg)**c** 19A · 0.0001\
−0.2585 · π

![furan, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S1_18A.svg)**b** 18A · 1.9999\
−0.3512 · π

S2, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44_S2.py.txt)

(a, d)

![furan, M08-SO (4,4), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0585 · π

![furan, M08-SO (4,4), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S2_17A.svg)**a** 17A · 2.0000\
−0.3648 · π

(b, c)

![furan, M08-SO (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S2_19A.svg)**c** 19A · 0.0000\
−0.1074 · π

![furan, M08-SO (4,4), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3073 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44.py.txt)

(a, d)

![furan, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_20A.svg)**d** 20A · 0.0000\
−0.0931 · π

![furan, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_17A.svg)**a** 17A · 2.0000\
−0.3962 · π

(b, c)

![furan, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_19A.svg)**c** 19A · 0.0000\
−0.1352 · π

![furan, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3399 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66_S1.py.txt)

(a, f)

![furan, M08-SO (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_19A.svg)**f** 19A · 0.0000\
−0.2869 · π

![furan, M08-SO (6,6), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_11A.svg)**a** 11A · 2.0000\
−0.6948 · σ

(b, e)

![furan, M08-SO (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_20A.svg)**e** 20A · 0.0000\
−0.2244 · π

![furan, M08-SO (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_17A.svg)**b** 17A · 2.0000\
−0.4250 · π

(c, d)

![furan, M08-SO (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_21A.svg)**d** 21A · 0.0000\
−0.0921 · σ<sup>f</sup>

![furan, M08-SO (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S1_18A.svg)**c** 18A · 2.0000\
−0.3586 · π

S2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); weights: PPS1 0.500, each other 0.062. [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66_S2.py.txt)

(a, f)

![furan, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_21A.svg)**f** 21A · 0.0000\
−0.0545 · σ<sup>f</sup>

![furan, M08-SO (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_11A.svg)**a** 11A · 2.0000\
−0.6512 · σ

(b, e)

![furan, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_20A.svg)**e** 20A · 0.0000\
−0.0964 · π

![furan, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3733 · π

(c, d)

![furan, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_19A.svg)**d** 19A · 0.0000\
−0.1379 · π

![furan, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3107 · π

T1, **T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66.py.txt)

(a, f)

![furan, M08-SO (6,6), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_21A.svg)**f** 21A · 0.0000\
−0.0541 · σ<sup>f</sup>

![furan, M08-SO (6,6), T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_11A.svg)**a** 11A · 2.0000\
−0.6711 · σ

(b, e)

![furan, M08-SO (6,6), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_20A.svg)**e** 20A · 0.0000\
−0.0909 · π

![furan, M08-SO (6,6), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_17A.svg)**b** 17A · 2.0000\
−0.3970 · π

(c, d)

![furan, M08-SO (6,6), T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_19A.svg)**d** 19A · 0.0000\
−0.1306 · π

![furan, M08-SO (6,6), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_66_18A.svg)**c** 18A · 2.0000\
−0.3323 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_88_S1.py.txt)

(a, h)

![furan, M08-SO (8,8), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_21A.svg)**h** 21A · 0.0000\
−0.1340 · σ

![furan, M08-SO (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_13A.svg)**a** 13A · 2.0000\
−0.5821 · σ

(b, g)

![furan, M08-SO (8,8), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_20A.svg)**g** 20A · 0.0000\
−0.1533 · σ

![furan, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_16A.svg)**b** 16A · 2.0000\
−0.5389 · σ

(c, f)

![furan, M08-SO (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_19A.svg)**f** 19A · 0.0000\
−0.3300 · π

![furan, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_17A.svg)**c** 17A · 2.0000\
−0.4263 · π

(d, e)

![furan, M08-SO (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_22A.svg)**e** 22A · 0.0000\
−0.0977 · σ<sup>f</sup>

![furan, M08-SO (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_S1_18A.svg)**d** 18A · 2.0000\
−0.3623 · π

**S2**, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_88.py.txt)

(a, h)

![furan, M08-SO (8,8), S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_22A.svg)**h** 22A · 0.0000\
−0.0884 · σ

![furan, M08-SO (8,8), S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_13A.svg)**a** 13A · 2.0000\
−0.5419 · σ

(b, g)

![furan, M08-SO (8,8), S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_21A.svg)**g** 21A · 0.0000\
−0.1130 · σ<sup>f</sup>

![furan, M08-SO (8,8), S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_16A.svg)**b** 16A · 2.0000\
−0.4777 · σ

(c, f)

![furan, M08-SO (8,8), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_19A.svg)**f** 19A · 0.0000\
−0.2494 · π

![furan, M08-SO (8,8), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_17A.svg)**c** 17A · 2.0000\
−0.3908 · π

(d, e)

![furan, M08-SO (8,8), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_20A.svg)**e** 20A · 0.0000\
−0.1811 · π

![furan, M08-SO (8,8), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/m08_88_18A.svg)**d** 18A · 2.0000\
−0.3299 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22.py.txt)

(a, b)

![furan, ωB97X (2,2), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_19A.svg)**b** 19A · 0.0000\
−0.0991 · σ<sup>f</sup>

![furan, ωB97X (2,2), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_18A.svg)**a** 18A · 2.0000\
−0.3847 · π

**S2**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22_S2.py.txt)

(a, b)

![furan, ωB97X (2,2), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_S2_19A.svg)**b** 19A · 0.0001\
−0.1438 · π

![furan, ωB97X (2,2), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_S2_18A.svg)**a** 18A · 1.9999\
−0.3453 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22_T2.py.txt)

(a, b)

![furan, ωB97X (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_T2_19A.svg)**b** 19A · 0.0000\
−0.1313 · π

![furan, ωB97X (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_22_T2_17A.svg)**a** 17A · 2.0000\
−0.4001 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_44.py.txt)

(a, d)

![furan, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_20A.svg)**d** 20A · 0.0000\
−0.1010 · σ<sup>f</sup>

![furan, ωB97X (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_17A.svg)**a** 17A · 2.0000\
−0.4514 · π

(b, c)

![furan, ωB97X (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_19A.svg)**c** 19A · 0.0001\
−0.2961 · π

![furan, ωB97X (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_18A.svg)**b** 18A · 1.9999\
−0.3914 · π

S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_44_S2.py.txt)

(a, d)

![furan, ωB97X (4,4), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0838 · π

![furan, ωB97X (4,4), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_S2_17A.svg)**a** 17A · 2.0000\
−0.3965 · π

(b, c)

![furan, ωB97X (4,4), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_S2_19A.svg)**c** 19A · 0.0000\
−0.1355 · π

![furan, ωB97X (4,4), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3407 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_66_S1.py.txt)

(a, f)

![furan, ωB97X (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_19A.svg)**f** 19A · 0.0000\
−0.3202 · π

![furan, ωB97X (6,6), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_11A.svg)**a** 11A · 2.0000\
−0.7266 · σ

(b, e)

![furan, ωB97X (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_20A.svg)**e** 20A · 0.0000\
−0.2615 · π

![furan, ωB97X (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_17A.svg)**b** 17A · 2.0000\
−0.4602 · π

(c, d)

![furan, ωB97X (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_21A.svg)**d** 21A · 0.0000\
−0.0997 · σ<sup>f</sup>

![furan, ωB97X (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_S1_18A.svg)**c** 18A · 2.0000\
−0.3974 · π

S2, T1, **T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_66.py.txt)

(a, f)

![furan, ωB97X (6,6), S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_21A.svg)**f** 21A · 0.0000\
−0.0582 · σ<sup>f</sup>

![furan, ωB97X (6,6), S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_11A.svg)**a** 11A · 2.0000\
−0.7013 · σ

(b, e)

![furan, ωB97X (6,6), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_20A.svg)**e** 20A · 0.0000\
−0.1208 · π

![furan, ωB97X (6,6), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_17A.svg)**b** 17A · 2.0000\
−0.4323 · π

(c, d)

![furan, ωB97X (6,6), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_19A.svg)**d** 19A · 0.0001\
−0.1602 · π

![furan, ωB97X (6,6), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_66_18A.svg)**c** 18A · 1.9999\
−0.3685 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88.py.txt)

(a, h)

![furan, ωB97X (8,8), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_21A.svg)**h** 21A · 0.0000\
−0.1613 · σ

![furan, ωB97X (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_14A.svg)**a** 14A · 2.0000\
−0.6125 · σ

(b, g)

![furan, ωB97X (8,8), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_20A.svg)**g** 20A · 0.0000\
−0.1824 · σ

![furan, ωB97X (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_16A.svg)**b** 16A · 2.0000\
−0.5668 · σ

(c, f)

![furan, ωB97X (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_19A.svg)**f** 19A · 0.0000\
−0.3619 · π

![furan, ωB97X (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_17A.svg)**c** 17A · 2.0000\
−0.4611 · π

(d, e)

![furan, ωB97X (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_22A.svg)**e** 22A · 0.0000\
−0.1077 · σ<sup>f</sup>

![furan, ωB97X (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_18A.svg)**d** 18A · 2.0000\
−0.4019 · π

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88_S2.py.txt)

(a, h)

![furan, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_22A.svg)**h** 22A · 0.0000\
−0.0998 · σ

![furan, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_13A.svg)**a** 13A · 2.0000\
−0.5737 · σ

(b, g)

![furan, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_21A.svg)**g** 21A · 0.0000\
−0.1257 · σ<sup>f</sup>

![furan, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_16A.svg)**b** 16A · 2.0000\
−0.5038 · σ

(c, f)

![furan, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_19A.svg)**f** 19A · 0.0000\
−0.2542 · π

![furan, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_17A.svg)**c** 17A · 2.0000\
−0.4215 · π

(d, e)

![furan, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_20A.svg)**e** 20A · 0.0001\
−0.2009 · π

![furan, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_S2_18A.svg)**d** 18A · 1.9999\
−0.3614 · π

T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88_T1.py.txt)

(a, h)

![furan, ωB97X (8,8), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_21A.svg)**h** 21A · 0.0000\
−0.1690 · σ<sup>f</sup>

![furan, ωB97X (8,8), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_16A.svg)**a** 16A · 2.0000\
−0.5219 · σ

(b, g)

![furan, ωB97X (8,8), T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_22A.svg)**g** 22A · 0.0000\
−0.1338 · σ<sup>f</sup>

![furan, ωB97X (8,8), T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_11A.svg)**b** 11A · 2.0000\
−0.7149 · σ

(c, f)

![furan, ωB97X (8,8), T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_19A.svg)**f** 19A · 0.0000\
−0.3429 · π

![furan, ωB97X (8,8), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_17A.svg)**c** 17A · 2.0000\
−0.4264 · π

(d, e)

![furan, ωB97X (8,8), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_20A.svg)**e** 20A · 0.0001\
−0.2348 · π

![furan, ωB97X (8,8), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_furan/wb_88_T1_18A.svg)**d** 18A · 1.9999\
−0.3767 · π

[← diacetylene](https://reksstudio.github.io/main/results/quest/quest3-diacetylene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-furan) · [glyoxal →](https://reksstudio.github.io/main/results/quest/quest3-glyoxal/index.md)

## Linked files

[inputs/quest/quest3_furan_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22.py.txt)

[inputs/quest/quest3_furan_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_S2.py.txt)

[inputs/quest/quest3_furan_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_T1.py.txt)

[inputs/quest/quest3_furan_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_22_T2.py.txt)

[inputs/quest/quest3_furan_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_44_S1.py.txt)

[inputs/quest/quest3_furan_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_44.py.txt)

[inputs/quest/quest3_furan_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_66.py.txt)

[inputs/quest/quest3_furan_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_88.py.txt)

[inputs/quest/quest3_furan_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_bh_88_S2.py.txt)

[inputs/quest/quest3_furan_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22.py.txt)

[inputs/quest/quest3_furan_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22_S2.py.txt)

[inputs/quest/quest3_furan_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_22_T2.py.txt)

[inputs/quest/quest3_furan_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44_S1.py.txt)

[inputs/quest/quest3_furan_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44_S2.py.txt)

[inputs/quest/quest3_furan_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_44.py.txt)

[inputs/quest/quest3_furan_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66_S1.py.txt)

[inputs/quest/quest3_furan_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66_S2.py.txt)

[inputs/quest/quest3_furan_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_66.py.txt)

[inputs/quest/quest3_furan_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_88_S1.py.txt)

[inputs/quest/quest3_furan_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_furan_m08_88.py.txt)

[inputs/quest/quest3_furan_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22.py.txt)

[inputs/quest/quest3_furan_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22_S2.py.txt)

[inputs/quest/quest3_furan_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_22_T2.py.txt)

[inputs/quest/quest3_furan_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_44.py.txt)

[inputs/quest/quest3_furan_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_44_S2.py.txt)

[inputs/quest/quest3_furan_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_66_S1.py.txt)

[inputs/quest/quest3_furan_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_66.py.txt)

[inputs/quest/quest3_furan_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88.py.txt)

[inputs/quest/quest3_furan_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88_S2.py.txt)

[inputs/quest/quest3_furan_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_furan_wb_88_T1.py.txt)
