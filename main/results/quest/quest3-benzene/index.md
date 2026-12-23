# benzene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-benzene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# benzene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![benzene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_benzene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>2u</sub> 5.06 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 6.270 | +1.210 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.881 | +0.821 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.272** | **+0.212** | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.351 | +0.291 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 6.192 | +1.132 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.772 | +0.712 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.292** | **+0.232** | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.347 | +0.287 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 6.364 | +1.304 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.970 | +0.910 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.374** | **+0.314** | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.435 | +0.375 | B<sub>3u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>1u</sub> 6.45 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 6.764 | +0.314 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 6.323 | −0.127 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **6.444** | **−0.006** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.442 | −0.008 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **6.426** | **−0.024** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 5.911 | −0.539 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 5.940 | −0.510 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 6.078 | −0.372 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.715 | +0.264 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.227 | −0.223 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 6.266 | −0.184 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **6.399** | **−0.051** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1u</sub> 4.16 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.656 | +0.496 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t1) | 4.418 | +0.258 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t1) | **4.158** | **−0.002** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.152 | −0.008 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.809 | +0.649 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.596 | +0.436 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t1) | **4.289** | **+0.129** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.301 | +0.141 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.739 | +0.579 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.527 | +0.367 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-t1) | **4.230** | **+0.070** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.255 | +0.095 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: E<sub>1u</sub> 4.85 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.687 | −0.163 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 5.048 | +0.198 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t1) | **4.851** | **+0.001** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 4.856 | +0.006 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.803** | **−0.047** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 5.196 | +0.346 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 4.960 | +0.110 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.001 | +0.151 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 4.780 | −0.070 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 5.165 | +0.315 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.868** | **+0.018** | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.920 | +0.070 | B<sub>2u</sub><sup>a</sup> | π→π<sup>\*</sup> |

<sup>a</sup> SSR irrep in the abelian subgroup, consistent with the TBE irrep by the correlation D<sub>6h</sub> → D<sub>2h</sub>.

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22.py.txt)

(a, b)

![benzene, BH\&HLYP (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_22A.svg)**b** 22A · 0.0000\
−0.0845 · π

![benzene, BH\&HLYP (2,2), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_20A.svg)**a** 20A · 2.0000\
−0.3090 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22_S2.py.txt)

(a, b)

![benzene, BH\&HLYP (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_S2_22A.svg)**b** 22A · 0.0001\
−0.0889 · π

![benzene, BH\&HLYP (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_S2_21A.svg)**a** 21A · 1.9999\
−0.3030 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22_T1.py.txt)

(a, b)

![benzene, BH\&HLYP (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_T1_22A.svg)**b** 22A · 0.0001\
−0.0890 · π

![benzene, BH\&HLYP (2,2), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_22_T1_21A.svg)**a** 21A · 1.9999\
−0.3023 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44.py.txt)

(a, d)

![benzene, BH\&HLYP (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_23A.svg)**d** 23A · 0.0001\
−0.0837 · π

![benzene, BH\&HLYP (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_21A.svg)**a** 21A · 1.9999\
−0.3056 · π

(b, c)

![benzene, BH\&HLYP (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_22A.svg)**c** 22A · 0.0001\
−0.0963 · π

![benzene, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_20A.svg)**b** 20A · 1.9999\
−0.3064 · π

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_S2.py.txt)

(a, d)

![benzene, BH\&HLYP (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_S2_23A.svg)**d** 23A · 0.0001\
−0.0967 · π

![benzene, BH\&HLYP (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_S2_21A.svg)**a** 21A · 1.9999\
−0.3094 · π

(b, c)

![benzene, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_S2_22A.svg)**c** 22A · 0.0002\
−0.1475 · π

![benzene, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_S2_20A.svg)**b** 20A · 1.9998\
−0.3148 · π

T1

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_T1.py.txt)

(a, d)

![benzene, BH\&HLYP (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T1_22A.svg)**d** 22A · 0.0003\
−0.1436 · π

![benzene, BH\&HLYP (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T1_20A.svg)**a** 20A · 1.9997\
−0.3146 · π

(b, c)

![benzene, BH\&HLYP (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T1_23A.svg)**c** 23A · 0.0001\
−0.0997 · π

![benzene, BH\&HLYP (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T1_21A.svg)**b** 21A · 1.9999\
−0.3109 · π

T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_T2.py.txt)

(a, d)

![benzene, BH\&HLYP (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T2_23A.svg)**d** 23A · 0.0003\
−0.1015 · π

![benzene, BH\&HLYP (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T2_21A.svg)**a** 21A · 1.9997\
−0.3106 · π

(b, c)

![benzene, BH\&HLYP (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T2_22A.svg)**c** 22A · 0.0002\
−0.1422 · π

![benzene, BH\&HLYP (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_44_T2_20A.svg)**b** 20A · 1.9998\
−0.3154 · π

### BH\&HLYP, (6,6)

**S1**

SA: PPS1, OSS6 (c→e), OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66.py.txt)

(a, f)

![benzene, BH\&HLYP (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_24A.svg)**f** 24A · 0.0000\
−0.0369 · π

![benzene, BH\&HLYP (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_17A.svg)**a** 17A · 2.0000\
−0.4388 · π

(b, e)

![benzene, BH\&HLYP (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_23A.svg)**e** 23A · 0.0003\
−0.1213 · π

![benzene, BH\&HLYP (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_21A.svg)**b** 21A · 1.9997\
−0.3105 · π

(c, d)

![benzene, BH\&HLYP (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_22A.svg)**d** 22A · 0.0002\
−0.1214 · π

![benzene, BH\&HLYP (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_20A.svg)**c** 20A · 1.9998\
−0.3117 · π

**S2**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66_S2.py.txt)

(a, f)

![benzene, BH\&HLYP (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0330 · π

![benzene, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_17A.svg)**a** 17A · 2.0000\
−0.4431 · π

(b, e)

![benzene, BH\&HLYP (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_23A.svg)**e** 23A · 0.0004\
−0.1247 · π

![benzene, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_21A.svg)**b** 21A · 1.9996\
−0.3147 · π

(c, d)

![benzene, BH\&HLYP (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_22A.svg)**d** 22A · 0.0003\
−0.1944 · π

![benzene, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_S2_20A.svg)**c** 20A · 1.9997\
−0.3222 · π

**T1**, **T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66_T1.py.txt)

(a, f)

![benzene, BH\&HLYP (6,6), T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_24A.svg)**f** 24A · 0.0000\
−0.0333 · π

![benzene, BH\&HLYP (6,6), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_17A.svg)**a** 17A · 2.0000\
−0.4437 · π

(b, e)

![benzene, BH\&HLYP (6,6), T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_23A.svg)**e** 23A · 0.0001\
−0.1203 · π

![benzene, BH\&HLYP (6,6), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_21A.svg)**b** 21A · 1.9999\
−0.3158 · π

(c, d)

![benzene, BH\&HLYP (6,6), T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_22A.svg)**d** 22A · 0.0003\
−0.1973 · π

![benzene, BH\&HLYP (6,6), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_66_T1_20A.svg)**c** 20A · 1.9997\
−0.3190 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88.py.txt)

(a, h)

![benzene, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_25A.svg)**h** 25A · 0.0000\
−0.0850 · σ<sup>f</sup>

![benzene, BH\&HLYP (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_12A.svg)**a** 12A · 2.0000\
−0.6202 · σ

(b, g)

![benzene, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_24A.svg)**g** 24A · 0.0000\
−0.1314 · π

![benzene, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_17A.svg)**b** 17A · 2.0000\
−0.4461 · π

(c, f)

![benzene, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_23A.svg)**f** 23A · 0.0003\
−0.1631 · π

![benzene, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_21A.svg)**c** 21A · 1.9997\
−0.3201 · π

(d, e)

![benzene, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_22A.svg)**e** 22A · 0.0002\
−0.1632 · π

![benzene, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_20A.svg)**d** 20A · 1.9998\
−0.3213 · π

S2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88_S2.py.txt)

(a, h)

![benzene, BH\&HLYP (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0836 · σ<sup>f</sup>

![benzene, BH\&HLYP (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_12A.svg)**a** 12A · 2.0000\
−0.6243 · σ

(b, g)

![benzene, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_24A.svg)**g** 24A · 0.0000\
−0.1273 · π

![benzene, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_17A.svg)**b** 17A · 2.0000\
−0.4551 · π

(c, f)

![benzene, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_23A.svg)**f** 23A · 0.0001\
−0.1608 · π

![benzene, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_20A.svg)**c** 20A · 1.9999\
−0.3322 · π

(d, e)

![benzene, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_22A.svg)**e** 22A · 0.0003\
−0.2904 · π

![benzene, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_S2_21A.svg)**d** 21A · 1.9997\
−0.3304 · π

T2

SA: PPS1, OSS3 (c→f), OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88_T2.py.txt)

(a, h)

![benzene, BH\&HLYP (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_25A.svg)**h** 25A · 0.0000\
−0.0850 · σ<sup>f</sup>

![benzene, BH\&HLYP (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_12A.svg)**a** 12A · 2.0000\
−0.6203 · σ

(b, g)

![benzene, BH\&HLYP (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_24A.svg)**g** 24A · 0.0000\
−0.1317 · π

![benzene, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_17A.svg)**b** 17A · 2.0000\
−0.4460 · π

(c, f)

![benzene, BH\&HLYP (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_23A.svg)**f** 23A · 0.0002\
−0.1612 · π

![benzene, BH\&HLYP (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_20A.svg)**c** 20A · 1.9998\
−0.3248 · π

(d, e)

![benzene, BH\&HLYP (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_22A.svg)**e** 22A · 0.0002\
−0.1663 · π

![benzene, BH\&HLYP (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/bh_88_T2_21A.svg)**d** 21A · 1.9998\
−0.3196 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22_S1.py.txt)

(a, b)

![benzene, M08-SO (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_S1_22A.svg)**b** 22A · 0.0000\
−0.0996 · π

![benzene, M08-SO (2,2), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_S1_20A.svg)**a** 20A · 2.0000\
−0.3238 · π

**S2**, **T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22.py.txt)

(a, b)

![benzene, M08-SO (2,2), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_22A.svg)**b** 22A · 0.0000\
−0.1092 · π

![benzene, M08-SO (2,2), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_21A.svg)**a** 21A · 2.0000\
−0.3188 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22_T1.py.txt)

(a, b)

![benzene, M08-SO (2,2), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_T1_22A.svg)**b** 22A · 0.0000\
−0.1095 · π

![benzene, M08-SO (2,2), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_22_T1_21A.svg)**a** 21A · 2.0000\
−0.3184 · π

### M08-SO, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44.py.txt)

(a, d)

![benzene, M08-SO (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_23A.svg)**d** 23A · 0.0000\
−0.1039 · π

![benzene, M08-SO (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_21A.svg)**a** 21A · 2.0000\
−0.3219 · π

(b, c)

![benzene, M08-SO (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_22A.svg)**c** 22A · 0.0000\
−0.1169 · π

![benzene, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_20A.svg)**b** 20A · 2.0000\
−0.3224 · π

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44_S2.py.txt)

(a, d)

![benzene, M08-SO (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1169 · π

![benzene, M08-SO (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_S2_21A.svg)**a** 21A · 2.0000\
−0.3247 · π

(b, c)

![benzene, M08-SO (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_S2_22A.svg)**c** 22A · 0.0000\
−0.1587 · π

![benzene, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_S2_20A.svg)**b** 20A · 2.0000\
−0.3295 · π

T1, T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44_T1.py.txt)

(a, d)

![benzene, M08-SO (4,4), T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_T1_23A.svg)**d** 23A · 0.0000\
−0.1168 · π

![benzene, M08-SO (4,4), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_T1_21A.svg)**a** 21A · 2.0000\
−0.3254 · π

(b, c)

![benzene, M08-SO (4,4), T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_T1_22A.svg)**c** 22A · 0.0000\
−0.1544 · π

![benzene, M08-SO (4,4), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_44_T1_20A.svg)**b** 20A · 2.0000\
−0.3290 · π

### M08-SO, (6,6)

**S1**

SA: PPS1, OSS6 (c→e), OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66.py.txt)

(a, f)

![benzene, M08-SO (6,6), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_24A.svg)**f** 24A · 0.0000\
−0.0506 · π

![benzene, M08-SO (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_17A.svg)**a** 17A · 2.0000\
−0.4524 · π

(b, e)

![benzene, M08-SO (6,6), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_22A.svg)**e** 22A · 0.0001\
−0.1368 · π

![benzene, M08-SO (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_21A.svg)**b** 21A · 1.9999\
−0.3254 · π

(c, d)

![benzene, M08-SO (6,6), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_23A.svg)**d** 23A · 0.0000\
−0.1350 · π

![benzene, M08-SO (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_20A.svg)**c** 20A · 2.0000\
−0.3257 · π

S2

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66_S2.py.txt)

(a, f)

![benzene, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0462 · π

![benzene, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_17A.svg)**a** 17A · 2.0000\
−0.4570 · π

(b, e)

![benzene, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_23A.svg)**e** 23A · 0.0001\
−0.1391 · π

![benzene, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_21A.svg)**b** 21A · 1.9999\
−0.3294 · π

(c, d)

![benzene, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_22A.svg)**d** 22A · 0.0000\
−0.2046 · π

![benzene, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_S2_20A.svg)**c** 20A · 2.0000\
−0.3351 · π

**T1**, T2

SA: PPS1, OSS6 (c→e), OSS5 (b→d); triplet configurations T_PPS2 (b→e), T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66_T1.py.txt)

(a, f)

![benzene, M08-SO (6,6), T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_24A.svg)**f** 24A · 0.0000\
−0.0509 · π

![benzene, M08-SO (6,6), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_17A.svg)**a** 17A · 2.0000\
−0.4478 · π

(b, e)

![benzene, M08-SO (6,6), T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_22A.svg)**e** 22A · 0.0001\
−0.1376 · π

![benzene, M08-SO (6,6), T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_21A.svg)**b** 21A · 1.9999\
−0.3276 · π

(c, d)

![benzene, M08-SO (6,6), T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_23A.svg)**d** 23A · 0.0000\
−0.1355 · π

![benzene, M08-SO (6,6), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_66_T1_20A.svg)**c** 20A · 2.0000\
−0.3276 · π

### M08-SO, (8,8)

S1, T1, T2

SA: PPS1, OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_88.py.txt)

(a, h)

![benzene, M08-SO (8,8), S1 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_25A.svg)**h** 25A · 0.0000\
−0.0979 · σ<sup>f</sup>

![benzene, M08-SO (8,8), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_12A.svg)**a** 12A · 2.0000\
−0.6242 · σ

(b, g)

![benzene, M08-SO (8,8), S1 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_24A.svg)**g** 24A · 0.0000\
−0.1399 · π

![benzene, M08-SO (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_17A.svg)**b** 17A · 2.0000\
−0.4591 · π

(c, f)

![benzene, M08-SO (8,8), S1 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_22A.svg)**f** 22A · 0.0001\
−0.1763 · π

![benzene, M08-SO (8,8), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_21A.svg)**c** 21A · 1.9999\
−0.3343 · π

(d, e)

![benzene, M08-SO (8,8), S1 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_23A.svg)**e** 23A · 0.0000\
−0.1744 · π

![benzene, M08-SO (8,8), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_20A.svg)**d** 20A · 2.0000\
−0.3346 · π

S2

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_88_S2.py.txt)

(a, h)

![benzene, M08-SO (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_25A.svg)**h** 25A · 0.0000\
−0.0961 · σ<sup>f</sup>

![benzene, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_12A.svg)**a** 12A · 2.0000\
−0.6275 · σ

(b, g)

![benzene, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_24A.svg)**g** 24A · 0.0000\
−0.1348 · π

![benzene, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_17A.svg)**b** 17A · 2.0000\
−0.4678 · π

(c, f)

![benzene, M08-SO (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_23A.svg)**f** 23A · 0.0001\
−0.1774 · π

![benzene, M08-SO (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_21A.svg)**c** 21A · 1.9999\
−0.3400 · π

(d, e)

![benzene, M08-SO (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_22A.svg)**e** 22A · 0.0000\
−0.2932 · π

![benzene, M08-SO (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/m08_88_S2_20A.svg)**d** 20A · 2.0000\
−0.3509 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22.py.txt)

(a, b)

![benzene, ωB97X (2,2), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_22A.svg)**b** 22A · 0.0000\
−0.1298 · π

![benzene, ωB97X (2,2), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_20A.svg)**a** 20A · 2.0000\
−0.3598 · π

S2, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22_S2.py.txt)

(a, b)

![benzene, ωB97X (2,2), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_S2_22A.svg)**b** 22A · 0.0001\
−0.1383 · π

![benzene, ωB97X (2,2), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_S2_21A.svg)**a** 21A · 1.9999\
−0.3525 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22_T2.py.txt)

(a, b)

![benzene, ωB97X (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_T2_22A.svg)**b** 22A · 0.0001\
−0.1381 · π

![benzene, ωB97X (2,2), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_22_T2_21A.svg)**a** 21A · 1.9999\
−0.3536 · π

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44.py.txt)

(a, d)

![benzene, ωB97X (4,4), S1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_23A.svg)**d** 23A · 0.0001\
−0.1301 · π

![benzene, ωB97X (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_21A.svg)**a** 21A · 1.9999\
−0.3566 · π

(b, c)

![benzene, ωB97X (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_22A.svg)**c** 22A · 0.0001\
−0.1438 · π

![benzene, ωB97X (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_20A.svg)**b** 20A · 1.9999\
−0.3569 · π

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_S2.py.txt)

(a, d)

![benzene, ωB97X (4,4), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_S2_23A.svg)**d** 23A · 0.0000\
−0.1450 · π

![benzene, ωB97X (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_S2_21A.svg)**a** 21A · 2.0000\
−0.3603 · π

(b, c)

![benzene, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_S2_22A.svg)**c** 22A · 0.0001\
−0.1892 · π

![benzene, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_S2_20A.svg)**b** 20A · 1.9999\
−0.3653 · π

T1

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_T1.py.txt)

(a, d)

![benzene, ωB97X (4,4), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T1_22A.svg)**d** 22A · 0.0001\
−0.1858 · π

![benzene, ωB97X (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T1_20A.svg)**a** 20A · 1.9999\
−0.3643 · π

(b, c)

![benzene, ωB97X (4,4), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T1_23A.svg)**c** 23A · 0.0001\
−0.1443 · π

![benzene, ωB97X (4,4), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T1_21A.svg)**b** 21A · 1.9999\
−0.3612 · π

T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_T2.py.txt)

(a, d)

![benzene, ωB97X (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T2_23A.svg)**d** 23A · 0.0001\
−0.1450 · π

![benzene, ωB97X (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T2_21A.svg)**a** 21A · 1.9999\
−0.3607 · π

(b, c)

![benzene, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T2_22A.svg)**c** 22A · 0.0001\
−0.1847 · π

![benzene, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_44_T2_20A.svg)**b** 20A · 1.9999\
−0.3653 · π

### ωB97X, (6,6)

**S1**, **T2**

SA: PPS1, OSS6 (c→e), OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66.py.txt)

(a, f)

![benzene, ωB97X (6,6), S1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_24A.svg)**f** 24A · 0.0000\
−0.0789 · π

![benzene, ωB97X (6,6), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_17A.svg)**a** 17A · 2.0000\
−0.4903 · π

(b, e)

![benzene, ωB97X (6,6), S1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_23A.svg)**e** 23A · 0.0001\
−0.1646 · π

![benzene, ωB97X (6,6), S1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_21A.svg)**b** 21A · 1.9999\
−0.3597 · π

(c, d)

![benzene, ωB97X (6,6), S1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_22A.svg)**d** 22A · 0.0001\
−0.1654 · π

![benzene, ωB97X (6,6), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_20A.svg)**c** 20A · 1.9999\
−0.3609 · π

S2

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66_S2.py.txt)

(a, f)

![benzene, ωB97X (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_24A.svg)**f** 24A · 0.0000\
−0.0755 · π

![benzene, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_17A.svg)**a** 17A · 2.0000\
−0.4941 · π

(b, e)

![benzene, ωB97X (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_23A.svg)**e** 23A · 0.0002\
−0.1680 · π

![benzene, ωB97X (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_21A.svg)**b** 21A · 1.9998\
−0.3636 · π

(c, d)

![benzene, ωB97X (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_22A.svg)**d** 22A · 0.0001\
−0.2354 · π

![benzene, ωB97X (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_S2_20A.svg)**c** 20A · 1.9999\
−0.3703 · π

**T1**

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66_T1.py.txt)

(a, f)

![benzene, ωB97X (6,6), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_24A.svg)**f** 24A · 0.0000\
−0.0763 · π

![benzene, ωB97X (6,6), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_17A.svg)**a** 17A · 2.0000\
−0.4945 · π

(b, e)

![benzene, ωB97X (6,6), T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_22A.svg)**e** 22A · 0.0002\
−0.2351 · π

![benzene, ωB97X (6,6), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_20A.svg)**b** 20A · 1.9998\
−0.3686 · π

(c, d)

![benzene, ωB97X (6,6), T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_23A.svg)**d** 23A · 0.0001\
−0.1677 · π

![benzene, ωB97X (6,6), T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_66_T1_21A.svg)**c** 21A · 1.9999\
−0.3644 · π

### ωB97X, (8,8)

S1, T1, T2

SA: PPS1, OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_88_S1.py.txt)

(a, h)

![benzene, ωB97X (8,8), S1 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_25A.svg)**h** 25A · 0.0000\
−0.1005 · σ<sup>f</sup>

![benzene, ωB97X (8,8), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_12A.svg)**a** 12A · 2.0000\
−0.6580 · σ

(b, g)

![benzene, ωB97X (8,8), S1 T1 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_24A.svg)**g** 24A · 0.0000\
−0.1778 · π

![benzene, ωB97X (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_17A.svg)**b** 17A · 2.0000\
−0.4978 · π

(c, f)

![benzene, ωB97X (8,8), S1 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_23A.svg)**f** 23A · 0.0002\
−0.2083 · π

![benzene, ωB97X (8,8), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_21A.svg)**c** 21A · 1.9998\
−0.3695 · π

(d, e)

![benzene, ωB97X (8,8), S1 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_22A.svg)**e** 22A · 0.0001\
−0.2091 · π

![benzene, ωB97X (8,8), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_S1_20A.svg)**d** 20A · 1.9999\
−0.3708 · π

**S2**

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_88.py.txt)

(a, h)

![benzene, ωB97X (8,8), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_25A.svg)**h** 25A · 0.0000\
−0.0988 · σ<sup>f</sup>

![benzene, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_12A.svg)**a** 12A · 2.0000\
−0.6625 · σ

(b, g)

![benzene, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_24A.svg)**g** 24A · 0.0000\
−0.1737 · π

![benzene, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_17A.svg)**b** 17A · 2.0000\
−0.5059 · π

(c, f)

![benzene, ωB97X (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_23A.svg)**f** 23A · 0.0002\
−0.2104 · π

![benzene, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_21A.svg)**c** 21A · 1.9998\
−0.3752 · π

(d, e)

![benzene, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_22A.svg)**e** 22A · 0.0001\
−0.3327 · π

![benzene, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_benzene/wb_88_20A.svg)**d** 20A · 1.9999\
−0.3875 · π

[← acrolein](https://reksstudio.github.io/main/results/quest/quest3-acrolein/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-benzene) · [butadiene →](https://reksstudio.github.io/main/results/quest/quest3-butadiene/index.md)

## Linked files

[inputs/quest/quest3_benzene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22.py.txt)

[inputs/quest/quest3_benzene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22_S2.py.txt)

[inputs/quest/quest3_benzene_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_22_T1.py.txt)

[inputs/quest/quest3_benzene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44.py.txt)

[inputs/quest/quest3_benzene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_S2.py.txt)

[inputs/quest/quest3_benzene_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_T1.py.txt)

[inputs/quest/quest3_benzene_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_44_T2.py.txt)

[inputs/quest/quest3_benzene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66.py.txt)

[inputs/quest/quest3_benzene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66_S2.py.txt)

[inputs/quest/quest3_benzene_bh_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_66_T1.py.txt)

[inputs/quest/quest3_benzene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88.py.txt)

[inputs/quest/quest3_benzene_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88_S2.py.txt)

[inputs/quest/quest3_benzene_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_bh_88_T2.py.txt)

[inputs/quest/quest3_benzene_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22_S1.py.txt)

[inputs/quest/quest3_benzene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22.py.txt)

[inputs/quest/quest3_benzene_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_22_T1.py.txt)

[inputs/quest/quest3_benzene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44.py.txt)

[inputs/quest/quest3_benzene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44_S2.py.txt)

[inputs/quest/quest3_benzene_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_44_T1.py.txt)

[inputs/quest/quest3_benzene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66.py.txt)

[inputs/quest/quest3_benzene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66_S2.py.txt)

[inputs/quest/quest3_benzene_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_66_T1.py.txt)

[inputs/quest/quest3_benzene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_88.py.txt)

[inputs/quest/quest3_benzene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_m08_88_S2.py.txt)

[inputs/quest/quest3_benzene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22.py.txt)

[inputs/quest/quest3_benzene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22_S2.py.txt)

[inputs/quest/quest3_benzene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_22_T2.py.txt)

[inputs/quest/quest3_benzene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44.py.txt)

[inputs/quest/quest3_benzene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_S2.py.txt)

[inputs/quest/quest3_benzene_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_T1.py.txt)

[inputs/quest/quest3_benzene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_44_T2.py.txt)

[inputs/quest/quest3_benzene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66.py.txt)

[inputs/quest/quest3_benzene_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66_S2.py.txt)

[inputs/quest/quest3_benzene_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_66_T1.py.txt)

[inputs/quest/quest3_benzene_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_88_S1.py.txt)

[inputs/quest/quest3_benzene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_benzene_wb_88.py.txt)
