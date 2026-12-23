# pyrazine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-pyrazine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# pyrazine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![pyrazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrazine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>3u</sub> 4.15 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.428 | +0.278 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.181** | **+0.031** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.007 | −0.143 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.618 | +0.468 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.203 | +0.053 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.147** | **−0.003** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 4.248 | +0.098 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.324 | +0.174 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.269 | +0.119 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.144** | **−0.006** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 4.320 | +0.170 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.487 | +0.337 | B<sub>3u</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>u</sub> 4.98 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.403 | +0.423 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **4.982** | **+0.002** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 5.222 | +0.242 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.518 | +0.537 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.147 | +0.167 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.942 | −0.038 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.949** | **−0.031** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.197 | +0.217 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.218 | +0.238 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **4.945** | **−0.035** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 5.039 | +0.059 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.275 | +0.295 | A<sub>u</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>3u</sub> 3.59 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.960 | +0.370 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **3.725** | **+0.135** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.397 | −0.193 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.094 | +0.504 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.849 | +0.259 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **3.626** | **+0.036** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.862 | +0.272 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.942 | +0.352 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.845 | +0.255 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **3.632** | **+0.042** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.852 | +0.262 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.998 | +0.408 | B<sub>3u</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>1u</sub> 4.35 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 4.702 | +0.352 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 4.631 | +0.281 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 4.283 | −0.067 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.292** | **−0.058** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 4.866 | +0.516 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 4.836 | +0.486 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t2) | **4.524** | **+0.174** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 4.630 | +0.280 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 4.768 | +0.418 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 4.723 | +0.373 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.391** | **+0.041** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 4.424 | +0.074 | B<sub>1u</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22.py.txt)

(a, b)

![pyrazine, BH\&HLYP (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.1733 · π

![pyrazine, BH\&HLYP (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_20A.svg)**a** 20A · 2.0000\
−0.3396 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22_S2.py.txt)

(a, b)

![pyrazine, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1232 · π

![pyrazine, BH\&HLYP (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3461 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22_T2.py.txt)

(a, b)

![pyrazine, BH\&HLYP (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_T2_22A.svg)**b** 22A · 0.0002\
−0.1113 · π

![pyrazine, BH\&HLYP (2,2), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_22_T2_21A.svg)**a** 21A · 1.9998\
−0.3289 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44.py.txt)

(a, d)

![pyrazine, BH\&HLYP (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_23A.svg)**d** 23A · 0.0000\
−0.1186 · π

![pyrazine, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_18A.svg)**a** 18A · 2.0000\
−0.4197 · σ

(b, c)

![pyrazine, BH\&HLYP (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_22A.svg)**c** 22A · 0.0000\
−0.1794 · π

![pyrazine, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_20A.svg)**b** 20A · 2.0000\
−0.3444 · σ

**S2**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_S2.py.txt)

(a, d)

![pyrazine, BH\&HLYP (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1172 · π

![pyrazine, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_S2_18A.svg)**a** 18A · 2.0000\
−0.4407 · σ

(b, c)

![pyrazine, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2257 · π

![pyrazine, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_S2_20A.svg)**b** 20A · 2.0000\
−0.3485 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_T1.py.txt)

(a, d)

![pyrazine, BH\&HLYP (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1179 · π

![pyrazine, BH\&HLYP (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T1_18A.svg)**a** 18A · 2.0000\
−0.4120 · σ

(b, c)

![pyrazine, BH\&HLYP (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1782 · π

![pyrazine, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T1_20A.svg)**b** 20A · 2.0000\
−0.3474 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_T2.py.txt)

(a, d)

![pyrazine, BH\&HLYP (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T2_22A.svg)**d** 22A · 0.0002\
−0.1401 · π

![pyrazine, BH\&HLYP (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T2_19A.svg)**a** 19A · 1.9998\
−0.3932 · π

(b, c)

![pyrazine, BH\&HLYP (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T2_23A.svg)**c** 23A · 0.0002\
−0.1179 · π

![pyrazine, BH\&HLYP (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_44_T2_20A.svg)**b** 20A · 1.9998\
−0.3310 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66.py.txt)

(a, f)

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.0649 · π

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_18A.svg)**a** 18A · 2.0000\
−0.4090 · σ

(b, e)

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_22A.svg)**e** 22A · 0.0000\
−0.2133 · π

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_20A.svg)**b** 20A · 2.0000\
−0.3522 · σ

(c, d)

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_23A.svg)**d** 23A · 0.0003\
−0.1783 · π

![pyrazine, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_21A.svg)**c** 21A · 1.9997\
−0.3408 · π

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66_S2.py.txt)

(a, f)

![pyrazine, BH\&HLYP (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0632 · π

![pyrazine, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_18A.svg)**a** 18A · 2.0000\
−0.4229 · σ

(b, e)

![pyrazine, BH\&HLYP (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1488 · π

![pyrazine, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_20A.svg)**b** 20A · 2.0000\
−0.3571 · σ

(c, d)

![pyrazine, BH\&HLYP (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2677 · π

![pyrazine, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3382 · π

T2

SA: PPS1, OSS3 (c→d), OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66_T2.py.txt)

(a, f)

![pyrazine, BH\&HLYP (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_24A.svg)**f** 24A · 0.0000\
−0.0858 · π

![pyrazine, BH\&HLYP (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_16A.svg)**a** 16A · 2.0000\
−0.5088 · π

(b, e)

![pyrazine, BH\&HLYP (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_22A.svg)**e** 22A · 0.0002\
−0.1881 · π

![pyrazine, BH\&HLYP (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_19A.svg)**b** 19A · 1.9998\
−0.4036 · π

(c, d)

![pyrazine, BH\&HLYP (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_23A.svg)**d** 23A · 0.0003\
−0.1422 · π

![pyrazine, BH\&HLYP (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_66_T2_20A.svg)**c** 20A · 1.9997\
−0.3366 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88_S1.py.txt)

(a, h)

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_25A.svg)**h** 25A · 0.0000\
−0.0698 · σ<sup>f</sup>

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_15A.svg)**a** 15A · 2.0000\
−0.5382 · σ

(b, g)

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_24A.svg)**g** 24A · 0.0000\
−0.1928 · π

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_18A.svg)**b** 18A · 2.0000\
−0.4261 · π

(c, f)

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_23A.svg)**f** 23A · 0.0000\
−0.2669 · π

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_20A.svg)**c** 20A · 2.0000\
−0.3639 · σ

(d, e)

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_22A.svg)**e** 22A · 0.0004\
−0.3242 · π

![pyrazine, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S1_21A.svg)**d** 21A · 1.9996\
−0.3582 · π

S2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88_S2.py.txt)

(a, h)

![pyrazine, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0710 · σ<sup>f</sup>

![pyrazine, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_15A.svg)**a** 15A · 2.0000\
−0.5347 · σ

(b, g)

![pyrazine, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_20A.svg)**g** 20A · 0.0005\
−0.3842 · π

![pyrazine, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_18A.svg)**b** 18A · 1.9995\
−0.4328 · π

(c, f)

![pyrazine, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_23A.svg)**f** 23A · 0.0000\
−0.2126 · π

![pyrazine, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_21A.svg)**c** 21A · 2.0000\
−0.3686 · σ

(d, e)

![pyrazine, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_24A.svg)**e** 24A · 0.0000\
−0.1905 · π

![pyrazine, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_S2_22A.svg)**d** 22A · 2.0000\
−0.3553 · π

**T2**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88.py.txt)

(a, h)

![pyrazine, BH\&HLYP (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0888 · σ<sup>f</sup>

![pyrazine, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_15A.svg)**a** 15A · 2.0000\
−0.5383 · σ

(b, g)

![pyrazine, BH\&HLYP (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_24A.svg)**g** 24A · 0.0000\
−0.1795 · π

![pyrazine, BH\&HLYP (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_16A.svg)**b** 16A · 2.0000\
−0.5269 · π

(c, f)

![pyrazine, BH\&HLYP (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_20A.svg)**f** 20A · 0.0004\
−0.3690 · π

![pyrazine, BH\&HLYP (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_18A.svg)**c** 18A · 1.9996\
−0.4236 · π

(d, e)

![pyrazine, BH\&HLYP (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_23A.svg)**e** 23A · 0.0003\
−0.1849 · π

![pyrazine, BH\&HLYP (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/bh_88_21A.svg)**d** 21A · 1.9997\
−0.3591 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22.py.txt)

(a, b)

![pyrazine, M08-SO (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1832 · π

![pyrazine, M08-SO (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_21A.svg)**a** 21A · 2.0000\
−0.3415 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22_S2.py.txt)

(a, b)

![pyrazine, M08-SO (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1358 · π

![pyrazine, M08-SO (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3476 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22_T2.py.txt)

(a, b)

![pyrazine, M08-SO (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_T2_22A.svg)**b** 22A · 0.0000\
−0.1320 · π

![pyrazine, M08-SO (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_22_T2_20A.svg)**a** 20A · 2.0000\
−0.3450 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44.py.txt)

(a, d)

![pyrazine, M08-SO (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_23A.svg)**d** 23A · 0.0000\
−0.1304 · π

![pyrazine, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_18A.svg)**a** 18A · 2.0000\
−0.4396 · σ

(b, c)

![pyrazine, M08-SO (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_22A.svg)**c** 22A · 0.0000\
−0.2318 · π

![pyrazine, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_20A.svg)**b** 20A · 2.0000\
−0.3500 · σ

S2, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44_T1.py.txt)

(a, d)

![pyrazine, M08-SO (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1309 · π

![pyrazine, M08-SO (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T1_19A.svg)**a** 19A · 2.0000\
−0.4150 · σ

(b, c)

![pyrazine, M08-SO (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1878 · π

![pyrazine, M08-SO (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T1_20A.svg)**b** 20A · 2.0000\
−0.3496 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44_T2.py.txt)

(a, d)

![pyrazine, M08-SO (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T2_22A.svg)**d** 22A · 0.0000\
−0.1584 · π

![pyrazine, M08-SO (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T2_18A.svg)**a** 18A · 2.0000\
−0.4085 · π

(b, c)

![pyrazine, M08-SO (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T2_23A.svg)**c** 23A · 0.0000\
−0.1382 · π

![pyrazine, M08-SO (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3469 · π

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66_S1.py.txt)

(a, f)

![pyrazine, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_22A.svg)**f** 22A · 0.0000\
−0.2254 · π

![pyrazine, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_21A.svg)**a** 21A · 2.0000\
−0.3460 · σ

(b, e)

![pyrazine, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_24A.svg)**e** 24A · 0.0000\
−0.0840 · π

![pyrazine, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_18A.svg)**b** 18A · 2.0000\
−0.4246 · π

(c, d)

![pyrazine, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_23A.svg)**d** 23A · 0.0000\
−0.2058 · π

![pyrazine, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_S1_20A.svg)**c** 20A · 2.0000\
−0.3554 · π

**S2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66.py.txt)

(a, f)

![pyrazine, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.0735 · π

![pyrazine, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_18A.svg)**a** 18A · 2.0000\
−0.4256 · σ

(b, e)

![pyrazine, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_23A.svg)**e** 23A · 0.0000\
−0.1605 · π

![pyrazine, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_20A.svg)**b** 20A · 2.0000\
−0.3567 · σ

(c, d)

![pyrazine, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2739 · π

![pyrazine, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_21A.svg)**c** 21A · 2.0000\
−0.3521 · π

**T2**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66_T2.py.txt)

(a, f)

![pyrazine, M08-SO (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_24A.svg)**f** 24A · 0.0000\
−0.0920 · π

![pyrazine, M08-SO (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_16A.svg)**a** 16A · 2.0000\
−0.5228 · π

(b, e)

![pyrazine, M08-SO (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_22A.svg)**e** 22A · 0.0001\
−0.2858 · π

![pyrazine, M08-SO (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_18A.svg)**b** 18A · 1.9999\
−0.4215 · π

(c, d)

![pyrazine, M08-SO (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_23A.svg)**d** 23A · 0.0000\
−0.1600 · π

![pyrazine, M08-SO (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_66_T2_20A.svg)**c** 20A · 2.0000\
−0.3617 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88.py.txt)

(a, h)

![pyrazine, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0783 · σ<sup>f</sup>

![pyrazine, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_16A.svg)**a** 16A · 2.0000\
−0.5376 · σ

(b, g)

![pyrazine, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_24A.svg)**g** 24A · 0.0000\
−0.1980 · π

![pyrazine, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_18A.svg)**b** 18A · 2.0000\
−0.4375 · π

(c, f)

![pyrazine, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_22A.svg)**f** 22A · 0.0001\
−0.3282 · π

![pyrazine, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_20A.svg)**c** 20A · 1.9999\
−0.3702 · π

(d, e)

![pyrazine, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_23A.svg)**e** 23A · 0.0000\
−0.2728 · π

![pyrazine, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_21A.svg)**d** 21A · 2.0000\
−0.3659 · σ

S2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88_S2.py.txt)

(a, h)

![pyrazine, M08-SO (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_25A.svg)**h** 25A · 0.0000\
−0.1006 · σ<sup>f</sup>

![pyrazine, M08-SO (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_21A.svg)**a** 21A · 2.0000\
−0.3653 · σ

(b, g)

![pyrazine, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_24A.svg)**g** 24A · 0.0000\
−0.1910 · π

![pyrazine, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_15A.svg)**b** 15A · 2.0000\
−0.5418 · π

(c, f)

![pyrazine, M08-SO (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_20A.svg)**f** 20A · 0.0001\
−0.3954 · π

![pyrazine, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_18A.svg)**c** 18A · 1.9999\
−0.4445 · π

(d, e)

![pyrazine, M08-SO (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_23A.svg)**e** 23A · 0.0000\
−0.2108 · π

![pyrazine, M08-SO (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_S2_22A.svg)**d** 22A · 2.0000\
−0.3635 · π

T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88_T2.py.txt)

(a, h)

![pyrazine, M08-SO (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_24A.svg)**h** 24A · 0.0000\
−0.1000 · σ<sup>f</sup>

![pyrazine, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_15A.svg)**a** 15A · 2.0000\
−0.5430 · σ

(b, g)

![pyrazine, M08-SO (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_25A.svg)**g** 25A · 0.0000\
−0.0524 · π

![pyrazine, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_16A.svg)**b** 16A · 2.0000\
−0.5324 · π

(c, f)

![pyrazine, M08-SO (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_23A.svg)**f** 23A · 0.0000\
−0.1848 · π

![pyrazine, M08-SO (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_18A.svg)**c** 18A · 2.0000\
−0.4261 · π

(d, e)

![pyrazine, M08-SO (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_22A.svg)**e** 22A · 0.0000\
−0.1976 · π

![pyrazine, M08-SO (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/m08_88_T2_20A.svg)**d** 20A · 2.0000\
−0.3686 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22.py.txt)

(a, b)

![pyrazine, ωB97X (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.2167 · π

![pyrazine, ωB97X (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_21A.svg)**a** 21A · 2.0000\
−0.3728 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22_S2.py.txt)

(a, b)

![pyrazine, ωB97X (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1698 · π

![pyrazine, ωB97X (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3789 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22_T2.py.txt)

(a, b)

![pyrazine, ωB97X (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_T2_22A.svg)**b** 22A · 0.0001\
−0.1626 · π

![pyrazine, ωB97X (2,2), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_22_T2_20A.svg)**a** 20A · 1.9999\
−0.3798 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44.py.txt)

(a, d)

![pyrazine, ωB97X (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_23A.svg)**d** 23A · 0.0000\
−0.1675 · π

![pyrazine, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_20A.svg)**a** 20A · 2.0000\
−0.3803

(b, c)

![pyrazine, ωB97X (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_22A.svg)**c** 22A · 0.0000\
−0.2153 · π

![pyrazine, ωB97X (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_21A.svg)**b** 21A · 2.0000\
−0.3750

**S2**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44_S2.py.txt)

(a, d)

![pyrazine, ωB97X (4,4), S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1642 · π

![pyrazine, ωB97X (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4529 · σ

(b, c)

![pyrazine, ωB97X (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2225 · π

![pyrazine, ωB97X (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_S2_20A.svg)**b** 20A · 2.0000\
−0.3784 · σ

T2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44_T2.py.txt)

(a, d)

![pyrazine, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_T2_22A.svg)**d** 22A · 0.0001\
−0.1892 · π

![pyrazine, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_T2_18A.svg)**a** 18A · 1.9999\
−0.4425 · π

(b, c)

![pyrazine, ωB97X (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_T2_23A.svg)**c** 23A · 0.0001\
−0.1674 · π

![pyrazine, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_44_T2_20A.svg)**b** 20A · 1.9999\
−0.3825 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66_S1.py.txt)

(a, f)

![pyrazine, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_22A.svg)**f** 22A · 0.0000\
−0.2560 · π

![pyrazine, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_21A.svg)**a** 21A · 2.0000\
−0.3770 · σ

(b, e)

![pyrazine, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_24A.svg)**e** 24A · 0.0000\
−0.1128 · π

![pyrazine, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_18A.svg)**b** 18A · 2.0000\
−0.4559 · π

(c, d)

![pyrazine, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_23A.svg)**d** 23A · 0.0002\
−0.2384 · π

![pyrazine, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S1_20A.svg)**c** 20A · 1.9998\
−0.3918 · π

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66_S2.py.txt)

(a, f)

![pyrazine, ωB97X (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1014 · π

![pyrazine, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_18A.svg)**a** 18A · 2.0000\
−0.4560 · σ

(b, e)

![pyrazine, ωB97X (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1936 · π

![pyrazine, ωB97X (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_20A.svg)**b** 20A · 2.0000\
−0.3883 · σ

(c, d)

![pyrazine, ωB97X (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2995 · π

![pyrazine, ωB97X (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3870 · π

**T2**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66.py.txt)

(a, f)

![pyrazine, ωB97X (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.1216 · π

![pyrazine, ωB97X (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_15A.svg)**a** 15A · 2.0000\
−0.5588 · π

(b, e)

![pyrazine, ωB97X (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_22A.svg)**e** 22A · 0.0001\
−0.3132 · π

![pyrazine, ωB97X (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_18A.svg)**b** 18A · 1.9999\
−0.4552 · π

(c, d)

![pyrazine, ωB97X (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_23A.svg)**d** 23A · 0.0001\
−0.1924 · π

![pyrazine, ωB97X (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_66_20A.svg)**c** 20A · 1.9999\
−0.3968 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88.py.txt)

(a, h)

![pyrazine, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.1069 · σ<sup>f</sup>

![pyrazine, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_21A.svg)**a** 21A · 2.0000\
−0.3940 · σ

(b, g)

![pyrazine, ωB97X (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_24A.svg)**g** 24A · 0.0000\
−0.2268 · π

![pyrazine, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_15A.svg)**b** 15A · 2.0000\
−0.5742 · π

(c, f)

![pyrazine, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_23A.svg)**f** 23A · 0.0002\
−0.3091 · π

![pyrazine, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_18A.svg)**c** 18A · 1.9998\
−0.4694 · π

(d, e)

![pyrazine, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_22A.svg)**e** 22A · 0.0002\
−0.3454 · π

![pyrazine, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_20A.svg)**d** 20A · 1.9998\
−0.4034 · π

S2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88_S2.py.txt)

(a, h)

![pyrazine, ωB97X (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_25A.svg)**h** 25A · 0.0000\
−0.1069 · σ<sup>f</sup>

![pyrazine, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_22A.svg)**a** 22A · 2.0000\
−0.3976 · σ

(b, g)

![pyrazine, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_24A.svg)**g** 24A · 0.0000\
−0.2263 · π

![pyrazine, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_15A.svg)**b** 15A · 2.0000\
−0.5781 · π

(c, f)

![pyrazine, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_20A.svg)**f** 20A · 0.0001\
−0.4281 · π

![pyrazine, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_18A.svg)**c** 18A · 1.9999\
−0.4776 · π

(d, e)

![pyrazine, ωB97X (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_23A.svg)**e** 23A · 0.0002\
−0.2480 · π

![pyrazine, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_S2_21A.svg)**d** 21A · 1.9998\
−0.3998 · π

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88_T2.py.txt)

(a, h)

![pyrazine, ωB97X (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_25A.svg)**h** 25A · 0.0000\
−0.1068 · σ<sup>f</sup>

![pyrazine, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_16A.svg)**a** 16A · 2.0000\
−0.5740 · σ

(b, g)

![pyrazine, ωB97X (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_24A.svg)**g** 24A · 0.0000\
−0.2209 · π

![pyrazine, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_15A.svg)**b** 15A · 2.0000\
−0.5752 · π

(c, f)

![pyrazine, ωB97X (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_21A.svg)**f** 21A · 0.0001\
−0.4042 · π

![pyrazine, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_18A.svg)**c** 18A · 1.9999\
−0.4700 · π

(d, e)

![pyrazine, ωB97X (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_23A.svg)**e** 23A · 0.0002\
−0.2359 · π

![pyrazine, ωB97X (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_pyrazine/wb_88_T2_20A.svg)**d** 20A · 1.9998\
−0.4085 · π

[← propynal](https://reksstudio.github.io/main/results/quest/quest3-propynal/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-pyrazine) · [pyridazine →](https://reksstudio.github.io/main/results/quest/quest3-pyridazine/index.md)

## Linked files

[inputs/quest/quest3_pyrazine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22.py.txt)

[inputs/quest/quest3_pyrazine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22_S2.py.txt)

[inputs/quest/quest3_pyrazine_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_22_T2.py.txt)

[inputs/quest/quest3_pyrazine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44.py.txt)

[inputs/quest/quest3_pyrazine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_S2.py.txt)

[inputs/quest/quest3_pyrazine_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_T1.py.txt)

[inputs/quest/quest3_pyrazine_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_44_T2.py.txt)

[inputs/quest/quest3_pyrazine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66.py.txt)

[inputs/quest/quest3_pyrazine_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66_S2.py.txt)

[inputs/quest/quest3_pyrazine_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_66_T2.py.txt)

[inputs/quest/quest3_pyrazine_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88_S1.py.txt)

[inputs/quest/quest3_pyrazine_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88_S2.py.txt)

[inputs/quest/quest3_pyrazine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_bh_88.py.txt)

[inputs/quest/quest3_pyrazine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22.py.txt)

[inputs/quest/quest3_pyrazine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22_S2.py.txt)

[inputs/quest/quest3_pyrazine_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_22_T2.py.txt)

[inputs/quest/quest3_pyrazine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44.py.txt)

[inputs/quest/quest3_pyrazine_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44_T1.py.txt)

[inputs/quest/quest3_pyrazine_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_44_T2.py.txt)

[inputs/quest/quest3_pyrazine_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66_S1.py.txt)

[inputs/quest/quest3_pyrazine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66.py.txt)

[inputs/quest/quest3_pyrazine_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_66_T2.py.txt)

[inputs/quest/quest3_pyrazine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88.py.txt)

[inputs/quest/quest3_pyrazine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88_S2.py.txt)

[inputs/quest/quest3_pyrazine_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_m08_88_T2.py.txt)

[inputs/quest/quest3_pyrazine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22.py.txt)

[inputs/quest/quest3_pyrazine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22_S2.py.txt)

[inputs/quest/quest3_pyrazine_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_22_T2.py.txt)

[inputs/quest/quest3_pyrazine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44.py.txt)

[inputs/quest/quest3_pyrazine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44_S2.py.txt)

[inputs/quest/quest3_pyrazine_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_44_T2.py.txt)

[inputs/quest/quest3_pyrazine_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66_S1.py.txt)

[inputs/quest/quest3_pyrazine_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66_S2.py.txt)

[inputs/quest/quest3_pyrazine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_66.py.txt)

[inputs/quest/quest3_pyrazine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88.py.txt)

[inputs/quest/quest3_pyrazine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88_S2.py.txt)

[inputs/quest/quest3_pyrazine_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_pyrazine_wb_88_T2.py.txt)
