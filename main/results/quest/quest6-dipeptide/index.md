# dipeptide — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-dipeptide/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# dipeptide

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![dipeptide: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dipeptide.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (CT: charge transfer). q: charge moved between the fragments CH<sub>3</sub>–C(O)–NH and CH<sub>2</sub>–C(O)–NH–CH<sub>3</sub>.

### S1 {#s1}

TBE: A′′ 8.15 eV (cc-pVTZ)

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 8.910 | +0.760 | A′′ | CT | 0.51 |
| | [**(4,4)**](#bh-44) | **8.181** | **+0.031** | A′′ | CT | 0.95 |
| | [(6,6)](#bh-66) | 7.832 | −0.318 | A′′ | CT | 0.96 |
| | [(8,8)](#bh-88) | 8.055 | −0.095 | A′′ | CT | 0.96 |
| M08-SO | [(2,2)](#m08-22) | 8.650 | +0.500 | A′′ | CT | 0.55 |
| | [**(4,4)**](#m08-44) | **8.113** | **−0.037** | A′′ | CT | 0.95 |
| | [(6,6)](#m08-66) | 7.801 | −0.349 | A′′ | CT | 0.95 |
| | [(8,8)](#m08-88) | 8.059 | −0.091 | A′′ | CT | 0.96 |
| ωB97X | [(2,2)](#wb-22) | 8.480 | +0.330 | A′′ | CT | 0.66 |
| | [**(4,4)**](#wb-44) | **8.123** | **−0.027** | A′′ | CT | 0.94 |
| | [(6,6)](#wb-66) | 8.072 | −0.078 | A′′ | CT | 0.95 |
| | [(8,8)](#wb-88) | 8.081 | −0.069 | A′′ | CT | 0.95 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_22.py.txt)

(a, b)

![dipeptide, BH\&HLYP (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_22_36A.svg)**b** 36A · 0.0000\
−0.0359 · π

![dipeptide, BH\&HLYP (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_22_32A.svg)**a** 32A · 2.0000\
−0.4183 · σ

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_44.py.txt)

(a, d)

![dipeptide, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_44_36A.svg)**d** 36A · 0.0000\
−0.1202 · π

![dipeptide, BH\&HLYP (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_44_33A.svg)**a** 33A · 2.0000\
−0.3572 · σ

(b, c)

![dipeptide, BH\&HLYP (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_44_37A.svg)**c** 37A · 0.0000\
−0.1030 · π

![dipeptide, BH\&HLYP (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_44_32A.svg)**b** 32A · 2.0000\
−0.3662 · σ

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_66.py.txt)

(a, f)

![dipeptide, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_38A.svg)**f** 38A · 0.0000\
−0.0857 · σ<sup>f</sup>

![dipeptide, BH\&HLYP (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_28A.svg)**a** 28A · 2.0000\
−0.4887 · σ

(b, e)

![dipeptide, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_36A.svg)**e** 36A · 0.0000\
−0.2047 · π

![dipeptide, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_33A.svg)**b** 33A · 2.0000\
−0.3674 · σ

(c, d)

![dipeptide, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_37A.svg)**d** 37A · 0.0000\
−0.1359 · π

![dipeptide, BH\&HLYP (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_66_32A.svg)**c** 32A · 2.0000\
−0.3804 · σ

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_88.py.txt)

(a, h)

![dipeptide, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_38A.svg)**h** 38A · 0.0000\
−0.1276 · σ<sup>f</sup>

![dipeptide, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_28A.svg)**a** 28A · 2.0000\
−0.5053 · σ

(b, g)

![dipeptide, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_39A.svg)**g** 39A · 0.0000\
−0.1055 · σ<sup>f</sup>

![dipeptide, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_29A.svg)**b** 29A · 2.0000\
−0.4941 · σ

(c, f)

![dipeptide, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_36A.svg)**f** 36A · 0.0000\
−0.2280 · π

![dipeptide, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_33A.svg)**c** 33A · 2.0000\
−0.3737 · σ

(d, e)

![dipeptide, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_37A.svg)**e** 37A · 0.0000\
−0.1480 · π

![dipeptide, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/bh_88_32A.svg)**d** 32A · 2.0000\
−0.3865 · σ

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_22.py.txt)

(a, b)

![dipeptide, M08-SO (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_22_37A.svg)**b** 37A · 0.0000\
−0.0463 · π

![dipeptide, M08-SO (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_22_32A.svg)**a** 32A · 2.0000\
−0.4237 · σ

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_44.py.txt)

(a, d)

![dipeptide, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_44_36A.svg)**d** 36A · 0.0000\
−0.1302 · π

![dipeptide, M08-SO (4,4), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_44_33A.svg)**a** 33A · 2.0000\
−0.3648 · σ

(b, c)

![dipeptide, M08-SO (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_44_37A.svg)**c** 37A · 0.0000\
−0.1157 · π

![dipeptide, M08-SO (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_44_32A.svg)**b** 32A · 2.0000\
−0.3706 · σ

### M08-SO, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_66.py.txt)

(a, f)

![dipeptide, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_38A.svg)**f** 38A · 0.0000\
−0.0983 · σ<sup>f</sup>

![dipeptide, M08-SO (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_28A.svg)**a** 28A · 2.0000\
−0.4885 · σ

(b, e)

![dipeptide, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_36A.svg)**e** 36A · 0.0000\
−0.2060 · π

![dipeptide, M08-SO (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_33A.svg)**b** 33A · 2.0000\
−0.3748 · σ

(c, d)

![dipeptide, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_37A.svg)**d** 37A · 0.0000\
−0.1456 · π

![dipeptide, M08-SO (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_66_32A.svg)**c** 32A · 2.0000\
−0.3836 · σ

### M08-SO, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_88.py.txt)

(a, h)

![dipeptide, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_38A.svg)**h** 38A · 0.0000\
−0.1329 · σ<sup>f</sup>

![dipeptide, M08-SO (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_28A.svg)**a** 28A · 2.0000\
−0.5066 · σ

(b, g)

![dipeptide, M08-SO (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_39A.svg)**g** 39A · 0.0000\
−0.1165 · σ<sup>f</sup>

![dipeptide, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_30A.svg)**b** 30A · 2.0000\
−0.4948 · σ

(c, f)

![dipeptide, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_36A.svg)**f** 36A · 0.0000\
−0.2318 · π

![dipeptide, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_34A.svg)**c** 34A · 2.0000\
−0.3802 · σ

(d, e)

![dipeptide, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_37A.svg)**e** 37A · 0.0000\
−0.1584 · π

![dipeptide, M08-SO (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/m08_88_32A.svg)**d** 32A · 2.0000\
−0.3900 · σ

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_22.py.txt)

(a, b)

![dipeptide, ωB97X (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_22_36A.svg)**b** 36A · 0.0000\
−0.0470 · π

![dipeptide, ωB97X (2,2), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_22_32A.svg)**a** 32A · 2.0000\
−0.4584 · σ

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_44.py.txt)

(a, d)

![dipeptide, ωB97X (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_44_37A.svg)**d** 37A · 0.0000\
−0.1157 · π

![dipeptide, ωB97X (4,4), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_44_32A.svg)**a** 32A · 2.0000\
−0.3885 · σ

(b, c)

![dipeptide, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_44_36A.svg)**c** 36A · 0.0000\
−0.1374 · π

![dipeptide, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_44_34A.svg)**b** 34A · 2.0000\
−0.3843 · σ

### ωB97X, (6,6)

S1

SA: PPS1, OSS2 (b→e), OSS3 (c→d), OSS5 (b→d), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_66.py.txt)

(a, f)

![dipeptide, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_38A.svg)**f** 38A · 0.0000\
−0.1261 · σ<sup>f</sup>

![dipeptide, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_29A.svg)**a** 29A · 2.0000\
−0.5103 · σ

(b, e)

![dipeptide, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_37A.svg)**e** 37A · 0.0000\
−0.1369 · π

![dipeptide, ωB97X (6,6), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_32A.svg)**b** 32A · 2.0000\
−0.3962 · σ

(c, d)

![dipeptide, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_36A.svg)**d** 36A · 0.0000\
−0.1483 · π

![dipeptide, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_66_34A.svg)**c** 34A · 2.0000\
−0.3831 · σ

### ωB97X, (8,8)

S1

SA: PPS1, OSS3 (c→f), OSS4 (d→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_88.py.txt)

(a, h)

![dipeptide, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_37A.svg)**h** 37A · 0.0000\
−0.1636 · σ

![dipeptide, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_28A.svg)**a** 28A · 2.0000\
−0.5289 · σ

(b, g)

![dipeptide, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_39A.svg)**g** 39A · 0.0000\
−0.1402 · σ<sup>f</sup>

![dipeptide, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_29A.svg)**b** 29A · 2.0000\
−0.5190 · σ

(c, f)

![dipeptide, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_38A.svg)**f** 38A · 0.0000\
−0.1467 · π

![dipeptide, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_33A.svg)**c** 33A · 2.0000\
−0.3977 · σ

(d, e)

![dipeptide, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_36A.svg)**e** 36A · 0.0000\
−0.1852 · π

![dipeptide, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dipeptide/wb_88_34A.svg)**d** 34A · 2.0000\
−0.3951 · σ

[← dimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-dipeptide) · [DMABN →](https://reksstudio.github.io/main/results/quest/quest6-dmabn/index.md)

## Linked files

[inputs/quest/quest6_dipeptide_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_22.py.txt)

[inputs/quest/quest6_dipeptide_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_44.py.txt)

[inputs/quest/quest6_dipeptide_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_66.py.txt)

[inputs/quest/quest6_dipeptide_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_bh_88.py.txt)

[inputs/quest/quest6_dipeptide_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_22.py.txt)

[inputs/quest/quest6_dipeptide_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_44.py.txt)

[inputs/quest/quest6_dipeptide_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_66.py.txt)

[inputs/quest/quest6_dipeptide_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_m08_88.py.txt)

[inputs/quest/quest6_dipeptide_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_22.py.txt)

[inputs/quest/quest6_dipeptide_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_44.py.txt)

[inputs/quest/quest6_dipeptide_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_66.py.txt)

[inputs/quest/quest6_dipeptide_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_dipeptide_wb_88.py.txt)
