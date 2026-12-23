# cyclopropenone — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyclopropenone

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyclopropenone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopropenone.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 4.26 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.088 | −0.172 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.711 | +0.451 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **4.262** | **+0.002** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.574 | +0.314 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.152 | −0.108 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 4.753 | +0.493 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.340** | **+0.080** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.697 | +0.437 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 4.066 | −0.194 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.647 | +0.387 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.270** | **+0.010** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.686 | +0.426 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 5.55 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.454 | −0.096 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **5.575** | **+0.025** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 6.402 | +0.852 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.492 | −0.058 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.582 | +0.032 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **5.542** | **−0.008** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 6.473 | +0.923 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.621 | +0.071 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **5.555** | **+0.005** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.494 | −0.056 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 6.507 | +0.957 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.578 | +0.028 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1</sub> 3.93 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.732 | −0.198 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 4.331 | +0.401 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **3.942** | **+0.012** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.173 | +0.243 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.755 | −0.175 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 4.325 | +0.395 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **3.959** | **+0.029** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.247 | +0.317 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.698 | −0.232 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.256 | +0.326 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **3.936** | **+0.006** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.301 | +0.371 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>2</sub> 4.88 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.759** | **−0.121** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.074 | +0.194 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.510 | −0.370 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 4.454 | −0.426 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.012 | +0.132 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **4.872** | **−0.008** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.794 | −0.086 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.809 | −0.071 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t2) | **4.876** | **−0.004** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.766 | −0.114 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.676 | −0.204 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 4.696 | −0.184 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22_S1.py.txt)

(a, b)

![cyclopropenone, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_S1_15A.svg)**b** 15A · 0.0000\
−0.1498 · π

![cyclopropenone, BH\&HLYP (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_S1_14A.svg)**a** 14A · 2.0000\
−0.3412 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22_S2.py.txt)

(a, b)

![cyclopropenone, BH\&HLYP (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_S2_15A.svg)**b** 15A · 0.0000\
−0.1066 · π

![cyclopropenone, BH\&HLYP (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_S2_14A.svg)**a** 14A · 2.0000\
−0.3390 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22.py.txt)

(a, b)

![cyclopropenone, BH\&HLYP (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_15A.svg)**b** 15A · 0.0001\
−0.1391 · π

![cyclopropenone, BH\&HLYP (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_22_13A.svg)**a** 13A · 1.9999\
−0.3773 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_44_S1.py.txt)

(a, d)

![cyclopropenone, BH\&HLYP (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_S1_16A.svg)**d** 16A · 0.0000\
−0.0891 · π

![cyclopropenone, BH\&HLYP (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_S1_13A.svg)**a** 13A · 2.0000\
−0.3903 · π

(b, c)

![cyclopropenone, BH\&HLYP (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_S1_15A.svg)**c** 15A · 0.0000\
−0.1700 · π

![cyclopropenone, BH\&HLYP (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_S1_14A.svg)**b** 14A · 2.0000\
−0.3445 · σ

**S2**, T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_44.py.txt)

(a, d)

![cyclopropenone, BH\&HLYP (4,4), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_16A.svg)**d** 16A · 0.0000\
−0.1250 · π

![cyclopropenone, BH\&HLYP (4,4), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_13A.svg)**a** 13A · 2.0000\
−0.4104 · π

(b, c)

![cyclopropenone, BH\&HLYP (4,4), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_15A.svg)**c** 15A · 0.0000\
−0.2121 · π

![cyclopropenone, BH\&HLYP (4,4), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_44_14A.svg)**b** 14A · 2.0000\
−0.3408 · σ

### BH\&HLYP, (6,6)

**S1**, S2, **T1**, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS16 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_66.py.txt)

(a, f)

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_17A.svg)**f** 17A · 0.0000\
−0.0939 · σ<sup>f</sup>

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_14A.svg)**a** 14A · 2.0000\
−0.3677 · σ

(b, e)

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_16A.svg)**e** 16A · 0.0000\
−0.1119 · π

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_11A.svg)**b** 11A · 2.0000\
−0.5449 · π

(c, d)

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_15A.svg)**d** 15A · 0.0000\
−0.1484 · π

![cyclopropenone, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_66_13A.svg)**c** 13A · 2.0000\
−0.4102 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88.py.txt)

(a, h)

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_18A.svg)**h** 18A · 0.0000\
−0.1008 · σ<sup>f</sup>

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_12A.svg)**a** 12A · 2.0000\
−0.4994 · σ

(b, g)

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_17A.svg)**g** 17A · 0.0000\
−0.1557 · σ

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_14A.svg)**b** 14A · 2.0000\
−0.3773 · σ

(c, f)

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_15A.svg)**f** 15A · 0.0000\
−0.3593 · π

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_10A.svg)**c** 10A · 2.0000\
−0.5547 · π

(d, e)

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_16A.svg)**e** 16A · 0.0000\
−0.2397 · π

![cyclopropenone, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_13A.svg)**d** 13A · 2.0000\
−0.4169 · π

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88_S2.py.txt)

(a, h)

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_17A.svg)**h** 17A · 0.0000\
−0.1051 · σ<sup>f</sup>

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_11A.svg)**a** 11A · 2.0000\
−0.5373 · σ

(b, g)

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_18A.svg)**g** 18A · 0.0000\
−0.0959 · σ<sup>f</sup>

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_12A.svg)**b** 12A · 2.0000\
−0.5064 · σ

(c, f)

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_15A.svg)**f** 15A · 0.0015\
−0.3765 · π

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_13A.svg)**c** 13A · 1.9985\
−0.4313 · π

(d, e)

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_16A.svg)**e** 16A · 0.0000\
−0.1977 · π

![cyclopropenone, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_S2_14A.svg)**d** 14A · 2.0000\
−0.3836 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88_T2.py.txt)

(a, h)

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_18A.svg)**h** 18A · 0.0000\
−0.1023 · σ<sup>f</sup>

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_12A.svg)**a** 12A · 2.0000\
−0.5009 · σ

(b, g)

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_17A.svg)**g** 17A · 0.0000\
−0.1567 · σ

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_14A.svg)**b** 14A · 2.0000\
−0.3686 · σ

(c, f)

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_15A.svg)**f** 15A · 0.0000\
−0.3573 · π

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_11A.svg)**c** 11A · 2.0000\
−0.5469 · π

(d, e)

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_16A.svg)**e** 16A · 0.0000\
−0.2105 · π

![cyclopropenone, BH\&HLYP (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/bh_88_T2_13A.svg)**d** 13A · 2.0000\
−0.4161 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22.py.txt)

(a, b)

![cyclopropenone, M08-SO (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_15A.svg)**b** 15A · 0.0000\
−0.1571 · π

![cyclopropenone, M08-SO (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_14A.svg)**a** 14A · 2.0000\
−0.3444 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22_S2.py.txt)

(a, b)

![cyclopropenone, M08-SO (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_S2_15A.svg)**b** 15A · 0.0000\
−0.1144 · π

![cyclopropenone, M08-SO (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_S2_14A.svg)**a** 14A · 2.0000\
−0.3423 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22_T2.py.txt)

(a, b)

![cyclopropenone, M08-SO (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_T2_15A.svg)**b** 15A · 0.0000\
−0.1550 · π

![cyclopropenone, M08-SO (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_22_T2_13A.svg)**a** 13A · 2.0000\
−0.3916 · π

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44_S1.py.txt)

(a, d)

![cyclopropenone, M08-SO (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_S1_16A.svg)**d** 16A · 0.0000\
−0.1001 · π

![cyclopropenone, M08-SO (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_S1_13A.svg)**a** 13A · 2.0000\
−0.4012 · π

(b, c)

![cyclopropenone, M08-SO (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_S1_15A.svg)**c** 15A · 0.0000\
−0.1751 · π

![cyclopropenone, M08-SO (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_S1_14A.svg)**b** 14A · 2.0000\
−0.3485 · σ

**S2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44.py.txt)

(a, d)

![cyclopropenone, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_16A.svg)**d** 16A · 0.0000\
−0.1287 · π

![cyclopropenone, M08-SO (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_13A.svg)**a** 13A · 2.0000\
−0.4180 · π

(b, c)

![cyclopropenone, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_15A.svg)**c** 15A · 0.0000\
−0.2157 · π

![cyclopropenone, M08-SO (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_14A.svg)**b** 14A · 2.0000\
−0.3516 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44_T2.py.txt)

(a, d)

![cyclopropenone, M08-SO (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_T2_16A.svg)**d** 16A · 0.0000\
−0.0968 · π

![cyclopropenone, M08-SO (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_T2_11A.svg)**a** 11A · 2.0000\
−0.5311 · π

(b, c)

![cyclopropenone, M08-SO (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_T2_15A.svg)**c** 15A · 0.0000\
−0.1418 · π

![cyclopropenone, M08-SO (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_44_T2_13A.svg)**b** 13A · 2.0000\
−0.3959 · π

### M08-SO, (6,6)

**S1**, S2, **T1**, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS16 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_66.py.txt)

(a, f)

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_17A.svg)**f** 17A · 0.0000\
−0.1038 · σ<sup>f</sup>

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_14A.svg)**a** 14A · 2.0000\
−0.3717 · σ

(b, e)

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_16A.svg)**e** 16A · 0.0000\
−0.1282 · π

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_11A.svg)**b** 11A · 2.0000\
−0.5595 · π

(c, d)

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_15A.svg)**d** 15A · 0.0000\
−0.1581 · π

![cyclopropenone, M08-SO (6,6), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_66_13A.svg)**c** 13A · 2.0000\
−0.4207 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88.py.txt)

(a, h)

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_18A.svg)**h** 18A · 0.0000\
−0.1165 · σ

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_12A.svg)**a** 12A · 2.0000\
−0.4999 · σ

(b, g)

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_17A.svg)**g** 17A · 0.0000\
−0.1672 · σ

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_14A.svg)**b** 14A · 2.0000\
−0.3808 · σ

(c, f)

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_15A.svg)**f** 15A · 0.0000\
−0.3660 · π

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_10A.svg)**c** 10A · 2.0000\
−0.5661 · π

(d, e)

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_16A.svg)**e** 16A · 0.0000\
−0.2458 · π

![cyclopropenone, M08-SO (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_13A.svg)**d** 13A · 2.0000\
−0.4271 · π

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88_S2.py.txt)

(a, h)

![cyclopropenone, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_17A.svg)**h** 17A · 0.0000\
−0.1188 · σ<sup>f</sup>

![cyclopropenone, M08-SO (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_11A.svg)**a** 11A · 2.0000\
−0.5458 · σ

(b, g)

![cyclopropenone, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_18A.svg)**g** 18A · 0.0000\
−0.1094 · σ<sup>f</sup>

![cyclopropenone, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_12A.svg)**b** 12A · 2.0000\
−0.5061 · σ

(c, f)

![cyclopropenone, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_15A.svg)**f** 15A · 0.0003\
−0.3777 · π

![cyclopropenone, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_13A.svg)**c** 13A · 1.9997\
−0.4449 · π

(d, e)

![cyclopropenone, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_16A.svg)**e** 16A · 0.0000\
−0.2056 · π

![cyclopropenone, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_S2_14A.svg)**d** 14A · 2.0000\
−0.3857 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88_T2.py.txt)

(a, h)

![cyclopropenone, M08-SO (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_18A.svg)**h** 18A · 0.0000\
−0.1201 · σ

![cyclopropenone, M08-SO (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_12A.svg)**a** 12A · 2.0000\
−0.5007 · σ

(b, g)

![cyclopropenone, M08-SO (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_17A.svg)**g** 17A · 0.0000\
−0.1668 · σ

![cyclopropenone, M08-SO (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_14A.svg)**b** 14A · 2.0000\
−0.3751 · σ

(c, f)

![cyclopropenone, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_15A.svg)**f** 15A · 0.0000\
−0.3639 · π

![cyclopropenone, M08-SO (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_11A.svg)**c** 11A · 2.0000\
−0.5597 · π

(d, e)

![cyclopropenone, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_16A.svg)**e** 16A · 0.0000\
−0.2262 · π

![cyclopropenone, M08-SO (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/m08_88_T2_13A.svg)**d** 13A · 2.0000\
−0.4282 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22_S1.py.txt)

(a, b)

![cyclopropenone, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_S1_15A.svg)**b** 15A · 0.0000\
−0.1942 · π

![cyclopropenone, ωB97X (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_S1_14A.svg)**a** 14A · 2.0000\
−0.3771 · σ

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22.py.txt)

(a, b)

![cyclopropenone, ωB97X (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_15A.svg)**b** 15A · 0.0000\
−0.1451 · π

![cyclopropenone, ωB97X (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_14A.svg)**a** 14A · 2.0000\
−0.3696 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22_T2.py.txt)

(a, b)

![cyclopropenone, ωB97X (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_T2_15A.svg)**b** 15A · 0.0000\
−0.1906 · π

![cyclopropenone, ωB97X (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_22_T2_13A.svg)**a** 13A · 2.0000\
−0.4242 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44.py.txt)

(a, d)

![cyclopropenone, ωB97X (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_16A.svg)**d** 16A · 0.0000\
−0.1283 · π

![cyclopropenone, ωB97X (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_13A.svg)**a** 13A · 2.0000\
−0.4317 · π

(b, c)

![cyclopropenone, ωB97X (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_15A.svg)**c** 15A · 0.0000\
−0.2105 · π

![cyclopropenone, ωB97X (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_14A.svg)**b** 14A · 2.0000\
−0.3788 · σ

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44_S2.py.txt)

(a, d)

![cyclopropenone, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_S2_16A.svg)**d** 16A · 0.0000\
−0.1594 · π

![cyclopropenone, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_S2_13A.svg)**a** 13A · 2.0000\
−0.4521 · π

(b, c)

![cyclopropenone, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_S2_15A.svg)**c** 15A · 0.0000\
−0.2507 · π

![cyclopropenone, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_S2_14A.svg)**b** 14A · 2.0000\
−0.3798 · σ

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44_T2.py.txt)

(a, d)

![cyclopropenone, ωB97X (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_T2_16A.svg)**d** 16A · 0.0000\
−0.1280 · π

![cyclopropenone, ωB97X (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_T2_11A.svg)**a** 11A · 2.0000\
−0.5603 · π

(b, c)

![cyclopropenone, ωB97X (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_T2_15A.svg)**c** 15A · 0.0000\
−0.1760 · π

![cyclopropenone, ωB97X (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_44_T2_13A.svg)**b** 13A · 2.0000\
−0.4257 · π

### ωB97X, (6,6)

**S1**, S2, **T1**, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_66.py.txt)

(a, f)

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_17A.svg)**f** 17A · 0.0000\
−0.1171 · σ<sup>f</sup>

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_14A.svg)**a** 14A · 2.0000\
−0.3996 · σ

(b, e)

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_16A.svg)**e** 16A · 0.0000\
−0.1612 · π

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_10A.svg)**b** 10A · 2.0000\
−0.5918 · π

(c, d)

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_15A.svg)**d** 15A · 0.0000\
−0.1928 · π

![cyclopropenone, ωB97X (6,6), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_66_13A.svg)**c** 13A · 2.0000\
−0.4517 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88.py.txt)

(a, h)

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_18A.svg)**h** 18A · 0.0000\
−0.1278 · σ<sup>f</sup>

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_11A.svg)**a** 11A · 2.0000\
−0.5873 · σ

(b, g)

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_17A.svg)**g** 17A · 0.0000\
−0.1315 · σ<sup>f</sup>

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_12A.svg)**b** 12A · 2.0000\
−0.5378 · σ

(c, f)

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_15A.svg)**f** 15A · 0.0000\
−0.3553 · π

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_13A.svg)**c** 13A · 2.0000\
−0.4731 · π

(d, e)

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_16A.svg)**e** 16A · 0.0000\
−0.2798 · π

![cyclopropenone, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_14A.svg)**d** 14A · 2.0000\
−0.4167 · σ

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88_S2.py.txt)

(a, h)

![cyclopropenone, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_17A.svg)**h** 17A · 0.0000\
−0.1338 · σ<sup>f</sup>

![cyclopropenone, ωB97X (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_11A.svg)**a** 11A · 2.0000\
−0.5737 · σ

(b, g)

![cyclopropenone, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_18A.svg)**g** 18A · 0.0000\
−0.1292 · σ<sup>f</sup>

![cyclopropenone, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_12A.svg)**b** 12A · 2.0000\
−0.5430 · σ

(c, f)

![cyclopropenone, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_15A.svg)**f** 15A · 0.0005\
−0.4099 · π

![cyclopropenone, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_13A.svg)**c** 13A · 1.9995\
−0.4764 · π

(d, e)

![cyclopropenone, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_16A.svg)**e** 16A · 0.0000\
−0.2365 · π

![cyclopropenone, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_S2_14A.svg)**d** 14A · 2.0000\
−0.4137 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88_T2.py.txt)

(a, h)

![cyclopropenone, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_18A.svg)**h** 18A · 0.0000\
−0.1313 · σ

![cyclopropenone, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_12A.svg)**a** 12A · 2.0000\
−0.5367 · σ

(b, g)

![cyclopropenone, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_17A.svg)**g** 17A · 0.0000\
−0.1959 · σ

![cyclopropenone, ωB97X (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_14A.svg)**b** 14A · 2.0000\
−0.4041 · σ

(c, f)

![cyclopropenone, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_15A.svg)**f** 15A · 0.0000\
−0.3869 · π

![cyclopropenone, ωB97X (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_10A.svg)**c** 10A · 2.0000\
−0.5905 · π

(d, e)

![cyclopropenone, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_16A.svg)**e** 16A · 0.0000\
−0.2599 · π

![cyclopropenone, ωB97X (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenone/wb_88_T2_13A.svg)**d** 13A · 2.0000\
−0.4586 · π

[← cyclopropenethione](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyclopropenone) · [diacetylene →](https://reksstudio.github.io/main/results/quest/quest3-diacetylene/index.md)

## Linked files

[inputs/quest/quest3_cyclopropenone_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22_S1.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_22.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_44_S1.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_44.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_66.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_bh_88_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_22_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44_S1.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_44_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_66.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_m08_88_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22_S1.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_22_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_44_T2.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_66.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88_S2.py.txt)

[inputs/quest/quest3_cyclopropenone_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenone_wb_88_T2.py.txt)
