# thioacetone — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-thioacetone/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# thioacetone

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![thioacetone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thioacetone.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: A<sub>2</sub> 2.53 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.224 | −0.306 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.549** | **+0.019** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.873 | +0.343 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.484 | −0.046 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **2.466** | **−0.064** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 2.655 | +0.125 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.001 | +0.471 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.655 | +0.125 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.333 | −0.197 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.627** | **+0.097** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.873 | +0.343 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.163 | +0.633 | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 5.56 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.127 | −0.433 | B<sub>2</sub> | n→R |
| | [**(4,4)**](#bh-44-s2) | **5.584** | **+0.024** | B<sub>2</sub> | n→R |
| | [(6,6)](#bh-66-s2) | 5.243 | −0.317 | B<sub>2</sub> | n→R |
| | [(8,8)](#bh-88-s2) | 5.230 | −0.330 | B<sub>2</sub> | n→R |
| M08-SO | [(2,2)](#m08-22-s2) | 5.254 | −0.306 | B<sub>2</sub> | n→R |
| | [**(4,4)**](#m08-44) | **5.558** | **−0.002** | B<sub>2</sub> | n→R |
| | [(6,6)](#m08-66-s2) | 5.202 | −0.357 | B<sub>2</sub> | n→R |
| | [(8,8)](#m08-88-s2) | 5.162 | −0.397 | B<sub>2</sub> | n→R |
| ωB97X | [(2,2)](#wb-22-s2) | 5.563 | +0.003 | B<sub>2</sub> | n→R |
| | [(4,4)](#wb-44-s2) | 5.530 | −0.030 | B<sub>2</sub> | n→R |
| | [(6,6)](#wb-66-s2) | 5.568 | +0.008 | B<sub>2</sub> | n→R |
| | [**(8,8)**](#wb-88) | **5.557** | **−0.003** | B<sub>2</sub> | n→R |

### T1 {#t1}

TBE: A<sub>2</sub> 2.33 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 1.933 | −0.397 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **2.296** | **−0.034** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.541 | +0.211 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.169 | −0.161 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 2.178 | −0.152 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **2.341** | **+0.011** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.671 | +0.341 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.353 | +0.023 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 2.041 | −0.289 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.331** | **+0.001** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.535 | +0.205 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.809 | +0.479 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 3.45 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 3.260 | −0.190 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t2) | **3.452** | **+0.002** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 3.619 | +0.169 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 3.461 | +0.011 | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t2) | **3.451** | **+0.001** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 3.570 | +0.120 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 3.843 | +0.393 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 3.651 | +0.201 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 3.335 | −0.115 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **3.442** | **−0.008** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 3.724 | +0.274 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 3.538 | +0.087 | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22.py.txt)

(a, b)

![thioacetone, BH\&HLYP (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_21A.svg)**b** 21A · 0.0000\
−0.1782 · π

![thioacetone, BH\&HLYP (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_20A.svg)**a** 20A · 2.0000\
−0.2999 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22_S2.py.txt)

(a, b)

![thioacetone, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_S2_22A.svg)**b** 22A · 0.0000\
−0.0828 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3339 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22_T2.py.txt)

(a, b)

![thioacetone, BH\&HLYP (2,2), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_T2_21A.svg)**b** 21A · 0.0007\
−0.1638 · π

![thioacetone, BH\&HLYP (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_22_T2_19A.svg)**a** 19A · 1.9993\
−0.3415 · π

### BH\&HLYP, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d); triplet configurations T_PPS2 (b→c), T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44.py.txt)

(a, d)

![thioacetone, BH\&HLYP (4,4), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_22A.svg)**d** 22A · 0.0000\
−0.0843 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_19A.svg)**a** 19A · 2.0000\
−0.3937 · π

(b, c)

![thioacetone, BH\&HLYP (4,4), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_21A.svg)**c** 21A · 0.0000\
−0.1985 · π

![thioacetone, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_20A.svg)**b** 20A · 2.0000\
−0.3620 · σ

**S2**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44_S2.py.txt)

(a, d)

![thioacetone, BH\&HLYP (4,4), S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_S2_22A.svg)**d** 22A · 0.0000\
−0.0860 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (4,4), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_S2_19A.svg)**a** 19A · 2.0000\
−0.3689 · π

(b, c)

![thioacetone, BH\&HLYP (4,4), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_S2_21A.svg)**c** 21A · 0.0000\
−0.2106 · π

![thioacetone, BH\&HLYP (4,4), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_S2_20A.svg)**b** 20A · 2.0000\
−0.3437 · σ

**T2**

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44_T2.py.txt)

(a, d)

![thioacetone, BH\&HLYP (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_T2_22A.svg)**d** 22A · 0.0000\
−0.0830 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_T2_19A.svg)**a** 19A · 2.0000\
−0.4162 · π

(b, c)

![thioacetone, BH\&HLYP (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_T2_21A.svg)**c** 21A · 0.0000\
−0.3103 · π

![thioacetone, BH\&HLYP (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3611 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66.py.txt)

(a, f)

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_21A.svg)**f** 21A · 0.0000\
−0.2646 · π

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_20A.svg)**a** 20A · 2.0000\
−0.3342 · σ

(b, e)

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_22A.svg)**e** 22A · 0.0000\
−0.2146 · σ

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_18A.svg)**b** 18A · 2.0000\
−0.4447 · σ

(c, d)

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_23A.svg)**d** 23A · 0.0000\
−0.0636 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_19A.svg)**c** 19A · 2.0000\
−0.3755 · π

S2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66_S2.py.txt)

(a, f)

![thioacetone, BH\&HLYP (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_23A.svg)**f** 23A · 0.0000\
−0.0865 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_20A.svg)**a** 20A · 2.0000\
−0.3483 · σ

(b, e)

![thioacetone, BH\&HLYP (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_22A.svg)**e** 22A · 0.0000\
−0.1758 · σ

![thioacetone, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_17A.svg)**b** 17A · 2.0000\
−0.4839 · σ

(c, d)

![thioacetone, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_21A.svg)**d** 21A · 0.0041\
−0.3386 · π

![thioacetone, BH\&HLYP (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_S2_19A.svg)**c** 19A · 1.9959\
−0.4124 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66_T2.py.txt)

(a, f)

![thioacetone, BH\&HLYP (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_22A.svg)**f** 22A · 0.0000\
−0.0666 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_17A.svg)**a** 17A · 2.0000\
−0.4811 · σ

(b, e)

![thioacetone, BH\&HLYP (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_23A.svg)**e** 23A · 0.0000\
−0.0657 · σ

![thioacetone, BH\&HLYP (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_18A.svg)**b** 18A · 2.0000\
−0.4664 · σ

(c, d)

![thioacetone, BH\&HLYP (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_21A.svg)**d** 21A · 0.0016\
−0.1891 · π

![thioacetone, BH\&HLYP (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_66_T2_19A.svg)**c** 19A · 1.9984\
−0.3700 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88.py.txt)

(a, h)

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_24A.svg)**h** 24A · 0.0000\
−0.0542 · π

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_16A.svg)**a** 16A · 2.0000\
−0.4977 · π

(b, g)

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_23A.svg)**g** 23A · 0.0000\
−0.0839 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_18A.svg)**b** 18A · 2.0000\
−0.4707 · σ

(c, f)

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_22A.svg)**f** 22A · 0.0000\
−0.1966 · σ

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_17A.svg)**c** 17A · 2.0000\
−0.4712 · σ

(d, e)

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_21A.svg)**e** 21A · 0.0000\
−0.2634 · π

![thioacetone, BH\&HLYP (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_20A.svg)**d** 20A · 2.0000\
−0.3302 · σ

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88_S2.py.txt)

(a, h)

![thioacetone, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_24A.svg)**h** 24A · 0.0000\
−0.0427 · π<sup>f</sup>

![thioacetone, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_16A.svg)**a** 16A · 2.0000\
−0.5146 · π

(b, g)

![thioacetone, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_22A.svg)**g** 22A · 0.0000\
−0.2394 · σ

![thioacetone, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_17A.svg)**b** 17A · 2.0000\
−0.5016 · σ

(c, f)

![thioacetone, BH\&HLYP (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_20A.svg)**f** 20A · 0.0028\
−0.4083 · π

![thioacetone, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_19A.svg)**c** 19A · 1.9972\
−0.4183 · π

(d, e)

![thioacetone, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_23A.svg)**e** 23A · 0.0000\
−0.1034 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_S2_21A.svg)**d** 21A · 2.0000\
−0.3606 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88_T2.py.txt)

(a, h)

![thioacetone, BH\&HLYP (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_23A.svg)**h** 23A · 0.0000\
−0.1521 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_15A.svg)**a** 15A · 2.0000\
−0.5547 · σ

(b, g)

![thioacetone, BH\&HLYP (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_24A.svg)**g** 24A · 0.0000\
−0.1114 · σ<sup>f</sup>

![thioacetone, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_17A.svg)**b** 17A · 2.0000\
−0.4853 · σ

(c, f)

![thioacetone, BH\&HLYP (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_22A.svg)**f** 22A · 0.0000\
−0.1895 · σ

![thioacetone, BH\&HLYP (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_18A.svg)**c** 18A · 2.0000\
−0.4630 · σ

(d, e)

![thioacetone, BH\&HLYP (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_21A.svg)**e** 21A · 0.0004\
−0.2431 · π

![thioacetone, BH\&HLYP (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/bh_88_T2_19A.svg)**d** 19A · 1.9996\
−0.3668 · π

### M08-SO, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22.py.txt)

(a, b)

![thioacetone, M08-SO (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_21A.svg)**b** 21A · 0.0000\
−0.1843 · π

![thioacetone, M08-SO (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_20A.svg)**a** 20A · 2.0000\
−0.3070 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22_S2.py.txt)

(a, b)

![thioacetone, M08-SO (2,2), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_S2_21A.svg)**b** 21A · 0.0000\
−0.0925 · σ<sup>f</sup>

![thioacetone, M08-SO (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3390 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22_T2.py.txt)

(a, b)

![thioacetone, M08-SO (2,2), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_T2_21A.svg)**b** 21A · 0.0006\
−0.1730 · π

![thioacetone, M08-SO (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_22_T2_19A.svg)**a** 19A · 1.9994\
−0.3504 · π

### M08-SO, (4,4)

S1, **T1**

SA: PPS1, OSS2 (b→c), OSS4 (b→d); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44_T1.py.txt)

(a, d)

![thioacetone, M08-SO (4,4), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T1_22A.svg)**d** 22A · 0.0000\
−0.0971 · σ<sup>f</sup>

![thioacetone, M08-SO (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T1_19A.svg)**a** 19A · 2.0000\
−0.3817 · π

(b, c)

![thioacetone, M08-SO (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T1_21A.svg)**c** 21A · 0.0000\
−0.2136 · π

![thioacetone, M08-SO (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T1_20A.svg)**b** 20A · 2.0000\
−0.3443 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); weights: PPS1 0.290, each other 0.237. [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44.py.txt)

(a, d)

![thioacetone, M08-SO (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_22A.svg)**d** 22A · 0.0000\
−0.0955 · σ<sup>f</sup>

![thioacetone, M08-SO (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_19A.svg)**a** 19A · 2.0000\
−0.3772 · π

(b, c)

![thioacetone, M08-SO (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_21A.svg)**c** 21A · 0.0000\
−0.2345 · π

![thioacetone, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_20A.svg)**b** 20A · 2.0000\
−0.3445 · σ

T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44_T2.py.txt)

(a, d)

![thioacetone, M08-SO (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T2_22A.svg)**d** 22A · 0.0000\
−0.0962 · σ<sup>f</sup>

![thioacetone, M08-SO (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T2_19A.svg)**a** 19A · 2.0000\
−0.3740 · π

(b, c)

![thioacetone, M08-SO (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T2_21A.svg)**c** 21A · 0.0000\
−0.2147 · π

![thioacetone, M08-SO (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3481 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66.py.txt)

(a, f)

![thioacetone, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_21A.svg)**f** 21A · 0.0000\
−0.2686 · π

![thioacetone, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_20A.svg)**a** 20A · 2.0000\
−0.3401 · σ

(b, e)

![thioacetone, M08-SO (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_22A.svg)**e** 22A · 0.0000\
−0.2133 · σ

![thioacetone, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_18A.svg)**b** 18A · 2.0000\
−0.4469 · σ

(c, d)

![thioacetone, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_23A.svg)**d** 23A · 0.0000\
−0.0733 · σ<sup>f</sup>

![thioacetone, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_19A.svg)**c** 19A · 2.0000\
−0.3814 · π

S2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66_S2.py.txt)

(a, f)

![thioacetone, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_23A.svg)**f** 23A · 0.0000\
−0.0970 · σ<sup>f</sup>

![thioacetone, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_20A.svg)**a** 20A · 2.0000\
−0.3534 · σ

(b, e)

![thioacetone, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_22A.svg)**e** 22A · 0.0000\
−0.1745 · σ

![thioacetone, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_17A.svg)**b** 17A · 2.0000\
−0.4844 · σ

(c, d)

![thioacetone, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_21A.svg)**d** 21A · 0.0010\
−0.3421 · π

![thioacetone, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_S2_19A.svg)**c** 19A · 1.9990\
−0.4167 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66_T2.py.txt)

(a, f)

![thioacetone, M08-SO (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_23A.svg)**f** 23A · 0.0000\
−0.0748 · σ<sup>f</sup>

![thioacetone, M08-SO (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_17A.svg)**a** 17A · 2.0000\
−0.4824 · σ

(b, e)

![thioacetone, M08-SO (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_22A.svg)**e** 22A · 0.0000\
−0.0793 · σ<sup>f</sup>

![thioacetone, M08-SO (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_18A.svg)**b** 18A · 2.0000\
−0.4668 · σ

(c, d)

![thioacetone, M08-SO (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_21A.svg)**d** 21A · 0.0005\
−0.1948 · π

![thioacetone, M08-SO (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_66_T2_19A.svg)**c** 19A · 1.9995\
−0.3791 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88.py.txt)

(a, h)

![thioacetone, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_24A.svg)**h** 24A · 0.0000\
−0.0650 · π

![thioacetone, M08-SO (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_16A.svg)**a** 16A · 2.0000\
−0.4975 · π

(b, g)

![thioacetone, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_23A.svg)**g** 23A · 0.0000\
−0.0947 · σ<sup>f</sup>

![thioacetone, M08-SO (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_17A.svg)**b** 17A · 2.0000\
−0.4707 · σ

(c, f)

![thioacetone, M08-SO (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_22A.svg)**f** 22A · 0.0000\
−0.1953 · σ

![thioacetone, M08-SO (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_18A.svg)**c** 18A · 2.0000\
−0.4636 · σ

(d, e)

![thioacetone, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_21A.svg)**e** 21A · 0.0000\
−0.2637 · π

![thioacetone, M08-SO (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_20A.svg)**d** 20A · 2.0000\
−0.3354 · σ

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88_S2.py.txt)

(a, h)

![thioacetone, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_24A.svg)**h** 24A · 0.0000\
−0.0558 · π<sup>f</sup>

![thioacetone, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_16A.svg)**a** 16A · 2.0000\
−0.5169 · π

(b, g)

![thioacetone, M08-SO (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_22A.svg)**g** 22A · 0.0000\
−0.2399 · σ

![thioacetone, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_18A.svg)**b** 18A · 2.0000\
−0.5003 · σ

(c, f)

![thioacetone, M08-SO (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_20A.svg)**f** 20A · 0.0007\
−0.4153 · π

![thioacetone, M08-SO (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_19A.svg)**c** 19A · 1.9993\
−0.4236 · π

(d, e)

![thioacetone, M08-SO (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_23A.svg)**e** 23A · 0.0000\
−0.1173 · σ<sup>f</sup>

![thioacetone, M08-SO (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_S2_21A.svg)**d** 21A · 2.0000\
−0.3660 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88_T2.py.txt)

(a, h)

![thioacetone, M08-SO (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_23A.svg)**h** 23A · 0.0000\
−0.1450 · σ<sup>f</sup>

![thioacetone, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_15A.svg)**a** 15A · 2.0000\
−0.5440 · σ

(b, g)

![thioacetone, M08-SO (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_24A.svg)**g** 24A · 0.0000\
−0.0984 · σ<sup>f</sup>

![thioacetone, M08-SO (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_17A.svg)**b** 17A · 2.0000\
−0.4714 · σ

(c, f)

![thioacetone, M08-SO (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_22A.svg)**f** 22A · 0.0000\
−0.1883 · σ

![thioacetone, M08-SO (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_18A.svg)**c** 18A · 2.0000\
−0.4564 · σ

(d, e)

![thioacetone, M08-SO (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_21A.svg)**e** 21A · 0.0004\
−0.2472 · π

![thioacetone, M08-SO (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/m08_88_T2_19A.svg)**d** 19A · 1.9996\
−0.3737 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22.py.txt)

(a, b)

![thioacetone, ωB97X (2,2), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_21A.svg)**b** 21A · 0.0000\
−0.2216 · π

![thioacetone, ωB97X (2,2), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_20A.svg)**a** 20A · 2.0000\
−0.3456 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22_S2.py.txt)

(a, b)

![thioacetone, ωB97X (2,2), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_S2_21A.svg)**b** 21A · 0.0000\
−0.1025 · σ<sup>f</sup>

![thioacetone, ωB97X (2,2), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_S2_20A.svg)**a** 20A · 2.0000\
−0.3789 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22_T2.py.txt)

(a, b)

![thioacetone, ωB97X (2,2), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_T2_21A.svg)**b** 21A · 0.0007\
−0.2096 · π

![thioacetone, ωB97X (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_22_T2_19A.svg)**a** 19A · 1.9993\
−0.3918 · π

### ωB97X, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d); triplet configurations T_PPS2 (b→c), T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44.py.txt)

(a, d)

![thioacetone, ωB97X (4,4), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_22A.svg)**d** 22A · 0.0000\
−0.1050 · σ<sup>f</sup>

![thioacetone, ωB97X (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_19A.svg)**a** 19A · 2.0000\
−0.4396 · π

(b, c)

![thioacetone, ωB97X (4,4), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_21A.svg)**c** 21A · 0.0000\
−0.2409 · π

![thioacetone, ωB97X (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_20A.svg)**b** 20A · 2.0000\
−0.4043 · σ

S2

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44_S2.py.txt)

(a, d)

![thioacetone, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_S2_22A.svg)**d** 22A · 0.0000\
−0.1027 · σ<sup>f</sup>

![thioacetone, ωB97X (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_S2_19A.svg)**a** 19A · 2.0000\
−0.4602 · π

(b, c)

![thioacetone, ωB97X (4,4), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_S2_21A.svg)**c** 21A · 0.0000\
−0.3464 · π

![thioacetone, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_S2_20A.svg)**b** 20A · 2.0000\
−0.4029 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44_T2.py.txt)

(a, d)

![thioacetone, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_T2_22A.svg)**d** 22A · 0.0000\
−0.1081 · σ<sup>f</sup>

![thioacetone, ωB97X (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_T2_19A.svg)**a** 19A · 2.0000\
−0.4150 · π

(b, c)

![thioacetone, ωB97X (4,4), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_T2_21A.svg)**c** 21A · 0.0000\
−0.2516 · π

![thioacetone, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_44_T2_20A.svg)**b** 20A · 2.0000\
−0.3847 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66.py.txt)

(a, f)

![thioacetone, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_21A.svg)**f** 21A · 0.0000\
−0.3072 · π

![thioacetone, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_20A.svg)**a** 20A · 2.0000\
−0.3786 · σ

(b, e)

![thioacetone, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_22A.svg)**e** 22A · 0.0000\
−0.2568 · σ

![thioacetone, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_18A.svg)**b** 18A · 2.0000\
−0.4855 · σ

(c, d)

![thioacetone, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_23A.svg)**d** 23A · 0.0000\
−0.0748 · σ<sup>f</sup>

![thioacetone, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_19A.svg)**c** 19A · 2.0000\
−0.4215 · π

S2

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66_S2.py.txt)

(a, f)

![thioacetone, ωB97X (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_23A.svg)**f** 23A · 0.0000\
−0.1071 · σ<sup>f</sup>

![thioacetone, ωB97X (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_20A.svg)**a** 20A · 2.0000\
−0.3936 · σ

(b, e)

![thioacetone, ωB97X (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_22A.svg)**e** 22A · 0.0000\
−0.2159 · σ

![thioacetone, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_17A.svg)**b** 17A · 2.0000\
−0.5251 · σ

(c, d)

![thioacetone, ωB97X (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_21A.svg)**d** 21A · 0.0020\
−0.3798 · π

![thioacetone, ωB97X (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_S2_19A.svg)**c** 19A · 1.9980\
−0.4600 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66_T2.py.txt)

(a, f)

![thioacetone, ωB97X (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_23A.svg)**f** 23A · 0.0000\
−0.0819 · σ<sup>f</sup>

![thioacetone, ωB97X (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_17A.svg)**a** 17A · 2.0000\
−0.5197 · σ

(b, e)

![thioacetone, ωB97X (6,6), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_22A.svg)**e** 22A · 0.0000\
−0.0995 · σ

![thioacetone, ωB97X (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_18A.svg)**b** 18A · 2.0000\
−0.5075 · σ

(c, d)

![thioacetone, ωB97X (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_21A.svg)**d** 21A · 0.0010\
−0.2334 · π

![thioacetone, ωB97X (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_66_T2_19A.svg)**c** 19A · 1.9990\
−0.4188 · π

### ωB97X, (8,8)

S1, **S2**, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_88.py.txt)

(a, h)

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_24A.svg)**h** 24A · 0.0000\
−0.0612 · π<sup>f</sup>

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_16A.svg)**a** 16A · 2.0000\
−0.5533 · π

(b, g)

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_22A.svg)**g** 22A · 0.0000\
−0.2753 · σ

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_17A.svg)**b** 17A · 2.0000\
−0.5420 · σ

(c, f)

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_20A.svg)**f** 20A · 0.0015\
−0.4454 · π

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_19A.svg)**c** 19A · 1.9985\
−0.4649 · π

(d, e)

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_23A.svg)**e** 23A · 0.0000\
−0.1253 · σ<sup>f</sup>

![thioacetone, ωB97X (8,8), S1 S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_21A.svg)**d** 21A · 2.0000\
−0.4050 · σ

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_88_T2.py.txt)

(a, h)

![thioacetone, ωB97X (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_23A.svg)**h** 23A · 0.0000\
−0.1907 · σ<sup>f</sup>

![thioacetone, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_15A.svg)**a** 15A · 2.0000\
−0.5930 · σ

(b, g)

![thioacetone, ωB97X (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_24A.svg)**g** 24A · 0.0000\
−0.1437 · σ<sup>f</sup>

![thioacetone, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_17A.svg)**b** 17A · 2.0000\
−0.5198 · σ

(c, f)

![thioacetone, ωB97X (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_22A.svg)**f** 22A · 0.0000\
−0.2268 · σ

![thioacetone, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_18A.svg)**c** 18A · 2.0000\
−0.5040 · σ

(d, e)

![thioacetone, ωB97X (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_21A.svg)**e** 21A · 0.0005\
−0.2869 · π

![thioacetone, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_thioacetone/wb_88_T2_19A.svg)**d** 19A · 1.9995\
−0.4178 · π

[← tetrazine](https://reksstudio.github.io/main/results/quest/quest3-tetrazine/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-thioacetone) · [thiophene →](https://reksstudio.github.io/main/results/quest/quest3-thiophene/index.md)

## Linked files

[inputs/quest/quest3_thioacetone_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22.py.txt)

[inputs/quest/quest3_thioacetone_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22_S2.py.txt)

[inputs/quest/quest3_thioacetone_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_22_T2.py.txt)

[inputs/quest/quest3_thioacetone_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44.py.txt)

[inputs/quest/quest3_thioacetone_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44_S2.py.txt)

[inputs/quest/quest3_thioacetone_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_44_T2.py.txt)

[inputs/quest/quest3_thioacetone_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66.py.txt)

[inputs/quest/quest3_thioacetone_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66_S2.py.txt)

[inputs/quest/quest3_thioacetone_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_66_T2.py.txt)

[inputs/quest/quest3_thioacetone_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88.py.txt)

[inputs/quest/quest3_thioacetone_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88_S2.py.txt)

[inputs/quest/quest3_thioacetone_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_bh_88_T2.py.txt)

[inputs/quest/quest3_thioacetone_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22.py.txt)

[inputs/quest/quest3_thioacetone_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22_S2.py.txt)

[inputs/quest/quest3_thioacetone_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_22_T2.py.txt)

[inputs/quest/quest3_thioacetone_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44_T1.py.txt)

[inputs/quest/quest3_thioacetone_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44.py.txt)

[inputs/quest/quest3_thioacetone_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_44_T2.py.txt)

[inputs/quest/quest3_thioacetone_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66.py.txt)

[inputs/quest/quest3_thioacetone_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66_S2.py.txt)

[inputs/quest/quest3_thioacetone_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_66_T2.py.txt)

[inputs/quest/quest3_thioacetone_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88.py.txt)

[inputs/quest/quest3_thioacetone_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88_S2.py.txt)

[inputs/quest/quest3_thioacetone_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_m08_88_T2.py.txt)

[inputs/quest/quest3_thioacetone_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22.py.txt)

[inputs/quest/quest3_thioacetone_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22_S2.py.txt)

[inputs/quest/quest3_thioacetone_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_22_T2.py.txt)

[inputs/quest/quest3_thioacetone_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44.py.txt)

[inputs/quest/quest3_thioacetone_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44_S2.py.txt)

[inputs/quest/quest3_thioacetone_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_44_T2.py.txt)

[inputs/quest/quest3_thioacetone_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66.py.txt)

[inputs/quest/quest3_thioacetone_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66_S2.py.txt)

[inputs/quest/quest3_thioacetone_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_66_T2.py.txt)

[inputs/quest/quest3_thioacetone_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_88.py.txt)

[inputs/quest/quest3_thioacetone_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_thioacetone_wb_88_T2.py.txt)
