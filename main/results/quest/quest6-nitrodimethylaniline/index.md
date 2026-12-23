# nitrodimethylaniline — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# nitrodimethylaniline

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![nitrodimethylaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitrodimethylaniline.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 4.14 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.089 | −0.051 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.23 |
| | [**(4,4)**](#bh-44) | **4.163** | **+0.023** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.22 |
| | [(6,6)](#bh-66) | 3.721 | −0.419 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.34 |
| | [(8,8)](#bh-88) | 3.952 | −0.188 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.31 |
| M08-SO | [(2,2)](#m08-22) | 4.148 | +0.008 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.19 |
| | [**(4,4)**](#m08-44) | **4.147** | **+0.007** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.20 |
| | [(6,6)](#m08-66) | 3.793 | −0.347 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.29 |
| | [(8,8)](#m08-88) | 3.986 | −0.154 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.22 |
| ωB97X | [(2,2)](#wb-22) | 4.437 | +0.297 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.20 |
| | [(4,4)](#wb-44) | 4.384 | +0.244 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.21 |
| | [(6,6)](#wb-66) | 4.016 | −0.124 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.33 |
| | [**(8,8)**](#wb-88) | **4.188** | **+0.048** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.26 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_22.py.txt)

(a, b)

![nitrodimethylaniline, BH\&HLYP (2,2), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_22_45A.svg)**b** 45A · 0.0000\
−0.1194 · π

![nitrodimethylaniline, BH\&HLYP (2,2), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_22_44A.svg)**a** 44A · 2.0000\
−0.2768 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_44.py.txt)

(a, d)

![nitrodimethylaniline, BH\&HLYP (4,4), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_44_46A.svg)**d** 46A · 0.0001\
−0.1150 · π

![nitrodimethylaniline, BH\&HLYP (4,4), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_44_43A.svg)**a** 43A · 1.9999\
−0.3292 · π

(b, c)

![nitrodimethylaniline, BH\&HLYP (4,4), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_44_45A.svg)**c** 45A · 0.0000\
−0.1248 · π

![nitrodimethylaniline, BH\&HLYP (4,4), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_44_44A.svg)**b** 44A · 2.0000\
−0.2781 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_66.py.txt)

(a, f)

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_45A.svg)**f** 45A · 0.0000\
−0.2016 · π

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_39A.svg)**a** 39A · 2.0000\
−0.3995 · π

(b, e)

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_46A.svg)**e** 46A · 0.0000\
−0.1490 · π

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_42A.svg)**b** 42A · 2.0000\
−0.3349 · π

(c, d)

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_47A.svg)**d** 47A · 0.0000\
−0.0568 · π

![nitrodimethylaniline, BH\&HLYP (6,6), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_66_44A.svg)**c** 44A · 2.0000\
−0.2880 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_88.py.txt)

(a, h)

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_45A.svg)**h** 45A · 0.0000\
−0.1400 · π

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_40A.svg)**a** 40A · 2.0000\
−0.3854 · π

(b, g)

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_47A.svg)**g** 47A · 0.0000\
−0.0729 · π

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_42A.svg)**b** 42A · 2.0000\
−0.3525 · π

(c, f)

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_46A.svg)**f** 46A · 0.0000\
−0.1021 · π

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_43A.svg)**c** 43A · 2.0000\
−0.3367 · π

(d, e)

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 49A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_49A.svg)**e** 49A · 0.0000\
−0.0014 · π<sup>f</sup>

![nitrodimethylaniline, BH\&HLYP (8,8), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/bh_88_44A.svg)**d** 44A · 2.0000\
−0.2724 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_22.py.txt)

(a, b)

![nitrodimethylaniline, M08-SO (2,2), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_22_45A.svg)**b** 45A · 0.0000\
−0.1331 · π

![nitrodimethylaniline, M08-SO (2,2), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_22_44A.svg)**a** 44A · 2.0000\
−0.2885 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_44.py.txt)

(a, d)

![nitrodimethylaniline, M08-SO (4,4), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_44_46A.svg)**d** 46A · 0.0000\
−0.1113 · π

![nitrodimethylaniline, M08-SO (4,4), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_44_43A.svg)**a** 43A · 2.0000\
−0.3377 · π

(b, c)

![nitrodimethylaniline, M08-SO (4,4), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_44_45A.svg)**c** 45A · 0.0000\
−0.1326 · π

![nitrodimethylaniline, M08-SO (4,4), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_44_44A.svg)**b** 44A · 2.0000\
−0.2893 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_66.py.txt)

(a, f)

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_45A.svg)**f** 45A · 0.0000\
−0.2093 · π

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_39A.svg)**a** 39A · 2.0000\
−0.4156 · π

(b, e)

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_46A.svg)**e** 46A · 0.0000\
−0.1659 · π

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_42A.svg)**b** 42A · 2.0000\
−0.3534 · π

(c, d)

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_47A.svg)**d** 47A · 0.0000\
−0.0721 · π

![nitrodimethylaniline, M08-SO (6,6), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_66_44A.svg)**c** 44A · 2.0000\
−0.2956 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_88.py.txt)

(a, h)

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_45A.svg)**h** 45A · 0.0000\
−0.1506 · π

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_39A.svg)**a** 39A · 2.0000\
−0.3970 · π

(b, g)

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_47A.svg)**g** 47A · 0.0000\
−0.0805 · π

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_42A.svg)**b** 42A · 2.0000\
−0.3620 · π

(c, f)

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_46A.svg)**f** 46A · 0.0000\
−0.1092 · π

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_43A.svg)**c** 43A · 2.0000\
−0.3454 · π

(d, e)

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 60A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_60A.svg)**e** 60A · 0.0000\
0.0340 · π

![nitrodimethylaniline, M08-SO (8,8), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/m08_88_44A.svg)**d** 44A · 2.0000\
−0.2835 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_22.py.txt)

(a, b)

![nitrodimethylaniline, ωB97X (2,2), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_22_45A.svg)**b** 45A · 0.0000\
−0.1557 · π

![nitrodimethylaniline, ωB97X (2,2), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_22_44A.svg)**a** 44A · 2.0000\
−0.3191 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_44.py.txt)

(a, d)

![nitrodimethylaniline, ωB97X (4,4), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_44_46A.svg)**d** 46A · 0.0001\
−0.1384 · π

![nitrodimethylaniline, ωB97X (4,4), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_44_42A.svg)**a** 42A · 1.9999\
−0.3719 · π

(b, c)

![nitrodimethylaniline, ωB97X (4,4), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_44_45A.svg)**c** 45A · 0.0000\
−0.1538 · π

![nitrodimethylaniline, ωB97X (4,4), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_44_44A.svg)**b** 44A · 2.0000\
−0.3199 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_66.py.txt)

(a, f)

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_45A.svg)**f** 45A · 0.0000\
−0.2370 · π

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_39A.svg)**a** 39A · 2.0000\
−0.4499 · π

(b, e)

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_46A.svg)**e** 46A · 0.0000\
−0.1957 · π

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_41A.svg)**b** 41A · 2.0000\
−0.3847 · π

(c, d)

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_47A.svg)**d** 47A · 0.0000\
−0.0935 · π

![nitrodimethylaniline, ωB97X (6,6), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_66_44A.svg)**c** 44A · 2.0000\
−0.3261 · π

### ωB97X, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS26 (b→h), OSS2 (b→g), OSS59 (c→h), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_88.py.txt)

(a, h)

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 45A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_45A.svg)**h** 45A · 0.0000\
−0.1813 · π

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_39A.svg)**a** 39A · 2.0000\
−0.4323 · π

(b, g)

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 47A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_47A.svg)**g** 47A · 0.0000\
−0.1111 · π

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_42A.svg)**b** 42A · 2.0000\
−0.3966 · π

(c, f)

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_46A.svg)**f** 46A · 0.0000\
−0.1470 · π

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_43A.svg)**c** 43A · 2.0000\
−0.3815 · π

(d, e)

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 48A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_48A.svg)**e** 48A · 0.0000\
−0.0332 · π<sup>f</sup>

![nitrodimethylaniline, ωB97X (8,8), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_nitrodimethylaniline/wb_88_44A.svg)**d** 44A · 2.0000\
−0.3154 · π

[← nitrobenzene](https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-nitrodimethylaniline) · [NPNO →](https://reksstudio.github.io/main/results/quest/quest6-npno/index.md)

## Linked files

[inputs/quest/quest6_nitrodimethylaniline_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_22.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_44.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_66.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_bh_88.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_22.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_44.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_66.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_m08_88.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_22.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_44.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_66.py.txt)

[inputs/quest/quest6_nitrodimethylaniline_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_nitrodimethylaniline_wb_88.py.txt)
