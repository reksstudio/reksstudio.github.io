# benzothiadiazole (QUEST6) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzothiadiazole

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[benzothiadiazole in QUEST7](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md): S1, S2, T1 and T2.

[S1](#s1) · [Orbitals](#orbitals)

![benzothiadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzothiadiazole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 4.29 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.335** | **+0.045** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.557 | +0.267 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.554 | +0.264 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.579 | +0.289 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.233** | **−0.057** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.466 | +0.176 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.398 | +0.108 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.380 | +0.090 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.418** | **+0.128** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.601 | +0.311 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.593 | +0.303 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.604 | +0.314 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22.py.txt)

(a, b)

![benzothiadiazole, BH\&HLYP (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_36A.svg)**b** 36A · 0.0002\
−0.1532 · π

![benzothiadiazole, BH\&HLYP (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_35A.svg)**a** 35A · 1.9998\
−0.2952 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44.py.txt)

(a, d)

![benzothiadiazole, BH\&HLYP (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_37A.svg)**d** 37A · 0.0000\
−0.0967 · π

![benzothiadiazole, BH\&HLYP (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_34A.svg)**a** 34A · 2.0000\
−0.3188 · π

(b, c)

![benzothiadiazole, BH\&HLYP (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_36A.svg)**c** 36A · 0.0002\
−0.1622 · π

![benzothiadiazole, BH\&HLYP (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_35A.svg)**b** 35A · 1.9998\
−0.2954 · π

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66.py.txt)

(a, f)

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0797 · π

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_30A.svg)**a** 30A · 2.0000\
−0.4212 · π

(b, e)

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_36A.svg)**e** 36A · 0.0000\
−0.1622 · π

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_34A.svg)**b** 34A · 2.0000\
−0.3171 · π

(c, d)

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_38A.svg)**d** 38A · 0.0000\
−0.0663 · π

![benzothiadiazole, BH\&HLYP (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_35A.svg)**c** 35A · 2.0000\
−0.2945 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88.py.txt)

(a, h)

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_39A.svg)**h** 39A · 0.0000\
−0.0143 · π<sup>f</sup>

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_30A.svg)**a** 30A · 2.0000\
−0.4282 · π

(b, g)

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_37A.svg)**g** 37A · 0.0000\
−0.1103 · π

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_32A.svg)**b** 32A · 2.0000\
−0.4051 · π

(c, f)

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_38A.svg)**f** 38A · 0.0000\
−0.0946 · π

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_34A.svg)**c** 34A · 2.0000\
−0.3338 · π

(d, e)

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_36A.svg)**e** 36A · 0.0002\
−0.1670 · π

![benzothiadiazole, BH\&HLYP (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_35A.svg)**d** 35A · 1.9998\
−0.3071 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22.py.txt)

(a, b)

![benzothiadiazole, M08-SO (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_36A.svg)**b** 36A · 0.0000\
−0.1685 · π

![benzothiadiazole, M08-SO (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_35A.svg)**a** 35A · 2.0000\
−0.3093 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44.py.txt)

(a, d)

![benzothiadiazole, M08-SO (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_37A.svg)**d** 37A · 0.0000\
−0.1154 · π

![benzothiadiazole, M08-SO (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_34A.svg)**a** 34A · 2.0000\
−0.3321 · π

(b, c)

![benzothiadiazole, M08-SO (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_36A.svg)**c** 36A · 0.0000\
−0.1748 · π

![benzothiadiazole, M08-SO (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_35A.svg)**b** 35A · 2.0000\
−0.3101 · π

### M08-SO, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66.py.txt)

(a, f)

![benzothiadiazole, M08-SO (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_37A.svg)**f** 37A · 0.0000\
−0.1055 · π

![benzothiadiazole, M08-SO (6,6), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_31A.svg)**a** 31A · 2.0000\
−0.4052 · π

(b, e)

![benzothiadiazole, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_38A.svg)**e** 38A · 0.0000\
−0.0857 · π

![benzothiadiazole, M08-SO (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_34A.svg)**b** 34A · 2.0000\
−0.3299 · π

(c, d)

![benzothiadiazole, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_36A.svg)**d** 36A · 0.0001\
−0.1748 · π

![benzothiadiazole, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_35A.svg)**c** 35A · 1.9999\
−0.3124 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88.py.txt)

(a, h)

![benzothiadiazole, M08-SO (8,8), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_40A.svg)**h** 40A · 0.0000\
−0.0275 · π<sup>f</sup>

![benzothiadiazole, M08-SO (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_30A.svg)**a** 30A · 2.0000\
−0.4409 · π

(b, g)

![benzothiadiazole, M08-SO (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_37A.svg)**g** 37A · 0.0000\
−0.1291 · π

![benzothiadiazole, M08-SO (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_31A.svg)**b** 31A · 2.0000\
−0.4187 · π

(c, f)

![benzothiadiazole, M08-SO (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_38A.svg)**f** 38A · 0.0000\
−0.1126 · π

![benzothiadiazole, M08-SO (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_34A.svg)**c** 34A · 2.0000\
−0.3476 · π

(d, e)

![benzothiadiazole, M08-SO (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_36A.svg)**e** 36A · 0.0000\
−0.1829 · π

![benzothiadiazole, M08-SO (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_35A.svg)**d** 35A · 2.0000\
−0.3213 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22.py.txt)

(a, b)

![benzothiadiazole, ωB97X (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_36A.svg)**b** 36A · 0.0001\
−0.2048 · π

![benzothiadiazole, ωB97X (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_35A.svg)**a** 35A · 1.9999\
−0.3496 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44.py.txt)

(a, d)

![benzothiadiazole, ωB97X (4,4), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_37A.svg)**d** 37A · 0.0000\
−0.1443 · π

![benzothiadiazole, ωB97X (4,4), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_34A.svg)**a** 34A · 2.0000\
−0.3679 · π

(b, c)

![benzothiadiazole, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_36A.svg)**c** 36A · 0.0002\
−0.2033 · π

![benzothiadiazole, ωB97X (4,4), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_35A.svg)**b** 35A · 1.9998\
−0.3429 · π

### ωB97X, (6,6)

S1

SA: PPS1, OSS2 (b→e), OSS7 (a→e); triplet configurations T_PPS2 (b→e), T_PPS7 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66.py.txt)

(a, f)

![benzothiadiazole, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_38A.svg)**f** 38A · 0.0000\
−0.1782 · π

![benzothiadiazole, ωB97X (6,6), S1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_29A.svg)**a** 29A · 2.0000\
−0.4786 · π

(b, e)

![benzothiadiazole, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_36A.svg)**e** 36A · 0.0000\
−0.2138 · π

![benzothiadiazole, ωB97X (6,6), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_34A.svg)**b** 34A · 2.0000\
−0.3703 · π

(c, d)

![benzothiadiazole, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_37A.svg)**d** 37A · 0.0000\
−0.1830 · π

![benzothiadiazole, ωB97X (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_35A.svg)**c** 35A · 2.0000\
−0.3516 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88.py.txt)

(a, h)

![benzothiadiazole, ωB97X (8,8), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_39A.svg)**h** 39A · 0.0000\
−0.0297 · π<sup>f</sup>

![benzothiadiazole, ωB97X (8,8), S1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_30A.svg)**a** 30A · 2.0000\
−0.4795 · π

(b, g)

![benzothiadiazole, ωB97X (8,8), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_37A.svg)**g** 37A · 0.0000\
−0.1545 · π

![benzothiadiazole, ωB97X (8,8), S1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_31A.svg)**b** 31A · 2.0000\
−0.4540 · π

(c, f)

![benzothiadiazole, ωB97X (8,8), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_38A.svg)**f** 38A · 0.0000\
−0.1386 · π

![benzothiadiazole, ωB97X (8,8), S1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_34A.svg)**c** 34A · 2.0000\
−0.3802 · π

(d, e)

![benzothiadiazole, ωB97X (8,8), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_36A.svg)**e** 36A · 0.0001\
−0.2091 · π

![benzothiadiazole, ωB97X (8,8), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_35A.svg)**d** 35A · 1.9999\
−0.3532 · π

[← benzonitrile](https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-benzothiadiazole) · [dimethylaniline →](https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/index.md)

## Linked files

[inputs/quest/quest6_benzothiadiazole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88.py.txt)
