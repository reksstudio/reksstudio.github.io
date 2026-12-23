# aminobenzonitrile — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# aminobenzonitrile

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![aminobenzonitrile: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_aminobenzonitrile.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 5.09 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.330 | +0.240 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [**(4,4)**](#bh-44) | **5.127** | **+0.037** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| | [(6,6)](#bh-66) | 5.001 | −0.089 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.14 |
| | [(8,8)](#bh-88) | 5.019 | −0.071 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.14 |
| M08-SO | [**(2,2)**](#m08-22) | **5.168** | **+0.078** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.07 |
| | [(4,4)](#m08-44) | 4.995 | −0.095 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.07 |
| | [(6,6)](#m08-66) | 4.823 | −0.267 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [(8,8)](#m08-88) | 4.861 | −0.229 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| ωB97X | [(2,2)](#wb-22) | 5.476 | +0.386 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| | [(4,4)](#wb-44) | 5.232 | +0.142 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| | [(6,6)](#wb-66) | 5.183 | +0.093 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [**(8,8)**](#wb-88) | **5.158** | **+0.068** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_22.py.txt)

(a, b)

![aminobenzonitrile, BH\&HLYP (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_22_32A.svg)**b** 32A · 0.0001\
−0.0999 · π

![aminobenzonitrile, BH\&HLYP (2,2), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_22_31A.svg)**a** 31A · 1.9999\
−0.2734 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_44.py.txt)

(a, d)

![aminobenzonitrile, BH\&HLYP (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_44_32A.svg)**d** 32A · 0.0001\
−0.1161 · π

![aminobenzonitrile, BH\&HLYP (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_44_30A.svg)**a** 30A · 1.9999\
−0.3288 · π

(b, c)

![aminobenzonitrile, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_44_33A.svg)**c** 33A · 0.0000\
−0.1075 · π

![aminobenzonitrile, BH\&HLYP (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_44_31A.svg)**b** 31A · 2.0000\
−0.2779 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_66.py.txt)

(a, f)

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_34A.svg)**f** 34A · 0.0000\
−0.0503 · π

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_29A.svg)**a** 29A · 2.0000\
−0.3916 · π

(b, e)

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_32A.svg)**e** 32A · 0.0001\
−0.1139 · π

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_30A.svg)**b** 30A · 1.9999\
−0.3376 · π

(c, d)

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_33A.svg)**d** 33A · 0.0000\
−0.1053 · π

![aminobenzonitrile, BH\&HLYP (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_66_31A.svg)**c** 31A · 2.0000\
−0.2865 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_88.py.txt)

(a, h)

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_34A.svg)**h** 34A · 0.0000\
−0.0567 · π

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_27A.svg)**a** 27A · 2.0000\
−0.4540 · π

(b, g)

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_33A.svg)**g** 33A · 0.0000\
−0.1128 · π

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_29A.svg)**b** 29A · 2.0000\
−0.3910 · π

(c, f)

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_32A.svg)**f** 32A · 0.0001\
−0.1279 · π

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_30A.svg)**c** 30A · 1.9999\
−0.3370 · π

(d, e)

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_35A.svg)**e** 35A · 0.0000\
−0.0301 · π<sup>f</sup>

![aminobenzonitrile, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/bh_88_31A.svg)**d** 31A · 2.0000\
−0.2870 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_22.py.txt)

(a, b)

![aminobenzonitrile, M08-SO (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_22_32A.svg)**b** 32A · 0.0000\
−0.1152 · π

![aminobenzonitrile, M08-SO (2,2), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_22_31A.svg)**a** 31A · 2.0000\
−0.2868 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_44.py.txt)

(a, d)

![aminobenzonitrile, M08-SO (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_44_32A.svg)**d** 32A · 0.0000\
−0.1358 · π

![aminobenzonitrile, M08-SO (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_44_30A.svg)**a** 30A · 2.0000\
−0.3438 · π

(b, c)

![aminobenzonitrile, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_44_33A.svg)**c** 33A · 0.0000\
−0.1227 · π

![aminobenzonitrile, M08-SO (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_44_31A.svg)**b** 31A · 2.0000\
−0.2915 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_66.py.txt)

(a, f)

![aminobenzonitrile, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_34A.svg)**f** 34A · 0.0000\
−0.0691 · π

![aminobenzonitrile, M08-SO (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_29A.svg)**a** 29A · 2.0000\
−0.4066 · π

(b, e)

![aminobenzonitrile, M08-SO (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_32A.svg)**e** 32A · 0.0000\
−0.1327 · π

![aminobenzonitrile, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_30A.svg)**b** 30A · 2.0000\
−0.3537 · π

(c, d)

![aminobenzonitrile, M08-SO (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_33A.svg)**d** 33A · 0.0000\
−0.1201 · π

![aminobenzonitrile, M08-SO (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_66_31A.svg)**c** 31A · 2.0000\
−0.3011 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_88.py.txt)

(a, h)

![aminobenzonitrile, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_34A.svg)**h** 34A · 0.0000\
−0.0722 · π

![aminobenzonitrile, M08-SO (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_25A.svg)**a** 25A · 2.0000\
−0.4655 · π

(b, g)

![aminobenzonitrile, M08-SO (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_33A.svg)**g** 33A · 0.0000\
−0.1304 · π

![aminobenzonitrile, M08-SO (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_29A.svg)**b** 29A · 2.0000\
−0.4038 · π

(c, f)

![aminobenzonitrile, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_32A.svg)**f** 32A · 0.0000\
−0.1453 · π

![aminobenzonitrile, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_30A.svg)**c** 30A · 2.0000\
−0.3516 · π

(d, e)

![aminobenzonitrile, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_36A.svg)**e** 36A · 0.0000\
−0.0435 · π<sup>f</sup>

![aminobenzonitrile, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/m08_88_31A.svg)**d** 31A · 2.0000\
−0.2997 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_22.py.txt)

(a, b)

![aminobenzonitrile, ωB97X (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_22_32A.svg)**b** 32A · 0.0001\
−0.1413 · π

![aminobenzonitrile, ωB97X (2,2), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_22_31A.svg)**a** 31A · 1.9999\
−0.3187 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_44.py.txt)

(a, d)

![aminobenzonitrile, ωB97X (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_44_32A.svg)**d** 32A · 0.0001\
−0.1635 · π

![aminobenzonitrile, ωB97X (4,4), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_44_30A.svg)**a** 30A · 1.9999\
−0.3789 · π

(b, c)

![aminobenzonitrile, ωB97X (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_44_33A.svg)**c** 33A · 0.0000\
−0.1483 · π

![aminobenzonitrile, ωB97X (4,4), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_44_31A.svg)**b** 31A · 2.0000\
−0.3243 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_66.py.txt)

(a, f)

![aminobenzonitrile, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_34A.svg)**f** 34A · 0.0000\
−0.0646 · π<sup>f</sup>

![aminobenzonitrile, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_29A.svg)**a** 29A · 2.0000\
−0.4385 · π

(b, e)

![aminobenzonitrile, ωB97X (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_32A.svg)**e** 32A · 0.0001\
−0.1605 · π

![aminobenzonitrile, ωB97X (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_30A.svg)**b** 30A · 1.9999\
−0.3870 · π

(c, d)

![aminobenzonitrile, ωB97X (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_33A.svg)**d** 33A · 0.0000\
−0.1478 · π

![aminobenzonitrile, ωB97X (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_66_31A.svg)**c** 31A · 2.0000\
−0.3290 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_88.py.txt)

(a, h)

![aminobenzonitrile, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_34A.svg)**h** 34A · 0.0000\
−0.0768 · π

![aminobenzonitrile, ωB97X (8,8), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_25A.svg)**a** 25A · 2.0000\
−0.4990 · π

(b, g)

![aminobenzonitrile, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_33A.svg)**g** 33A · 0.0000\
−0.1559 · π

![aminobenzonitrile, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_29A.svg)**b** 29A · 2.0000\
−0.4335 · π

(c, f)

![aminobenzonitrile, ωB97X (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_32A.svg)**f** 32A · 0.0001\
−0.1708 · π

![aminobenzonitrile, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_30A.svg)**c** 30A · 1.9999\
−0.3846 · π

(d, e)

![aminobenzonitrile, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_35A.svg)**e** 35A · 0.0000\
−0.0471 · π<sup>f</sup>

![aminobenzonitrile, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_aminobenzonitrile/wb_88_31A.svg)**d** 31A · 2.0000\
−0.3273 · π

[← thioacrolein](https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-aminobenzonitrile) · [aniline →](https://reksstudio.github.io/main/results/quest/quest6-aniline/index.md)

## Linked files

[inputs/quest/quest6_aminobenzonitrile_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_22.py.txt)

[inputs/quest/quest6_aminobenzonitrile_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_44.py.txt)

[inputs/quest/quest6_aminobenzonitrile_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_66.py.txt)

[inputs/quest/quest6_aminobenzonitrile_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_bh_88.py.txt)

[inputs/quest/quest6_aminobenzonitrile_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_22.py.txt)

[inputs/quest/quest6_aminobenzonitrile_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_44.py.txt)

[inputs/quest/quest6_aminobenzonitrile_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_66.py.txt)

[inputs/quest/quest6_aminobenzonitrile_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_m08_88.py.txt)

[inputs/quest/quest6_aminobenzonitrile_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_22.py.txt)

[inputs/quest/quest6_aminobenzonitrile_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_44.py.txt)

[inputs/quest/quest6_aminobenzonitrile_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_66.py.txt)

[inputs/quest/quest6_aminobenzonitrile_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_aminobenzonitrile_wb_88.py.txt)
