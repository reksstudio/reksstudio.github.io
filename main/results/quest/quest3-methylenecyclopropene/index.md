# methylenecyclopropene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# methylenecyclopropene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![methylenecyclopropene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_methylenecyclopropene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: B<sub>2</sub> 4.28 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.244 | −0.036 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.654 | +0.374 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.256** | **−0.024** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.708 | +0.428 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.268** | **−0.012** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.652 | +0.372 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.241 | −0.039 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 4.632 | +0.352 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.346** | **+0.066** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.768 | +0.488 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.372 | +0.091 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.811 | +0.531 | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>1</sub> 5.44 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.949 | −0.491 | B<sub>1</sub> | π→R |
| | [(4,4)](#bh-44) | 4.734 | −0.706 | B<sub>1</sub> | π→R |
| | [(6,6)](#bh-66) | 5.043 | −0.397 | B<sub>1</sub> | π→R |
| | [**(8,8)**](#bh-88) | **5.433** | **−0.007** | B<sub>1</sub> | π→R |
| M08-SO | [(2,2)](#m08-22-s2) | 5.096 | −0.345 | B<sub>1</sub> | π→R |
| | [(4,4)](#m08-44-s2) | 4.992 | −0.448 | B<sub>1</sub> | π→R |
| | [(6,6)](#m08-66) | 5.207 | −0.233 | B<sub>1</sub> | π→R |
| | [**(8,8)**](#m08-88) | **5.481** | **+0.041** | B<sub>1</sub> | π→R |
| ωB97X | [(2,2)](#wb-22-s2) | 5.379 | −0.061 | B<sub>1</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 5.261 | −0.179 | B<sub>1</sub> | π→R |
| | [(6,6)](#wb-66) | 5.536 | +0.096 | B<sub>1</sub> | π→R |
| | [**(8,8)**](#wb-88) | **5.482** | **+0.042** | B<sub>1</sub> | π→R |

### T1 {#t1}

TBE: B<sub>2</sub> 3.49 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.136 | −0.354 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.441** | **−0.049** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.176 | −0.314 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 3.395 | −0.095 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.451** | **−0.039** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.648 | +0.158 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.446 | −0.044 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.584 | +0.094 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.311 | −0.179 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.508 | +0.018 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.364 | −0.126 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.503** | **+0.013** | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 4.74 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.533** | **−0.207** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.261 | −0.479 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.252 | −0.488 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 4.520 | −0.220 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **4.797** | **+0.057** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.372 | −0.368 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.365 | −0.375 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 4.613 | −0.127 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t2) | **4.692** | **−0.048** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.457 | −0.283 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.456 | −0.284 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.633 | −0.107 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22_S1.py.txt)

(a, b)

![methylenecyclopropene, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_S1_15A.svg)**b** 15A · 0.0000\
−0.0955 · π

![methylenecyclopropene, BH\&HLYP (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_S1_14A.svg)**a** 14A · 2.0000\
−0.2747 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22_S2.py.txt)

(a, b)

![methylenecyclopropene, BH\&HLYP (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_S2_15A.svg)**b** 15A · 0.0000\
−0.0809 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_S2_14A.svg)**a** 14A · 2.0000\
−0.3086 · π

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22.py.txt)

(a, b)

![methylenecyclopropene, BH\&HLYP (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_15A.svg)**b** 15A · 0.0000\
−0.0683 · π

![methylenecyclopropene, BH\&HLYP (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_22_14A.svg)**a** 14A · 2.0000\
−0.2904 · π

### BH\&HLYP, (4,4)

S1, T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_44_S1.py.txt)

(a, d)

![methylenecyclopropene, BH\&HLYP (4,4), S1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_S1_15A.svg)**d** 15A · 0.0000\
−0.1198 · π

![methylenecyclopropene, BH\&HLYP (4,4), S1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_S1_12A.svg)**a** 12A · 2.0000\
−0.4541 · π

(b, c)

![methylenecyclopropene, BH\&HLYP (4,4), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_S1_16A.svg)**c** 16A · 0.0000\
−0.0752 · π

![methylenecyclopropene, BH\&HLYP (4,4), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_S1_14A.svg)**b** 14A · 2.0000\
−0.2820 · π

S2, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_44.py.txt)

(a, d)

![methylenecyclopropene, BH\&HLYP (4,4), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_15A.svg)**d** 15A · 0.0000\
−0.1664 · π

![methylenecyclopropene, BH\&HLYP (4,4), S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_12A.svg)**a** 12A · 2.0000\
−0.4930 · π

(b, c)

![methylenecyclopropene, BH\&HLYP (4,4), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_16A.svg)**c** 16A · 0.0000\
−0.0837 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (4,4), S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_44_14A.svg)**b** 14A · 2.0000\
−0.2991 · π

### BH\&HLYP, (6,6)

**S1**, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_66.py.txt)

(a, f)

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_17A.svg)**f** 17A · 0.0000\
−0.0870 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_10A.svg)**a** 10A · 2.0000\
−0.5546 · σ

(b, e)

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_16A.svg)**e** 16A · 0.0000\
−0.1143 · π

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_12A.svg)**b** 12A · 2.0000\
−0.4699 · π

(c, d)

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_15A.svg)**d** 15A · 0.0001\
−0.1171 · π

![methylenecyclopropene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_66_14A.svg)**c** 14A · 1.9999\
−0.3146 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS88 (d→h), T_PPS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88_S1.py.txt)

(a, h)

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_18A.svg)**h** 18A · 0.0000\
−0.0851 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_11A.svg)**a** 11A · 2.0000\
−0.4964 · σ

(b, g)

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_17A.svg)**g** 17A · 0.0000\
−0.0858 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_10A.svg)**b** 10A · 2.0000\
−0.5703 · σ

(c, f)

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_16A.svg)**f** 16A · 0.0000\
−0.1390 · π

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_12A.svg)**c** 12A · 2.0000\
−0.4951 · π

(d, e)

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_15A.svg)**e** 15A · 0.0002\
−0.1764 · π

![methylenecyclopropene, BH\&HLYP (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_S1_14A.svg)**d** 14A · 1.9998\
−0.3280 · π

**S2**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS88 (d→h), T_PPS24 (d→g); weights: PPS1 0.100, each other 0.075. [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88.py.txt)

(a, h)

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_18A.svg)**h** 18A · 0.0000\
−0.0850 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_11A.svg)**a** 11A · 2.0000\
−0.4947 · σ

(b, g)

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_17A.svg)**g** 17A · 0.0000\
−0.0860 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_10A.svg)**b** 10A · 2.0000\
−0.5677 · σ

(c, f)

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_16A.svg)**f** 16A · 0.0000\
−0.1388 · π

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_12A.svg)**c** 12A · 2.0000\
−0.4936 · π

(d, e)

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_15A.svg)**e** 15A · 0.0002\
−0.1770 · π

![methylenecyclopropene, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_14A.svg)**d** 14A · 1.9998\
−0.3246 · π

T1, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS88 (d→h), T_PPS24 (d→g); weights: PPS1 0.200, each other 0.067. [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88_T1.py.txt)

(a, h)

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_18A.svg)**h** 18A · 0.0000\
−0.0849 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_11A.svg)**a** 11A · 2.0000\
−0.4879 · σ

(b, g)

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_17A.svg)**g** 17A · 0.0000\
−0.0869 · σ<sup>f</sup>

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_10A.svg)**b** 10A · 2.0000\
−0.5568 · σ

(c, f)

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_16A.svg)**f** 16A · 0.0000\
−0.1381 · π

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_12A.svg)**c** 12A · 2.0000\
−0.4872 · π

(d, e)

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_15A.svg)**e** 15A · 0.0002\
−0.1794 · π

![methylenecyclopropene, BH\&HLYP (8,8), T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/bh_88_T1_14A.svg)**d** 14A · 1.9998\
−0.3115 · π

### M08-SO, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22.py.txt)

(a, b)

![methylenecyclopropene, M08-SO (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_15A.svg)**b** 15A · 0.0000\
−0.1080 · π

![methylenecyclopropene, M08-SO (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_14A.svg)**a** 14A · 2.0000\
−0.2880 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22_S2.py.txt)

(a, b)

![methylenecyclopropene, M08-SO (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_S2_15A.svg)**b** 15A · 0.0000\
−0.0888 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_S2_14A.svg)**a** 14A · 2.0000\
−0.3199 · π

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22_T2.py.txt)

(a, b)

![methylenecyclopropene, M08-SO (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_T2_15A.svg)**b** 15A · 0.0000\
−0.0757 · π

![methylenecyclopropene, M08-SO (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_22_T2_14A.svg)**a** 14A · 2.0000\
−0.2926 · π

### M08-SO, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_44.py.txt)

(a, d)

![methylenecyclopropene, M08-SO (4,4), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_15A.svg)**d** 15A · 0.0000\
−0.1314 · π

![methylenecyclopropene, M08-SO (4,4), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_11A.svg)**a** 11A · 2.0000\
−0.4669 · π

(b, c)

![methylenecyclopropene, M08-SO (4,4), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_16A.svg)**c** 16A · 0.0000\
−0.0870 · π

![methylenecyclopropene, M08-SO (4,4), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_14A.svg)**b** 14A · 2.0000\
−0.2947 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_44_S2.py.txt)

(a, d)

![methylenecyclopropene, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_S2_15A.svg)**d** 15A · 0.0000\
−0.1798 · π

![methylenecyclopropene, M08-SO (4,4), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_S2_11A.svg)**a** 11A · 2.0000\
−0.5067 · π

(b, c)

![methylenecyclopropene, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_S2_16A.svg)**c** 16A · 0.0000\
−0.0928 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_44_S2_14A.svg)**b** 14A · 2.0000\
−0.3103 · π

### M08-SO, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_66.py.txt)

(a, f)

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_17A.svg)**f** 17A · 0.0000\
−0.0962 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_10A.svg)**a** 10A · 2.0000\
−0.5576 · σ

(b, e)

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_16A.svg)**e** 16A · 0.0000\
−0.1251 · π

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_11A.svg)**b** 11A · 2.0000\
−0.4834 · π

(c, d)

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_15A.svg)**d** 15A · 0.0001\
−0.1303 · π

![methylenecyclopropene, M08-SO (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_66_14A.svg)**c** 14A · 1.9999\
−0.3271 · π

### M08-SO, (8,8)

S1, T1, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS88 (d→h), T_PPS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_88_S1.py.txt)

(a, h)

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_17A.svg)**h** 17A · 0.0000\
−0.0979 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_12A.svg)**a** 12A · 2.0000\
−0.4973 · σ

(b, g)

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_18A.svg)**g** 18A · 0.0000\
−0.0920 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_10A.svg)**b** 10A · 2.0000\
−0.5737 · σ

(c, f)

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_16A.svg)**f** 16A · 0.0000\
−0.1473 · π

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_11A.svg)**c** 11A · 2.0000\
−0.5090 · π

(d, e)

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_15A.svg)**e** 15A · 0.0001\
−0.1900 · π

![methylenecyclopropene, M08-SO (8,8), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_S1_14A.svg)**d** 14A · 1.9999\
−0.3402 · π

**S2**

SA: PPS1, OSS88 (d→h), OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_88.py.txt)

(a, h)

![methylenecyclopropene, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_18A.svg)**h** 18A · 0.0000\
−0.0868 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_12A.svg)**a** 12A · 2.0000\
−0.5329 · σ

(b, g)

![methylenecyclopropene, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_17A.svg)**g** 17A · 0.0000\
−0.1103 · σ<sup>f</sup>

![methylenecyclopropene, M08-SO (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_10A.svg)**b** 10A · 2.0000\
−0.5898 · σ

(c, f)

![methylenecyclopropene, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_14A.svg)**f** 14A · 0.0000\
−0.4308 · π

![methylenecyclopropene, M08-SO (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_11A.svg)**c** 11A · 2.0000\
−0.5378 · π

(d, e)

![methylenecyclopropene, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_15A.svg)**e** 15A · 0.0001\
−0.3869 · π

![methylenecyclopropene, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/m08_88_16A.svg)**d** 16A · 1.9999\
−0.3653 · π

### ωB97X, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22.py.txt)

(a, b)

![methylenecyclopropene, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_15A.svg)**b** 15A · 0.0000\
−0.1431 · π

![methylenecyclopropene, ωB97X (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_14A.svg)**a** 14A · 2.0000\
−0.3237 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22_S2.py.txt)

(a, b)

![methylenecyclopropene, ωB97X (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_S2_15A.svg)**b** 15A · 0.0000\
−0.1006 · σ<sup>f</sup>

![methylenecyclopropene, ωB97X (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_S2_14A.svg)**a** 14A · 2.0000\
−0.3597 · π

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22_T2.py.txt)

(a, b)

![methylenecyclopropene, ωB97X (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_T2_15A.svg)**b** 15A · 0.0000\
−0.1054 · π

![methylenecyclopropene, ωB97X (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_22_T2_14A.svg)**a** 14A · 2.0000\
−0.3354 · π

### ωB97X, (4,4)

S1, T1, T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_44.py.txt)

(a, d)

![methylenecyclopropene, ωB97X (4,4), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_15A.svg)**d** 15A · 0.0000\
−0.1667 · π

![methylenecyclopropene, ωB97X (4,4), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_11A.svg)**a** 11A · 2.0000\
−0.5023 · π

(b, c)

![methylenecyclopropene, ωB97X (4,4), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_16A.svg)**c** 16A · 0.0000\
−0.1087 · π

![methylenecyclopropene, ωB97X (4,4), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_14A.svg)**b** 14A · 2.0000\
−0.3295 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_44_S2.py.txt)

(a, d)

![methylenecyclopropene, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_S2_15A.svg)**d** 15A · 0.0000\
−0.2194 · π

![methylenecyclopropene, ωB97X (4,4), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_S2_11A.svg)**a** 11A · 2.0000\
−0.5469 · π

(b, c)

![methylenecyclopropene, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_S2_16A.svg)**c** 16A · 0.0000\
−0.1058 · σ<sup>f</sup>

![methylenecyclopropene, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_44_S2_14A.svg)**b** 14A · 2.0000\
−0.3490 · π

### ωB97X, (6,6)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_66.py.txt)

(a, f)

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_17A.svg)**f** 17A · 0.0000\
−0.1098 · σ<sup>f</sup>

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_10A.svg)**a** 10A · 2.0000\
−0.5926 · σ

(b, e)

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_15A.svg)**e** 15A · 0.0000\
−0.1597 · π

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_11A.svg)**b** 11A · 2.0000\
−0.5206 · π

(c, d)

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_16A.svg)**d** 16A · 0.0001\
−0.1583 · π

![methylenecyclopropene, ωB97X (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_66_14A.svg)**c** 14A · 1.9999\
−0.3642 · π

### ωB97X, (8,8)

S1, **S2**, **T1**, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_88.py.txt)

(a, h)

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_18A.svg)**h** 18A · 0.0000\
−0.1124 · σ<sup>f</sup>

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_12A.svg)**a** 12A · 2.0000\
−0.5210 · σ

(b, g)

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_17A.svg)**g** 17A · 0.0000\
−0.1244 · σ<sup>f</sup>

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_10A.svg)**b** 10A · 2.0000\
−0.6003 · σ

(c, f)

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_16A.svg)**f** 16A · 0.0000\
−0.1849 · π

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_11A.svg)**c** 11A · 2.0000\
−0.5388 · π

(d, e)

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_15A.svg)**e** 15A · 0.0001\
−0.2200 · π

![methylenecyclopropene, ωB97X (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_methylenecyclopropene/wb_88_14A.svg)**d** 14A · 1.9999\
−0.3693 · π

[← isobutene](https://reksstudio.github.io/main/results/quest/quest3-isobutene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-methylenecyclopropene) · [propynal →](https://reksstudio.github.io/main/results/quest/quest3-propynal/index.md)

## Linked files

[inputs/quest/quest3_methylenecyclopropene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22_S1.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22_S2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_22.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_44_S1.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_44.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_66.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88_S1.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88.py.txt)

[inputs/quest/quest3_methylenecyclopropene_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_bh_88_T1.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22_S2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_22_T2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_44.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_44_S2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_66.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_88_S1.py.txt)

[inputs/quest/quest3_methylenecyclopropene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_m08_88.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22_S2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_22_T2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_44.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_44_S2.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_66.py.txt)

[inputs/quest/quest3_methylenecyclopropene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_methylenecyclopropene_wb_88.py.txt)
