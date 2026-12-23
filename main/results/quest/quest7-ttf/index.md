# TTF — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest7-ttf/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# TTF

QUEST7: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST7.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![TTF: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_ttf.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>3u</sub> 2.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **3.032** | **+0.232** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 3.041 | +0.241 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.146 | +0.346 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.207 | +0.407 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.921** | **+0.121** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 2.939 | +0.139 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.027 | +0.228 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.082 | +0.282 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **3.222** | **+0.422** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 3.255 | +0.455 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.350 | +0.550 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.464 | +0.664 | B<sub>3u</sub> | π→σ<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2u</sub> 3.773 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-s2) | **3.783** | **+0.010** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 3.760 | −0.013 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.787 | +0.014 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.860 | +0.087 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.690 | −0.083 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 3.668 | −0.105 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.689 | −0.084 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.703** | **−0.071** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.059 | +0.286 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.997** | **+0.224** | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.068 | +0.295 | B<sub>2u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.144 | +0.371 | B<sub>2u</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>3u</sub> 2.652 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **2.884** | **+0.232** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 2.896 | +0.244 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.002 | +0.350 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.058 | +0.406 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.831** | **+0.179** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 2.845 | +0.193 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.930 | +0.278 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 2.987 | +0.335 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **3.088** | **+0.436** | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 3.125 | +0.473 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.220 | +0.568 | B<sub>3u</sub> | π→σ<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.334 | +0.682 | B<sub>3u</sub> | π→σ<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>1u</sub> 2.993 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 3.006 | +0.014 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.985** | **−0.008** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 3.120 | +0.127 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.646 | +0.653 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 3.086 | +0.093 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.071** | **+0.079** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 3.187 | +0.194 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.812 | +0.819 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 3.047 | +0.054 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **3.044** | **+0.051** | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 3.187 | +0.194 | B<sub>1u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.650 | +0.657 | B<sub>1u</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22.py.txt)

(a, b)

![TTF, BH\&HLYP (2,2), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_53A.svg)**b** 53A · 0.0000\
−0.0972 · σ

![TTF, BH\&HLYP (2,2), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_52A.svg)**a** 52A · 2.0000\
−0.2144 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22_S2.py.txt)

(a, b)

![TTF, BH\&HLYP (2,2), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_S2_53A.svg)**b** 53A · 0.0000\
−0.0664 · π

![TTF, BH\&HLYP (2,2), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_S2_52A.svg)**a** 52A · 2.0000\
−0.2131 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22_T2.py.txt)

(a, b)

![TTF, BH\&HLYP (2,2), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_T2_53A.svg)**b** 53A · 0.0002\
−0.0680 · π

![TTF, BH\&HLYP (2,2), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_22_T2_52A.svg)**a** 52A · 1.9998\
−0.2101 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44_S1.py.txt)

(a, d)

![TTF, BH\&HLYP (4,4), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S1_54A.svg)**d** 54A · 0.0000\
−0.0935 · π

![TTF, BH\&HLYP (4,4), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S1_51A.svg)**a** 51A · 2.0000\
−0.2867 · π

(b, c)

![TTF, BH\&HLYP (4,4), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S1_53A.svg)**c** 53A · 0.0000\
−0.0995 · σ

![TTF, BH\&HLYP (4,4), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S1_52A.svg)**b** 52A · 2.0000\
−0.2164 · π

S2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44_S2.py.txt)

(a, d)

![TTF, BH\&HLYP (4,4), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S2_53A.svg)**d** 53A · 0.0000\
−0.0828 · π

![TTF, BH\&HLYP (4,4), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S2_51A.svg)**a** 51A · 2.0000\
−0.2863 · π

(b, c)

![TTF, BH\&HLYP (4,4), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S2_54A.svg)**c** 54A · 0.0000\
−0.0762 · π

![TTF, BH\&HLYP (4,4), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_S2_52A.svg)**b** 52A · 2.0000\
−0.2138 · π

**T2**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44.py.txt)

(a, d)

![TTF, BH\&HLYP (4,4), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_53A.svg)**d** 53A · 0.0000\
−0.0920 · π

![TTF, BH\&HLYP (4,4), T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_51A.svg)**a** 51A · 2.0000\
−0.2866 · π

(b, c)

![TTF, BH\&HLYP (4,4), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_54A.svg)**c** 54A · 0.0002\
−0.0854 · π

![TTF, BH\&HLYP (4,4), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_44_52A.svg)**b** 52A · 1.9998\
−0.2173 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66.py.txt)

(a, f)

![TTF, BH\&HLYP (6,6), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_54A.svg)**f** 54A · 0.0000\
−0.1218 · π

![TTF, BH\&HLYP (6,6), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_50A.svg)**a** 50A · 2.0000\
−0.3378 · π

(b, e)

![TTF, BH\&HLYP (6,6), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_53A.svg)**e** 53A · 0.0000\
−0.1365 · π

![TTF, BH\&HLYP (6,6), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_51A.svg)**b** 51A · 2.0000\
−0.2977 · π

(c, d)

![TTF, BH\&HLYP (6,6), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_55A.svg)**d** 55A · 0.0000\
−0.1028 · σ

![TTF, BH\&HLYP (6,6), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_52A.svg)**c** 52A · 2.0000\
−0.2201 · π

S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66_S2.py.txt)

(a, f)

![TTF, BH\&HLYP (6,6), S2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_55A.svg)**f** 55A · 0.0000\
−0.0653 · π

![TTF, BH\&HLYP (6,6), S2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_50A.svg)**a** 50A · 2.0000\
−0.3429 · π

(b, e)

![TTF, BH\&HLYP (6,6), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_53A.svg)**e** 53A · 0.0000\
−0.0782 · π

![TTF, BH\&HLYP (6,6), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_51A.svg)**b** 51A · 2.0000\
−0.2873 · π

(c, d)

![TTF, BH\&HLYP (6,6), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_54A.svg)**d** 54A · 0.0000\
−0.0717 · π

![TTF, BH\&HLYP (6,6), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_S2_52A.svg)**c** 52A · 2.0000\
−0.2166 · π

T2

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66_T2.py.txt)

(a, f)

![TTF, BH\&HLYP (6,6), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_54A.svg)**f** 54A · 0.0000\
−0.1217 · π

![TTF, BH\&HLYP (6,6), T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_50A.svg)**a** 50A · 2.0000\
−0.3383 · π

(b, e)

![TTF, BH\&HLYP (6,6), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_53A.svg)**e** 53A · 0.0000\
−0.1353 · π

![TTF, BH\&HLYP (6,6), T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_51A.svg)**b** 51A · 2.0000\
−0.2957 · π

(c, d)

![TTF, BH\&HLYP (6,6), T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_55A.svg)**d** 55A · 0.0001\
−0.0898 · π

![TTF, BH\&HLYP (6,6), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_66_T2_52A.svg)**c** 52A · 1.9999\
−0.2198 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_88.py.txt)

(a, h)

![TTF, BH\&HLYP (8,8), S1 T1, orbital 56A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_56A.svg)**h** 56A · 0.0000\
−0.1048 · σ

![TTF, BH\&HLYP (8,8), S1 T1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_40A.svg)**a** 40A · 2.0000\
−0.4881 · σ

(b, g)

![TTF, BH\&HLYP (8,8), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_55A.svg)**g** 55A · 0.0000\
−0.1395 · π

![TTF, BH\&HLYP (8,8), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_50A.svg)**b** 50A · 2.0000\
−0.3393 · π

(c, f)

![TTF, BH\&HLYP (8,8), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_53A.svg)**f** 53A · 0.0000\
−0.1522 · π

![TTF, BH\&HLYP (8,8), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_51A.svg)**c** 51A · 2.0000\
−0.2918 · π

(d, e)

![TTF, BH\&HLYP (8,8), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_54A.svg)**e** 54A · 0.0001\
−0.1433 · π

![TTF, BH\&HLYP (8,8), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_52A.svg)**d** 52A · 1.9999\
−0.2239 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_88_S2.py.txt)

(a, h)

![TTF, BH\&HLYP (8,8), S2 T2, orbital 56A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_56A.svg)**h** 56A · 0.0000\
−0.0597 · σ<sup>f</sup>

![TTF, BH\&HLYP (8,8), S2 T2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_41A.svg)**a** 41A · 2.0000\
−0.4956 · σ

(b, g)

![TTF, BH\&HLYP (8,8), S2 T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_55A.svg)**g** 55A · 0.0000\
−0.0736 · π

![TTF, BH\&HLYP (8,8), S2 T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_50A.svg)**b** 50A · 2.0000\
−0.3463 · π

(c, f)

![TTF, BH\&HLYP (8,8), S2 T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_54A.svg)**f** 54A · 0.0000\
−0.0820 · π

![TTF, BH\&HLYP (8,8), S2 T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_51A.svg)**c** 51A · 2.0000\
−0.2926 · π

(d, e)

![TTF, BH\&HLYP (8,8), S2 T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_53A.svg)**e** 53A · 0.0000\
−0.0970 · π

![TTF, BH\&HLYP (8,8), S2 T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/bh_88_S2_52A.svg)**d** 52A · 2.0000\
−0.2231 · π

### M08-SO, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22.py.txt)

(a, b)

![TTF, M08-SO (2,2), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_53A.svg)**b** 53A · 0.0000\
−0.1110 · σ

![TTF, M08-SO (2,2), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_52A.svg)**a** 52A · 2.0000\
−0.2261 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22_S2.py.txt)

(a, b)

![TTF, M08-SO (2,2), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_S2_53A.svg)**b** 53A · 0.0000\
−0.0804 · π

![TTF, M08-SO (2,2), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_S2_52A.svg)**a** 52A · 2.0000\
−0.2252 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22_T2.py.txt)

(a, b)

![TTF, M08-SO (2,2), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_T2_53A.svg)**b** 53A · 0.0001\
−0.0817 · π

![TTF, M08-SO (2,2), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_22_T2_52A.svg)**a** 52A · 1.9999\
−0.2237 · π

### M08-SO, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44_S1.py.txt)

(a, d)

![TTF, M08-SO (4,4), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S1_54A.svg)**d** 54A · 0.0000\
−0.1046 · π

![TTF, M08-SO (4,4), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S1_51A.svg)**a** 51A · 2.0000\
−0.2990 · π

(b, c)

![TTF, M08-SO (4,4), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S1_53A.svg)**c** 53A · 0.0000\
−0.1138 · σ

![TTF, M08-SO (4,4), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S1_52A.svg)**b** 52A · 2.0000\
−0.2282 · π

S2

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44_S2.py.txt)

(a, d)

![TTF, M08-SO (4,4), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S2_53A.svg)**d** 53A · 0.0000\
−0.0980 · π

![TTF, M08-SO (4,4), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S2_51A.svg)**a** 51A · 2.0000\
−0.2993 · π

(b, c)

![TTF, M08-SO (4,4), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S2_54A.svg)**c** 54A · 0.0000\
−0.0883 · π

![TTF, M08-SO (4,4), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_S2_52A.svg)**b** 52A · 2.0000\
−0.2266 · π

**T2**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44.py.txt)

(a, d)

![TTF, M08-SO (4,4), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_53A.svg)**d** 53A · 0.0000\
−0.1030 · π

![TTF, M08-SO (4,4), T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_51A.svg)**a** 51A · 2.0000\
−0.2989 · π

(b, c)

![TTF, M08-SO (4,4), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_54A.svg)**c** 54A · 0.0001\
−0.0972 · π

![TTF, M08-SO (4,4), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_44_52A.svg)**b** 52A · 1.9999\
−0.2294 · π

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66.py.txt)

(a, f)

![TTF, M08-SO (6,6), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_54A.svg)**f** 54A · 0.0000\
−0.1301 · π

![TTF, M08-SO (6,6), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_50A.svg)**a** 50A · 2.0000\
−0.3469 · π

(b, e)

![TTF, M08-SO (6,6), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_53A.svg)**e** 53A · 0.0000\
−0.1464 · π

![TTF, M08-SO (6,6), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_51A.svg)**b** 51A · 2.0000\
−0.3087 · π

(c, d)

![TTF, M08-SO (6,6), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_55A.svg)**d** 55A · 0.0000\
−0.1172 · σ

![TTF, M08-SO (6,6), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_52A.svg)**c** 52A · 2.0000\
−0.2315 · π

S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66_S2.py.txt)

(a, f)

![TTF, M08-SO (6,6), S2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_55A.svg)**f** 55A · 0.0000\
−0.0781 · π

![TTF, M08-SO (6,6), S2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_50A.svg)**a** 50A · 2.0000\
−0.3522 · π

(b, e)

![TTF, M08-SO (6,6), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_53A.svg)**e** 53A · 0.0000\
−0.0932 · π

![TTF, M08-SO (6,6), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_51A.svg)**b** 51A · 2.0000\
−0.3004 · π

(c, d)

![TTF, M08-SO (6,6), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_54A.svg)**d** 54A · 0.0000\
−0.0852 · π

![TTF, M08-SO (6,6), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_S2_52A.svg)**c** 52A · 2.0000\
−0.2295 · π

T2

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66_T2.py.txt)

(a, f)

![TTF, M08-SO (6,6), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_54A.svg)**f** 54A · 0.0000\
−0.1299 · π

![TTF, M08-SO (6,6), T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_50A.svg)**a** 50A · 2.0000\
−0.3477 · π

(b, e)

![TTF, M08-SO (6,6), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_53A.svg)**e** 53A · 0.0000\
−0.1450 · π

![TTF, M08-SO (6,6), T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_51A.svg)**b** 51A · 2.0000\
−0.3069 · π

(c, d)

![TTF, M08-SO (6,6), T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_55A.svg)**d** 55A · 0.0000\
−0.1016 · π

![TTF, M08-SO (6,6), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_66_T2_52A.svg)**c** 52A · 2.0000\
−0.2316 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_88_S1.py.txt)

(a, h)

![TTF, M08-SO (8,8), S1 T1, orbital 56A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_56A.svg)**h** 56A · 0.0000\
−0.1177 · σ

![TTF, M08-SO (8,8), S1 T1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_42A.svg)**a** 42A · 2.0000\
−0.4798 · σ

(b, g)

![TTF, M08-SO (8,8), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_55A.svg)**g** 55A · 0.0000\
−0.1413 · π

![TTF, M08-SO (8,8), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_50A.svg)**b** 50A · 2.0000\
−0.3481 · π

(c, f)

![TTF, M08-SO (8,8), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_54A.svg)**f** 54A · 0.0000\
−0.1550 · π

![TTF, M08-SO (8,8), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_51A.svg)**c** 51A · 2.0000\
−0.3037 · π

(d, e)

![TTF, M08-SO (8,8), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_53A.svg)**e** 53A · 0.0000\
−0.1576 · π

![TTF, M08-SO (8,8), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_S1_52A.svg)**d** 52A · 2.0000\
−0.2342 · π

**S2**, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_88.py.txt)

(a, h)

![TTF, M08-SO (8,8), S2 T2, orbital 56A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_56A.svg)**h** 56A · 0.0000\
−0.0647 · σ<sup>f</sup>

![TTF, M08-SO (8,8), S2 T2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_41A.svg)**a** 41A · 2.0000\
−0.5026 · σ

(b, g)

![TTF, M08-SO (8,8), S2 T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_55A.svg)**g** 55A · 0.0000\
−0.0960 · π

![TTF, M08-SO (8,8), S2 T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_50A.svg)**b** 50A · 2.0000\
−0.3655 · π

(c, f)

![TTF, M08-SO (8,8), S2 T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_54A.svg)**f** 54A · 0.0000\
−0.1018 · π

![TTF, M08-SO (8,8), S2 T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_51A.svg)**c** 51A · 2.0000\
−0.3135 · π

(d, e)

![TTF, M08-SO (8,8), S2 T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_53A.svg)**e** 53A · 0.0000\
−0.1318 · π

![TTF, M08-SO (8,8), S2 T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/m08_88_52A.svg)**d** 52A · 2.0000\
−0.2433 · π

### ωB97X, (2,2)

**S1**, **T1**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22.py.txt)

(a, b)

![TTF, ωB97X (2,2), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_53A.svg)**b** 53A · 0.0000\
−0.1331 · σ

![TTF, ωB97X (2,2), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_52A.svg)**a** 52A · 2.0000\
−0.2591 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22_S2.py.txt)

(a, b)

![TTF, ωB97X (2,2), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_S2_53A.svg)**b** 53A · 0.0000\
−0.0932 · π

![TTF, ωB97X (2,2), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_S2_52A.svg)**a** 52A · 2.0000\
−0.2580 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22_T2.py.txt)

(a, b)

![TTF, ωB97X (2,2), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_T2_53A.svg)**b** 53A · 0.0002\
−0.1122 · π

![TTF, ωB97X (2,2), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_22_T2_52A.svg)**a** 52A · 1.9998\
−0.2571 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44_S1.py.txt)

(a, d)

![TTF, ωB97X (4,4), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_S1_54A.svg)**d** 54A · 0.0000\
−0.1172 · π

![TTF, ωB97X (4,4), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_S1_51A.svg)**a** 51A · 2.0000\
−0.3332 · π

(b, c)

![TTF, ωB97X (4,4), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_S1_53A.svg)**c** 53A · 0.0000\
−0.1354 · σ

![TTF, ωB97X (4,4), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_S1_52A.svg)**b** 52A · 2.0000\
−0.2607 · π

**S2**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44.py.txt)

(a, d)

![TTF, ωB97X (4,4), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_53A.svg)**d** 53A · 0.0000\
−0.1135 · π

![TTF, ωB97X (4,4), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_51A.svg)**a** 51A · 2.0000\
−0.3325 · π

(b, c)

![TTF, ωB97X (4,4), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_54A.svg)**c** 54A · 0.0000\
−0.1113 · π

![TTF, ωB97X (4,4), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_52A.svg)**b** 52A · 2.0000\
−0.2598 · π

**T2**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44_T2.py.txt)

(a, d)

![TTF, ωB97X (4,4), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_T2_54A.svg)**d** 54A · 0.0000\
−0.0811 · π

![TTF, ωB97X (4,4), T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_T2_50A.svg)**a** 50A · 2.0000\
−0.3848 · π

(b, c)

![TTF, ωB97X (4,4), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_T2_53A.svg)**c** 53A · 0.0003\
−0.1326 · π

![TTF, ωB97X (4,4), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_44_T2_52A.svg)**b** 52A · 1.9997\
−0.2657 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66.py.txt)

(a, f)

![TTF, ωB97X (6,6), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_54A.svg)**f** 54A · 0.0000\
−0.1621 · π

![TTF, ωB97X (6,6), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_50A.svg)**a** 50A · 2.0000\
−0.3848 · π

(b, e)

![TTF, ωB97X (6,6), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_53A.svg)**e** 53A · 0.0000\
−0.1778 · π

![TTF, ωB97X (6,6), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_51A.svg)**b** 51A · 2.0000\
−0.3422 · π

(c, d)

![TTF, ωB97X (6,6), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_55A.svg)**d** 55A · 0.0000\
−0.1391 · σ

![TTF, ωB97X (6,6), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_52A.svg)**c** 52A · 2.0000\
−0.2641 · π

S2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66_S2.py.txt)

(a, f)

![TTF, ωB97X (6,6), S2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_55A.svg)**f** 55A · 0.0000\
−0.0962 · π

![TTF, ωB97X (6,6), S2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_50A.svg)**a** 50A · 2.0000\
−0.3901 · π

(b, e)

![TTF, ωB97X (6,6), S2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_54A.svg)**e** 54A · 0.0000\
−0.1101 · π

![TTF, ωB97X (6,6), S2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_51A.svg)**b** 51A · 2.0000\
−0.3356 · π

(c, d)

![TTF, ωB97X (6,6), S2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_53A.svg)**d** 53A · 0.0001\
−0.1126 · π

![TTF, ωB97X (6,6), S2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_S2_52A.svg)**c** 52A · 1.9999\
−0.2616 · π

T2

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66_T2.py.txt)

(a, f)

![TTF, ωB97X (6,6), T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_54A.svg)**f** 54A · 0.0000\
−0.1622 · π

![TTF, ωB97X (6,6), T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_50A.svg)**a** 50A · 2.0000\
−0.3863 · π

(b, e)

![TTF, ωB97X (6,6), T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_53A.svg)**e** 53A · 0.0000\
−0.1769 · π

![TTF, ωB97X (6,6), T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_51A.svg)**b** 51A · 2.0000\
−0.3406 · π

(c, d)

![TTF, ωB97X (6,6), T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_55A.svg)**d** 55A · 0.0001\
−0.1345 · π

![TTF, ωB97X (6,6), T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_66_T2_52A.svg)**c** 52A · 1.9999\
−0.2657 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_88.py.txt)

(a, h)

![TTF, ωB97X (8,8), S1 T1, orbital 56A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_56A.svg)**h** 56A · 0.0000\
−0.1430 · σ

![TTF, ωB97X (8,8), S1 T1, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_42A.svg)**a** 42A · 2.0000\
−0.5208 · σ

(b, g)

![TTF, ωB97X (8,8), S1 T1, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_55A.svg)**g** 55A · 0.0000\
−0.1744 · π

![TTF, ωB97X (8,8), S1 T1, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_50A.svg)**b** 50A · 2.0000\
−0.3889 · π

(c, f)

![TTF, ωB97X (8,8), S1 T1, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_54A.svg)**f** 54A · 0.0000\
−0.1876 · π

![TTF, ωB97X (8,8), S1 T1, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_51A.svg)**c** 51A · 2.0000\
−0.3423 · π

(d, e)

![TTF, ωB97X (8,8), S1 T1, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_53A.svg)**e** 53A · 0.0000\
−0.2074 · π

![TTF, ωB97X (8,8), S1 T1, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_52A.svg)**d** 52A · 2.0000\
−0.2692 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_88_S2.py.txt)

(a, h)

![TTF, ωB97X (8,8), S2 T2, orbital 66A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_66A.svg)**h** 66A · 0.0000\
0.0893 · σ<sup>f</sup>

![TTF, ωB97X (8,8), S2 T2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_41A.svg)**a** 41A · 2.0000\
−0.5332 · σ

(b, g)

![TTF, ωB97X (8,8), S2 T2, orbital 55A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_55A.svg)**g** 55A · 0.0000\
−0.1095 · π

![TTF, ωB97X (8,8), S2 T2, orbital 50A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_50A.svg)**b** 50A · 2.0000\
−0.3988 · π

(c, f)

![TTF, ωB97X (8,8), S2 T2, orbital 54A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_54A.svg)**f** 54A · 0.0000\
−0.1155 · π

![TTF, ωB97X (8,8), S2 T2, orbital 51A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_51A.svg)**c** 51A · 2.0000\
−0.3445 · π

(d, e)

![TTF, ωB97X (8,8), S2 T2, orbital 53A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_53A.svg)**e** 53A · 0.0001\
−0.1389 · π

![TTF, ωB97X (8,8), S2 T2, orbital 52A](https://reksstudio.github.io/figures/quest/orb/quest7_ttf/wb_88_S2_52A.svg)**d** 52A · 1.9999\
−0.2705 · π

[← thienothiophene](https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest7-ttf)

## Linked files

[inputs/quest/quest7_ttf_bh_22.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22.py.txt)

[inputs/quest/quest7_ttf_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22_S2.py.txt)

[inputs/quest/quest7_ttf_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_22_T2.py.txt)

[inputs/quest/quest7_ttf_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44_S1.py.txt)

[inputs/quest/quest7_ttf_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44_S2.py.txt)

[inputs/quest/quest7_ttf_bh_44.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_44.py.txt)

[inputs/quest/quest7_ttf_bh_66.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66.py.txt)

[inputs/quest/quest7_ttf_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66_S2.py.txt)

[inputs/quest/quest7_ttf_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_66_T2.py.txt)

[inputs/quest/quest7_ttf_bh_88.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_88.py.txt)

[inputs/quest/quest7_ttf_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_bh_88_S2.py.txt)

[inputs/quest/quest7_ttf_m08_22.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22.py.txt)

[inputs/quest/quest7_ttf_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22_S2.py.txt)

[inputs/quest/quest7_ttf_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_22_T2.py.txt)

[inputs/quest/quest7_ttf_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44_S1.py.txt)

[inputs/quest/quest7_ttf_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44_S2.py.txt)

[inputs/quest/quest7_ttf_m08_44.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_44.py.txt)

[inputs/quest/quest7_ttf_m08_66.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66.py.txt)

[inputs/quest/quest7_ttf_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66_S2.py.txt)

[inputs/quest/quest7_ttf_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_66_T2.py.txt)

[inputs/quest/quest7_ttf_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_88_S1.py.txt)

[inputs/quest/quest7_ttf_m08_88.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_m08_88.py.txt)

[inputs/quest/quest7_ttf_wb_22.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22.py.txt)

[inputs/quest/quest7_ttf_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22_S2.py.txt)

[inputs/quest/quest7_ttf_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_22_T2.py.txt)

[inputs/quest/quest7_ttf_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44_S1.py.txt)

[inputs/quest/quest7_ttf_wb_44.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44.py.txt)

[inputs/quest/quest7_ttf_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_44_T2.py.txt)

[inputs/quest/quest7_ttf_wb_66.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66.py.txt)

[inputs/quest/quest7_ttf_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66_S2.py.txt)

[inputs/quest/quest7_ttf_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_66_T2.py.txt)

[inputs/quest/quest7_ttf_wb_88.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_88.py.txt)

[inputs/quest/quest7_ttf_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest7_ttf_wb_88_S2.py.txt)
