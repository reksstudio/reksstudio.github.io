# streptocyanine-C3 — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# streptocyanine-C3

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, T1: order in the TBE list of QUEST5.

[S1](#s1) · [T1](#t1) · [Orbitals](#orbitals)

![streptocyanine-C3: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_strepto-c3.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 4.82 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.941 | +0.121 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.855** | **+0.035** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 5.183 | +0.363 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.563 | +0.743 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 5.040 | +0.220 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.976** | **+0.156** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.248 | +0.428 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.594 | +0.774 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.049 | +0.229 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.977** | **+0.157** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 5.267 | +0.447 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.679 | +0.859 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 3.44 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.166 | −0.274 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **3.438** | **−0.002** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 3.456 | +0.016 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.571 | +0.131 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.227 | −0.213 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **3.424** | **−0.016** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 3.475 | +0.035 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.613 | +0.173 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.196 | −0.244 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **3.420** | **−0.020** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 3.487 | +0.047 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.619 | +0.179 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_22.py.txt)

(a, b)

![streptocyanine-C3, BH\&HLYP (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_22_20A.svg)**b** 20A · 0.0001\
−0.3062 · π

![streptocyanine-C3, BH\&HLYP (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_22_19A.svg)**a** 19A · 1.9999\
−0.4768 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_44.py.txt)

(a, d)

![streptocyanine-C3, BH\&HLYP (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_21A.svg)**d** 21A · 0.0000\
−0.2771 · π

![streptocyanine-C3, BH\&HLYP (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_16A.svg)**a** 16A · 2.0000\
−0.6506 · π

(b, c)

![streptocyanine-C3, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_20A.svg)**c** 20A · 0.0001\
−0.3172 · π

![streptocyanine-C3, BH\&HLYP (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_19A.svg)**b** 19A · 1.9999\
−0.4811 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_44_T1.py.txt)

(a, d)

![streptocyanine-C3, BH\&HLYP (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_T1_21A.svg)**d** 21A · 0.0000\
−0.2202 · π

![streptocyanine-C3, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_T1_18A.svg)**a** 18A · 2.0000\
−0.6257 · π

(b, c)

![streptocyanine-C3, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_T1_20A.svg)**c** 20A · 0.0001\
−0.3277 · π

![streptocyanine-C3, BH\&HLYP (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_44_T1_19A.svg)**b** 19A · 1.9999\
−0.4762 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_66.py.txt)

(a, f)

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_22A.svg)**f** 22A · 0.0000\
−0.1549 · σ<sup>f</sup>

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_15A.svg)**a** 15A · 2.0000\
−0.6926 · σ

(b, e)

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_21A.svg)**e** 21A · 0.0000\
−0.3662 · π

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_18A.svg)**b** 18A · 2.0000\
−0.6231 · π

(c, d)

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_20A.svg)**d** 20A · 0.0000\
−0.3805 · π

![streptocyanine-C3, BH\&HLYP (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_19A.svg)**c** 19A · 2.0000\
−0.5051 · π

T1

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_66_T1.py.txt)

(a, f)

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_22A.svg)**f** 22A · 0.0000\
−0.1504 · σ<sup>f</sup>

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_15A.svg)**a** 15A · 2.0000\
−0.7055 · σ

(b, e)

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_20A.svg)**e** 20A · 0.0000\
−0.3318 · π

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_18A.svg)**b** 18A · 2.0000\
−0.6404 · π

(c, d)

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_21A.svg)**d** 21A · 0.0000\
−0.2698 · π

![streptocyanine-C3, BH\&HLYP (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_66_T1_19A.svg)**c** 19A · 2.0000\
−0.5011 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_88.py.txt)

(a, h)

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_22A.svg)**h** 22A · 0.0000\
−0.1982 · σ<sup>f</sup>

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_14A.svg)**a** 14A · 2.0000\
−0.7728 · σ

(b, g)

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_23A.svg)**g** 23A · 0.0000\
−0.1602 · σ<sup>f</sup>

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_15A.svg)**b** 15A · 2.0000\
−0.7135 · σ

(c, f)

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_20A.svg)**f** 20A · 0.0000\
−0.3469 · π

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_18A.svg)**c** 18A · 2.0000\
−0.6451 · π

(d, e)

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_21A.svg)**e** 21A · 0.0000\
−0.3092 · π

![streptocyanine-C3, BH\&HLYP (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/bh_88_19A.svg)**d** 19A · 2.0000\
−0.5060 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_22.py.txt)

(a, b)

![streptocyanine-C3, M08-SO (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_22_20A.svg)**b** 20A · 0.0001\
−0.3162 · π

![streptocyanine-C3, M08-SO (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_22_19A.svg)**a** 19A · 1.9999\
−0.4868 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_44.py.txt)

(a, d)

![streptocyanine-C3, M08-SO (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_21A.svg)**d** 21A · 0.0000\
−0.2900 · π

![streptocyanine-C3, M08-SO (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_16A.svg)**a** 16A · 2.0000\
−0.6685 · π

(b, c)

![streptocyanine-C3, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_20A.svg)**c** 20A · 0.0001\
−0.3413 · π

![streptocyanine-C3, M08-SO (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_19A.svg)**b** 19A · 1.9999\
−0.4938 · π

**T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_44_T1.py.txt)

(a, d)

![streptocyanine-C3, M08-SO (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_T1_21A.svg)**d** 21A · 0.0000\
−0.2733 · π

![streptocyanine-C3, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_T1_18A.svg)**a** 18A · 2.0000\
−0.6337 · π

(b, c)

![streptocyanine-C3, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_T1_20A.svg)**c** 20A · 0.0001\
−0.3393 · π

![streptocyanine-C3, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_44_T1_19A.svg)**b** 19A · 1.9999\
−0.4919 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_66.py.txt)

(a, f)

![streptocyanine-C3, M08-SO (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_22A.svg)**f** 22A · 0.0000\
−0.1663 · σ<sup>f</sup>

![streptocyanine-C3, M08-SO (6,6), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_15A.svg)**a** 15A · 2.0000\
−0.6921 · σ

(b, e)

![streptocyanine-C3, M08-SO (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_21A.svg)**e** 21A · 0.0000\
−0.3744 · π

![streptocyanine-C3, M08-SO (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_18A.svg)**b** 18A · 2.0000\
−0.6345 · π

(c, d)

![streptocyanine-C3, M08-SO (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_20A.svg)**d** 20A · 0.0000\
−0.3879 · π

![streptocyanine-C3, M08-SO (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_19A.svg)**c** 19A · 2.0000\
−0.5139 · π

T1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_66_T1.py.txt)

(a, f)

![streptocyanine-C3, M08-SO (6,6), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_22A.svg)**f** 22A · 0.0000\
−0.1659 · σ<sup>f</sup>

![streptocyanine-C3, M08-SO (6,6), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_15A.svg)**a** 15A · 2.0000\
−0.6981 · σ

(b, e)

![streptocyanine-C3, M08-SO (6,6), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_20A.svg)**e** 20A · 0.0000\
−0.3886 · π

![streptocyanine-C3, M08-SO (6,6), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_18A.svg)**b** 18A · 2.0000\
−0.6434 · π

(c, d)

![streptocyanine-C3, M08-SO (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_21A.svg)**d** 21A · 0.0000\
−0.3871 · π

![streptocyanine-C3, M08-SO (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_66_T1_19A.svg)**c** 19A · 2.0000\
−0.5080 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_88.py.txt)

(a, h)

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_22A.svg)**h** 22A · 0.0000\
−0.2097 · σ<sup>f</sup>

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_14A.svg)**a** 14A · 2.0000\
−0.7679 · σ

(b, g)

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_23A.svg)**g** 23A · 0.0000\
−0.1710 · σ<sup>f</sup>

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_15A.svg)**b** 15A · 2.0000\
−0.7125 · σ

(c, f)

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_20A.svg)**f** 20A · 0.0000\
−0.3588 · π

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_18A.svg)**c** 18A · 2.0000\
−0.6569 · π

(d, e)

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_21A.svg)**e** 21A · 0.0000\
−0.3253 · π

![streptocyanine-C3, M08-SO (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/m08_88_19A.svg)**d** 19A · 2.0000\
−0.5157 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_22.py.txt)

(a, b)

![streptocyanine-C3, ωB97X (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_22_20A.svg)**b** 20A · 0.0001\
−0.3471 · π

![streptocyanine-C3, ωB97X (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_22_19A.svg)**a** 19A · 1.9999\
−0.5208 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_44.py.txt)

(a, d)

![streptocyanine-C3, ωB97X (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_21A.svg)**d** 21A · 0.0000\
−0.3201 · π

![streptocyanine-C3, ωB97X (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_16A.svg)**a** 16A · 2.0000\
−0.7030 · π

(b, c)

![streptocyanine-C3, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_20A.svg)**c** 20A · 0.0001\
−0.3724 · π

![streptocyanine-C3, ωB97X (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_19A.svg)**b** 19A · 1.9999\
−0.5256 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_44_T1.py.txt)

(a, d)

![streptocyanine-C3, ωB97X (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_T1_21A.svg)**d** 21A · 0.0000\
−0.2687 · π

![streptocyanine-C3, ωB97X (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_T1_16A.svg)**a** 16A · 2.0000\
−0.7034 · π

(b, c)

![streptocyanine-C3, ωB97X (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_T1_20A.svg)**c** 20A · 0.0001\
−0.3694 · π

![streptocyanine-C3, ωB97X (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_44_T1_19A.svg)**b** 19A · 1.9999\
−0.5225 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_66.py.txt)

(a, f)

![streptocyanine-C3, ωB97X (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_22A.svg)**f** 22A · 0.0000\
−0.1676 · σ<sup>f</sup>

![streptocyanine-C3, ωB97X (6,6), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_15A.svg)**a** 15A · 2.0000\
−0.7281 · σ

(b, e)

![streptocyanine-C3, ωB97X (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_21A.svg)**e** 21A · 0.0000\
−0.4068 · π

![streptocyanine-C3, ωB97X (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_18A.svg)**b** 18A · 2.0000\
−0.6658 · π

(c, d)

![streptocyanine-C3, ωB97X (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_20A.svg)**d** 20A · 0.0000\
−0.4232 · π

![streptocyanine-C3, ωB97X (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_19A.svg)**c** 19A · 2.0000\
−0.5476 · π

T1

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_66_T1.py.txt)

(a, f)

![streptocyanine-C3, ωB97X (6,6), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_22A.svg)**f** 22A · 0.0000\
−0.1672 · σ<sup>f</sup>

![streptocyanine-C3, ωB97X (6,6), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_15A.svg)**a** 15A · 2.0000\
−0.7343 · σ

(b, e)

![streptocyanine-C3, ωB97X (6,6), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_20A.svg)**e** 20A · 0.0000\
−0.4224 · π

![streptocyanine-C3, ωB97X (6,6), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_18A.svg)**b** 18A · 2.0000\
−0.6750 · π

(c, d)

![streptocyanine-C3, ωB97X (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_21A.svg)**d** 21A · 0.0000\
−0.4222 · π

![streptocyanine-C3, ωB97X (6,6), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_66_T1_19A.svg)**c** 19A · 2.0000\
−0.5412 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_88.py.txt)

(a, h)

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_22A.svg)**h** 22A · 0.0000\
−0.2188 · σ<sup>f</sup>

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_14A.svg)**a** 14A · 2.0000\
−0.8032 · σ

(b, g)

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_23A.svg)**g** 23A · 0.0000\
−0.1750 · σ<sup>f</sup>

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_15A.svg)**b** 15A · 2.0000\
−0.7465 · σ

(c, f)

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_20A.svg)**f** 20A · 0.0000\
−0.3896 · π

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_18A.svg)**c** 18A · 2.0000\
−0.6883 · π

(d, e)

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_21A.svg)**e** 21A · 0.0000\
−0.3563 · π

![streptocyanine-C3, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_strepto-c3/wb_88_19A.svg)**d** 19A · 2.0000\
−0.5493 · π

[← octatetraene](https://reksstudio.github.io/main/results/quest/quest5-octatetraene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-strepto-c3) · [streptocyanine-C5 →](https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/index.md)

## Linked files

[inputs/quest/quest5_strepto-c3_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_22.py.txt)

[inputs/quest/quest5_strepto-c3_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_44.py.txt)

[inputs/quest/quest5_strepto-c3_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_44_T1.py.txt)

[inputs/quest/quest5_strepto-c3_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_66.py.txt)

[inputs/quest/quest5_strepto-c3_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_66_T1.py.txt)

[inputs/quest/quest5_strepto-c3_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_bh_88.py.txt)

[inputs/quest/quest5_strepto-c3_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_22.py.txt)

[inputs/quest/quest5_strepto-c3_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_44.py.txt)

[inputs/quest/quest5_strepto-c3_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_44_T1.py.txt)

[inputs/quest/quest5_strepto-c3_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_66.py.txt)

[inputs/quest/quest5_strepto-c3_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_66_T1.py.txt)

[inputs/quest/quest5_strepto-c3_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_m08_88.py.txt)

[inputs/quest/quest5_strepto-c3_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_22.py.txt)

[inputs/quest/quest5_strepto-c3_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_44.py.txt)

[inputs/quest/quest5_strepto-c3_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_44_T1.py.txt)

[inputs/quest/quest5_strepto-c3_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_66.py.txt)

[inputs/quest/quest5_strepto-c3_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_66_T1.py.txt)

[inputs/quest/quest5_strepto-c3_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_strepto-c3_wb_88.py.txt)
