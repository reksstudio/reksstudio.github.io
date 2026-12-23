# DMABN — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-dmabn/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# DMABN

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [Orbitals](#orbitals)

![DMABN: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dmabn.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 20° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: A<sub>1</sub> 4.86 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.123 | +0.263 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| | [(4,4)](#bh-44) | 4.978 | +0.118 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.11 |
| | [**(6,6)**](#bh-66) | **4.853** | **−0.007** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.16 |
| | [(8,8)](#bh-88) | 4.801 | −0.059 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.18 |
| M08-SO | [(2,2)](#m08-22) | 4.989 | +0.129 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [**(4,4)**](#m08-44) | **4.864** | **+0.004** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [(6,6)](#m08-66) | 4.736 | −0.124 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.12 |
| | [(8,8)](#m08-88) | 4.783 | −0.077 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.08 |
| ωB97X | [(2,2)](#wb-22) | 5.293 | +0.433 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.09 |
| | [(4,4)](#wb-44) | 5.106 | +0.246 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |
| | [**(6,6)**](#wb-66) | **4.988** | **+0.128** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.13 |
| | [(8,8)](#wb-88) | 5.022 | +0.162 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.10 |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_22.py.txt)

(a, b)

![DMABN, BH\&HLYP (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_22_40A.svg)**b** 40A · 0.0000\
−0.0903 · π

![DMABN, BH\&HLYP (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_22_39A.svg)**a** 39A · 2.0000\
−0.2607 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_44.py.txt)

(a, d)

![DMABN, BH\&HLYP (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_44_40A.svg)**d** 40A · 0.0001\
−0.1087 · π

![DMABN, BH\&HLYP (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_44_38A.svg)**a** 38A · 1.9999\
−0.3220 · π

(b, c)

![DMABN, BH\&HLYP (4,4), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_44_41A.svg)**c** 41A · 0.0000\
−0.0981 · π

![DMABN, BH\&HLYP (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_44_39A.svg)**b** 39A · 2.0000\
−0.2655 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_66.py.txt)

(a, f)

![DMABN, BH\&HLYP (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_41A.svg)**f** 41A · 0.0000\
−0.0966 · π

![DMABN, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_37A.svg)**a** 37A · 2.0000\
−0.3597 · π

(b, e)

![DMABN, BH\&HLYP (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_40A.svg)**e** 40A · 0.0001\
−0.0986 · π

![DMABN, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_38A.svg)**b** 38A · 1.9999\
−0.3194 · π

(c, d)

![DMABN, BH\&HLYP (6,6), S1, orbital 44A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_44A.svg)**d** 44A · 0.0000\
0.0038 · π

![DMABN, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_66_39A.svg)**c** 39A · 2.0000\
−0.2635 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_88.py.txt)

(a, h)

![DMABN, BH\&HLYP (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_43A.svg)**h** 43A · 0.0000\
−0.0011 · π

![DMABN, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_35A.svg)**a** 35A · 2.0000\
−0.4129 · π

(b, g)

![DMABN, BH\&HLYP (8,8), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_41A.svg)**g** 41A · 0.0000\
−0.0987 · π

![DMABN, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_37A.svg)**b** 37A · 2.0000\
−0.3642 · π

(c, f)

![DMABN, BH\&HLYP (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_40A.svg)**f** 40A · 0.0001\
−0.1048 · π

![DMABN, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_38A.svg)**c** 38A · 1.9999\
−0.3211 · π

(d, e)

![DMABN, BH\&HLYP (8,8), S1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_55A.svg)**e** 55A · 0.0000\
0.0674 · π

![DMABN, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/bh_88_39A.svg)**d** 39A · 2.0000\
−0.2658 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_22.py.txt)

(a, b)

![DMABN, M08-SO (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_22_40A.svg)**b** 40A · 0.0000\
−0.1061 · π

![DMABN, M08-SO (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_22_39A.svg)**a** 39A · 2.0000\
−0.2741 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_44.py.txt)

(a, d)

![DMABN, M08-SO (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_44_40A.svg)**d** 40A · 0.0000\
−0.1084 · π

![DMABN, M08-SO (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_44_38A.svg)**a** 38A · 2.0000\
−0.3317 · π

(b, c)

![DMABN, M08-SO (4,4), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_44_41A.svg)**c** 41A · 0.0000\
−0.1083 · π

![DMABN, M08-SO (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_44_39A.svg)**b** 39A · 2.0000\
−0.2773 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_66.py.txt)

(a, f)

![DMABN, M08-SO (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_41A.svg)**f** 41A · 0.0000\
−0.1144 · π

![DMABN, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_37A.svg)**a** 37A · 2.0000\
−0.3743 · π

(b, e)

![DMABN, M08-SO (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_40A.svg)**e** 40A · 0.0000\
−0.1195 · π

![DMABN, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_38A.svg)**b** 38A · 2.0000\
−0.3356 · π

(c, d)

![DMABN, M08-SO (6,6), S1, orbital 46A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_46A.svg)**d** 46A · 0.0000\
−0.0156 · π

![DMABN, M08-SO (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_66_39A.svg)**c** 39A · 2.0000\
−0.2779 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_88.py.txt)

(a, h)

![DMABN, M08-SO (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_42A.svg)**h** 42A · 0.0000\
−0.0689 · π<sup>f</sup>

![DMABN, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_37A.svg)**a** 37A · 2.0000\
−0.3778 · π

(b, g)

![DMABN, M08-SO (8,8), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_41A.svg)**g** 41A · 0.0000\
−0.1187 · π

![DMABN, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_35A.svg)**b** 35A · 2.0000\
−0.4407 · π

(c, f)

![DMABN, M08-SO (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_40A.svg)**f** 40A · 0.0000\
−0.1348 · π

![DMABN, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_38A.svg)**c** 38A · 2.0000\
−0.3459 · π

(d, e)

![DMABN, M08-SO (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_43A.svg)**e** 43A · 0.0000\
−0.0546 · π

![DMABN, M08-SO (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/m08_88_39A.svg)**d** 39A · 2.0000\
−0.2868 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_22.py.txt)

(a, b)

![DMABN, ωB97X (2,2), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_22_40A.svg)**b** 40A · 0.0000\
−0.1316 · π

![DMABN, ωB97X (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_22_39A.svg)**a** 39A · 2.0000\
−0.3049 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_44.py.txt)

(a, d)

![DMABN, ωB97X (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_44_40A.svg)**d** 40A · 0.0001\
−0.1357 · π

![DMABN, ωB97X (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_44_38A.svg)**a** 38A · 1.9999\
−0.3667 · π

(b, c)

![DMABN, ωB97X (4,4), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_44_41A.svg)**c** 41A · 0.0000\
−0.1322 · π

![DMABN, ωB97X (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_44_39A.svg)**b** 39A · 2.0000\
−0.3083 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_66.py.txt)

(a, f)

![DMABN, ωB97X (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_41A.svg)**f** 41A · 0.0000\
−0.1387 · π

![DMABN, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_37A.svg)**a** 37A · 2.0000\
−0.4063 · π

(b, e)

![DMABN, ωB97X (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_40A.svg)**e** 40A · 0.0001\
−0.1445 · π

![DMABN, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_38A.svg)**b** 38A · 1.9999\
−0.3686 · π

(c, d)

![DMABN, ωB97X (6,6), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_42A.svg)**d** 42A · 0.0000\
−0.0240 · π

![DMABN, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_66_39A.svg)**c** 39A · 2.0000\
−0.3069 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_88.py.txt)

(a, h)

![DMABN, ωB97X (8,8), S1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_42A.svg)**h** 42A · 0.0000\
−0.0713 · π<sup>f</sup>

![DMABN, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_37A.svg)**a** 37A · 2.0000\
−0.4108 · π

(b, g)

![DMABN, ωB97X (8,8), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_41A.svg)**g** 41A · 0.0000\
−0.1437 · π

![DMABN, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_34A.svg)**b** 34A · 2.0000\
−0.4767 · π

(c, f)

![DMABN, ωB97X (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_40A.svg)**f** 40A · 0.0001\
−0.1615 · π

![DMABN, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_38A.svg)**c** 38A · 1.9999\
−0.3820 · π

(d, e)

![DMABN, ωB97X (8,8), S1, orbital 43A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_43A.svg)**e** 43A · 0.0000\
−0.0692 · π

![DMABN, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_dmabn/wb_88_39A.svg)**d** 39A · 2.0000\
−0.3187 · π

[← dipeptide](https://reksstudio.github.io/main/results/quest/quest6-dipeptide/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-dmabn) · [N-phenylpyrrole →](https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/index.md)

## Linked files

[inputs/quest/quest6_dmabn_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_22.py.txt)

[inputs/quest/quest6_dmabn_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_44.py.txt)

[inputs/quest/quest6_dmabn_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_66.py.txt)

[inputs/quest/quest6_dmabn_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_bh_88.py.txt)

[inputs/quest/quest6_dmabn_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_22.py.txt)

[inputs/quest/quest6_dmabn_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_44.py.txt)

[inputs/quest/quest6_dmabn_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_66.py.txt)

[inputs/quest/quest6_dmabn_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_m08_88.py.txt)

[inputs/quest/quest6_dmabn_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_22.py.txt)

[inputs/quest/quest6_dmabn_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_44.py.txt)

[inputs/quest/quest6_dmabn_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_66.py.txt)

[inputs/quest/quest6_dmabn_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_dmabn_wb_88.py.txt)
