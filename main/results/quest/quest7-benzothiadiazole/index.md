# benzothiadiazole (QUEST7) — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzothiadiazole

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[benzothiadiazole in QUEST6](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md): S1.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![benzothiadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzothiadiazole.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2</sub> 4.291 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.335** | **+0.044** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.557 | +0.266 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.554 | +0.263 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.579 | +0.288 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.233** | **−0.058** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.466 | +0.175 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.398 | +0.107 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.380 | +0.089 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **4.418** | **+0.127** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.601 | +0.310 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.593 | +0.302 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.604 | +0.313 | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>1</sub> 4.371 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.738 | +0.367 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 4.492 | +0.121 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **4.407** | **+0.036** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.535 | +0.164 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.712 | +0.341 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.560 | +0.189 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-s2) | **4.362** | **−0.010** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.560 | +0.189 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.000 | +0.629 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 4.790 | +0.419 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-s2) | **4.552** | **+0.181** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.835 | +0.464 | A<sub>1</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>2</sub> 2.82 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **2.820** | **+0.000** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 3.085 | +0.265 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t1) | 2.845 | +0.025 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.910 | +0.090 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **2.950** | **+0.130** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 3.286 | +0.466 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 3.097 | +0.277 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.070 | +0.250 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **2.893** | **+0.073** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.241 | +0.421 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 2.994 | +0.174 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.014 | +0.194 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 3.485 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.238 | −0.247 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t2) | **3.453** | **−0.032** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.426 | −0.059 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 3.575 | +0.090 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.380 | −0.105 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **3.476** | **−0.009** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 3.421 | −0.064 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 3.688 | +0.204 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.375 | −0.110 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **3.450** | **−0.035** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.355 | −0.130 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 3.751 | +0.266 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22.py.txt)

(a, b)

![benzothiadiazole, BH\&HLYP (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_36A.svg)**b** 36A · 0.0002\
−0.1532 · π

![benzothiadiazole, BH\&HLYP (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_35A.svg)**a** 35A · 1.9998\
−0.2952 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22_S2.py.txt)

(a, b)

![benzothiadiazole, BH\&HLYP (2,2), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_S2_36A.svg)**b** 36A · 0.0001\
−0.1579 · π

![benzothiadiazole, BH\&HLYP (2,2), S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_22_S2_34A.svg)**a** 34A · 1.9999\
−0.3166 · π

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

S2, **T2**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44_T2.py.txt)

(a, d)

![benzothiadiazole, BH\&HLYP (4,4), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T2_36A.svg)**d** 36A · 0.0000\
−0.1699 · π

![benzothiadiazole, BH\&HLYP (4,4), S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T2_34A.svg)**a** 34A · 2.0000\
−0.3191 · π

(b, c)

![benzothiadiazole, BH\&HLYP (4,4), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T2_37A.svg)**c** 37A · 0.0000\
−0.1161 · π

![benzothiadiazole, BH\&HLYP (4,4), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T2_35A.svg)**b** 35A · 2.0000\
−0.3021 · π

T1

SA: PPS1, OSS3 (a→c), OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44_T1.py.txt)

(a, d)

![benzothiadiazole, BH\&HLYP (4,4), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T1_37A.svg)**d** 37A · 0.0000\
−0.0898 · π

![benzothiadiazole, BH\&HLYP (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T1_34A.svg)**a** 34A · 2.0000\
−0.3194 · π

(b, c)

![benzothiadiazole, BH\&HLYP (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T1_36A.svg)**c** 36A · 0.0003\
−0.1748 · π

![benzothiadiazole, BH\&HLYP (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_44_T1_35A.svg)**b** 35A · 1.9997\
−0.2985 · π

### BH\&HLYP, (6,6)

S1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66.py.txt)

(a, f)

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_37A.svg)**f** 37A · 0.0000\
−0.0797 · π

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_30A.svg)**a** 30A · 2.0000\
−0.4212 · π

(b, e)

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_36A.svg)**e** 36A · 0.0000\
−0.1622 · π

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_34A.svg)**b** 34A · 2.0000\
−0.3171 · π

(c, d)

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_38A.svg)**d** 38A · 0.0000\
−0.0663 · π

![benzothiadiazole, BH\&HLYP (6,6), S1 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_35A.svg)**c** 35A · 2.0000\
−0.2945 · π

**S2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66_S2.py.txt)

(a, f)

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_38A.svg)**f** 38A · 0.0000\
−0.1427 · π

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_30A.svg)**a** 30A · 2.0000\
−0.4365 · π

(b, e)

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_36A.svg)**e** 36A · 0.0000\
−0.1833 · π

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_34A.svg)**b** 34A · 2.0000\
−0.3243 · π

(c, d)

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1482 · π

![benzothiadiazole, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_S2_35A.svg)**c** 35A · 2.0000\
−0.3078 · π

T1

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66_T1.py.txt)

(a, f)

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_37A.svg)**f** 37A · 0.0000\
−0.1475 · π

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_31A.svg)**a** 31A · 2.0000\
−0.4042 · π

(b, e)

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_38A.svg)**e** 38A · 0.0000\
−0.1287 · π

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_34A.svg)**b** 34A · 2.0000\
−0.3256 · π

(c, d)

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_36A.svg)**d** 36A · 0.0006\
−0.1929 · π

![benzothiadiazole, BH\&HLYP (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_66_T1_35A.svg)**c** 35A · 1.9994\
−0.3096 · π

### BH\&HLYP, (8,8)

S1, S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88.py.txt)

(a, h)

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_39A.svg)**h** 39A · 0.0000\
−0.0143 · π<sup>f</sup>

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_30A.svg)**a** 30A · 2.0000\
−0.4282 · π

(b, g)

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_37A.svg)**g** 37A · 0.0000\
−0.1103 · π

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_32A.svg)**b** 32A · 2.0000\
−0.4051 · π

(c, f)

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_38A.svg)**f** 38A · 0.0000\
−0.0946 · π

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_34A.svg)**c** 34A · 2.0000\
−0.3338 · π

(d, e)

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_36A.svg)**e** 36A · 0.0002\
−0.1670 · π

![benzothiadiazole, BH\&HLYP (8,8), S1 S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_35A.svg)**d** 35A · 1.9998\
−0.3071 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88_T2.py.txt)

(a, h)

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_39A.svg)**h** 39A · 0.0000\
−0.0151 · π<sup>f</sup>

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_30A.svg)**a** 30A · 2.0000\
−0.4301 · π

(b, g)

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_37A.svg)**g** 37A · 0.0000\
−0.1105 · π

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 32A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_32A.svg)**b** 32A · 2.0000\
−0.4031 · π

(c, f)

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_38A.svg)**f** 38A · 0.0000\
−0.0892 · π

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_34A.svg)**c** 34A · 2.0000\
−0.3280 · π

(d, e)

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_36A.svg)**e** 36A · 0.0002\
−0.1690 · π

![benzothiadiazole, BH\&HLYP (8,8), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/bh_88_T2_35A.svg)**d** 35A · 1.9998\
−0.3060 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22.py.txt)

(a, b)

![benzothiadiazole, M08-SO (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_36A.svg)**b** 36A · 0.0000\
−0.1685 · π

![benzothiadiazole, M08-SO (2,2), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_35A.svg)**a** 35A · 2.0000\
−0.3093 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22_S2.py.txt)

(a, b)

![benzothiadiazole, M08-SO (2,2), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_S2_36A.svg)**b** 36A · 0.0000\
−0.1706 · π

![benzothiadiazole, M08-SO (2,2), S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_S2_34A.svg)**a** 34A · 2.0000\
−0.3291 · π

**T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22_T1.py.txt)

(a, b)

![benzothiadiazole, M08-SO (2,2), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_T1_36A.svg)**b** 36A · 0.0001\
−0.1761 · π

![benzothiadiazole, M08-SO (2,2), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_22_T1_35A.svg)**a** 35A · 1.9999\
−0.3152 · π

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

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_S2.py.txt)

(a, d)

![benzothiadiazole, M08-SO (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_S2_36A.svg)**d** 36A · 0.0000\
−0.1806 · π

![benzothiadiazole, M08-SO (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_S2_34A.svg)**a** 34A · 2.0000\
−0.3313 · π

(b, c)

![benzothiadiazole, M08-SO (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_S2_37A.svg)**c** 37A · 0.0000\
−0.1278 · π

![benzothiadiazole, M08-SO (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_S2_35A.svg)**b** 35A · 2.0000\
−0.3158 · π

T1

SA: PPS1, OSS3 (a→c), OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_T1.py.txt)

(a, d)

![benzothiadiazole, M08-SO (4,4), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T1_37A.svg)**d** 37A · 0.0000\
−0.1062 · π

![benzothiadiazole, M08-SO (4,4), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T1_34A.svg)**a** 34A · 2.0000\
−0.3320 · π

(b, c)

![benzothiadiazole, M08-SO (4,4), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T1_36A.svg)**c** 36A · 0.0001\
−0.1858 · π

![benzothiadiazole, M08-SO (4,4), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T1_35A.svg)**b** 35A · 1.9999\
−0.3120 · π

**T2**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_T2.py.txt)

(a, d)

![benzothiadiazole, M08-SO (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T2_36A.svg)**d** 36A · 0.0000\
−0.1850 · π

![benzothiadiazole, M08-SO (4,4), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T2_34A.svg)**a** 34A · 2.0000\
−0.3369 · π

(b, c)

![benzothiadiazole, M08-SO (4,4), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T2_37A.svg)**c** 37A · 0.0000\
−0.1248 · π

![benzothiadiazole, M08-SO (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_44_T2_35A.svg)**b** 35A · 2.0000\
−0.3134 · π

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

**S2**

SA: PPS1, OSS2 (b→e), OSS7 (a→e); triplet configurations T_PPS2 (b→e), T_PPS7 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_S2.py.txt)

(a, f)

![benzothiadiazole, M08-SO (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_38A.svg)**f** 38A · 0.0000\
−0.1463 · π

![benzothiadiazole, M08-SO (6,6), S2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_30A.svg)**a** 30A · 2.0000\
−0.4395 · π

(b, e)

![benzothiadiazole, M08-SO (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_36A.svg)**e** 36A · 0.0000\
−0.1844 · π

![benzothiadiazole, M08-SO (6,6), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_34A.svg)**b** 34A · 2.0000\
−0.3366 · π

(c, d)

![benzothiadiazole, M08-SO (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1537 · π

![benzothiadiazole, M08-SO (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_S2_35A.svg)**c** 35A · 2.0000\
−0.3180 · π

T1

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_T1.py.txt)

(a, f)

![benzothiadiazole, M08-SO (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_37A.svg)**f** 37A · 0.0000\
−0.1581 · π

![benzothiadiazole, M08-SO (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_31A.svg)**a** 31A · 2.0000\
−0.4161 · π

(b, e)

![benzothiadiazole, M08-SO (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_38A.svg)**e** 38A · 0.0000\
−0.1402 · π

![benzothiadiazole, M08-SO (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_34A.svg)**b** 34A · 2.0000\
−0.3367 · π

(c, d)

![benzothiadiazole, M08-SO (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_36A.svg)**d** 36A · 0.0001\
−0.2017 · π

![benzothiadiazole, M08-SO (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T1_35A.svg)**c** 35A · 1.9999\
−0.3228 · π

T2

SA: PPS1, OSS2 (b→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_T2.py.txt)

(a, f)

![benzothiadiazole, M08-SO (6,6), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_37A.svg)**f** 37A · 0.0000\
−0.1538 · π

![benzothiadiazole, M08-SO (6,6), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_30A.svg)**a** 30A · 2.0000\
−0.4426 · π

(b, e)

![benzothiadiazole, M08-SO (6,6), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_36A.svg)**e** 36A · 0.0000\
−0.1900 · π

![benzothiadiazole, M08-SO (6,6), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_34A.svg)**b** 34A · 2.0000\
−0.3298 · π

(c, d)

![benzothiadiazole, M08-SO (6,6), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_38A.svg)**d** 38A · 0.0000\
−0.1047 · π

![benzothiadiazole, M08-SO (6,6), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_66_T2_35A.svg)**c** 35A · 2.0000\
−0.3172 · π

### M08-SO, (8,8)

S1, S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88.py.txt)

(a, h)

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_40A.svg)**h** 40A · 0.0000\
−0.0275 · π<sup>f</sup>

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_30A.svg)**a** 30A · 2.0000\
−0.4409 · π

(b, g)

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_37A.svg)**g** 37A · 0.0000\
−0.1291 · π

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_31A.svg)**b** 31A · 2.0000\
−0.4187 · π

(c, f)

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_38A.svg)**f** 38A · 0.0000\
−0.1126 · π

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_34A.svg)**c** 34A · 2.0000\
−0.3476 · π

(d, e)

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_36A.svg)**e** 36A · 0.0000\
−0.1829 · π

![benzothiadiazole, M08-SO (8,8), S1 S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_35A.svg)**d** 35A · 2.0000\
−0.3213 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88_T2.py.txt)

(a, h)

![benzothiadiazole, M08-SO (8,8), T2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_40A.svg)**h** 40A · 0.0000\
−0.0346 · π<sup>f</sup>

![benzothiadiazole, M08-SO (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_30A.svg)**a** 30A · 2.0000\
−0.4441 · π

(b, g)

![benzothiadiazole, M08-SO (8,8), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_37A.svg)**g** 37A · 0.0000\
−0.1301 · π

![benzothiadiazole, M08-SO (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_31A.svg)**b** 31A · 2.0000\
−0.4177 · π

(c, f)

![benzothiadiazole, M08-SO (8,8), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_38A.svg)**f** 38A · 0.0000\
−0.1042 · π

![benzothiadiazole, M08-SO (8,8), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_34A.svg)**c** 34A · 2.0000\
−0.3417 · π

(d, e)

![benzothiadiazole, M08-SO (8,8), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_36A.svg)**e** 36A · 0.0000\
−0.1840 · π

![benzothiadiazole, M08-SO (8,8), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/m08_88_T2_35A.svg)**d** 35A · 2.0000\
−0.3204 · π

### ωB97X, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22.py.txt)

(a, b)

![benzothiadiazole, ωB97X (2,2), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_36A.svg)**b** 36A · 0.0001\
−0.2048 · π

![benzothiadiazole, ωB97X (2,2), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_35A.svg)**a** 35A · 1.9999\
−0.3496 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22_S2.py.txt)

(a, b)

![benzothiadiazole, ωB97X (2,2), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_S2_36A.svg)**b** 36A · 0.0001\
−0.1968 · π

![benzothiadiazole, ωB97X (2,2), S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_22_S2_34A.svg)**a** 34A · 1.9999\
−0.3651 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44.py.txt)

(a, d)

![benzothiadiazole, ωB97X (4,4), S1 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_37A.svg)**d** 37A · 0.0000\
−0.1443 · π

![benzothiadiazole, ωB97X (4,4), S1 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_34A.svg)**a** 34A · 2.0000\
−0.3679 · π

(b, c)

![benzothiadiazole, ωB97X (4,4), S1 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_36A.svg)**c** 36A · 0.0002\
−0.2033 · π

![benzothiadiazole, ωB97X (4,4), S1 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_35A.svg)**b** 35A · 1.9998\
−0.3429 · π

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44_S2.py.txt)

(a, d)

![benzothiadiazole, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_S2_36A.svg)**d** 36A · 0.0000\
−0.2080 · π

![benzothiadiazole, ωB97X (4,4), S2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_S2_34A.svg)**a** 34A · 2.0000\
−0.3666 · π

(b, c)

![benzothiadiazole, ωB97X (4,4), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_S2_37A.svg)**c** 37A · 0.0000\
−0.1607 · π

![benzothiadiazole, ωB97X (4,4), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_S2_35A.svg)**b** 35A · 2.0000\
−0.3500 · π

**T2**

SA: PPS1, OSS1 (a→d); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44_T2.py.txt)

(a, d)

![benzothiadiazole, ωB97X (4,4), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_T2_36A.svg)**d** 36A · 0.0001\
−0.2138 · π

![benzothiadiazole, ωB97X (4,4), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_T2_34A.svg)**a** 34A · 1.9999\
−0.3735 · π

(b, c)

![benzothiadiazole, ωB97X (4,4), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_T2_37A.svg)**c** 37A · 0.0000\
−0.1567 · π

![benzothiadiazole, ωB97X (4,4), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_44_T2_35A.svg)**b** 35A · 2.0000\
−0.3475 · π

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

**S2**, T2

SA: PPS1, OSS2 (b→e), OSS7 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66_S2.py.txt)

(a, f)

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_38A.svg)**f** 38A · 0.0000\
−0.1809 · π

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_30A.svg)**a** 30A · 2.0000\
−0.4780 · π

(b, e)

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_36A.svg)**e** 36A · 0.0000\
−0.2096 · π

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_34A.svg)**b** 34A · 2.0000\
−0.3712 · π

(c, d)

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_37A.svg)**d** 37A · 0.0000\
−0.1865 · π

![benzothiadiazole, ωB97X (6,6), S2 T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_S2_35A.svg)**c** 35A · 2.0000\
−0.3542 · π

T1

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66_T1.py.txt)

(a, f)

![benzothiadiazole, ωB97X (6,6), T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_37A.svg)**f** 37A · 0.0000\
−0.1865 · π

![benzothiadiazole, ωB97X (6,6), T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_31A.svg)**a** 31A · 2.0000\
−0.4527 · π

(b, e)

![benzothiadiazole, ωB97X (6,6), T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_38A.svg)**e** 38A · 0.0000\
−0.1703 · π

![benzothiadiazole, ωB97X (6,6), T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_34A.svg)**b** 34A · 2.0000\
−0.3725 · π

(c, d)

![benzothiadiazole, ωB97X (6,6), T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_36A.svg)**d** 36A · 0.0002\
−0.2320 · π

![benzothiadiazole, ωB97X (6,6), T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_66_T1_35A.svg)**c** 35A · 1.9998\
−0.3558 · π

### ωB97X, (8,8)

S1, S2, T1

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88.py.txt)

(a, h)

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_39A.svg)**h** 39A · 0.0000\
−0.0297 · π<sup>f</sup>

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_30A.svg)**a** 30A · 2.0000\
−0.4795 · π

(b, g)

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_37A.svg)**g** 37A · 0.0000\
−0.1545 · π

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_31A.svg)**b** 31A · 2.0000\
−0.4540 · π

(c, f)

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_38A.svg)**f** 38A · 0.0000\
−0.1386 · π

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_34A.svg)**c** 34A · 2.0000\
−0.3802 · π

(d, e)

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_36A.svg)**e** 36A · 0.0001\
−0.2091 · π

![benzothiadiazole, ωB97X (8,8), S1 S2 T1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_35A.svg)**d** 35A · 1.9999\
−0.3532 · π

T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS7 (c→e), T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88_T2.py.txt)

(a, h)

![benzothiadiazole, ωB97X (8,8), T2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_39A.svg)**h** 39A · 0.0000\
−0.0298 · π<sup>f</sup>

![benzothiadiazole, ωB97X (8,8), T2, orbital 30A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_30A.svg)**a** 30A · 2.0000\
−0.4810 · π

(b, g)

![benzothiadiazole, ωB97X (8,8), T2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_37A.svg)**g** 37A · 0.0000\
−0.1541 · π

![benzothiadiazole, ωB97X (8,8), T2, orbital 31A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_31A.svg)**b** 31A · 2.0000\
−0.4515 · π

(c, f)

![benzothiadiazole, ωB97X (8,8), T2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_38A.svg)**f** 38A · 0.0000\
−0.1327 · π

![benzothiadiazole, ωB97X (8,8), T2, orbital 34A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_34A.svg)**c** 34A · 2.0000\
−0.3741 · π

(d, e)

![benzothiadiazole, ωB97X (8,8), T2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_36A.svg)**e** 36A · 0.0001\
−0.2106 · π

![benzothiadiazole, ωB97X (8,8), T2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_benzothiadiazole/wb_88_T2_35A.svg)**d** 35A · 1.9999\
−0.3524 · π

[← azulene (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-benzothiadiazole) · [benzoxadiazole →](https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/index.md)

## Linked files

[inputs/quest/quest6_benzothiadiazole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_22_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_44_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_66_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88.py.txt)

[inputs/quest/quest6_benzothiadiazole_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_bh_88_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_22_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_44_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_66_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88.py.txt)

[inputs/quest/quest6_benzothiadiazole_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_m08_88_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_22_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_44_T2.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66_S2.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_66_T1.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88.py.txt)

[inputs/quest/quest6_benzothiadiazole_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest6_benzothiadiazole_wb_88_T2.py.txt)
