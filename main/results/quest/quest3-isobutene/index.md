# isobutene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-isobutene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# isobutene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [Orbitals](#orbitals)

![isobutene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_isobutene.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: B<sub>1</sub> 6.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.799 | −0.661 | B<sub>1</sub> | π→R |
| | [**(4,4)**](#bh-44) | **6.458** | **−0.002** | B<sub>1</sub> | π→R |
| | [(6,6)](#bh-66-s1) | 6.440 | −0.020 | B<sub>1</sub> | π→R |
| | [(8,8)](#bh-88) | 7.282 | +0.822 | B<sub>1</sub> | π→R |
| M08-SO | [(2,2)](#m08-22-s1) | 5.856 | −0.604 | B<sub>1</sub> | π→R |
| | [**(4,4)**](#m08-44) | **6.465** | **+0.005** | B<sub>1</sub> | π→R |
| | [(6,6)](#m08-66) | 6.434 | −0.026 | B<sub>1</sub> | π→R |
| | [(8,8)](#m08-88) | 7.315 | +0.855 | B<sub>1</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **6.655** | **+0.195** | B<sub>1</sub> | π→R |
| | [(4,4)](#wb-44-s1) | 6.879 | +0.419 | B<sub>1</sub> | π→R |
| | [(6,6)](#wb-66) | 7.594 | +1.134 | B<sub>1</sub> | π→R |
| | [(8,8)](#wb-88) | 7.837 | +1.377 | B<sub>1</sub> | π→R |

### S2 {#s2}

TBE: A<sub>1</sub> 7.01 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **6.975** | **−0.035** | A<sub>1</sub> | π→R |
| | [(4,4)](#bh-44-s2) | 6.924 | −0.086 | A<sub>1</sub> | π→R |
| | [(6,6)](#bh-66-s2) | 6.912 | −0.098 | A<sub>1</sub> | π→R |
| | [(8,8)](#bh-88-s2) | 6.457 | −0.553 | A<sub>1</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22) | **6.943** | **−0.067** | A<sub>1</sub> | π→R |
| | [(4,4)](#m08-44-t1) | 7.540 | +0.530 | A<sub>1</sub> | π→R |
| | [(6,6)](#m08-66-s2) | 6.858 | −0.152 | A<sub>1</sub> | π→R |
| | [(8,8)](#m08-88-s2) | 6.323 | −0.687 | A<sub>1</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22-s2) | **7.031** | **+0.021** | A<sub>1</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 6.676 | −0.334 | A<sub>1</sub> | π→R |
| | [(6,6)](#wb-66-s2) | 7.275 | +0.265 | A<sub>1</sub> | π→R |
| | [(8,8)](#wb-88-s2) | 7.413 | +0.404 | A<sub>1</sub> | π→R |

### T1 {#t1}

TBE: A<sub>1</sub> 4.53 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.476 | −0.054 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.540 | +0.010 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.538** | **+0.008** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.690 | +0.160 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.575 | +0.045 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **4.537** | **+0.007** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 4.622 | +0.092 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.822 | +0.292 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 4.565 | +0.035 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.558** | **+0.028** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.714 | +0.184 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.858 | +0.328 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22_S1.py.txt)

(a, b)

![isobutene, BH\&HLYP (2,2), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_S1_17A.svg)**b** 17A · 0.0000\
−0.0855 · σ<sup>f</sup>

![isobutene, BH\&HLYP (2,2), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_S1_16A.svg)**a** 16A · 2.0000\
−0.3507 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22.py.txt)

(a, b)

![isobutene, BH\&HLYP (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_17A.svg)**b** 17A · 0.0000\
−0.0502 · π<sup>f</sup>

![isobutene, BH\&HLYP (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_16A.svg)**a** 16A · 2.0000\
−0.3586 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22_T1.py.txt)

(a, b)

![isobutene, BH\&HLYP (2,2), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_T1_17A.svg)**b** 17A · 0.0003\
−0.0888 · π

![isobutene, BH\&HLYP (2,2), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_22_T1_16A.svg)**a** 16A · 1.9997\
−0.3111 · π

### BH\&HLYP, (4,4)

**S1**, T1

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_44.py.txt)

(a, d)

![isobutene, BH\&HLYP (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_18A.svg)**d** 18A · 0.0000\
−0.0632 · σ<sup>f</sup>

![isobutene, BH\&HLYP (4,4), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_9A.svg)**a** 9A · 2.0000\
−0.6161 · σ

(b, c)

![isobutene, BH\&HLYP (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_17A.svg)**c** 17A · 0.0034\
−0.2588 · π

![isobutene, BH\&HLYP (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_16A.svg)**b** 16A · 1.9966\
−0.3890 · π

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d); weights: PPS1 0.500, each other 0.167. [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_44_S2.py.txt)

(a, d)

![isobutene, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_S2_18A.svg)**d** 18A · 0.0000\
−0.0542 · π<sup>f</sup>

![isobutene, BH\&HLYP (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_S2_15A.svg)**a** 15A · 2.0000\
−0.4502 · σ

(b, c)

![isobutene, BH\&HLYP (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_S2_17A.svg)**c** 17A · 0.0016\
−0.2720 · π

![isobutene, BH\&HLYP (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_44_S2_16A.svg)**b** 16A · 1.9984\
−0.3363 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS18 (c→f), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66_S1.py.txt)

(a, f)

![isobutene, BH\&HLYP (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_18A.svg)**f** 18A · 0.0000\
−0.0737 · σ<sup>f</sup>

![isobutene, BH\&HLYP (6,6), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_9A.svg)**a** 9A · 2.0000\
−0.6127 · σ

(b, e)

![isobutene, BH\&HLYP (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_19A.svg)**e** 19A · 0.0000\
−0.0553 · σ<sup>f</sup>

![isobutene, BH\&HLYP (6,6), S1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_10A.svg)**b** 10A · 2.0000\
−0.5947 · σ

(c, d)

![isobutene, BH\&HLYP (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_17A.svg)**d** 17A · 0.0030\
−0.3759 · π

![isobutene, BH\&HLYP (6,6), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S1_16A.svg)**c** 16A · 1.9970\
−0.3982 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66_S2.py.txt)

(a, f)

![isobutene, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_18A.svg)**f** 18A · 0.0000\
−0.0994 · σ<sup>f</sup>

![isobutene, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_15A.svg)**a** 15A · 2.0000\
−0.5104 · σ

(b, e)

![isobutene, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_17A.svg)**e** 17A · 0.0000\
−0.1532 · σ

![isobutene, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_14A.svg)**b** 14A · 2.0000\
−0.5219 · σ

(c, d)

![isobutene, BH\&HLYP (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_19A.svg)**d** 19A · 0.0000\
−0.0662 · π<sup>f</sup>

![isobutene, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_S2_16A.svg)**c** 16A · 2.0000\
−0.3769 · π

**T1**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66.py.txt)

(a, f)

![isobutene, BH\&HLYP (6,6), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_18A.svg)**f** 18A · 0.0000\
−0.0728 · σ<sup>f</sup>

![isobutene, BH\&HLYP (6,6), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_9A.svg)**a** 9A · 2.0000\
−0.5937 · σ

(b, e)

![isobutene, BH\&HLYP (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_19A.svg)**e** 19A · 0.0000\
−0.0510 · σ<sup>f</sup>

![isobutene, BH\&HLYP (6,6), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_10A.svg)**b** 10A · 2.0000\
−0.5798 · σ

(c, d)

![isobutene, BH\&HLYP (6,6), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_17A.svg)**d** 17A · 0.0006\
−0.1144 · π

![isobutene, BH\&HLYP (6,6), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_66_16A.svg)**c** 16A · 1.9994\
−0.3546 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_88.py.txt)

(a, h)

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_18A.svg)**h** 18A · 0.0000\
−0.0820 · σ<sup>f</sup>

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_7A.svg)**a** 7A · 2.0000\
−0.8489 · σ

(b, g)

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_19A.svg)**g** 19A · 0.0000\
−0.0797 · σ<sup>f</sup>

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_9A.svg)**b** 9A · 2.0000\
−0.5944 · σ

(c, f)

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_20A.svg)**f** 20A · 0.0000\
−0.0631 · σ<sup>f</sup>

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_10A.svg)**c** 10A · 2.0000\
−0.5822 · σ

(d, e)

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_17A.svg)**e** 17A · 0.0004\
−0.1094 · π

![isobutene, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_16A.svg)**d** 16A · 1.9996\
−0.3486 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_88_S2.py.txt)

(a, h)

![isobutene, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1241 · π

![isobutene, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_15A.svg)**a** 15A · 2.0000\
−0.4960 · σ

(b, g)

![isobutene, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_19A.svg)**g** 19A · 0.0000\
−0.1195 · σ<sup>f</sup>

![isobutene, BH\&HLYP (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_10A.svg)**b** 10A · 2.0000\
−0.6034 · σ

(c, f)

![isobutene, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_20A.svg)**f** 20A · 0.0000\
−0.1157 · σ<sup>f</sup>

![isobutene, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_13A.svg)**c** 13A · 2.0000\
−0.5063 · σ

(d, e)

![isobutene, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_17A.svg)**e** 17A · 0.0003\
−0.3164 · π

![isobutene, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/bh_88_S2_16A.svg)**d** 16A · 1.9997\
−0.3831 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22_S1.py.txt)

(a, b)

![isobutene, M08-SO (2,2), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_S1_17A.svg)**b** 17A · 0.0000\
−0.0941 · σ<sup>f</sup>

![isobutene, M08-SO (2,2), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_S1_16A.svg)**a** 16A · 2.0000\
−0.3599 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22.py.txt)

(a, b)

![isobutene, M08-SO (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_17A.svg)**b** 17A · 0.0000\
−0.0637 · π<sup>f</sup>

![isobutene, M08-SO (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_16A.svg)**a** 16A · 2.0000\
−0.3682 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22_T1.py.txt)

(a, b)

![isobutene, M08-SO (2,2), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_T1_17A.svg)**b** 17A · 0.0001\
−0.1057 · π

![isobutene, M08-SO (2,2), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_22_T1_16A.svg)**a** 16A · 1.9999\
−0.3226 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_44.py.txt)

(a, d)

![isobutene, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_18A.svg)**d** 18A · 0.0000\
−0.0709 · σ<sup>f</sup>

![isobutene, M08-SO (4,4), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_9A.svg)**a** 9A · 2.0000\
−0.6191 · σ

(b, c)

![isobutene, M08-SO (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_17A.svg)**c** 17A · 0.0008\
−0.2681 · π

![isobutene, M08-SO (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_16A.svg)**b** 16A · 1.9992\
−0.3964 · π

S2, **T1**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_44_T1.py.txt)

(a, d)

![isobutene, M08-SO (4,4), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_T1_18A.svg)**d** 18A · 0.0000\
−0.0643 · π<sup>f</sup>

![isobutene, M08-SO (4,4), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_T1_15A.svg)**a** 15A · 2.0000\
−0.4605 · σ

(b, c)

![isobutene, M08-SO (4,4), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_T1_17A.svg)**c** 17A · 0.0004\
−0.1442 · π

![isobutene, M08-SO (4,4), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_44_T1_16A.svg)**b** 16A · 1.9996\
−0.3790 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS18 (c→f), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66.py.txt)

(a, f)

![isobutene, M08-SO (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_18A.svg)**f** 18A · 0.0000\
−0.0799 · σ<sup>f</sup>

![isobutene, M08-SO (6,6), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_9A.svg)**a** 9A · 2.0000\
−0.6141 · σ

(b, e)

![isobutene, M08-SO (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_19A.svg)**e** 19A · 0.0000\
−0.0688 · σ<sup>f</sup>

![isobutene, M08-SO (6,6), S1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_10A.svg)**b** 10A · 2.0000\
−0.5952 · σ

(c, d)

![isobutene, M08-SO (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_17A.svg)**d** 17A · 0.0007\
−0.3781 · π

![isobutene, M08-SO (6,6), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_16A.svg)**c** 16A · 1.9993\
−0.4038 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66_S2.py.txt)

(a, f)

![isobutene, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_18A.svg)**f** 18A · 0.0000\
−0.1137 · σ<sup>f</sup>

![isobutene, M08-SO (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_15A.svg)**a** 15A · 2.0000\
−0.5067 · σ

(b, e)

![isobutene, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_17A.svg)**e** 17A · 0.0000\
−0.1495 · σ

![isobutene, M08-SO (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_13A.svg)**b** 13A · 2.0000\
−0.5209 · σ

(c, d)

![isobutene, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_19A.svg)**d** 19A · 0.0000\
−0.0737 · π<sup>f</sup>

![isobutene, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_S2_16A.svg)**c** 16A · 2.0000\
−0.3842 · π

T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS18 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66_T1.py.txt)

(a, f)

![isobutene, M08-SO (6,6), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_18A.svg)**f** 18A · 0.0000\
−0.0788 · σ<sup>f</sup>

![isobutene, M08-SO (6,6), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_9A.svg)**a** 9A · 2.0000\
−0.6011 · σ

(b, e)

![isobutene, M08-SO (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_19A.svg)**e** 19A · 0.0000\
−0.0599 · σ<sup>f</sup>

![isobutene, M08-SO (6,6), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_10A.svg)**b** 10A · 2.0000\
−0.5847 · σ

(c, d)

![isobutene, M08-SO (6,6), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_17A.svg)**d** 17A · 0.0001\
−0.1242 · π

![isobutene, M08-SO (6,6), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_66_T1_16A.svg)**c** 16A · 1.9999\
−0.3697 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_88.py.txt)

(a, h)

![isobutene, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_18A.svg)**h** 18A · 0.0000\
−0.0893 · σ<sup>f</sup>

![isobutene, M08-SO (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_7A.svg)**a** 7A · 2.0000\
−0.7278 · σ

(b, g)

![isobutene, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_19A.svg)**g** 19A · 0.0000\
−0.0871 · σ<sup>f</sup>

![isobutene, M08-SO (8,8), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_8A.svg)**b** 8A · 2.0000\
−0.6954 · σ

(c, f)

![isobutene, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_20A.svg)**f** 20A · 0.0000\
−0.0796 · σ<sup>f</sup>

![isobutene, M08-SO (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_10A.svg)**c** 10A · 2.0000\
−0.5849 · σ

(d, e)

![isobutene, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_17A.svg)**e** 17A · 0.0001\
−0.1215 · π

![isobutene, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_16A.svg)**d** 16A · 1.9999\
−0.3604 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_88_S2.py.txt)

(a, h)

![isobutene, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1542 · π

![isobutene, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_15A.svg)**a** 15A · 2.0000\
−0.4902 · σ

(b, g)

![isobutene, M08-SO (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_19A.svg)**g** 19A · 0.0000\
−0.1321<sup>f</sup>

![isobutene, M08-SO (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5986 · σ

(c, f)

![isobutene, M08-SO (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_20A.svg)**f** 20A · 0.0000\
−0.1256 · σ<sup>f</sup>

![isobutene, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_13A.svg)**c** 13A · 2.0000\
−0.5012 · σ

(d, e)

![isobutene, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_17A.svg)**e** 17A · 0.0000\
−0.2799

![isobutene, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/m08_88_S2_16A.svg)**d** 16A · 2.0000\
−0.3865 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22.py.txt)

(a, b)

![isobutene, ωB97X (2,2), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_17A.svg)**b** 17A · 0.0000\
−0.0765 · σ<sup>f</sup>

![isobutene, ωB97X (2,2), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_16A.svg)**a** 16A · 2.0000\
−0.4301 · π

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22_S2.py.txt)

(a, b)

![isobutene, ωB97X (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_S2_17A.svg)**b** 17A · 0.0000\
−0.0685 · π<sup>f</sup>

![isobutene, ωB97X (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_S2_16A.svg)**a** 16A · 2.0000\
−0.4280 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22_T1.py.txt)

(a, b)

![isobutene, ωB97X (2,2), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_T1_17A.svg)**b** 17A · 0.0003\
−0.1340 · π

![isobutene, ωB97X (2,2), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_22_T1_16A.svg)**a** 16A · 1.9997\
−0.3578 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44_S1.py.txt)

(a, d)

![isobutene, ωB97X (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S1_18A.svg)**d** 18A · 0.0000\
−0.0770 · σ<sup>f</sup>

![isobutene, ωB97X (4,4), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S1_9A.svg)**a** 9A · 2.0000\
−0.6592 · σ

(b, c)

![isobutene, ωB97X (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S1_17A.svg)**c** 17A · 0.0011\
−0.3076 · π

![isobutene, ωB97X (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S1_16A.svg)**b** 16A · 1.9989\
−0.4378 · π

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44_S2.py.txt)

(a, d)

![isobutene, ωB97X (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S2_18A.svg)**d** 18A · 0.0000\
−0.0706 · π<sup>f</sup>

![isobutene, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S2_15A.svg)**a** 15A · 2.0000\
−0.5232 · σ

(b, c)

![isobutene, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S2_17A.svg)**c** 17A · 0.0007\
−0.3028 · π

![isobutene, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_S2_16A.svg)**b** 16A · 1.9993\
−0.4329 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configurations T_PPS4 (b→d), T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44.py.txt)

(a, d)

![isobutene, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_18A.svg)**d** 18A · 0.0000\
−0.0720 · π<sup>f</sup>

![isobutene, ωB97X (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_15A.svg)**a** 15A · 2.0000\
−0.4996 · σ

(b, c)

![isobutene, ωB97X (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_17A.svg)**c** 17A · 0.0006\
−0.1460 · π

![isobutene, ωB97X (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_44_16A.svg)**b** 16A · 1.9994\
−0.4084 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_66.py.txt)

(a, f)

![isobutene, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_18A.svg)**f** 18A · 0.0000\
−0.0884 · σ<sup>f</sup>

![isobutene, ωB97X (6,6), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_9A.svg)**a** 9A · 2.0000\
−0.6323 · σ

(b, e)

![isobutene, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_19A.svg)**e** 19A · 0.0000\
−0.0671 · σ<sup>f</sup>

![isobutene, ωB97X (6,6), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_10A.svg)**b** 10A · 2.0000\
−0.6164 · σ

(c, d)

![isobutene, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_17A.svg)**d** 17A · 0.0003\
−0.1567 · π

![isobutene, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_16A.svg)**c** 16A · 1.9997\
−0.4020 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_66_S2.py.txt)

(a, f)

![isobutene, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_18A.svg)**f** 18A · 0.0000\
−0.1180 · σ<sup>f</sup>

![isobutene, ωB97X (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_14A.svg)**a** 14A · 2.0000\
−0.5479 · σ

(b, e)

![isobutene, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_17A.svg)**e** 17A · 0.0000\
−0.1854 · σ

![isobutene, ωB97X (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_13A.svg)**b** 13A · 2.0000\
−0.5583 · σ

(c, d)

![isobutene, ωB97X (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_19A.svg)**d** 19A · 0.0000\
−0.0871 · π<sup>f</sup>

![isobutene, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_66_S2_16A.svg)**c** 16A · 2.0000\
−0.4265 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_88.py.txt)

(a, h)

![isobutene, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_18A.svg)**h** 18A · 0.0000\
−0.1006 · σ<sup>f</sup>

![isobutene, ωB97X (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_7A.svg)**a** 7A · 2.0000\
−0.8714 · σ

(b, g)

![isobutene, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_19A.svg)**g** 19A · 0.0000\
−0.0965 · σ<sup>f</sup>

![isobutene, ωB97X (8,8), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_9A.svg)**b** 9A · 2.0000\
−0.6336 · σ

(c, f)

![isobutene, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_20A.svg)**f** 20A · 0.0000\
−0.0850 · σ<sup>f</sup>

![isobutene, ωB97X (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_10A.svg)**c** 10A · 2.0000\
−0.6165 · σ

(d, e)

![isobutene, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_17A.svg)**e** 17A · 0.0002\
−0.1481 · π

![isobutene, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_16A.svg)**d** 16A · 1.9998\
−0.3938 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_88_S2.py.txt)

(a, h)

![isobutene, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_19A.svg)**h** 19A · 0.0000\
−0.1689 · π

![isobutene, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_15A.svg)**a** 15A · 2.0000\
−0.5088 · σ

(b, g)

![isobutene, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_20A.svg)**g** 20A · 0.0000\
−0.1395 · σ<sup>f</sup>

![isobutene, ωB97X (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_9A.svg)**b** 9A · 2.0000\
−0.6156 · σ

(c, f)

![isobutene, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_18A.svg)**f** 18A · 0.0000\
−0.1752 · σ

![isobutene, ωB97X (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_10A.svg)**c** 10A · 2.0000\
−0.6146 · σ

(d, e)

![isobutene, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_17A.svg)**e** 17A · 0.0000\
−0.2680 · π

![isobutene, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_isobutene/wb_88_S2_16A.svg)**d** 16A · 2.0000\
−0.4114 · π

[← imidazole](https://reksstudio.github.io/main/results/quest/quest3-imidazole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-isobutene) · [methylenecyclopropene →](https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/index.md)

## Linked files

[inputs/quest/quest3_isobutene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22_S1.py.txt)

[inputs/quest/quest3_isobutene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22.py.txt)

[inputs/quest/quest3_isobutene_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_22_T1.py.txt)

[inputs/quest/quest3_isobutene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_44.py.txt)

[inputs/quest/quest3_isobutene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_44_S2.py.txt)

[inputs/quest/quest3_isobutene_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66_S1.py.txt)

[inputs/quest/quest3_isobutene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66_S2.py.txt)

[inputs/quest/quest3_isobutene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_66.py.txt)

[inputs/quest/quest3_isobutene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_88.py.txt)

[inputs/quest/quest3_isobutene_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_bh_88_S2.py.txt)

[inputs/quest/quest3_isobutene_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22_S1.py.txt)

[inputs/quest/quest3_isobutene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22.py.txt)

[inputs/quest/quest3_isobutene_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_22_T1.py.txt)

[inputs/quest/quest3_isobutene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_44.py.txt)

[inputs/quest/quest3_isobutene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_44_T1.py.txt)

[inputs/quest/quest3_isobutene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66.py.txt)

[inputs/quest/quest3_isobutene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66_S2.py.txt)

[inputs/quest/quest3_isobutene_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_66_T1.py.txt)

[inputs/quest/quest3_isobutene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_88.py.txt)

[inputs/quest/quest3_isobutene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_m08_88_S2.py.txt)

[inputs/quest/quest3_isobutene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22.py.txt)

[inputs/quest/quest3_isobutene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22_S2.py.txt)

[inputs/quest/quest3_isobutene_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_22_T1.py.txt)

[inputs/quest/quest3_isobutene_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44_S1.py.txt)

[inputs/quest/quest3_isobutene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44_S2.py.txt)

[inputs/quest/quest3_isobutene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_44.py.txt)

[inputs/quest/quest3_isobutene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_66.py.txt)

[inputs/quest/quest3_isobutene_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_66_S2.py.txt)

[inputs/quest/quest3_isobutene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_88.py.txt)

[inputs/quest/quest3_isobutene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_isobutene_wb_88_S2.py.txt)
