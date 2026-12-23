# benzonitrile — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzonitrile

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![benzonitrile: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzonitrile.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>2</sub> 7.05 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 6.562 | −0.488 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **7.061** | **+0.011** | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 7.207 | +0.157 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 7.082 | +0.032 | A<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 6.759 | −0.291 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **7.082** | **+0.032** | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 7.337 | +0.287 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 7.154 | +0.104 | A<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 6.793 | −0.257 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **7.122** | **+0.072** | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 7.416 | +0.366 | A<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 7.142 | +0.092 | A<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_22.py.txt)

(a, b)

![benzonitrile, BH\&HLYP (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_22_28A.svg)**b** 28A · 0.0000\
−0.1651 · π

![benzonitrile, BH\&HLYP (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_22_22A.svg)**a** 22A · 2.0000\
−0.4391 · σ

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_44.py.txt)

(a, d)

![benzonitrile, BH\&HLYP (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_44_29A.svg)**d** 29A · 0.0011\
−0.1429 · σ

![benzonitrile, BH\&HLYP (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_44_22A.svg)**a** 22A · 1.9989\
−0.4485 · σ

(b, c)

![benzonitrile, BH\&HLYP (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_44_28A.svg)**c** 28A · 0.0001\
−0.1585 · π

![benzonitrile, BH\&HLYP (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_44_26A.svg)**b** 26A · 1.9999\
−0.3428 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_66.py.txt)

(a, f)

![benzonitrile, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_30A.svg)**f** 30A · 0.0002\
−0.0706 · σ

![benzonitrile, BH\&HLYP (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_24A.svg)**a** 24A · 1.9998\
−0.4315 · σ

(b, e)

![benzonitrile, BH\&HLYP (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_28A.svg)**e** 28A · 0.0002\
−0.1808 · π

![benzonitrile, BH\&HLYP (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_27A.svg)**b** 27A · 1.9998\
−0.3269 · π

(c, d)

![benzonitrile, BH\&HLYP (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_29A.svg)**d** 29A · 0.0000\
−0.1656 · π

![benzonitrile, BH\&HLYP (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_66_26A.svg)**c** 26A · 2.0000\
−0.3343 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_88.py.txt)

(a, h)

![benzonitrile, BH\&HLYP (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_31A.svg)**h** 31A · 0.0000\
−0.1061 · π

![benzonitrile, BH\&HLYP (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_23A.svg)**a** 23A · 2.0000\
−0.4495 · π

(b, g)

![benzonitrile, BH\&HLYP (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_29A.svg)**g** 29A · 0.0013\
−0.1862 · σ

![benzonitrile, BH\&HLYP (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_22A.svg)**b** 22A · 1.9987\
−0.4517 · σ

(c, f)

![benzonitrile, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_30A.svg)**f** 30A · 0.0002\
−0.1686 · π

![benzonitrile, BH\&HLYP (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_27A.svg)**c** 27A · 1.9998\
−0.3297 · π

(d, e)

![benzonitrile, BH\&HLYP (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_28A.svg)**e** 28A · 0.0000\
−0.1887 · π

![benzonitrile, BH\&HLYP (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/bh_88_26A.svg)**d** 26A · 2.0000\
−0.3401 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_22.py.txt)

(a, b)

![benzonitrile, M08-SO (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_22_28A.svg)**b** 28A · 0.0000\
−0.1738 · π

![benzonitrile, M08-SO (2,2), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_22_23A.svg)**a** 23A · 2.0000\
−0.4413 · σ

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_44.py.txt)

(a, d)

![benzonitrile, M08-SO (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_44_28A.svg)**d** 28A · 0.0001\
−0.1552 · σ

![benzonitrile, M08-SO (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_44_22A.svg)**a** 22A · 1.9999\
−0.4469 · σ

(b, c)

![benzonitrile, M08-SO (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_44_29A.svg)**c** 29A · 0.0000\
−0.1539 · π

![benzonitrile, M08-SO (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_44_26A.svg)**b** 26A · 2.0000\
−0.3595 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_66.py.txt)

(a, f)

![benzonitrile, M08-SO (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_30A.svg)**f** 30A · 0.0001\
−0.0927 · σ

![benzonitrile, M08-SO (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_24A.svg)**a** 24A · 1.9999\
−0.4385 · σ

(b, e)

![benzonitrile, M08-SO (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_28A.svg)**e** 28A · 0.0000\
−0.1874 · π

![benzonitrile, M08-SO (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_27A.svg)**b** 27A · 2.0000\
−0.3411 · π

(c, d)

![benzonitrile, M08-SO (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_29A.svg)**d** 29A · 0.0000\
−0.1772 · π

![benzonitrile, M08-SO (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_66_26A.svg)**c** 26A · 2.0000\
−0.3521 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS22 (b→e); triplet configuration T_PPS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_88.py.txt)

(a, h)

![benzonitrile, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_31A.svg)**h** 31A · 0.0000\
−0.1172 · π

![benzonitrile, M08-SO (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_23A.svg)**a** 23A · 2.0000\
−0.4636 · π

(b, g)

![benzonitrile, M08-SO (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_29A.svg)**g** 29A · 0.0002\
−0.1898 · σ

![benzonitrile, M08-SO (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_22A.svg)**b** 22A · 1.9998\
−0.4654 · σ

(c, f)

![benzonitrile, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_30A.svg)**f** 30A · 0.0000\
−0.1797 · π

![benzonitrile, M08-SO (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_27A.svg)**c** 27A · 2.0000\
−0.3376 · π

(d, e)

![benzonitrile, M08-SO (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_28A.svg)**e** 28A · 0.0000\
−0.1915 · π

![benzonitrile, M08-SO (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/m08_88_26A.svg)**d** 26A · 2.0000\
−0.3512 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_22.py.txt)

(a, b)

![benzonitrile, ωB97X (2,2), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_22_28A.svg)**b** 28A · 0.0000\
−0.2047 · π

![benzonitrile, ωB97X (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_22_22A.svg)**a** 22A · 2.0000\
−0.4830 · σ

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_44.py.txt)

(a, d)

![benzonitrile, ωB97X (4,4), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_44_28A.svg)**d** 28A · 0.0002\
−0.1873 · σ

![benzonitrile, ωB97X (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_44_22A.svg)**a** 22A · 1.9998\
−0.4837 · σ

(b, c)

![benzonitrile, ωB97X (4,4), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_44_29A.svg)**c** 29A · 0.0000\
−0.1824 · π

![benzonitrile, ωB97X (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_44_26A.svg)**b** 26A · 2.0000\
−0.3912 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_66.py.txt)

(a, f)

![benzonitrile, ωB97X (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_30A.svg)**f** 30A · 0.0001\
−0.1247 · σ

![benzonitrile, ωB97X (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_23A.svg)**a** 23A · 1.9999\
−0.4760 · σ

(b, e)

![benzonitrile, ωB97X (6,6), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_28A.svg)**e** 28A · 0.0001\
−0.2234 · π

![benzonitrile, ωB97X (6,6), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_27A.svg)**b** 27A · 1.9999\
−0.3765 · π

(c, d)

![benzonitrile, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_29A.svg)**d** 29A · 0.0000\
−0.2059 · π

![benzonitrile, ωB97X (6,6), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_66_26A.svg)**c** 26A · 2.0000\
−0.3834 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS22 (b→e); triplet configuration T_PPS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_88.py.txt)

(a, h)

![benzonitrile, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_31A.svg)**h** 31A · 0.0000\
−0.1459 · π

![benzonitrile, ωB97X (8,8), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_23A.svg)**a** 23A · 2.0000\
−0.4981 · π

(b, g)

![benzonitrile, ωB97X (8,8), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_29A.svg)**g** 29A · 0.0003\
−0.2217 · σ

![benzonitrile, ωB97X (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_22A.svg)**b** 22A · 1.9997\
−0.5034 · σ

(c, f)

![benzonitrile, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_30A.svg)**f** 30A · 0.0001\
−0.2114 · π

![benzonitrile, ωB97X (8,8), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_27A.svg)**c** 27A · 1.9999\
−0.3736 · π

(d, e)

![benzonitrile, ωB97X (8,8), S1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_28A.svg)**e** 28A · 0.0000\
−0.2225 · π

![benzonitrile, ωB97X (8,8), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest6_benzonitrile/wb_88_26A.svg)**d** 26A · 2.0000\
−0.3845 · π

[← azulene (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-benzonitrile) · [benzothiadiazole (QUEST6) →](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md)

## Linked files

[inputs/quest/quest6_benzonitrile_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_22.py.txt)

[inputs/quest/quest6_benzonitrile_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_44.py.txt)

[inputs/quest/quest6_benzonitrile_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_66.py.txt)

[inputs/quest/quest6_benzonitrile_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_bh_88.py.txt)

[inputs/quest/quest6_benzonitrile_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_22.py.txt)

[inputs/quest/quest6_benzonitrile_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_44.py.txt)

[inputs/quest/quest6_benzonitrile_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_66.py.txt)

[inputs/quest/quest6_benzonitrile_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_m08_88.py.txt)

[inputs/quest/quest6_benzonitrile_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_22.py.txt)

[inputs/quest/quest6_benzonitrile_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_44.py.txt)

[inputs/quest/quest6_benzonitrile_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_66.py.txt)

[inputs/quest/quest6_benzonitrile_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzonitrile_wb_88.py.txt)
