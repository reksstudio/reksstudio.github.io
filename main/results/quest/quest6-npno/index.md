# NPNO — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-npno/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# NPNO

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![NPNO: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_npno.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 4.10 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.873 | −0.226 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.05 |
| | [**(4,4)**](#bh-44) | **3.964** | **−0.136** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [(6,6)](#bh-66) | 6.326 | +2.226 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.34 |
| | [(8,8)](#bh-88) | 5.993 | +1.893 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.34 |
| M08-SO | [(2,2)](#m08-22) | 3.922 | −0.177 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.04 |
| | [**(4,4)**](#m08-44) | **4.006** | **−0.094** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| | [(6,6)](#m08-66) | 6.180 | +2.080 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.23 |
| | [(8,8)](#m08-88) | 5.950 | +1.850 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.28 |
| ωB97X | [**(2,2)**](#wb-22) | **4.156** | **+0.056** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.06 |
| | [(4,4)](#wb-44) | 4.195 | +0.095 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| | [(6,6)](#wb-66) | 6.418 | +2.318 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.35 |
| | [(8,8)](#wb-88) | 6.033 | +1.933 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.34 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_22.py.txt)

(a, b)

![NPNO, BH\&HLYP (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_22_37A.svg)**b** 37A · 0.0004\
−0.1793 · π

![NPNO, BH\&HLYP (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_22_36A.svg)**a** 36A · 1.9996\
−0.3221 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_44.py.txt)

(a, d)

![NPNO, BH\&HLYP (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_44_38A.svg)**d** 38A · 0.0001\
−0.1325 · π

![NPNO, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_44_35A.svg)**a** 35A · 1.9999\
−0.3697 · π

(b, c)

![NPNO, BH\&HLYP (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_44_37A.svg)**c** 37A · 0.0007\
−0.1760 · π

![NPNO, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_44_36A.svg)**b** 36A · 1.9993\
−0.3172 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_66.py.txt)

(a, f)

![NPNO, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_39A.svg)**f** 39A · 0.0000\
−0.1152 · π

![NPNO, BH\&HLYP (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_33A.svg)**a** 33A · 2.0000\
−0.3889 · π

(b, e)

![NPNO, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_38A.svg)**e** 38A · 0.0000\
−0.1197 · π

![NPNO, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_35A.svg)**b** 35A · 2.0000\
−0.3745 · π

(c, d)

![NPNO, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_37A.svg)**d** 37A · 0.0001\
−0.1848 · π

![NPNO, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_66_36A.svg)**c** 36A · 1.9999\
−0.3081 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_88.py.txt)

(a, h)

![NPNO, BH\&HLYP (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_40A.svg)**h** 40A · 0.0000\
−0.0568 · π<sup>f</sup>

![NPNO, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_30A.svg)**a** 30A · 2.0000\
−0.4551 · π

(b, g)

![NPNO, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_39A.svg)**g** 39A · 0.0000\
−0.1370 · π

![NPNO, BH\&HLYP (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_33A.svg)**b** 33A · 2.0000\
−0.4014 · π

(c, f)

![NPNO, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_38A.svg)**f** 38A · 0.0000\
−0.1443 · π

![NPNO, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_35A.svg)**c** 35A · 2.0000\
−0.3874 · π

(d, e)

![NPNO, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_37A.svg)**e** 37A · 0.0001\
−0.1934 · π

![NPNO, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/bh_88_36A.svg)**d** 36A · 1.9999\
−0.3282 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_22.py.txt)

(a, b)

![NPNO, M08-SO (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_22_37A.svg)**b** 37A · 0.0003\
−0.1919 · π

![NPNO, M08-SO (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_22_36A.svg)**a** 36A · 1.9997\
−0.3319 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_44.py.txt)

(a, d)

![NPNO, M08-SO (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_44_38A.svg)**d** 38A · 0.0000\
−0.1505 · π

![NPNO, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_44_35A.svg)**a** 35A · 2.0000\
−0.3835 · π

(b, c)

![NPNO, M08-SO (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_44_37A.svg)**c** 37A · 0.0003\
−0.1893 · π

![NPNO, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_44_36A.svg)**b** 36A · 1.9997\
−0.3295 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_66.py.txt)

(a, f)

![NPNO, M08-SO (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_39A.svg)**f** 39A · 0.0000\
−0.1284 · π

![NPNO, M08-SO (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_33A.svg)**a** 33A · 2.0000\
−0.4008 · π

(b, e)

![NPNO, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_38A.svg)**e** 38A · 0.0000\
−0.1360 · π

![NPNO, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_35A.svg)**b** 35A · 2.0000\
−0.3870 · π

(c, d)

![NPNO, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_37A.svg)**d** 37A · 0.0000\
−0.1978 · π

![NPNO, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_66_36A.svg)**c** 36A · 2.0000\
−0.3208 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_88.py.txt)

(a, h)

![NPNO, M08-SO (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_40A.svg)**h** 40A · 0.0000\
−0.0742 · π<sup>f</sup>

![NPNO, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_30A.svg)**a** 30A · 2.0000\
−0.4681 · π

(b, g)

![NPNO, M08-SO (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_39A.svg)**g** 39A · 0.0000\
−0.1494 · π

![NPNO, M08-SO (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_33A.svg)**b** 33A · 2.0000\
−0.4137 · π

(c, f)

![NPNO, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_38A.svg)**f** 38A · 0.0000\
−0.1607 · π

![NPNO, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_35A.svg)**c** 35A · 2.0000\
−0.4005 · π

(d, e)

![NPNO, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_37A.svg)**e** 37A · 0.0000\
−0.2062 · π

![NPNO, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/m08_88_36A.svg)**d** 36A · 2.0000\
−0.3408 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_22.py.txt)

(a, b)

![NPNO, ωB97X (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_22_37A.svg)**b** 37A · 0.0004\
−0.2162 · π

![NPNO, ωB97X (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_22_36A.svg)**a** 36A · 1.9996\
−0.3592 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_44.py.txt)

(a, d)

![NPNO, ωB97X (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_44_38A.svg)**d** 38A · 0.0001\
−0.1791 · π

![NPNO, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_44_34A.svg)**a** 34A · 1.9999\
−0.4181 · π

(b, c)

![NPNO, ωB97X (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_44_37A.svg)**c** 37A · 0.0005\
−0.2112 · π

![NPNO, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_44_36A.svg)**b** 36A · 1.9995\
−0.3578 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_66.py.txt)

(a, f)

![NPNO, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_39A.svg)**f** 39A · 0.0000\
−0.1498 · π

![NPNO, ωB97X (6,6), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_33A.svg)**a** 33A · 2.0000\
−0.4307 · π

(b, e)

![NPNO, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_38A.svg)**e** 38A · 0.0000\
−0.1643 · π

![NPNO, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_34A.svg)**b** 34A · 2.0000\
−0.4180 · π

(c, d)

![NPNO, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_37A.svg)**d** 37A · 0.0000\
−0.2225 · π

![NPNO, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_66_36A.svg)**c** 36A · 2.0000\
−0.3490 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_88.py.txt)

(a, h)

![NPNO, ωB97X (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_40A.svg)**h** 40A · 0.0000\
−0.0743 · π<sup>f</sup>

![NPNO, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_30A.svg)**a** 30A · 2.0000\
−0.5004 · π

(b, g)

![NPNO, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_39A.svg)**g** 39A · 0.0000\
−0.1729 · π

![NPNO, ωB97X (8,8), S1, orbital 33A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_33A.svg)**b** 33A · 2.0000\
−0.4435 · π

(c, f)

![NPNO, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_38A.svg)**f** 38A · 0.0000\
−0.1891 · π

![NPNO, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_34A.svg)**c** 34A · 2.0000\
−0.4313 · π

(d, e)

![NPNO, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_37A.svg)**e** 37A · 0.0001\
−0.2317 · π

![NPNO, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_npno/wb_88_36A.svg)**d** 36A · 1.9999\
−0.3680 · π

[← nitrodimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-npno) · [phthalazine (QUEST6) →](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md)

## Linked files

[inputs/quest/quest6_npno_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_22.py.txt)

[inputs/quest/quest6_npno_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_44.py.txt)

[inputs/quest/quest6_npno_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_66.py.txt)

[inputs/quest/quest6_npno_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_npno_bh_88.py.txt)

[inputs/quest/quest6_npno_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_22.py.txt)

[inputs/quest/quest6_npno_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_44.py.txt)

[inputs/quest/quest6_npno_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_66.py.txt)

[inputs/quest/quest6_npno_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_npno_m08_88.py.txt)

[inputs/quest/quest6_npno_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_22.py.txt)

[inputs/quest/quest6_npno_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_44.py.txt)

[inputs/quest/quest6_npno_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_66.py.txt)

[inputs/quest/quest6_npno_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_npno_wb_88.py.txt)
