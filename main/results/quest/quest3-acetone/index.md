# acetone — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-acetone/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# acetone

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![acetone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_acetone.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>2</sub> 4.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 4.145 | −0.325 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.585** | **+0.115** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 4.596 | +0.126 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.303 | −0.167 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 4.311 | −0.159 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.534** | **+0.064** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.567 | +0.098 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 4.337 | −0.133 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 4.356 | −0.114 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.519** | **+0.049** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.621 | +0.151 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.617 | +0.147 | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 6.46 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.964 | −0.496 | B<sub>2</sub> | n→R |
| | [**(4,4)**](#bh-44-s2) | **6.463** | **+0.003** | B<sub>2</sub> | n→R |
| | [(6,6)](#bh-66-s2) | 6.075 | −0.385 | B<sub>2</sub> | n→R |
| | [(8,8)](#bh-88-s2) | 6.583 | +0.123 | B<sub>2</sub> | n→R |
| M08-SO | [(2,2)](#m08-22-s2) | 6.079 | −0.381 | B<sub>2</sub> | n→R |
| | [**(4,4)**](#m08-44-s2) | **6.471** | **+0.011** | B<sub>2</sub> | n→R |
| | [(6,6)](#m08-66-s2) | 5.909 | −0.551 | B<sub>2</sub> | n→R |
| | [(8,8)](#m08-88) | 7.067 | +0.607 | B<sub>2</sub> | n→R |
| ωB97X | [(2,2)](#wb-22-s2) | 6.422 | −0.038 | B<sub>2</sub> | n→R |
| | [(4,4)](#wb-44-s2) | 6.315 | −0.145 | B<sub>2</sub> | n→R |
| | [(6,6)](#wb-66-s2) | 6.267 | −0.193 | B<sub>2</sub> | n→R |
| | [**(8,8)**](#wb-88) | **6.457** | **−0.003** | B<sub>2</sub> | n→R |

### T1 {#t1}

TBE: A<sub>2</sub> 4.13 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.730 | −0.400 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **4.146** | **+0.016** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s1) | 4.107 | −0.023 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 4.326 | +0.196 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 4.014 | −0.116 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 4.192 | +0.062 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **4.191** | **+0.061** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.989 | −0.141 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.929 | −0.201 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.160 | +0.030 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **4.131** | **+0.001** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.165 | +0.035 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 6.25 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 5.992 | −0.258 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 6.496 | +0.246 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **6.300** | **+0.050** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 6.542 | +0.292 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **6.161** | **−0.089** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 7.033 | +0.783 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 6.698 | +0.448 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 6.817 | +0.567 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **6.215** | **−0.035** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 6.915 | +0.665 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 6.587 | +0.337 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 6.479 | +0.229 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22.py.txt)

(a, b)

![acetone, BH\&HLYP (2,2), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_17A.svg)**b** 17A · 0.0000\
−0.1615 · π

![acetone, BH\&HLYP (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_16A.svg)**a** 16A · 2.0000\
−0.3552 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22_S2.py.txt)

(a, b)

![acetone, BH\&HLYP (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_S2_17A.svg)**b** 17A · 0.0000\
−0.0905 · σ<sup>f</sup>

![acetone, BH\&HLYP (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_S2_16A.svg)**a** 16A · 2.0000\
−0.3927 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22_T2.py.txt)

(a, b)

![acetone, BH\&HLYP (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_T2_17A.svg)**b** 17A · 0.0000\
−0.1324 · π

![acetone, BH\&HLYP (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_22_T2_15A.svg)**a** 15A · 2.0000\
−0.4373 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44.py.txt)

(a, d)

![acetone, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_18A.svg)**d** 18A · 0.0000\
−0.0929 · σ<sup>f</sup>

![acetone, BH\&HLYP (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_15A.svg)**a** 15A · 2.0000\
−0.4566 · π

(b, c)

![acetone, BH\&HLYP (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_17A.svg)**c** 17A · 0.0000\
−0.2418 · π

![acetone, BH\&HLYP (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_16A.svg)**b** 16A · 2.0000\
−0.3813 · σ

**S2**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44_S2.py.txt)

(a, d)

![acetone, BH\&HLYP (4,4), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_S2_18A.svg)**d** 18A · 0.0000\
−0.0914 · σ<sup>f</sup>

![acetone, BH\&HLYP (4,4), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_S2_15A.svg)**a** 15A · 2.0000\
−0.4715 · π

(b, c)

![acetone, BH\&HLYP (4,4), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_S2_17A.svg)**c** 17A · 0.0000\
−0.2272 · π

![acetone, BH\&HLYP (4,4), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_S2_16A.svg)**b** 16A · 2.0000\
−0.4107 · σ

T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44_T2.py.txt)

(a, d)

![acetone, BH\&HLYP (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_T2_18A.svg)**d** 18A · 0.0000\
−0.0901 · σ<sup>f</sup>

![acetone, BH\&HLYP (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_T2_13A.svg)**a** 13A · 2.0000\
−0.5141 · π

(b, c)

![acetone, BH\&HLYP (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_T2_17A.svg)**c** 17A · 0.0000\
−0.3498 · π

![acetone, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_44_T2_16A.svg)**b** 16A · 2.0000\
−0.4028 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66_S1.py.txt)

(a, f)

![acetone, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_19A.svg)**f** 19A · 0.0000\
−0.1039 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_14A.svg)**a** 14A · 2.0000\
−0.4800 · σ

(b, e)

![acetone, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_18A.svg)**e** 18A · 0.0000\
−0.1465 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_15A.svg)**b** 15A · 2.0000\
−0.4722 · π

(c, d)

![acetone, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_17A.svg)**d** 17A · 0.0000\
−0.2847 · π

![acetone, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S1_16A.svg)**c** 16A · 2.0000\
−0.4038 · σ

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66_S2.py.txt)

(a, f)

![acetone, BH\&HLYP (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_19A.svg)**f** 19A · 0.0000\
−0.1035 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_15A.svg)**a** 15A · 2.0000\
−0.5110 · σ

(b, e)

![acetone, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_16A.svg)**e** 16A · 0.0008\
−0.4461 · π

![acetone, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_14A.svg)**b** 14A · 1.9992\
−0.5313 · π

(c, d)

![acetone, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_18A.svg)**d** 18A · 0.0000\
−0.1133 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_S2_17A.svg)**c** 17A · 2.0000\
−0.4222 · σ

**T2**

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66.py.txt)

(a, f)

![acetone, BH\&HLYP (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_19A.svg)**f** 19A · 0.0000\
−0.1051 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_14A.svg)**a** 14A · 2.0000\
−0.4832 · σ

(b, e)

![acetone, BH\&HLYP (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_17A.svg)**e** 17A · 0.0001\
−0.2311 · π

![acetone, BH\&HLYP (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_15A.svg)**b** 15A · 1.9999\
−0.4733 · π

(c, d)

![acetone, BH\&HLYP (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_18A.svg)**d** 18A · 0.0000\
−0.1479 · σ<sup>f</sup>

![acetone, BH\&HLYP (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_66_16A.svg)**c** 16A · 2.0000\
−0.3702 · σ

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88.py.txt)

(a, h)

![acetone, BH\&HLYP (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_18A.svg)**h** 18A · 0.0000\
−0.1338 · π

![acetone, BH\&HLYP (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_14A.svg)**a** 14A · 2.0000\
−0.4980 · π

(b, g)

![acetone, BH\&HLYP (8,8), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_20A.svg)**g** 20A · 0.0000\
−0.1051 · π

![acetone, BH\&HLYP (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_13A.svg)**b** 13A · 2.0000\
−0.5131 · π

(c, f)

![acetone, BH\&HLYP (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_19A.svg)**f** 19A · 0.0000\
−0.1062 · σ<sup>f</sup>

![acetone, BH\&HLYP (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_15A.svg)**c** 15A · 2.0000\
−0.4881 · σ

(d, e)

![acetone, BH\&HLYP (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_17A.svg)**e** 17A · 0.0000\
−0.2726 · π

![acetone, BH\&HLYP (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_16A.svg)**d** 16A · 2.0000\
−0.4062 · σ

S2, T2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88_S2.py.txt)

(a, h)

![acetone, BH\&HLYP (8,8), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1482 · σ

![acetone, BH\&HLYP (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_12A.svg)**a** 12A · 2.0000\
−0.5637 · σ

(b, g)

![acetone, BH\&HLYP (8,8), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_19A.svg)**g** 19A · 0.0000\
−0.1307 · σ

![acetone, BH\&HLYP (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_17A.svg)**b** 17A · 2.0000\
−0.4069 · σ

(c, f)

![acetone, BH\&HLYP (8,8), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_20A.svg)**f** 20A · 0.0000\
−0.1192 · σ<sup>f</sup>

![acetone, BH\&HLYP (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_14A.svg)**c** 14A · 2.0000\
−0.5348 · σ

(d, e)

![acetone, BH\&HLYP (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_16A.svg)**e** 16A · 0.0018\
−0.4773 · π

![acetone, BH\&HLYP (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_S2_15A.svg)**d** 15A · 1.9982\
−0.4976 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88_T1.py.txt)

(a, h)

![acetone, BH\&HLYP (8,8), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_20A.svg)**h** 20A · 0.0000\
−0.0922 · π

![acetone, BH\&HLYP (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_13A.svg)**a** 13A · 2.0000\
−0.5357 · π

(b, g)

![acetone, BH\&HLYP (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_18A.svg)**g** 18A · 0.0000\
−0.1254 · σ<sup>f</sup>

![acetone, BH\&HLYP (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_15A.svg)**b** 15A · 2.0000\
−0.5203 · σ

(c, f)

![acetone, BH\&HLYP (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_16A.svg)**f** 16A · 0.0000\
−0.4363 · π

![acetone, BH\&HLYP (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_14A.svg)**c** 14A · 2.0000\
−0.5213 · π

(d, e)

![acetone, BH\&HLYP (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_19A.svg)**e** 19A · 0.0000\
−0.1206 · σ<sup>f</sup>

![acetone, BH\&HLYP (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/bh_88_T1_17A.svg)**d** 17A · 2.0000\
−0.4270 · σ

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22_S1.py.txt)

(a, b)

![acetone, M08-SO (2,2), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_S1_17A.svg)**b** 17A · 0.0000\
−0.1659 · π

![acetone, M08-SO (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_S1_16A.svg)**a** 16A · 2.0000\
−0.3571 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22_S2.py.txt)

(a, b)

![acetone, M08-SO (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_S2_17A.svg)**b** 17A · 0.0000\
−0.0992 · σ<sup>f</sup>

![acetone, M08-SO (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_S2_16A.svg)**a** 16A · 2.0000\
−0.3947 · σ

**T2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22.py.txt)

(a, b)

![acetone, M08-SO (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_17A.svg)**b** 17A · 0.0001\
−0.1651 · π

![acetone, M08-SO (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_22_14A.svg)**a** 14A · 1.9999\
−0.4656 · π

### M08-SO, (4,4)

**S1**

SA: PPS1, OSS2 (b→c), OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44.py.txt)

(a, d)

![acetone, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_18A.svg)**d** 18A · 0.0000\
−0.1066 · σ<sup>f</sup>

![acetone, M08-SO (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_15A.svg)**a** 15A · 2.0000\
−0.4662 · π

(b, c)

![acetone, M08-SO (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_17A.svg)**c** 17A · 0.0000\
−0.1895 · π

![acetone, M08-SO (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_16A.svg)**b** 16A · 2.0000\
−0.3628 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_S2.py.txt)

(a, d)

![acetone, M08-SO (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_S2_18A.svg)**d** 18A · 0.0000\
−0.1004 · σ<sup>f</sup>

![acetone, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_S2_15A.svg)**a** 15A · 2.0000\
−0.4744 · π

(b, c)

![acetone, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_S2_17A.svg)**c** 17A · 0.0000\
−0.2250 · π

![acetone, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_S2_16A.svg)**b** 16A · 2.0000\
−0.4099 · σ

T1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_T1.py.txt)

(a, d)

![acetone, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T1_18A.svg)**d** 18A · 0.0000\
−0.1029 · σ<sup>f</sup>

![acetone, M08-SO (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T1_15A.svg)**a** 15A · 2.0000\
−0.4621 · π

(b, c)

![acetone, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T1_17A.svg)**c** 17A · 0.0000\
−0.2374 · π

![acetone, M08-SO (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T1_16A.svg)**b** 16A · 2.0000\
−0.3828 · σ

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_T2.py.txt)

(a, d)

![acetone, M08-SO (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T2_18A.svg)**d** 18A · 0.0000\
−0.1021 · σ<sup>f</sup>

![acetone, M08-SO (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T2_14A.svg)**a** 14A · 2.0000\
−0.5018 · σ

(b, c)

![acetone, M08-SO (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T2_17A.svg)**c** 17A · 0.0000\
−0.1353 · π

![acetone, M08-SO (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_44_T2_15A.svg)**b** 15A · 2.0000\
−0.4597 · π

### M08-SO, (6,6)

S1, **T1**

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66.py.txt)

(a, f)

![acetone, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_19A.svg)**f** 19A · 0.0000\
−0.1135 · σ<sup>f</sup>

![acetone, M08-SO (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_14A.svg)**a** 14A · 2.0000\
−0.4842 · σ

(b, e)

![acetone, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_18A.svg)**e** 18A · 0.0000\
−0.1565 · σ<sup>f</sup>

![acetone, M08-SO (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_15A.svg)**b** 15A · 2.0000\
−0.4748 · π

(c, d)

![acetone, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_17A.svg)**d** 17A · 0.0000\
−0.2793 · π

![acetone, M08-SO (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_16A.svg)**c** 16A · 2.0000\
−0.4030 · σ

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66_S2.py.txt)

(a, f)

![acetone, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_19A.svg)**f** 19A · 0.0000\
−0.1127 · σ<sup>f</sup>

![acetone, M08-SO (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_15A.svg)**a** 15A · 2.0000\
−0.5138 · σ

(b, e)

![acetone, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_16A.svg)**e** 16A · 0.0001\
−0.4346 · π

![acetone, M08-SO (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_14A.svg)**b** 14A · 1.9999\
−0.5304 · π

(c, d)

![acetone, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_18A.svg)**d** 18A · 0.0000\
−0.1227 · σ<sup>f</sup>

![acetone, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_S2_17A.svg)**c** 17A · 2.0000\
−0.4220 · σ

T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66_T2.py.txt)

(a, f)

![acetone, M08-SO (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_19A.svg)**f** 19A · 0.0000\
−0.1144 · σ<sup>f</sup>

![acetone, M08-SO (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_14A.svg)**a** 14A · 2.0000\
−0.4846 · σ

(b, e)

![acetone, M08-SO (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_17A.svg)**e** 17A · 0.0000\
−0.2410 · π

![acetone, M08-SO (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_15A.svg)**b** 15A · 2.0000\
−0.4775 · π

(c, d)

![acetone, M08-SO (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_18A.svg)**d** 18A · 0.0000\
−0.1574 · σ<sup>f</sup>

![acetone, M08-SO (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_66_T2_16A.svg)**c** 16A · 2.0000\
−0.3753 · σ

### M08-SO, (8,8)

S1, S2, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_88.py.txt)

(a, h)

![acetone, M08-SO (8,8), S1 S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_19A.svg)**h** 19A · 0.0000\
−0.1295 · π

![acetone, M08-SO (8,8), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_14A.svg)**a** 14A · 2.0000\
−0.4913 · π

(b, g)

![acetone, M08-SO (8,8), S1 S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_20A.svg)**g** 20A · 0.0000\
−0.0962 · π

![acetone, M08-SO (8,8), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_13A.svg)**b** 13A · 2.0000\
−0.5105 · π

(c, f)

![acetone, M08-SO (8,8), S1 S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_18A.svg)**f** 18A · 0.0000\
−0.1583 · σ<sup>f</sup>

![acetone, M08-SO (8,8), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_15A.svg)**c** 15A · 2.0000\
−0.4909 · σ

(d, e)

![acetone, M08-SO (8,8), S1 S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_17A.svg)**e** 17A · 0.0000\
−0.2666 · π

![acetone, M08-SO (8,8), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_16A.svg)**d** 16A · 2.0000\
−0.4035 · σ

T2

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_88_T2.py.txt)

(a, h)

![acetone, M08-SO (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_18A.svg)**h** 18A · 0.0000\
−0.2083 · π

![acetone, M08-SO (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_13A.svg)**a** 13A · 2.0000\
−0.5197 · π

(b, g)

![acetone, M08-SO (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_19A.svg)**g** 19A · 0.0000\
−0.1493 · σ

![acetone, M08-SO (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_14A.svg)**b** 14A · 2.0000\
−0.4971 · σ

(c, f)

![acetone, M08-SO (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_17A.svg)**f** 17A · 0.0000\
−0.2225 · π

![acetone, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_15A.svg)**c** 15A · 2.0000\
−0.4949 · π

(d, e)

![acetone, M08-SO (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_20A.svg)**e** 20A · 0.0000\
−0.0554 · σ<sup>f</sup>

![acetone, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/m08_88_T2_16A.svg)**d** 16A · 2.0000\
−0.3935 · σ

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22_S1.py.txt)

(a, b)

![acetone, ωB97X (2,2), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_S1_17A.svg)**b** 17A · 0.0000\
−0.1981 · π

![acetone, ωB97X (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_S1_16A.svg)**a** 16A · 2.0000\
−0.3820 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22_S2.py.txt)

(a, b)

![acetone, ωB97X (2,2), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_S2_17A.svg)**b** 17A · 0.0000\
−0.1116 · σ<sup>f</sup>

![acetone, ωB97X (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_S2_16A.svg)**a** 16A · 2.0000\
−0.4229 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22.py.txt)

(a, b)

![acetone, ωB97X (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_17A.svg)**b** 17A · 0.0000\
−0.1804 · π

![acetone, ωB97X (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_22_15A.svg)**a** 15A · 2.0000\
−0.4766 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c); weights: PPS1 0.320, each other 0.227. [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44.py.txt)

(a, d)

![acetone, ωB97X (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_18A.svg)**d** 18A · 0.0000\
−0.1141 · σ<sup>f</sup>

![acetone, ωB97X (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_15A.svg)**a** 15A · 2.0000\
−0.4874 · π

(b, c)

![acetone, ωB97X (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_17A.svg)**c** 17A · 0.0000\
−0.2469 · π

![acetone, ωB97X (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_16A.svg)**b** 16A · 2.0000\
−0.4029 · σ

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_S2.py.txt)

(a, d)

![acetone, ωB97X (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_S2_18A.svg)**d** 18A · 0.0000\
−0.1104 · σ<sup>f</sup>

![acetone, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_S2_13A.svg)**a** 13A · 2.0000\
−0.5598 · π

(b, c)

![acetone, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_S2_17A.svg)**c** 17A · 0.0000\
−0.3576 · π

![acetone, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_S2_16A.svg)**b** 16A · 2.0000\
−0.4504 · σ

T1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_T1.py.txt)

(a, d)

![acetone, ωB97X (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T1_18A.svg)**d** 18A · 0.0000\
−0.1131 · σ<sup>f</sup>

![acetone, ωB97X (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T1_15A.svg)**a** 15A · 2.0000\
−0.4922 · π

(b, c)

![acetone, ωB97X (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T1_17A.svg)**c** 17A · 0.0000\
−0.2723 · π

![acetone, ωB97X (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T1_16A.svg)**b** 16A · 2.0000\
−0.4090 · σ

T2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_T2.py.txt)

(a, d)

![acetone, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T2_18A.svg)**d** 18A · 0.0000\
−0.1105 · σ<sup>f</sup>

![acetone, ωB97X (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T2_14A.svg)**a** 14A · 2.0000\
−0.5466 · π

(b, c)

![acetone, ωB97X (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T2_17A.svg)**c** 17A · 0.0000\
−0.3737 · π

![acetone, ωB97X (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_44_T2_16A.svg)**b** 16A · 2.0000\
−0.4348 · σ

### ωB97X, (6,6)

S1, **T1**

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66.py.txt)

(a, f)

![acetone, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_19A.svg)**f** 19A · 0.0000\
−0.1332 · σ<sup>f</sup>

![acetone, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_14A.svg)**a** 14A · 2.0000\
−0.5182 · σ

(b, e)

![acetone, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_18A.svg)**e** 18A · 0.0000\
−0.1794 · σ<sup>f</sup>

![acetone, ωB97X (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_15A.svg)**b** 15A · 2.0000\
−0.5053 · π

(c, d)

![acetone, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_17A.svg)**d** 17A · 0.0000\
−0.3156 · π

![acetone, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_16A.svg)**c** 16A · 2.0000\
−0.4287 · σ

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66_S2.py.txt)

(a, f)

![acetone, ωB97X (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_19A.svg)**f** 19A · 0.0000\
−0.1293 · σ<sup>f</sup>

![acetone, ωB97X (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_15A.svg)**a** 15A · 2.0000\
−0.5488 · σ

(b, e)

![acetone, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_16A.svg)**e** 16A · 0.0001\
−0.4739 · π

![acetone, ωB97X (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_14A.svg)**b** 14A · 1.9999\
−0.5622 · π

(c, d)

![acetone, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_18A.svg)**d** 18A · 0.0000\
−0.1392 · σ<sup>f</sup>

![acetone, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_S2_17A.svg)**c** 17A · 2.0000\
−0.4518 · σ

T2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66_T2.py.txt)

(a, f)

![acetone, ωB97X (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_19A.svg)**f** 19A · 0.0000\
−0.1339 · σ<sup>f</sup>

![acetone, ωB97X (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_14A.svg)**a** 14A · 2.0000\
−0.5185 · σ

(b, e)

![acetone, ωB97X (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_17A.svg)**e** 17A · 0.0000\
−0.2822 · π

![acetone, ωB97X (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_15A.svg)**b** 15A · 2.0000\
−0.5110 · π

(c, d)

![acetone, ωB97X (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_18A.svg)**d** 18A · 0.0000\
−0.1807 · σ<sup>f</sup>

![acetone, ωB97X (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_66_T2_16A.svg)**c** 16A · 2.0000\
−0.4033 · σ

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88_S1.py.txt)

(a, h)

![acetone, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_18A.svg)**h** 18A · 0.0000\
−0.1896 · π

![acetone, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_13A.svg)**a** 13A · 2.0000\
−0.5558 · π

(b, g)

![acetone, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_19A.svg)**g** 19A · 0.0000\
−0.1437 · σ<sup>f</sup>

![acetone, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_14A.svg)**b** 14A · 2.0000\
−0.5308 · σ

(c, f)

![acetone, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_17A.svg)**f** 17A · 0.0000\
−0.2894 · π

![acetone, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_15A.svg)**c** 15A · 2.0000\
−0.5251 · π

(d, e)

![acetone, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_20A.svg)**e** 20A · 0.0000\
−0.0677 · σ<sup>f</sup>

![acetone, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_S1_16A.svg)**d** 16A · 2.0000\
−0.4113 · σ

**S2**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88.py.txt)

(a, h)

![acetone, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_19A.svg)**h** 19A · 0.0000\
−0.1163 · π

![acetone, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_13A.svg)**a** 13A · 2.0000\
−0.5720 · π

(b, g)

![acetone, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_20A.svg)**g** 20A · 0.0000\
−0.1075 · σ<sup>f</sup>

![acetone, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_14A.svg)**b** 14A · 2.0000\
−0.5577 · σ

(c, f)

![acetone, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_17A.svg)**f** 17A · 0.0000\
−0.4426 · π

![acetone, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_15A.svg)**c** 15A · 2.0000\
−0.5532 · π

(d, e)

![acetone, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_18A.svg)**e** 18A · 0.0000\
−0.1364 · σ<sup>f</sup>

![acetone, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_16A.svg)**d** 16A · 2.0000\
−0.4521 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88_T2.py.txt)

(a, h)

![acetone, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_19A.svg)**h** 19A · 0.0000\
−0.1897 · σ

![acetone, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_12A.svg)**a** 12A · 2.0000\
−0.5689 · σ

(b, g)

![acetone, ωB97X (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_20A.svg)**g** 20A · 0.0000\
−0.1694 · σ

![acetone, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_16A.svg)**b** 16A · 2.0000\
−0.4114 · σ

(c, f)

![acetone, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_18A.svg)**f** 18A · 0.0000\
−0.1927 · σ<sup>f</sup>

![acetone, ωB97X (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_14A.svg)**c** 14A · 2.0000\
−0.5290 · σ

(d, e)

![acetone, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_17A.svg)**e** 17A · 0.0001\
−0.2825 · π

![acetone, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_acetone/wb_88_T2_15A.svg)**d** 15A · 1.9999\
−0.5149 · π

[Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-acetone) · [acrolein →](https://reksstudio.github.io/main/results/quest/quest3-acrolein/index.md)

## Linked files

[inputs/quest/quest3_acetone_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22.py.txt)

[inputs/quest/quest3_acetone_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22_S2.py.txt)

[inputs/quest/quest3_acetone_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_22_T2.py.txt)

[inputs/quest/quest3_acetone_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44.py.txt)

[inputs/quest/quest3_acetone_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44_S2.py.txt)

[inputs/quest/quest3_acetone_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_44_T2.py.txt)

[inputs/quest/quest3_acetone_bh_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66_S1.py.txt)

[inputs/quest/quest3_acetone_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66_S2.py.txt)

[inputs/quest/quest3_acetone_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_66.py.txt)

[inputs/quest/quest3_acetone_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88.py.txt)

[inputs/quest/quest3_acetone_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88_S2.py.txt)

[inputs/quest/quest3_acetone_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_bh_88_T1.py.txt)

[inputs/quest/quest3_acetone_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22_S1.py.txt)

[inputs/quest/quest3_acetone_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22_S2.py.txt)

[inputs/quest/quest3_acetone_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_22.py.txt)

[inputs/quest/quest3_acetone_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44.py.txt)

[inputs/quest/quest3_acetone_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_S2.py.txt)

[inputs/quest/quest3_acetone_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_T1.py.txt)

[inputs/quest/quest3_acetone_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_44_T2.py.txt)

[inputs/quest/quest3_acetone_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66.py.txt)

[inputs/quest/quest3_acetone_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66_S2.py.txt)

[inputs/quest/quest3_acetone_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_66_T2.py.txt)

[inputs/quest/quest3_acetone_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_88.py.txt)

[inputs/quest/quest3_acetone_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_m08_88_T2.py.txt)

[inputs/quest/quest3_acetone_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22_S1.py.txt)

[inputs/quest/quest3_acetone_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22_S2.py.txt)

[inputs/quest/quest3_acetone_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_22.py.txt)

[inputs/quest/quest3_acetone_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44.py.txt)

[inputs/quest/quest3_acetone_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_S2.py.txt)

[inputs/quest/quest3_acetone_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_T1.py.txt)

[inputs/quest/quest3_acetone_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_44_T2.py.txt)

[inputs/quest/quest3_acetone_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66.py.txt)

[inputs/quest/quest3_acetone_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66_S2.py.txt)

[inputs/quest/quest3_acetone_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_66_T2.py.txt)

[inputs/quest/quest3_acetone_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88_S1.py.txt)

[inputs/quest/quest3_acetone_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88.py.txt)

[inputs/quest/quest3_acetone_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_acetone_wb_88_T2.py.txt)
