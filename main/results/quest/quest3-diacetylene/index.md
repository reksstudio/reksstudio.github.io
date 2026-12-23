# diacetylene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-diacetylene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# diacetylene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![diacetylene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_diacetylene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: Σ<sub>u</sub><sup>−</sup> 5.33 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.872 | −0.458 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.165 | −0.165 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.329** | **−0.001** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 5.219 | −0.111 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 5.113 | −0.217 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.285 | −0.045 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.352** | **+0.022** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.383 | +0.053 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.066 | −0.264 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.375 | +0.045 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.318** | **−0.012** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.291 | −0.039 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: Δ<sub>u</sub> 5.61 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.872 | −0.738 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 5.017 | −0.593 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-s2) | **5.523** | **−0.087** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.990 | −0.620 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 6.333 | +0.723 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.449 | −0.161 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.686** | **+0.076** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.203 | −0.407 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 6.729 | +1.119 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.230 | −0.380 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.622** | **+0.012** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.108 | −0.502 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: Σ<sub>u</sub><sup>+</sup> 4.10 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.401 | +0.301 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.311 | +0.211 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.313 | +0.213 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.192** | **+0.093** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.642 | +0.542 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.599 | +0.499 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 4.585 | +0.485 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.426** | **+0.326** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 4.580 | +0.480 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 4.483 | +0.383 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 4.502 | +0.402 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.332** | **+0.232** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: Δ<sub>u</sub> 4.78 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.667 | −0.113 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.723 | −0.057 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66-t2) | **4.784** | **+0.003** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.674 | −0.106 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.832 | +0.052 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.886 | +0.106 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t1) | 4.888 | +0.107 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.783** | **+0.003** | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.580 | −0.200 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.792** | **+0.012** | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t1) | 4.823 | +0.043 | B<sub>1u</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.725 | −0.055 | A<sub>u</sub><sup>a</sup> | π→π<sup>\*</sup> |

<sup>a</sup> SSR irrep in the abelian subgroup, consistent with the TBE irrep by the correlation D<sub>∞h</sub> → D<sub>2h</sub>.

## Active orbitals

SA-REKS orbitals of the calculations in the tables, linear molecule: slice in a plane through the axis, turned per orbital to its largest lobe; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: symmetry about the molecular axis.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22.py.txt)

(a, b)

![diacetylene, BH\&HLYP (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_14A.svg)**b** 14A · 0.0000\
−0.1422 · π

![diacetylene, BH\&HLYP (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_12A.svg)**a** 12A · 2.0000\
−0.3307 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22_S2.py.txt)

(a, b)

![diacetylene, BH\&HLYP (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_S2_14A.svg)**b** 14A · 0.0000\
−0.1422 · π

![diacetylene, BH\&HLYP (2,2), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_S2_12A.svg)**a** 12A · 2.0000\
−0.3307 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22_T1.py.txt)

(a, b)

![diacetylene, BH\&HLYP (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_T1_14A.svg)**b** 14A · 0.0002\
−0.1198 · π

![diacetylene, BH\&HLYP (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_22_T1_13A.svg)**a** 13A · 1.9998\
−0.3276 · π

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_44.py.txt)

(a, d)

![diacetylene, BH\&HLYP (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_14A.svg)**d** 14A · 0.0002\
−0.1296 · π

![diacetylene, BH\&HLYP (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_13A.svg)**a** 13A · 1.9998\
−0.3340 · π

(b, c)

![diacetylene, BH\&HLYP (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_15A.svg)**c** 15A · 0.0002\
−0.1255 · π

![diacetylene, BH\&HLYP (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_12A.svg)**b** 12A · 1.9998\
−0.3342 · π

S2, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_44_S2.py.txt)

(a, d)

![diacetylene, BH\&HLYP (4,4), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_S2_14A.svg)**d** 14A · 0.0002\
−0.1265 · π

![diacetylene, BH\&HLYP (4,4), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_S2_13A.svg)**a** 13A · 1.9998\
−0.3327 · π

(b, c)

![diacetylene, BH\&HLYP (4,4), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_S2_15A.svg)**c** 15A · 0.0002\
−0.1265 · π

![diacetylene, BH\&HLYP (4,4), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_44_S2_12A.svg)**b** 12A · 1.9998\
−0.3327 · π

### BH\&HLYP, (6,6)

**S1**, T1

SA: PPS1, OSS6 (c→e); triplet configurations T_PPS2 (b→e), T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66.py.txt)

(a, f)

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_16A.svg)**f** 16A · 0.0000\
−0.0801 · σ

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_9A.svg)**a** 9A · 2.0000\
−0.6193 · σ

(b, e)

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_15A.svg)**e** 15A · 0.0008\
−0.1916 · π

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_13A.svg)**b** 13A · 1.9992\
−0.3487 · π

(c, d)

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_14A.svg)**d** 14A · 0.0009\
−0.2233 · π

![diacetylene, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_12A.svg)**c** 12A · 1.9991\
−0.3536 · π

**S2**

SA: PPS1, OSS6 (c→e); weights: PPS1 0.950, each other 0.025. [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66_S2.py.txt)

(a, f)

![diacetylene, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_16A.svg)**f** 16A · 0.0000\
−0.0799 · σ

![diacetylene, BH\&HLYP (6,6), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_9A.svg)**a** 9A · 2.0000\
−0.6075 · σ

(b, e)

![diacetylene, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_15A.svg)**e** 15A · 0.0005\
−0.2141 · π

![diacetylene, BH\&HLYP (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_12A.svg)**b** 12A · 1.9995\
−0.3191 · π

(c, d)

![diacetylene, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_14A.svg)**d** 14A · 0.0005\
−0.2972 · π

![diacetylene, BH\&HLYP (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_S2_13A.svg)**c** 13A · 1.9995\
−0.3189 · π

**T2**

SA: PPS1, OSS2 (b→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66_T2.py.txt)

(a, f)

![diacetylene, BH\&HLYP (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_16A.svg)**f** 16A · 0.0000\
−0.0809 · σ

![diacetylene, BH\&HLYP (6,6), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_9A.svg)**a** 9A · 2.0000\
−0.6272 · σ

(b, e)

![diacetylene, BH\&HLYP (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_14A.svg)**e** 14A · 0.0003\
−0.1784 · π

![diacetylene, BH\&HLYP (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_12A.svg)**b** 12A · 1.9997\
−0.3440 · π

(c, d)

![diacetylene, BH\&HLYP (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_15A.svg)**d** 15A · 0.0003\
−0.1784 · π

![diacetylene, BH\&HLYP (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_66_T2_13A.svg)**c** 13A · 1.9997\
−0.3440 · π

### BH\&HLYP, (8,8)

S1, S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_88_S1.py.txt)

(a, h)

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_16A.svg)**h** 16A · 0.0000\
−0.0481 · π

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_10A.svg)**a** 10A · 2.0000\
−0.4611 · π

(b, g)

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_17A.svg)**g** 17A · 0.0000\
−0.0411 · π

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_11A.svg)**b** 11A · 2.0000\
−0.4569 · π

(c, f)

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_15A.svg)**f** 15A · 0.0003\
−0.1534 · π

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_12A.svg)**c** 12A · 1.9997\
−0.3586 · π

(d, e)

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_14A.svg)**e** 14A · 0.0003\
−0.2162 · π

![diacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_S1_13A.svg)**d** 13A · 1.9997\
−0.3562 · π

**T1**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_88.py.txt)

(a, h)

![diacetylene, BH\&HLYP (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_16A.svg)**h** 16A · 0.0000\
−0.0485 · π

![diacetylene, BH\&HLYP (8,8), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_10A.svg)**a** 10A · 2.0000\
−0.4536 · π

(b, g)

![diacetylene, BH\&HLYP (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_17A.svg)**g** 17A · 0.0000\
−0.0415 · π

![diacetylene, BH\&HLYP (8,8), T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_11A.svg)**b** 11A · 2.0000\
−0.4501 · π

(c, f)

![diacetylene, BH\&HLYP (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_15A.svg)**f** 15A · 0.0003\
−0.1534 · π

![diacetylene, BH\&HLYP (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_12A.svg)**c** 12A · 1.9997\
−0.3563 · π

(d, e)

![diacetylene, BH\&HLYP (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_14A.svg)**e** 14A · 0.0004\
−0.1925 · π

![diacetylene, BH\&HLYP (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/bh_88_13A.svg)**d** 13A · 1.9996\
−0.3539 · π

### M08-SO, (2,2)

S1, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22.py.txt)

(a, b)

![diacetylene, M08-SO (2,2), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_14A.svg)**b** 14A · 0.0000\
−0.1510 · π

![diacetylene, M08-SO (2,2), S1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_13A.svg)**a** 13A · 2.0000\
−0.3395 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22_S2.py.txt)

(a, b)

![diacetylene, M08-SO (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_S2_14A.svg)**b** 14A · 0.0000\
−0.1341 · π

![diacetylene, M08-SO (2,2), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_S2_13A.svg)**a** 13A · 2.0000\
−0.3379 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22_T1.py.txt)

(a, b)

![diacetylene, M08-SO (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_T1_14A.svg)**b** 14A · 0.0000\
−0.1341 · π

![diacetylene, M08-SO (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_22_T1_13A.svg)**a** 13A · 2.0000\
−0.3379 · π

### M08-SO, (4,4)

S1, S2, T1, T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_44.py.txt)

(a, d)

![diacetylene, M08-SO (4,4), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_44_14A.svg)**d** 14A · 0.0000\
−0.1418 · π

![diacetylene, M08-SO (4,4), S1 S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_44_12A.svg)**a** 12A · 2.0000\
−0.3445 · π

(b, c)

![diacetylene, M08-SO (4,4), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_44_15A.svg)**c** 15A · 0.0000\
−0.1418 · π

![diacetylene, M08-SO (4,4), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_44_13A.svg)**b** 13A · 2.0000\
−0.3445 · π

### M08-SO, (6,6)

**S1**, **S2**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_66.py.txt)

(a, f)

![diacetylene, M08-SO (6,6), S1 S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_16A.svg)**f** 16A · 0.0000\
−0.0866 · σ

![diacetylene, M08-SO (6,6), S1 S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_9A.svg)**a** 9A · 2.0000\
−0.6230 · σ

(b, e)

![diacetylene, M08-SO (6,6), S1 S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_15A.svg)**e** 15A · 0.0002\
−0.2168 · π

![diacetylene, M08-SO (6,6), S1 S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_13A.svg)**b** 13A · 1.9998\
−0.3647 · π

(c, d)

![diacetylene, M08-SO (6,6), S1 S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_14A.svg)**d** 14A · 0.0002\
−0.3065 · π

![diacetylene, M08-SO (6,6), S1 S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_12A.svg)**c** 12A · 1.9998\
−0.3710 · π

T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_66_T1.py.txt)

(a, f)

![diacetylene, M08-SO (6,6), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_16A.svg)**f** 16A · 0.0000\
−0.0779 · σ<sup>f</sup>

![diacetylene, M08-SO (6,6), T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_9A.svg)**a** 9A · 2.0000\
−0.6335 · σ

(b, e)

![diacetylene, M08-SO (6,6), T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_14A.svg)**e** 14A · 0.0001\
−0.1794 · π

![diacetylene, M08-SO (6,6), T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_12A.svg)**b** 12A · 1.9999\
−0.3799 · π

(c, d)

![diacetylene, M08-SO (6,6), T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_15A.svg)**d** 15A · 0.0001\
−0.1674 · π

![diacetylene, M08-SO (6,6), T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_66_T1_13A.svg)**c** 13A · 1.9999\
−0.3736 · π

### M08-SO, (8,8)

S1, **T1**, **T2**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS4 (d→e), T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_88.py.txt)

(a, h)

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_16A.svg)**h** 16A · 0.0000\
−0.0627 · π

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_10A.svg)**a** 10A · 2.0000\
−0.4611 · π

(b, g)

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_17A.svg)**g** 17A · 0.0000\
−0.0566 · π

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_11A.svg)**b** 11A · 2.0000\
−0.4570 · π

(c, f)

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_14A.svg)**f** 14A · 0.0001\
−0.1861 · π

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_12A.svg)**c** 12A · 1.9999\
−0.3649 · π

(d, e)

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_15A.svg)**e** 15A · 0.0001\
−0.1644 · π

![diacetylene, M08-SO (8,8), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_13A.svg)**d** 13A · 1.9999\
−0.3617 · π

S2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_88_S2.py.txt)

(a, h)

![diacetylene, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_16A.svg)**h** 16A · 0.0000\
−0.0622 · π

![diacetylene, M08-SO (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_10A.svg)**a** 10A · 2.0000\
−0.4664 · π

(b, g)

![diacetylene, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_17A.svg)**g** 17A · 0.0000\
−0.0562 · π

![diacetylene, M08-SO (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_11A.svg)**b** 11A · 2.0000\
−0.4615 · π

(c, f)

![diacetylene, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_14A.svg)**f** 14A · 0.0001\
−0.1956 · π

![diacetylene, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_12A.svg)**c** 12A · 1.9999\
−0.3666 · π

(d, e)

![diacetylene, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_15A.svg)**e** 15A · 0.0001\
−0.1650 · π

![diacetylene, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/m08_88_S2_13A.svg)**d** 13A · 1.9999\
−0.3633 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22.py.txt)

(a, b)

![diacetylene, ωB97X (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_14A.svg)**b** 14A · 0.0000\
−0.1832 · π

![diacetylene, ωB97X (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_12A.svg)**a** 12A · 2.0000\
−0.3777 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22_S2.py.txt)

(a, b)

![diacetylene, ωB97X (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_S2_14A.svg)**b** 14A · 0.0001\
−0.1610 · π

![diacetylene, ωB97X (2,2), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_S2_13A.svg)**a** 13A · 1.9999\
−0.3743 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22_T1.py.txt)

(a, b)

![diacetylene, ωB97X (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_T1_14A.svg)**b** 14A · 0.0001\
−0.1610 · π

![diacetylene, ωB97X (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_22_T1_13A.svg)**a** 13A · 1.9999\
−0.3743 · π

### ωB97X, (4,4)

S1, T1, **T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_44.py.txt)

(a, d)

![diacetylene, ωB97X (4,4), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_15A.svg)**d** 15A · 0.0002\
−0.1695 · π

![diacetylene, ωB97X (4,4), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_13A.svg)**a** 13A · 1.9998\
−0.3809 · π

(b, c)

![diacetylene, ωB97X (4,4), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_14A.svg)**c** 14A · 0.0002\
−0.1695 · π

![diacetylene, ωB97X (4,4), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_12A.svg)**b** 12A · 1.9998\
−0.3809 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_44_S2.py.txt)

(a, d)

![diacetylene, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_S2_15A.svg)**d** 15A · 0.0002\
−0.1673 · π

![diacetylene, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_S2_13A.svg)**a** 13A · 1.9998\
−0.3788 · π

(b, c)

![diacetylene, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_S2_14A.svg)**c** 14A · 0.0002\
−0.1673 · π

![diacetylene, ωB97X (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_44_S2_12A.svg)**b** 12A · 1.9998\
−0.3788 · π

### ωB97X, (6,6)

**S1**, **S2**

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_66.py.txt)

(a, f)

![diacetylene, ωB97X (6,6), S1 S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_16A.svg)**f** 16A · 0.0000\
−0.0917 · σ<sup>f</sup>

![diacetylene, ωB97X (6,6), S1 S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_9A.svg)**a** 9A · 2.0000\
−0.6595 · σ

(b, e)

![diacetylene, ωB97X (6,6), S1 S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_15A.svg)**e** 15A · 0.0006\
−0.2525 · π

![diacetylene, ωB97X (6,6), S1 S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_13A.svg)**b** 13A · 1.9994\
−0.4002 · π

(c, d)

![diacetylene, ωB97X (6,6), S1 S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_14A.svg)**d** 14A · 0.0007\
−0.3449 · π

![diacetylene, ωB97X (6,6), S1 S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_12A.svg)**c** 12A · 1.9993\
−0.4101 · π

T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_66_T1.py.txt)

(a, f)

![diacetylene, ωB97X (6,6), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_16A.svg)**f** 16A · 0.0000\
−0.0839 · σ<sup>f</sup>

![diacetylene, ωB97X (6,6), T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_9A.svg)**a** 9A · 2.0000\
−0.6705 · σ

(b, e)

![diacetylene, ωB97X (6,6), T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_14A.svg)**e** 14A · 0.0003\
−0.2099 · π

![diacetylene, ωB97X (6,6), T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_12A.svg)**b** 12A · 1.9997\
−0.4169 · π

(c, d)

![diacetylene, ωB97X (6,6), T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_15A.svg)**d** 15A · 0.0003\
−0.1984 · π

![diacetylene, ωB97X (6,6), T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_66_T1_13A.svg)**c** 13A · 1.9997\
−0.4109 · π

### ωB97X, (8,8)

S1, S2, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_88_S1.py.txt)

(a, h)

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_16A.svg)**h** 16A · 0.0000\
−0.0725 · π

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_10A.svg)**a** 10A · 2.0000\
−0.5021 · π

(b, g)

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_17A.svg)**g** 17A · 0.0000\
−0.0640 · π

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_11A.svg)**b** 11A · 2.0000\
−0.4966 · π

(c, f)

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_14A.svg)**f** 14A · 0.0002\
−0.2228 · π

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_12A.svg)**c** 12A · 1.9998\
−0.3979 · π

(d, e)

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_15A.svg)**e** 15A · 0.0002\
−0.1941 · π

![diacetylene, ωB97X (8,8), S1 S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_S1_13A.svg)**d** 13A · 1.9998\
−0.3960 · π

**T1**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_88.py.txt)

(a, h)

![diacetylene, ωB97X (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_16A.svg)**h** 16A · 0.0000\
−0.0729 · π

![diacetylene, ωB97X (8,8), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_10A.svg)**a** 10A · 2.0000\
−0.4970 · π

(b, g)

![diacetylene, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_17A.svg)**g** 17A · 0.0000\
−0.0644 · π

![diacetylene, ωB97X (8,8), T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_11A.svg)**b** 11A · 2.0000\
−0.4924 · π

(c, f)

![diacetylene, ωB97X (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_14A.svg)**f** 14A · 0.0002\
−0.2146 · π

![diacetylene, ωB97X (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_12A.svg)**c** 12A · 1.9998\
−0.3967 · π

(d, e)

![diacetylene, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_15A.svg)**e** 15A · 0.0002\
−0.1942 · π

![diacetylene, ωB97X (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_diacetylene/wb_88_13A.svg)**d** 13A · 1.9998\
−0.3949 · π

[← cyclopropenone](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-diacetylene) · [furan →](https://reksstudio.github.io/main/results/quest/quest3-furan/index.md)

## Linked files

[inputs/quest/quest3_diacetylene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22.py.txt)

[inputs/quest/quest3_diacetylene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22_S2.py.txt)

[inputs/quest/quest3_diacetylene_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_22_T1.py.txt)

[inputs/quest/quest3_diacetylene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_44.py.txt)

[inputs/quest/quest3_diacetylene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_44_S2.py.txt)

[inputs/quest/quest3_diacetylene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66.py.txt)

[inputs/quest/quest3_diacetylene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66_S2.py.txt)

[inputs/quest/quest3_diacetylene_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_66_T2.py.txt)

[inputs/quest/quest3_diacetylene_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_88_S1.py.txt)

[inputs/quest/quest3_diacetylene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_bh_88.py.txt)

[inputs/quest/quest3_diacetylene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22.py.txt)

[inputs/quest/quest3_diacetylene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22_S2.py.txt)

[inputs/quest/quest3_diacetylene_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_22_T1.py.txt)

[inputs/quest/quest3_diacetylene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_44.py.txt)

[inputs/quest/quest3_diacetylene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_66.py.txt)

[inputs/quest/quest3_diacetylene_m08_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_66_T1.py.txt)

[inputs/quest/quest3_diacetylene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_88.py.txt)

[inputs/quest/quest3_diacetylene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_m08_88_S2.py.txt)

[inputs/quest/quest3_diacetylene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22.py.txt)

[inputs/quest/quest3_diacetylene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22_S2.py.txt)

[inputs/quest/quest3_diacetylene_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_22_T1.py.txt)

[inputs/quest/quest3_diacetylene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_44.py.txt)

[inputs/quest/quest3_diacetylene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_44_S2.py.txt)

[inputs/quest/quest3_diacetylene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_66.py.txt)

[inputs/quest/quest3_diacetylene_wb_66_T1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_66_T1.py.txt)

[inputs/quest/quest3_diacetylene_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_88_S1.py.txt)

[inputs/quest/quest3_diacetylene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_diacetylene_wb_88.py.txt)
