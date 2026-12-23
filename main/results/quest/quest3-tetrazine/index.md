# tetrazine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-tetrazine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# tetrazine

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![tetrazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_tetrazine.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>3u</sub> 2.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.753 | +0.283 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 2.729 | +0.259 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **2.623** | **+0.153** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.223 | +0.753 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.598 | +0.128 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 2.562 | +0.092 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **2.438** | **−0.032** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.860 | +0.390 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.552 | +0.082 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 2.527 | +0.057 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **2.469** | **−0.002** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.815 | +0.345 | B<sub>3u</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>u</sub> 3.69 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.239 | +0.549 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.149 | +0.459 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **4.013** | **+0.323** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.423 | +0.733 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 4.013 | +0.323 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.914 | +0.224 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-s2) | **3.780** | **+0.090** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.196 | +0.506 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.968 | +0.278 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 3.879 | +0.189 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-s2) | **3.739** | **+0.049** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.156 | +0.466 | A<sub>u</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>3u</sub> 1.85 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.270 | +0.420 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 2.228 | +0.378 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **1.977** | **+0.127** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.631 | +0.781 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.181 | +0.331 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 2.133 | +0.283 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **1.868** | **+0.018** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.375 | +0.525 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.105 | +0.255 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 2.066 | +0.216 | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **1.861** | **+0.010** | B<sub>3u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.293 | +0.443 | B<sub>3u</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>u</sub> 3.45 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.027 | +0.577 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 3.930 | +0.480 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **3.750** | **+0.300** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.204 | +0.754 | A<sub>u</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.798 | +0.348 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.695 | +0.245 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-s2) | **3.518** | **+0.068** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 3.981 | +0.531 | A<sub>u</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.747 | +0.296 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 3.654 | +0.204 | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-s2) | **3.472** | **+0.022** | A<sub>u</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.931 | +0.481 | A<sub>u</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_22.py.txt)

(a, b)

![tetrazine, BH\&HLYP (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_22_22A.svg)**b** 22A · 0.0000\
−0.2344 · π

![tetrazine, BH\&HLYP (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_22_21A.svg)**a** 21A · 2.0000\
−0.3377 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_22_S2.py.txt)

(a, b)

![tetrazine, BH\&HLYP (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1710 · π

![tetrazine, BH\&HLYP (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3462 · σ

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_44.py.txt)

(a, d)

![tetrazine, BH\&HLYP (4,4), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_23A.svg)**d** 23A · 0.0000\
−0.1782 · π

![tetrazine, BH\&HLYP (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_19A.svg)**a** 19A · 2.0000\
−0.4241 · σ

(b, c)

![tetrazine, BH\&HLYP (4,4), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_22A.svg)**c** 22A · 0.0000\
−0.2478 · π

![tetrazine, BH\&HLYP (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_21A.svg)**b** 21A · 2.0000\
−0.3486 · σ

S2, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_44_S2.py.txt)

(a, d)

![tetrazine, BH\&HLYP (4,4), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1741 · π

![tetrazine, BH\&HLYP (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4359 · σ

(b, c)

![tetrazine, BH\&HLYP (4,4), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2723 · π

![tetrazine, BH\&HLYP (4,4), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3557 · σ

### BH\&HLYP, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_66.py.txt)

(a, f)

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_24A.svg)**f** 24A · 0.0000\
−0.1113 · π

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_16A.svg)**a** 16A · 2.0000\
−0.4642 · σ

(b, e)

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_23A.svg)**e** 23A · 0.0000\
−0.2093 · π

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_19A.svg)**b** 19A · 2.0000\
−0.4280 · σ

(c, d)

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_22A.svg)**d** 22A · 0.0000\
−0.2665 · π

![tetrazine, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_21A.svg)**c** 21A · 2.0000\
−0.3547 · σ

**S2**, **T2**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_66_S2.py.txt)

(a, f)

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1090 · π

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_16A.svg)**a** 16A · 2.0000\
−0.4797 · σ

(b, e)

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1843 · π

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_18A.svg)**b** 18A · 2.0000\
−0.4396 · σ

(c, d)

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_22A.svg)**d** 22A · 0.0000\
−0.3374 · π

![tetrazine, BH\&HLYP (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3615 · σ

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_88.py.txt)

(a, h)

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0537 · σ<sup>f</sup>

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_22A.svg)**a** 22A · 2.0000\
−0.3692 · σ

(b, g)

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_23A.svg)**g** 23A · 0.0000\
−0.2772 · π

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_15A.svg)**b** 15A · 2.0000\
−0.6035 · π

(c, f)

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_17A.svg)**f** 17A · 0.0010\
−0.4999 · π

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_18A.svg)**c** 18A · 1.9990\
−0.4972 · π

(d, e)

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_24A.svg)**e** 24A · 0.0002\
−0.2683 · π

![tetrazine, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/bh_88_21A.svg)**d** 21A · 1.9998\
−0.4289 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_22.py.txt)

(a, b)

![tetrazine, M08-SO (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_22_22A.svg)**b** 22A · 0.0000\
−0.2429 · π

![tetrazine, M08-SO (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_22_21A.svg)**a** 21A · 2.0000\
−0.3390 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_22_S2.py.txt)

(a, b)

![tetrazine, M08-SO (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_22_S2_22A.svg)**b** 22A · 0.0000\
−0.1825 · π

![tetrazine, M08-SO (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3468 · σ

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_44.py.txt)

(a, d)

![tetrazine, M08-SO (4,4), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_23A.svg)**d** 23A · 0.0000\
−0.1884 · π

![tetrazine, M08-SO (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_19A.svg)**a** 19A · 2.0000\
−0.4242 · σ

(b, c)

![tetrazine, M08-SO (4,4), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_22A.svg)**c** 22A · 0.0000\
−0.2553 · π

![tetrazine, M08-SO (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_21A.svg)**b** 21A · 2.0000\
−0.3484 · σ

S2, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_44_S2.py.txt)

(a, d)

![tetrazine, M08-SO (4,4), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1853 · π

![tetrazine, M08-SO (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4359 · σ

(b, c)

![tetrazine, M08-SO (4,4), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_S2_22A.svg)**c** 22A · 0.0000\
−0.2776 · π

![tetrazine, M08-SO (4,4), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3550 · σ

### M08-SO, (6,6)

**S1**, **T1**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_66.py.txt)

(a, f)

![tetrazine, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_24A.svg)**f** 24A · 0.0000\
−0.1178 · π

![tetrazine, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_17A.svg)**a** 17A · 2.0000\
−0.4701 · σ

(b, e)

![tetrazine, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_23A.svg)**e** 23A · 0.0000\
−0.2173 · π

![tetrazine, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_19A.svg)**b** 19A · 2.0000\
−0.4281 · σ

(c, d)

![tetrazine, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_22A.svg)**d** 22A · 0.0000\
−0.2732 · π

![tetrazine, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_21A.svg)**c** 21A · 2.0000\
−0.3541 · σ

**S2**, **T2**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_66_S2.py.txt)

(a, f)

![tetrazine, M08-SO (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1148 · π

![tetrazine, M08-SO (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_16A.svg)**a** 16A · 2.0000\
−0.4851 · σ

(b, e)

![tetrazine, M08-SO (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_23A.svg)**e** 23A · 0.0000\
−0.1949 · π

![tetrazine, M08-SO (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_18A.svg)**b** 18A · 2.0000\
−0.4394 · σ

(c, d)

![tetrazine, M08-SO (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_22A.svg)**d** 22A · 0.0000\
−0.3392 · π

![tetrazine, M08-SO (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3603 · σ

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_88.py.txt)

(a, h)

![tetrazine, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0610 · σ<sup>f</sup>

![tetrazine, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_22A.svg)**a** 22A · 2.0000\
−0.3668 · σ

(b, g)

![tetrazine, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_24A.svg)**g** 24A · 0.0000\
−0.2825 · π

![tetrazine, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_15A.svg)**b** 15A · 2.0000\
−0.6107 · π

(c, f)

![tetrazine, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_23A.svg)**f** 23A · 0.0001\
−0.3563 · π

![tetrazine, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_17A.svg)**c** 17A · 1.9999\
−0.4996 · π

(d, e)

![tetrazine, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_21A.svg)**e** 21A · 0.0000\
−0.3950 · π

![tetrazine, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_20A.svg)**d** 20A · 2.0000\
−0.4444 · π

S2, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_88_S2.py.txt)

(a, h)

![tetrazine, M08-SO (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0616 · σ<sup>f</sup>

![tetrazine, M08-SO (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_22A.svg)**a** 22A · 2.0000\
−0.3708 · σ

(b, g)

![tetrazine, M08-SO (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_23A.svg)**g** 23A · 0.0000\
−0.2810 · π

![tetrazine, M08-SO (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_14A.svg)**b** 14A · 2.0000\
−0.6143 · π

(c, f)

![tetrazine, M08-SO (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_18A.svg)**f** 18A · 0.0001\
−0.4986 · π

![tetrazine, M08-SO (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_16A.svg)**c** 16A · 1.9999\
−0.5082 · π

(d, e)

![tetrazine, M08-SO (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_24A.svg)**e** 24A · 0.0000\
−0.2759 · π

![tetrazine, M08-SO (8,8), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/m08_88_S2_21A.svg)**d** 21A · 2.0000\
−0.4403 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_22.py.txt)

(a, b)

![tetrazine, ωB97X (2,2), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_22_22A.svg)**b** 22A · 0.0000\
−0.2762 · π

![tetrazine, ωB97X (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_22_21A.svg)**a** 21A · 2.0000\
−0.3698 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_22_S2.py.txt)

(a, b)

![tetrazine, ωB97X (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_22_S2_22A.svg)**b** 22A · 0.0000\
−0.2174 · π

![tetrazine, ωB97X (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_22_S2_21A.svg)**a** 21A · 2.0000\
−0.3771 · σ

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_44.py.txt)

(a, d)

![tetrazine, ωB97X (4,4), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_23A.svg)**d** 23A · 0.0000\
−0.2209 · π

![tetrazine, ωB97X (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_19A.svg)**a** 19A · 2.0000\
−0.4564 · σ

(b, c)

![tetrazine, ωB97X (4,4), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_22A.svg)**c** 22A · 0.0000\
−0.2874 · π

![tetrazine, ωB97X (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_21A.svg)**b** 21A · 2.0000\
−0.3798 · σ

S2, T2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_44_S2.py.txt)

(a, d)

![tetrazine, ωB97X (4,4), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_S2_23A.svg)**d** 23A · 0.0000\
−0.2196 · π

![tetrazine, ωB97X (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4669 · σ

(b, c)

![tetrazine, ωB97X (4,4), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_S2_22A.svg)**c** 22A · 0.0000\
−0.3070 · π

![tetrazine, ωB97X (4,4), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_44_S2_21A.svg)**b** 21A · 2.0000\
−0.3859 · σ

### ωB97X, (6,6)

**S1**, **T1**

SA: PPS1, OSS1 (a→f), OSS2 (b→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_66.py.txt)

(a, f)

![tetrazine, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_24A.svg)**f** 24A · 0.0000\
−0.1022 · π

![tetrazine, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_17A.svg)**a** 17A · 2.0000\
−0.5073 · σ

(b, e)

![tetrazine, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_23A.svg)**e** 23A · 0.0000\
−0.2310 · π

![tetrazine, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_18A.svg)**b** 18A · 2.0000\
−0.4713 · σ

(c, d)

![tetrazine, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_22A.svg)**d** 22A · 0.0000\
−0.3122 · π

![tetrazine, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_21A.svg)**c** 21A · 2.0000\
−0.3765 · σ

**S2**, **T2**

SA: PPS1, OSS6 (c→e); triplet configuration T_PPS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_66_S2.py.txt)

(a, f)

![tetrazine, ωB97X (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.1441 · π

![tetrazine, ωB97X (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_16A.svg)**a** 16A · 2.0000\
−0.5126 · σ

(b, e)

![tetrazine, ωB97X (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_23A.svg)**e** 23A · 0.0000\
−0.2287 · π

![tetrazine, ωB97X (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_18A.svg)**b** 18A · 2.0000\
−0.4706 · σ

(c, d)

![tetrazine, ωB97X (6,6), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_22A.svg)**d** 22A · 0.0000\
−0.3633 · π

![tetrazine, ωB97X (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_66_S2_21A.svg)**c** 21A · 2.0000\
−0.3915 · σ

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS57 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_88.py.txt)

(a, h)

![tetrazine, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_25A.svg)**h** 25A · 0.0000\
−0.0676 · σ<sup>f</sup>

![tetrazine, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_22A.svg)**a** 22A · 2.0000\
−0.3968 · σ

(b, g)

![tetrazine, ωB97X (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_24A.svg)**g** 24A · 0.0000\
−0.3118 · π

![tetrazine, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_15A.svg)**b** 15A · 2.0000\
−0.6439 · π

(c, f)

![tetrazine, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_23A.svg)**f** 23A · 0.0002\
−0.3859 · π

![tetrazine, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_16A.svg)**c** 16A · 1.9998\
−0.5301 · π

(d, e)

![tetrazine, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_21A.svg)**e** 21A · 0.0001\
−0.4275 · π

![tetrazine, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_20A.svg)**d** 20A · 1.9999\
−0.4789 · π

S2, T2

SA: PPS1, OSS85 (a→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_88_S2.py.txt)

(a, h)

![tetrazine, ωB97X (8,8), S2 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0682 · σ<sup>f</sup>

![tetrazine, ωB97X (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_22A.svg)**a** 22A · 2.0000\
−0.4004 · σ

(b, g)

![tetrazine, ωB97X (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_23A.svg)**g** 23A · 0.0000\
−0.3103 · π

![tetrazine, ωB97X (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_14A.svg)**b** 14A · 2.0000\
−0.6477 · π

(c, f)

![tetrazine, ωB97X (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_18A.svg)**f** 18A · 0.0002\
−0.5239 · π

![tetrazine, ωB97X (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_16A.svg)**c** 16A · 1.9998\
−0.5396 · π

(d, e)

![tetrazine, ωB97X (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_24A.svg)**e** 24A · 0.0001\
−0.3100 · π

![tetrazine, ωB97X (8,8), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_tetrazine/wb_88_S2_21A.svg)**d** 21A · 1.9999\
−0.4746 · π

[← pyrrole](https://reksstudio.github.io/main/results/quest/quest3-pyrrole/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-tetrazine) · [thioacetone →](https://reksstudio.github.io/main/results/quest/quest3-thioacetone/index.md)

## Linked files

[inputs/quest/quest3_tetrazine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_22.py.txt)

[inputs/quest/quest3_tetrazine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_22_S2.py.txt)

[inputs/quest/quest3_tetrazine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_44.py.txt)

[inputs/quest/quest3_tetrazine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_44_S2.py.txt)

[inputs/quest/quest3_tetrazine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_66.py.txt)

[inputs/quest/quest3_tetrazine_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_66_S2.py.txt)

[inputs/quest/quest3_tetrazine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_bh_88.py.txt)

[inputs/quest/quest3_tetrazine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_22.py.txt)

[inputs/quest/quest3_tetrazine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_22_S2.py.txt)

[inputs/quest/quest3_tetrazine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_44.py.txt)

[inputs/quest/quest3_tetrazine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_44_S2.py.txt)

[inputs/quest/quest3_tetrazine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_66.py.txt)

[inputs/quest/quest3_tetrazine_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_66_S2.py.txt)

[inputs/quest/quest3_tetrazine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_88.py.txt)

[inputs/quest/quest3_tetrazine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_m08_88_S2.py.txt)

[inputs/quest/quest3_tetrazine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_22.py.txt)

[inputs/quest/quest3_tetrazine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_22_S2.py.txt)

[inputs/quest/quest3_tetrazine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_44.py.txt)

[inputs/quest/quest3_tetrazine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_44_S2.py.txt)

[inputs/quest/quest3_tetrazine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_66.py.txt)

[inputs/quest/quest3_tetrazine_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_66_S2.py.txt)

[inputs/quest/quest3_tetrazine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_88.py.txt)

[inputs/quest/quest3_tetrazine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_tetrazine_wb_88_S2.py.txt)
