# cyanoformaldehyde — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyanoformaldehyde

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyanoformaldehyde: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanoformaldehyde.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 3.81 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.417 | −0.393 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.765** | **−0.045** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 3.386 | −0.424 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.311 | −0.499 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.649 | −0.161 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.842** | **+0.032** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.662 | −0.148 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.452 | −0.358 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.646 | −0.164 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.859** | **+0.049** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.668 | −0.142 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.490 | −0.320 | A′′ | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A′′ 6.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.664 | −0.796 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 6.023 | −0.437 | A′′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **6.498** | **+0.038** | A′′ | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.764 | +0.304 | A′′ | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.992 | −0.468 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 6.315 | −0.145 | A′′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **6.385** | **−0.075** | A′′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 6.989 | +0.529 | A′′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.927 | −0.533 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 6.248 | −0.212 | A′′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **6.427** | **−0.033** | A′′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 6.888 | +0.428 | A′′ | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′′ 3.44 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 2.948 | −0.492 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t1) | **3.451** | **+0.011** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 2.923 | −0.517 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.854 | −0.586 | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.315 | −0.125 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.512** | **+0.072** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s1) | 3.328 | −0.112 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.113 | −0.327 | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.177 | −0.263 | A′′ | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **3.469** | **+0.029** | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.200 | −0.240 | A′′ | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.017 | −0.423 | A′′ | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A′ 5.01 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.888** | **−0.122** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 4.851 | −0.159 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 4.778 | −0.232 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 4.803 | −0.207 | A′ | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.264 | +0.254 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 5.070 | +0.060 | A′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-t2) | **5.041** | **+0.031** | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.066 | +0.056 | A′ | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **5.011** | **+0.001** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.019 | +0.009 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 4.896 | −0.114 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 4.945 | −0.065 | A′ | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22_S1.py.txt)

(a, b)

![cyanoformaldehyde, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_S1_15A.svg)**b** 15A · 0.0000\
−0.2697 · π

![cyanoformaldehyde, BH\&HLYP (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_S1_12A.svg)**a** 12A · 2.0000\
−0.4430 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22_S2.py.txt)

(a, b)

![cyanoformaldehyde, BH\&HLYP (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_S2_15A.svg)**b** 15A · 0.0000\
−0.2334 · π

![cyanoformaldehyde, BH\&HLYP (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4798 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22.py.txt)

(a, b)

![cyanoformaldehyde, BH\&HLYP (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_15A.svg)**b** 15A · 0.0001\
−0.2055 · π

![cyanoformaldehyde, BH\&HLYP (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_22_13A.svg)**a** 13A · 1.9999\
−0.4526 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44.py.txt)

(a, d)

![cyanoformaldehyde, BH\&HLYP (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_15A.svg)**d** 15A · 0.0000\
−0.2784 · π

![cyanoformaldehyde, BH\&HLYP (4,4), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_14A.svg)**a** 14A · 2.0000\
−0.4368 · σ

(b, c)

![cyanoformaldehyde, BH\&HLYP (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_16A.svg)**c** 16A · 0.0000\
−0.1669 · σ

![cyanoformaldehyde, BH\&HLYP (4,4), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_12A.svg)**b** 12A · 2.0000\
−0.4447 · π

S2

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_S2.py.txt)

(a, d)

![cyanoformaldehyde, BH\&HLYP (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_S2_16A.svg)**d** 16A · 0.0014\
−0.2395 · σ

![cyanoformaldehyde, BH\&HLYP (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_S2_12A.svg)**a** 12A · 1.9986\
−0.4936 · σ

(b, c)

![cyanoformaldehyde, BH\&HLYP (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_S2_15A.svg)**c** 15A · 0.0009\
−0.2449 · π

![cyanoformaldehyde, BH\&HLYP (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_S2_13A.svg)**b** 13A · 1.9991\
−0.4763 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_T1.py.txt)

(a, d)

![cyanoformaldehyde, BH\&HLYP (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T1_15A.svg)**d** 15A · 0.0000\
−0.2782 · π

![cyanoformaldehyde, BH\&HLYP (4,4), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T1_14A.svg)**a** 14A · 2.0000\
−0.4262 · σ

(b, c)

![cyanoformaldehyde, BH\&HLYP (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T1_16A.svg)**c** 16A · 0.0000\
−0.1649 · σ

![cyanoformaldehyde, BH\&HLYP (4,4), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T1_12A.svg)**b** 12A · 2.0000\
−0.4517 · π

T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_T2.py.txt)

(a, d)

![cyanoformaldehyde, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T2_16A.svg)**d** 16A · 0.0005\
−0.1473 · σ

![cyanoformaldehyde, BH\&HLYP (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T2_12A.svg)**a** 12A · 1.9995\
−0.4781 · σ

(b, c)

![cyanoformaldehyde, BH\&HLYP (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T2_15A.svg)**c** 15A · 0.0002\
−0.2133 · π

![cyanoformaldehyde, BH\&HLYP (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_44_T2_13A.svg)**b** 13A · 1.9998\
−0.4734 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66_S1.py.txt)

(a, f)

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_15A.svg)**f** 15A · 0.0000\
−0.2703 · π

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_14A.svg)**a** 14A · 2.0000\
−0.4360 · σ

(b, e)

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_16A.svg)**e** 16A · 0.0015\
−0.2241 · σ

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_13A.svg)**b** 13A · 1.9985\
−0.4579 · σ

(c, d)

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_17A.svg)**d** 17A · 0.0001\
−0.1482 · π

![cyanoformaldehyde, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_S1_12A.svg)**c** 12A · 1.9999\
−0.4637 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66.py.txt)

(a, f)

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_17A.svg)**f** 17A · 0.0000\
−0.0677 · π

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_10A.svg)**a** 10A · 2.0000\
−0.5255 · π

(b, e)

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_16A.svg)**e** 16A · 0.0004\
−0.1388 · σ

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_12A.svg)**b** 12A · 1.9996\
−0.4627 · σ

(c, d)

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_15A.svg)**d** 15A · 0.0003\
−0.2162 · π

![cyanoformaldehyde, BH\&HLYP (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_13A.svg)**c** 13A · 1.9997\
−0.4579 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66_T2.py.txt)

(a, f)

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_17A.svg)**f** 17A · 0.0000\
−0.0656 · π

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_10A.svg)**a** 10A · 2.0000\
−0.5274 · π

(b, e)

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_16A.svg)**e** 16A · 0.0004\
−0.1415 · σ

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_12A.svg)**b** 12A · 1.9996\
−0.4600 · σ

(c, d)

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_15A.svg)**d** 15A · 0.0003\
−0.2138 · π

![cyanoformaldehyde, BH\&HLYP (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_66_T2_13A.svg)**c** 13A · 1.9997\
−0.4570 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_88.py.txt)

(a, h)

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_18A.svg)**h** 18A · 0.0000\
−0.1226 · σ

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_8A.svg)**a** 8A · 2.0000\
−0.6817 · σ

(b, g)

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_16A.svg)**g** 16A · 0.0011\
−0.2822 · σ

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_13A.svg)**b** 13A · 1.9989\
−0.4660 · σ

(c, f)

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_17A.svg)**f** 17A · 0.0001\
−0.2155 · π

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_12A.svg)**c** 12A · 1.9999\
−0.4727 · π

(d, e)

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_15A.svg)**e** 15A · 0.0000\
−0.3310 · π

![cyanoformaldehyde, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_14A.svg)**d** 14A · 2.0000\
−0.4651 · σ

S2, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_88_S2.py.txt)

(a, h)

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.0765 · σ<sup>f</sup>

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_8A.svg)**a** 8A · 2.0000\
−0.6845 · σ

(b, g)

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_17A.svg)**g** 17A · 0.0000\
−0.0861 · π

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5492 · π

(c, f)

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_16A.svg)**f** 16A · 0.0004\
−0.1674 · σ

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_12A.svg)**c** 12A · 1.9996\
−0.4759 · σ

(d, e)

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_15A.svg)**e** 15A · 0.0002\
−0.2428 · π

![cyanoformaldehyde, BH\&HLYP (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/bh_88_S2_13A.svg)**d** 13A · 1.9998\
−0.4697 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22.py.txt)

(a, b)

![cyanoformaldehyde, M08-SO (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_15A.svg)**b** 15A · 0.0000\
−0.2733 · π

![cyanoformaldehyde, M08-SO (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_14A.svg)**a** 14A · 2.0000\
−0.4406 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22_S2.py.txt)

(a, b)

![cyanoformaldehyde, M08-SO (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_S2_15A.svg)**b** 15A · 0.0000\
−0.2386 · π

![cyanoformaldehyde, M08-SO (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4830 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22_T2.py.txt)

(a, b)

![cyanoformaldehyde, M08-SO (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_T2_15A.svg)**b** 15A · 0.0000\
−0.2176 · π

![cyanoformaldehyde, M08-SO (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_22_T2_13A.svg)**a** 13A · 2.0000\
−0.4611 · π

### M08-SO, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44.py.txt)

(a, d)

![cyanoformaldehyde, M08-SO (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_15A.svg)**d** 15A · 0.0000\
−0.2765 · π

![cyanoformaldehyde, M08-SO (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_14A.svg)**a** 14A · 2.0000\
−0.4415 · σ

(b, c)

![cyanoformaldehyde, M08-SO (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_16A.svg)**c** 16A · 0.0000\
−0.1727 · σ

![cyanoformaldehyde, M08-SO (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_12A.svg)**b** 12A · 2.0000\
−0.4592 · π

S2

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44_S2.py.txt)

(a, d)

![cyanoformaldehyde, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_S2_16A.svg)**d** 16A · 0.0001\
−0.1613 · σ

![cyanoformaldehyde, M08-SO (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_S2_12A.svg)**a** 12A · 1.9999\
−0.4853 · σ

(b, c)

![cyanoformaldehyde, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_S2_15A.svg)**c** 15A · 0.0001\
−0.2245 · π

![cyanoformaldehyde, M08-SO (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_S2_13A.svg)**b** 13A · 1.9999\
−0.4816 · π

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44_T2.py.txt)

(a, d)

![cyanoformaldehyde, M08-SO (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_T2_16A.svg)**d** 16A · 0.0000\
−0.0808 · π

![cyanoformaldehyde, M08-SO (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_T2_10A.svg)**a** 10A · 2.0000\
−0.5382 · π

(b, c)

![cyanoformaldehyde, M08-SO (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_T2_15A.svg)**c** 15A · 0.0000\
−0.2268 · π

![cyanoformaldehyde, M08-SO (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_44_T2_13A.svg)**b** 13A · 2.0000\
−0.4713 · π

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66_S1.py.txt)

(a, f)

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_15A.svg)**f** 15A · 0.0000\
−0.2749 · π

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_14A.svg)**a** 14A · 2.0000\
−0.4354 · σ

(b, e)

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_16A.svg)**e** 16A · 0.0003\
−0.2327 · σ

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_13A.svg)**b** 13A · 1.9997\
−0.4683 · σ

(c, d)

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_17A.svg)**d** 17A · 0.0000\
−0.1579 · π

![cyanoformaldehyde, M08-SO (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_S1_12A.svg)**c** 12A · 2.0000\
−0.4733 · π

**S2**

SA: PPS1, OSS5 (b→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66.py.txt)

(a, f)

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_17A.svg)**f** 17A · 0.0000\
−0.1639 · π

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_10A.svg)**a** 10A · 2.0000\
−0.5433 · π

(b, e)

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_16A.svg)**e** 16A · 0.0001\
−0.2019 · σ

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_12A.svg)**b** 12A · 1.9999\
−0.4939 · σ

(c, d)

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_15A.svg)**d** 15A · 0.0001\
−0.2625 · π

![cyanoformaldehyde, M08-SO (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_13A.svg)**c** 13A · 1.9999\
−0.4805 · π

**T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66_T2.py.txt)

(a, f)

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_17A.svg)**f** 17A · 0.0000\
−0.0840 · π

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_10A.svg)**a** 10A · 2.0000\
−0.5386 · π

(b, e)

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_16A.svg)**e** 16A · 0.0001\
−0.1534 · σ

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_12A.svg)**b** 12A · 1.9999\
−0.4674 · σ

(c, d)

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_15A.svg)**d** 15A · 0.0001\
−0.2263 · π

![cyanoformaldehyde, M08-SO (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_66_T2_13A.svg)**c** 13A · 1.9999\
−0.4665 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_88.py.txt)

(a, h)

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_18A.svg)**h** 18A · 0.0000\
−0.1297 · σ

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_8A.svg)**a** 8A · 2.0000\
−0.6796 · σ

(b, g)

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_16A.svg)**g** 16A · 0.0002\
−0.2890 · σ

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_13A.svg)**b** 13A · 1.9998\
−0.4753 · σ

(c, f)

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_17A.svg)**f** 17A · 0.0000\
−0.2244 · π

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_12A.svg)**c** 12A · 2.0000\
−0.4829 · π

(d, e)

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_15A.svg)**e** 15A · 0.0000\
−0.3389 · π

![cyanoformaldehyde, M08-SO (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_14A.svg)**d** 14A · 2.0000\
−0.4656 · σ

S2, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_88_S2.py.txt)

(a, h)

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_18A.svg)**h** 18A · 0.0000\
−0.0877 · σ<sup>f</sup>

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_8A.svg)**a** 8A · 2.0000\
−0.6810 · σ

(b, g)

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_17A.svg)**g** 17A · 0.0000\
−0.1059 · π

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5602 · π

(c, f)

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_16A.svg)**f** 16A · 0.0001\
−0.1785 · σ

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_12A.svg)**c** 12A · 1.9999\
−0.4838 · σ

(d, e)

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_15A.svg)**e** 15A · 0.0000\
−0.2528 · π

![cyanoformaldehyde, M08-SO (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/m08_88_S2_13A.svg)**d** 13A · 2.0000\
−0.4791 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22_S1.py.txt)

(a, b)

![cyanoformaldehyde, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_S1_15A.svg)**b** 15A · 0.0000\
−0.3056 · π

![cyanoformaldehyde, ωB97X (2,2), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_S1_14A.svg)**a** 14A · 2.0000\
−0.4651 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22_S2.py.txt)

(a, b)

![cyanoformaldehyde, ωB97X (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_S2_15A.svg)**b** 15A · 0.0000\
−0.2725 · π

![cyanoformaldehyde, ωB97X (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_S2_12A.svg)**a** 12A · 2.0000\
−0.5234 · σ

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22.py.txt)

(a, b)

![cyanoformaldehyde, ωB97X (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_15A.svg)**b** 15A · 0.0001\
−0.2661 · π

![cyanoformaldehyde, ωB97X (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_22_13A.svg)**a** 13A · 1.9999\
−0.5070 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44.py.txt)

(a, d)

![cyanoformaldehyde, ωB97X (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_15A.svg)**d** 15A · 0.0000\
−0.3090 · π

![cyanoformaldehyde, ωB97X (4,4), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_14A.svg)**a** 14A · 2.0000\
−0.4654 · σ

(b, c)

![cyanoformaldehyde, ωB97X (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_16A.svg)**c** 16A · 0.0000\
−0.2025 · σ

![cyanoformaldehyde, ωB97X (4,4), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_12A.svg)**b** 12A · 2.0000\
−0.4955 · π

S2, T2

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44_S2.py.txt)

(a, d)

![cyanoformaldehyde, ωB97X (4,4), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_S2_16A.svg)**d** 16A · 0.0003\
−0.2763 · σ

![cyanoformaldehyde, ωB97X (4,4), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_S2_12A.svg)**a** 12A · 1.9997\
−0.5349 · σ

(b, c)

![cyanoformaldehyde, ωB97X (4,4), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_S2_15A.svg)**c** 15A · 0.0003\
−0.2845 · π

![cyanoformaldehyde, ωB97X (4,4), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_S2_13A.svg)**b** 13A · 1.9997\
−0.5191 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44_T1.py.txt)

(a, d)

![cyanoformaldehyde, ωB97X (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_T1_15A.svg)**d** 15A · 0.0000\
−0.3136 · π

![cyanoformaldehyde, ωB97X (4,4), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_T1_14A.svg)**a** 14A · 2.0000\
−0.4603 · σ

(b, c)

![cyanoformaldehyde, ωB97X (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_T1_16A.svg)**c** 16A · 0.0000\
−0.2042 · σ

![cyanoformaldehyde, ωB97X (4,4), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_44_T1_12A.svg)**b** 12A · 2.0000\
−0.4902 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66_S1.py.txt)

(a, f)

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_15A.svg)**f** 15A · 0.0000\
−0.3064 · π

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_14A.svg)**a** 14A · 2.0000\
−0.4600 · σ

(b, e)

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_16A.svg)**e** 16A · 0.0003\
−0.2626 · σ

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_13A.svg)**b** 13A · 1.9997\
−0.5018 · σ

(c, d)

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_17A.svg)**d** 17A · 0.0000\
−0.1859 · π

![cyanoformaldehyde, ωB97X (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_S1_12A.svg)**c** 12A · 2.0000\
−0.5059 · π

**S2**

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66.py.txt)

(a, f)

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_17A.svg)**f** 17A · 0.0000\
−0.1947 · π

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_10A.svg)**a** 10A · 2.0000\
−0.5834 · π

(b, e)

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_16A.svg)**e** 16A · 0.0003\
−0.2389 · σ

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_12A.svg)**b** 12A · 1.9997\
−0.5236 · σ

(c, d)

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_15A.svg)**d** 15A · 0.0002\
−0.3060 · π

![cyanoformaldehyde, ωB97X (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_13A.svg)**c** 13A · 1.9998\
−0.5147 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66_T2.py.txt)

(a, f)

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_17A.svg)**f** 17A · 0.0000\
−0.1125 · π

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_10A.svg)**a** 10A · 2.0000\
−0.5718 · π

(b, e)

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_16A.svg)**e** 16A · 0.0001\
−0.1834 · σ

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_12A.svg)**b** 12A · 1.9999\
−0.4992 · σ

(c, d)

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_15A.svg)**d** 15A · 0.0001\
−0.2611 · π

![cyanoformaldehyde, ωB97X (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_66_T2_13A.svg)**c** 13A · 1.9999\
−0.4977 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_88.py.txt)

(a, h)

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_18A.svg)**h** 18A · 0.0000\
−0.1590 · σ

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_8A.svg)**a** 8A · 2.0000\
−0.7153 · σ

(b, g)

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_16A.svg)**g** 16A · 0.0002\
−0.3224 · σ

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_13A.svg)**b** 13A · 1.9998\
−0.5096 · σ

(c, f)

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_17A.svg)**f** 17A · 0.0000\
−0.2548 · π

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_12A.svg)**c** 12A · 2.0000\
−0.5160 · π

(d, e)

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_15A.svg)**e** 15A · 0.0000\
−0.3669 · π

![cyanoformaldehyde, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_14A.svg)**d** 14A · 2.0000\
−0.4891 · σ

S2, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_88_S2.py.txt)

(a, h)

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1020 · σ<sup>f</sup>

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 8A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_8A.svg)**a** 8A · 2.0000\
−0.7122 · σ

(b, g)

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_17A.svg)**g** 17A · 0.0000\
−0.1386 · π

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5950 · π

(c, f)

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_16A.svg)**f** 16A · 0.0001\
−0.2114 · σ

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_12A.svg)**c** 12A · 1.9999\
−0.5187 · σ

(d, e)

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_15A.svg)**e** 15A · 0.0001\
−0.2879 · π

![cyanoformaldehyde, ωB97X (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoformaldehyde/wb_88_S2_13A.svg)**d** 13A · 1.9999\
−0.5121 · π

[← cyanoacetylene](https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyanoformaldehyde) · [cyanogen →](https://reksstudio.github.io/main/results/quest/quest3-cyanogen/index.md)

## Linked files

[inputs/quest/quest3_cyanoformaldehyde_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22_S1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_22.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_T1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_44_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66_S1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_66_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_88.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_bh_88_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_22_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_44_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66_S1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_66_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_88.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_m08_88_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22_S1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_22.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44_S2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_44_T1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66_S1.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_66_T2.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_88.py.txt)

[inputs/quest/quest3_cyanoformaldehyde_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoformaldehyde_wb_88_S2.py.txt)
