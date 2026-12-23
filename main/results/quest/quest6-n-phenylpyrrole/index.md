# N-phenylpyrrole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# N-phenylpyrrole

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![N-phenylpyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_n-phenylpyrrole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: B<sub>2</sub> 5.32 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.409 | +0.089 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.22 |
| | [**(4,4)**](#bh-44) | **5.373** | **+0.053** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.17 |
| | [(6,6)](#bh-66) | 5.087 | −0.233 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.42 |
| | [(8,8)](#bh-88) | 5.744 | +0.424 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.19 |
| M08-SO | [**(2,2)**](#m08-22) | **5.308** | **−0.012** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.22 |
| | [(4,4)](#m08-44) | 5.285 | −0.035 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.05 |
| | [(6,6)](#m08-66) | 5.405 | +0.085 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.22 |
| | [(8,8)](#m08-88) | 5.520 | +0.200 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.18 |
| ωB97X | [(2,2)](#wb-22) | 5.528 | +0.208 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.21 |
| | [(4,4)](#wb-44) | 5.787 | +0.467 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.33 |
| | [**(6,6)**](#wb-66) | **5.209** | **−0.111** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.44 |
| | [(8,8)](#wb-88) | 5.854 | +0.534 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.21 |

### S2 {#s2}

TBE: A<sub>1</sub> 5.85 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 7.462 | +1.612 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.13 |
| | [(4,4)](#bh-44-s2) | 5.383 | −0.467 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.17 |
| | [**(6,6)**](#bh-66) | **5.771** | **−0.079** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.60 |
| | [(8,8)](#bh-88) | 6.770 | +0.920 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.35 |
| M08-SO | [(2,2)](#m08-22-s2) | 7.253 | +1.403 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.15 |
| | [**(4,4)**](#m08-44) | **5.858** | **+0.008** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.31 |
| | [(6,6)](#m08-66) | 6.849 | +0.999 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.60 |
| | [(8,8)](#m08-88) | 6.625 | +0.775 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.24 |
| ωB97X | [(2,2)](#wb-22-s2) | 7.789 | +1.939 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.16 |
| | [(4,4)](#wb-44) | 5.629 | −0.221 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.18 |
| | [**(6,6)**](#wb-66-s2) | **5.892** | **+0.042** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.65 |
| | [(8,8)](#wb-88) | 6.911 | +1.061 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.20 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_22.py.txt)

(a, b)

![N-phenylpyrrole, BH\&HLYP (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_22_39A.svg)**b** 39A · 0.0000\
−0.0779 · π

![N-phenylpyrrole, BH\&HLYP (2,2), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_22_38A.svg)**a** 38A · 2.0000\
−0.2726 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_22_S2.py.txt)

(a, b)

![N-phenylpyrrole, BH\&HLYP (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_22_S2_39A.svg)**b** 39A · 0.0000\
−0.0834 · π

![N-phenylpyrrole, BH\&HLYP (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_22_S2_35A.svg)**a** 35A · 2.0000\
−0.3473 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_44.py.txt)

(a, d)

![N-phenylpyrrole, BH\&HLYP (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_40A.svg)**d** 40A · 0.0000\
−0.0653 · π

![N-phenylpyrrole, BH\&HLYP (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_37A.svg)**a** 37A · 2.0000\
−0.2876 · π

(b, c)

![N-phenylpyrrole, BH\&HLYP (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_39A.svg)**c** 39A · 0.0000\
−0.0860 · π

![N-phenylpyrrole, BH\&HLYP (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_38A.svg)**b** 38A · 2.0000\
−0.2679 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_44_S2.py.txt)

(a, d)

![N-phenylpyrrole, BH\&HLYP (4,4), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_S2_39A.svg)**d** 39A · 0.0000\
−0.0877 · π

![N-phenylpyrrole, BH\&HLYP (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_S2_37A.svg)**a** 37A · 2.0000\
−0.2785 · π

(b, c)

![N-phenylpyrrole, BH\&HLYP (4,4), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_S2_40A.svg)**c** 40A · 0.0000\
−0.0860 · π

![N-phenylpyrrole, BH\&HLYP (4,4), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_44_S2_38A.svg)**b** 38A · 2.0000\
−0.2781 · π

### BH\&HLYP, (6,6)

S1, **S2**

SA: PPS1, OSS2 (b→e), OSS8 (b→f); triplet configuration T_PPS8 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_66.py.txt)

(a, f)

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_40A.svg)**f** 40A · 0.0000\
−0.0706 · π

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_37A.svg)**a** 37A · 2.0000\
−0.2821 · π

(b, e)

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_41A.svg)**e** 41A · 0.0000\
−0.0474 · π

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_36A.svg)**b** 36A · 2.0000\
−0.3153 · π

(c, d)

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_39A.svg)**d** 39A · 0.0000\
−0.1710 · π

![N-phenylpyrrole, BH\&HLYP (6,6), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_66_38A.svg)**c** 38A · 2.0000\
−0.2690 · π

### BH\&HLYP, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_88.py.txt)

(a, h)

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_42A.svg)**h** 42A · 0.0000\
−0.0121 · π

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_35A.svg)**a** 35A · 2.0000\
−0.3491 · π

(b, g)

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_40A.svg)**g** 40A · 0.0001\
−0.0841 · π

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_36A.svg)**b** 36A · 1.9999\
−0.3114 · π

(c, f)

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_41A.svg)**f** 41A · 0.0000\
−0.0470 · π

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_37A.svg)**c** 37A · 2.0000\
−0.2731 · π

(d, e)

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_39A.svg)**e** 39A · 0.0000\
−0.0878 · π

![N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/bh_88_38A.svg)**d** 38A · 2.0000\
−0.2709 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_22.py.txt)

(a, b)

![N-phenylpyrrole, M08-SO (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_22_39A.svg)**b** 39A · 0.0000\
−0.0939 · π

![N-phenylpyrrole, M08-SO (2,2), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_22_38A.svg)**a** 38A · 2.0000\
−0.2881 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_22_S2.py.txt)

(a, b)

![N-phenylpyrrole, M08-SO (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_22_S2_39A.svg)**b** 39A · 0.0000\
−0.1016 · π

![N-phenylpyrrole, M08-SO (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_22_S2_35A.svg)**a** 35A · 2.0000\
−0.3625 · π

### M08-SO, (4,4)

S1, **S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_44.py.txt)

(a, d)

![N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_44_39A.svg)**d** 39A · 0.0000\
−0.1060 · π

![N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_44_37A.svg)**a** 37A · 2.0000\
−0.2942 · π

(b, c)

![N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_44_40A.svg)**c** 40A · 0.0000\
−0.1041 · π

![N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_44_38A.svg)**b** 38A · 2.0000\
−0.2937 · π

### M08-SO, (6,6)

S1, S2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_66.py.txt)

(a, f)

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_40A.svg)**f** 40A · 0.0000\
−0.1015 · π

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_36A.svg)**a** 36A · 2.0000\
−0.3219 · π

(b, e)

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_41A.svg)**e** 41A · 0.0000\
−0.0588 · π

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_37A.svg)**b** 37A · 2.0000\
−0.2884 · π

(c, d)

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_39A.svg)**d** 39A · 0.0000\
−0.1055 · π

![N-phenylpyrrole, M08-SO (6,6), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_66_38A.svg)**c** 38A · 2.0000\
−0.2868 · π

### M08-SO, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_88.py.txt)

(a, h)

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_43A.svg)**h** 43A · 0.0000\
−0.0312 · π

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_35A.svg)**a** 35A · 2.0000\
−0.3647 · π

(b, g)

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_40A.svg)**g** 40A · 0.0000\
−0.1032 · π

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_36A.svg)**b** 36A · 2.0000\
−0.3278 · π

(c, f)

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_41A.svg)**f** 41A · 0.0000\
−0.0646 · π

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_37A.svg)**c** 37A · 2.0000\
−0.2884 · π

(d, e)

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_39A.svg)**e** 39A · 0.0000\
−0.1068 · π

![N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/m08_88_38A.svg)**d** 38A · 2.0000\
−0.2866 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_22.py.txt)

(a, b)

![N-phenylpyrrole, ωB97X (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_22_39A.svg)**b** 39A · 0.0000\
−0.1243 · π

![N-phenylpyrrole, ωB97X (2,2), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_22_38A.svg)**a** 38A · 2.0000\
−0.3225 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_22_S2.py.txt)

(a, b)

![N-phenylpyrrole, ωB97X (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_22_S2_39A.svg)**b** 39A · 0.0000\
−0.1239 · π

![N-phenylpyrrole, ωB97X (2,2), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_22_S2_35A.svg)**a** 35A · 2.0000\
−0.3995 · π

### ωB97X, (4,4)

S1, S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_44.py.txt)

(a, d)

![N-phenylpyrrole, ωB97X (4,4), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_44_40A.svg)**d** 40A · 0.0000\
−0.1289 · π

![N-phenylpyrrole, ωB97X (4,4), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_44_37A.svg)**a** 37A · 2.0000\
−0.3282 · π

(b, c)

![N-phenylpyrrole, ωB97X (4,4), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_44_39A.svg)**c** 39A · 0.0000\
−0.1290 · π

![N-phenylpyrrole, ωB97X (4,4), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_44_38A.svg)**b** 38A · 2.0000\
−0.3282 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS8 (b→f); triplet configuration T_PPS8 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_66.py.txt)

(a, f)

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_41A.svg)**f** 41A · 0.0000\
−0.1078 · π

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_37A.svg)**a** 37A · 2.0000\
−0.3255 · π

(b, e)

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_40A.svg)**e** 40A · 0.0000\
−0.1248 · π

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_36A.svg)**b** 36A · 2.0000\
−0.3649 · π

(c, d)

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_39A.svg)**d** 39A · 0.0000\
−0.2054 · π

![N-phenylpyrrole, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_38A.svg)**c** 38A · 2.0000\
−0.3176 · π

**S2**

SA: PPS1, OSS2 (b→e), OSS5 (b→d), OSS8 (b→f); triplet configuration T_PPS8 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_66_S2.py.txt)

(a, f)

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_40A.svg)**f** 40A · 0.0000\
−0.1129 · π

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_37A.svg)**a** 37A · 2.0000\
−0.3333 · π

(b, e)

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_41A.svg)**e** 41A · 0.0000\
−0.0807 · π

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_36A.svg)**b** 36A · 2.0000\
−0.3604 · π

(c, d)

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_39A.svg)**d** 39A · 0.0000\
−0.1582 · π

![N-phenylpyrrole, ωB97X (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_66_S2_38A.svg)**c** 38A · 2.0000\
−0.3146 · π

### ωB97X, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_88.py.txt)

(a, h)

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_42A.svg)**h** 42A · 0.0000\
−0.0474 · π

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_35A.svg)**a** 35A · 2.0000\
−0.3978 · π

(b, g)

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_39A.svg)**g** 39A · 0.0001\
−0.1293 · π

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_36A.svg)**b** 36A · 1.9999\
−0.3621 · π

(c, f)

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_41A.svg)**f** 41A · 0.0000\
−0.0773 · π

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_37A.svg)**c** 37A · 2.0000\
−0.3211 · π

(d, e)

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_40A.svg)**e** 40A · 0.0000\
−0.1263 · π

![N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_n-phenylpyrrole/wb_88_38A.svg)**d** 38A · 2.0000\
−0.3154 · π

[← DMABN](https://reksstudio.github.io/main/results/quest/quest6-dmabn/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-n-phenylpyrrole) · [nitroaniline →](https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/index.md)

## Linked files

[inputs/quest/quest6_n-phenylpyrrole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_22.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_22_S2.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_44.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_44_S2.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_66.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_bh_88.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_22.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_22_S2.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_44.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_66.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_m08_88.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_22.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_22_S2.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_44.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_66.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_66_S2.py.txt)

[inputs/quest/quest6_n-phenylpyrrole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_n-phenylpyrrole_wb_88.py.txt)
