# twisted DMABN — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-tdmabn/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# twisted DMABN

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![twisted DMABN: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_tdmabn.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 35° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>2</sub> 4.11 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.687 | −0.423 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.66 |
| | [**(4,4)**](#bh-44) | **4.153** | **+0.043** | A<sub>2</sub> | π→π<sup>\*</sup> | 0.65 |
| | [(6,6)](#bh-66) | 4.659 | +0.549 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.64 |
| | [(8,8)](#bh-88) | 4.975 | +0.865 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.68 |
| M08-SO | [(2,2)](#m08-22) | 3.832 | −0.279 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.62 |
| | [**(4,4)**](#m08-44) | **4.020** | **−0.090** | A<sub>2</sub> | π→π<sup>\*</sup> | 0.60 |
| | [(6,6)](#m08-66) | 4.681 | +0.571 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.61 |
| | [(8,8)](#m08-88) | 4.916 | +0.806 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.66 |
| ωB97X | [(2,2)](#wb-22) | 3.756 | −0.355 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.65 |
| | [**(4,4)**](#wb-44) | **4.209** | **+0.099** | A<sub>2</sub> | π→π<sup>\*</sup> | 0.63 |
| | [(6,6)](#wb-66) | 4.610 | +0.500 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.62 |
| | [(8,8)](#wb-88) | 4.880 | +0.770 | A<sub>2</sub> | π→π<sup>\*</sup> | 0.66 |

### S2 {#s2}

TBE: B<sub>1</sub> 4.74 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.307 | −0.433 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.71 |
| | [**(4,4)**](#bh-44) | **4.766** | **+0.026** | B<sub>1</sub> | π→π<sup>\*</sup> | 0.66 |
| | [(6,6)](#bh-66) | 5.629 | +0.889 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.70 |
| | [(8,8)](#bh-88) | 5.819 | +1.079 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.71 |
| M08-SO | [(2,2)](#m08-22-s2) | 4.425 | −0.316 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.66 |
| | [**(4,4)**](#m08-44-s2) | **4.748** | **+0.008** | B<sub>1</sub> | π→π<sup>\*</sup> | 0.61 |
| | [(6,6)](#m08-66) | 5.585 | +0.845 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.67 |
| | [(8,8)](#m08-88) | 5.726 | +0.986 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.68 |
| ωB97X | [(2,2)](#wb-22-s2) | 4.344 | −0.396 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.70 |
| | [**(4,4)**](#wb-44-s2) | **4.703** | **−0.037** | B<sub>1</sub> | π→π<sup>\*</sup> | 0.65 |
| | [(6,6)](#wb-66) | 5.564 | +0.824 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.68 |
| | [(8,8)](#wb-88) | 5.681 | +0.941 | B<sub>1</sub> | π→π<sup>\*</sup> | 0.69 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, non-planar molecule: slice 0.6 Å above the best plane of the heavy atoms; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_22.py.txt)

(a, b)

![twisted DMABN, BH\&HLYP (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_22_40A.svg)**b** 40A · 0.0000\
−0.1081

![twisted DMABN, BH\&HLYP (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_22_37A.svg)**a** 37A · 2.0000\
−0.3237

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_22_S2.py.txt)

(a, b)

![twisted DMABN, BH\&HLYP (2,2), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_22_S2_40A.svg)**b** 40A · 0.0000\
−0.0747

![twisted DMABN, BH\&HLYP (2,2), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_22_S2_37A.svg)**a** 37A · 2.0000\
−0.3211

### BH\&HLYP, (4,4)

**S1**, **S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_44.py.txt)

(a, d)

![twisted DMABN, BH\&HLYP (4,4), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_44_40A.svg)**d** 40A · 0.0001\
−0.1099

![twisted DMABN, BH\&HLYP (4,4), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_44_39A.svg)**a** 39A · 1.9999\
−0.2977

(b, c)

![twisted DMABN, BH\&HLYP (4,4), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_44_41A.svg)**c** 41A · 0.0000\
−0.0771

![twisted DMABN, BH\&HLYP (4,4), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_44_37A.svg)**b** 37A · 2.0000\
−0.3122

### BH\&HLYP, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_66.py.txt)

(a, f)

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_41A.svg)**f** 41A · 0.0001\
−0.1108

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_37A.svg)**a** 37A · 1.9999\
−0.3177

(b, e)

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_40A.svg)**e** 40A · 0.0001\
−0.1241

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_38A.svg)**b** 38A · 1.9999\
−0.3101

(c, d)

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_42A.svg)**d** 42A · 0.0000\
−0.0399

![twisted DMABN, BH\&HLYP (6,6), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_66_39A.svg)**c** 39A · 2.0000\
−0.3025

### BH\&HLYP, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_88.py.txt)

(a, h)

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_42A.svg)**h** 42A · 0.0000\
−0.0599<sup>f</sup>

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_38A.svg)**a** 38A · 2.0000\
−0.3226

(b, g)

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_40A.svg)**g** 40A · 0.0001\
−0.1388

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_37A.svg)**b** 37A · 1.9999\
−0.3336

(c, f)

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_41A.svg)**f** 41A · 0.0000\
−0.1354

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_35A.svg)**c** 35A · 2.0000\
−0.4217

(d, e)

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_43A.svg)**e** 43A · 0.0000\
−0.0515<sup>f</sup>

![twisted DMABN, BH\&HLYP (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/bh_88_39A.svg)**d** 39A · 2.0000\
−0.3060

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_22.py.txt)

(a, b)

![twisted DMABN, M08-SO (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_22_40A.svg)**b** 40A · 0.0000\
−0.1222

![twisted DMABN, M08-SO (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_22_37A.svg)**a** 37A · 2.0000\
−0.3253

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_22_S2.py.txt)

(a, b)

![twisted DMABN, M08-SO (2,2), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_22_S2_40A.svg)**b** 40A · 0.0000\
−0.0925

![twisted DMABN, M08-SO (2,2), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_22_S2_37A.svg)**a** 37A · 2.0000\
−0.3243

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configurations T_PPS2 (b→c), T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_44.py.txt)

(a, d)

![twisted DMABN, M08-SO (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_40A.svg)**d** 40A · 0.0000\
−0.1290

![twisted DMABN, M08-SO (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_39A.svg)**a** 39A · 2.0000\
−0.3122

(b, c)

![twisted DMABN, M08-SO (4,4), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_41A.svg)**c** 41A · 0.0000\
−0.0942

![twisted DMABN, M08-SO (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_37A.svg)**b** 37A · 2.0000\
−0.3254

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_44_S2.py.txt)

(a, d)

![twisted DMABN, M08-SO (4,4), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_S2_40A.svg)**d** 40A · 0.0000\
−0.1357

![twisted DMABN, M08-SO (4,4), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_S2_39A.svg)**a** 39A · 2.0000\
−0.3158

(b, c)

![twisted DMABN, M08-SO (4,4), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_S2_41A.svg)**c** 41A · 0.0000\
−0.0957

![twisted DMABN, M08-SO (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_44_S2_37A.svg)**b** 37A · 2.0000\
−0.3190

### M08-SO, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_66.py.txt)

(a, f)

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_41A.svg)**f** 41A · 0.0000\
−0.1300

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_37A.svg)**a** 37A · 2.0000\
−0.3339

(b, e)

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_40A.svg)**e** 40A · 0.0000\
−0.1415

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_38A.svg)**b** 38A · 2.0000\
−0.3254

(c, d)

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_42A.svg)**d** 42A · 0.0000\
−0.0515

![twisted DMABN, M08-SO (6,6), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_66_39A.svg)**c** 39A · 2.0000\
−0.3101

### M08-SO, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_88.py.txt)

(a, h)

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_42A.svg)**h** 42A · 0.0000\
−0.0726<sup>f</sup>

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_38A.svg)**a** 38A · 2.0000\
−0.3360

(b, g)

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_40A.svg)**g** 40A · 0.0000\
−0.1566

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_37A.svg)**b** 37A · 2.0000\
−0.3483

(c, f)

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_41A.svg)**f** 41A · 0.0000\
−0.1519

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_35A.svg)**c** 35A · 2.0000\
−0.4359

(d, e)

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_43A.svg)**e** 43A · 0.0000\
−0.0636<sup>f</sup>

![twisted DMABN, M08-SO (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/m08_88_39A.svg)**d** 39A · 2.0000\
−0.3136

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_22.py.txt)

(a, b)

![twisted DMABN, ωB97X (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_22_40A.svg)**b** 40A · 0.0000\
−0.1504

![twisted DMABN, ωB97X (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_22_37A.svg)**a** 37A · 2.0000\
−0.3573

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_22_S2.py.txt)

(a, b)

![twisted DMABN, ωB97X (2,2), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_22_S2_40A.svg)**b** 40A · 0.0000\
−0.1206

![twisted DMABN, ωB97X (2,2), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_22_S2_37A.svg)**a** 37A · 2.0000\
−0.3554

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_44.py.txt)

(a, d)

![twisted DMABN, ωB97X (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_40A.svg)**d** 40A · 0.0001\
−0.1541

![twisted DMABN, ωB97X (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_39A.svg)**a** 39A · 1.9999\
−0.3469

(b, c)

![twisted DMABN, ωB97X (4,4), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_41A.svg)**c** 41A · 0.0000\
−0.1215

![twisted DMABN, ωB97X (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_38A.svg)**b** 38A · 2.0000\
−0.3482

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_44_S2.py.txt)

(a, d)

![twisted DMABN, ωB97X (4,4), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_S2_40A.svg)**d** 40A · 0.0001\
−0.1612

![twisted DMABN, ωB97X (4,4), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_S2_39A.svg)**a** 39A · 1.9999\
−0.3485

(b, c)

![twisted DMABN, ωB97X (4,4), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_S2_41A.svg)**c** 41A · 0.0000\
−0.1237

![twisted DMABN, ωB97X (4,4), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_44_S2_38A.svg)**b** 38A · 2.0000\
−0.3494

### ωB97X, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_66.py.txt)

(a, f)

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_41A.svg)**f** 41A · 0.0001\
−0.1558

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_37A.svg)**a** 37A · 1.9999\
−0.3665

(b, e)

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_40A.svg)**e** 40A · 0.0001\
−0.1664

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_38A.svg)**b** 38A · 1.9999\
−0.3571

(c, d)

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_42A.svg)**d** 42A · 0.0000\
−0.0561

![twisted DMABN, ωB97X (6,6), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_66_39A.svg)**c** 39A · 2.0000\
−0.3396

### ωB97X, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_88.py.txt)

(a, h)

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_42A.svg)**h** 42A · 0.0000\
−0.0732<sup>f</sup>

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_38A.svg)**a** 38A · 2.0000\
−0.3686

(b, g)

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_40A.svg)**g** 40A · 0.0001\
−0.1841

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_37A.svg)**b** 37A · 1.9999\
−0.3822

(c, f)

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_41A.svg)**f** 41A · 0.0000\
−0.1782

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_35A.svg)**c** 35A · 2.0000\
−0.4703

(d, e)

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_43A.svg)**e** 43A · 0.0000\
−0.0671<sup>f</sup>

![twisted DMABN, ωB97X (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_tdmabn/wb_88_39A.svg)**d** 39A · 2.0000\
−0.3439

[← quinoxaline (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-tdmabn) · [twisted N-phenylpyrrole →](https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/index.md)

## Linked files

[inputs/quest/quest6_tdmabn_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_22.py.txt)

[inputs/quest/quest6_tdmabn_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_22_S2.py.txt)

[inputs/quest/quest6_tdmabn_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_44.py.txt)

[inputs/quest/quest6_tdmabn_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_66.py.txt)

[inputs/quest/quest6_tdmabn_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_bh_88.py.txt)

[inputs/quest/quest6_tdmabn_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_22.py.txt)

[inputs/quest/quest6_tdmabn_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_22_S2.py.txt)

[inputs/quest/quest6_tdmabn_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_44.py.txt)

[inputs/quest/quest6_tdmabn_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_44_S2.py.txt)

[inputs/quest/quest6_tdmabn_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_66.py.txt)

[inputs/quest/quest6_tdmabn_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_m08_88.py.txt)

[inputs/quest/quest6_tdmabn_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_22.py.txt)

[inputs/quest/quest6_tdmabn_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_22_S2.py.txt)

[inputs/quest/quest6_tdmabn_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_44.py.txt)

[inputs/quest/quest6_tdmabn_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_44_S2.py.txt)

[inputs/quest/quest6_tdmabn_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_66.py.txt)

[inputs/quest/quest6_tdmabn_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_tdmabn_wb_88.py.txt)
