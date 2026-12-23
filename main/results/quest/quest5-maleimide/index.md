# maleimide — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-maleimide/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# maleimide

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![maleimide: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_maleimide.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 3.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 4.034 | +0.234 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.860** | **+0.060** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.345 | +0.545 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 4.303 | +0.503 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.880 | +0.080 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.749** | **−0.051** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.112 | +0.312 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 4.019 | +0.219 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 4.009 | +0.209 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.873** | **+0.073** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.899 | +0.099 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 4.147 | +0.347 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 4.52 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **4.753** | **+0.233** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 4.209 | −0.311 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 5.178 | +0.658 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 5.099 | +0.579 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.665** | **+0.146** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 4.197 | −0.323 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.982 | +0.462 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 4.928 | +0.408 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 4.787 | +0.267 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **4.302** | **−0.218** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 4.786 | +0.266 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.048 | +0.528 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1</sub> 3.57 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.767 | +0.197 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.591** | **+0.021** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.040 | +0.470 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.979 | +0.409 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.737 | +0.167 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.599** | **+0.029** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.953 | +0.383 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.843 | +0.273 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.744 | +0.174 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.605** | **+0.035** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.607 | +0.037 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 3.836 | +0.266 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>2</sub> 3.74 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 3.691 | −0.049 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.740** | **+0.000** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 3.692 | −0.048 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 3.668 | −0.072 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 3.764 | +0.024 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 3.776 | +0.036 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 3.821 | +0.081 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.743** | **+0.002** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 3.757 | +0.017 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 3.764 | +0.024 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 3.768 | +0.028 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.755** | **+0.015** | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N and O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22_S1.py.txt)

(a, b)

![maleimide, BH\&HLYP (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_S1_26A.svg)**b** 26A · 0.0000\
−0.2046 · π

![maleimide, BH\&HLYP (2,2), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_S1_24A.svg)**a** 24A · 2.0000\
−0.3737 · σ

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22.py.txt)

(a, b)

![maleimide, BH\&HLYP (2,2), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_26A.svg)**b** 26A · 0.0000\
−0.2077 · π

![maleimide, BH\&HLYP (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_22A.svg)**a** 22A · 2.0000\
−0.4112 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22_T2.py.txt)

(a, b)

![maleimide, BH\&HLYP (2,2), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_T2_26A.svg)**b** 26A · 0.0000\
−0.1981 · π

![maleimide, BH\&HLYP (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_22_T2_22A.svg)**a** 22A · 2.0000\
−0.3829 · π

### BH\&HLYP, (4,4)

**S1**, **T1**, **T2**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_44.py.txt)

(a, d)

![maleimide, BH\&HLYP (4,4), S1 T1 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_27A.svg)**d** 27A · 0.0000\
−0.0952 · π

![maleimide, BH\&HLYP (4,4), S1 T1 T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_25A.svg)**a** 25A · 2.0000\
−0.3723 · π

(b, c)

![maleimide, BH\&HLYP (4,4), S1 T1 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_26A.svg)**c** 26A · 0.0000\
−0.2190 · π

![maleimide, BH\&HLYP (4,4), S1 T1 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_23A.svg)**b** 23A · 2.0000\
−0.3791 · σ

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_44_S2.py.txt)

(a, d)

![maleimide, BH\&HLYP (4,4), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_S2_26A.svg)**d** 26A · 0.0000\
−0.2217 · π

![maleimide, BH\&HLYP (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_S2_22A.svg)**a** 22A · 2.0000\
−0.4159 · σ

(b, c)

![maleimide, BH\&HLYP (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_S2_27A.svg)**c** 27A · 0.0000\
−0.0734 · π

![maleimide, BH\&HLYP (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_44_S2_24A.svg)**b** 24A · 2.0000\
−0.3672 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66.py.txt)

(a, f)

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_26A.svg)**f** 26A · 0.0000\
−0.2016 · π

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_25A.svg)**a** 25A · 2.0000\
−0.3741 · σ

(b, e)

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_28A.svg)**e** 28A · 0.0000\
−0.0619 · π

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_23A.svg)**b** 23A · 2.0000\
−0.3889 · π

(c, d)

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_27A.svg)**d** 27A · 0.0000\
−0.0625 · π

![maleimide, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_24A.svg)**c** 24A · 2.0000\
−0.3785 · π

S2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66_S2.py.txt)

(a, f)

![maleimide, BH\&HLYP (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_26A.svg)**f** 26A · 0.0000\
−0.2026 · π

![maleimide, BH\&HLYP (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_22A.svg)**a** 22A · 2.0000\
−0.4063 · σ

(b, e)

![maleimide, BH\&HLYP (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_28A.svg)**e** 28A · 0.0000\
−0.0611 · π

![maleimide, BH\&HLYP (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_23A.svg)**b** 23A · 2.0000\
−0.3896 · π

(c, d)

![maleimide, BH\&HLYP (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_27A.svg)**d** 27A · 0.0000\
−0.0636 · π

![maleimide, BH\&HLYP (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_S2_24A.svg)**c** 24A · 2.0000\
−0.3782 · π

T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66_T2.py.txt)

(a, f)

![maleimide, BH\&HLYP (6,6), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_26A.svg)**f** 26A · 0.0000\
−0.1895 · π

![maleimide, BH\&HLYP (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_21A.svg)**a** 21A · 2.0000\
−0.4850 · π

(b, e)

![maleimide, BH\&HLYP (6,6), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_28A.svg)**e** 28A · 0.0000\
−0.0631 · π

![maleimide, BH\&HLYP (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_23A.svg)**b** 23A · 2.0000\
−0.3831 · π

(c, d)

![maleimide, BH\&HLYP (6,6), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_27A.svg)**d** 27A · 0.0000\
−0.0645 · π

![maleimide, BH\&HLYP (6,6), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_66_T2_25A.svg)**c** 25A · 2.0000\
−0.3746 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88.py.txt)

(a, h)

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_26A.svg)**h** 26A · 0.0000\
−0.2676 · π

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_21A.svg)**a** 21A · 2.0000\
−0.5199 · π

(b, g)

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_27A.svg)**g** 27A · 0.0000\
−0.2588 · π

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_23A.svg)**b** 23A · 2.0000\
−0.4046 · π

(c, f)

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_28A.svg)**f** 28A · 0.0000\
−0.1863 · π

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_25A.svg)**c** 25A · 2.0000\
−0.3910 · π

(d, e)

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_29A.svg)**e** 29A · 0.0000\
−0.0402 · σ<sup>f</sup>

![maleimide, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_24A.svg)**d** 24A · 2.0000\
−0.4036 · σ

S2

SA: PPS1, OSS26 (b→h); triplet configuration T_PPS26 (b→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88_S2.py.txt)

(a, h)

![maleimide, BH\&HLYP (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_26A.svg)**h** 26A · 0.0000\
−0.2639 · π

![maleimide, BH\&HLYP (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_21A.svg)**a** 21A · 2.0000\
−0.5173 · π

(b, g)

![maleimide, BH\&HLYP (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_29A.svg)**g** 29A · 0.0000\
−0.0920 · σ<sup>f</sup>

![maleimide, BH\&HLYP (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_22A.svg)**b** 22A · 2.0000\
−0.4323 · σ

(c, f)

![maleimide, BH\&HLYP (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_27A.svg)**f** 27A · 0.0000\
−0.2308 · π

![maleimide, BH\&HLYP (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_23A.svg)**c** 23A · 2.0000\
−0.4055 · π

(d, e)

![maleimide, BH\&HLYP (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_28A.svg)**e** 28A · 0.0000\
−0.1855 · π

![maleimide, BH\&HLYP (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_S2_24A.svg)**d** 24A · 2.0000\
−0.3842 · π

T2

SA: PPS1, OSS11 (c→g). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88_T2.py.txt)

(a, h)

![maleimide, BH\&HLYP (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_29A.svg)**h** 29A · 0.0000\
−0.0749 · σ<sup>f</sup>

![maleimide, BH\&HLYP (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_19A.svg)**a** 19A · 2.0000\
−0.5701 · σ

(b, g)

![maleimide, BH\&HLYP (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_26A.svg)**g** 26A · 0.0000\
−0.2604 · π

![maleimide, BH\&HLYP (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_21A.svg)**b** 21A · 2.0000\
−0.5097 · π

(c, f)

![maleimide, BH\&HLYP (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_27A.svg)**f** 27A · 0.0000\
−0.2189 · π

![maleimide, BH\&HLYP (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_23A.svg)**c** 23A · 2.0000\
−0.4148 · π

(d, e)

![maleimide, BH\&HLYP (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_28A.svg)**e** 28A · 0.0000\
−0.2172 · π

![maleimide, BH\&HLYP (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/bh_88_T2_25A.svg)**d** 25A · 2.0000\
−0.3884 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22_S1.py.txt)

(a, b)

![maleimide, M08-SO (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_S1_26A.svg)**b** 26A · 0.0000\
−0.2170 · π

![maleimide, M08-SO (2,2), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_S1_24A.svg)**a** 24A · 2.0000\
−0.3796 · σ

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22.py.txt)

(a, b)

![maleimide, M08-SO (2,2), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_26A.svg)**b** 26A · 0.0000\
−0.2199 · π

![maleimide, M08-SO (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_22A.svg)**a** 22A · 2.0000\
−0.4158 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22_T2.py.txt)

(a, b)

![maleimide, M08-SO (2,2), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_T2_26A.svg)**b** 26A · 0.0000\
−0.2151 · π

![maleimide, M08-SO (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_22_T2_22A.svg)**a** 22A · 2.0000\
−0.3933 · π

### M08-SO, (4,4)

**S1**, **T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44.py.txt)

(a, d)

![maleimide, M08-SO (4,4), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_27A.svg)**d** 27A · 0.0000\
−0.1083 · π

![maleimide, M08-SO (4,4), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_24A.svg)**a** 24A · 2.0000\
−0.3844 · π

(b, c)

![maleimide, M08-SO (4,4), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_26A.svg)**c** 26A · 0.0000\
−0.2298 · π

![maleimide, M08-SO (4,4), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_25A.svg)**b** 25A · 2.0000\
−0.3837 · σ

S2

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44_S2.py.txt)

(a, d)

![maleimide, M08-SO (4,4), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_S2_26A.svg)**d** 26A · 0.0000\
−0.2337 · π

![maleimide, M08-SO (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_S2_22A.svg)**a** 22A · 2.0000\
−0.4196 · σ

(b, c)

![maleimide, M08-SO (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_S2_27A.svg)**c** 27A · 0.0000\
−0.0884 · π

![maleimide, M08-SO (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_S2_24A.svg)**b** 24A · 2.0000\
−0.3739 · σ

T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44_T2.py.txt)

(a, d)

![maleimide, M08-SO (4,4), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_T2_27A.svg)**d** 27A · 0.0000\
−0.1076 · π

![maleimide, M08-SO (4,4), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_T2_23A.svg)**a** 23A · 2.0000\
−0.3916 · π

(b, c)

![maleimide, M08-SO (4,4), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_T2_26A.svg)**c** 26A · 0.0000\
−0.2335 · π

![maleimide, M08-SO (4,4), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_44_T2_25A.svg)**b** 25A · 2.0000\
−0.3794 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66.py.txt)

(a, f)

![maleimide, M08-SO (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_26A.svg)**f** 26A · 0.0000\
−0.2149 · π

![maleimide, M08-SO (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_25A.svg)**a** 25A · 2.0000\
−0.3820 · σ

(b, e)

![maleimide, M08-SO (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_28A.svg)**e** 28A · 0.0000\
−0.0769 · π

![maleimide, M08-SO (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_23A.svg)**b** 23A · 2.0000\
−0.4003 · π

(c, d)

![maleimide, M08-SO (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_27A.svg)**d** 27A · 0.0000\
−0.0798 · π

![maleimide, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_24A.svg)**c** 24A · 2.0000\
−0.3891 · π

S2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66_S2.py.txt)

(a, f)

![maleimide, M08-SO (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_26A.svg)**f** 26A · 0.0000\
−0.2161 · π

![maleimide, M08-SO (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_22A.svg)**a** 22A · 2.0000\
−0.4144 · σ

(b, e)

![maleimide, M08-SO (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_28A.svg)**e** 28A · 0.0000\
−0.0761 · π

![maleimide, M08-SO (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_23A.svg)**b** 23A · 2.0000\
−0.4009 · π

(c, d)

![maleimide, M08-SO (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_27A.svg)**d** 27A · 0.0000\
−0.0811 · π

![maleimide, M08-SO (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_S2_24A.svg)**c** 24A · 2.0000\
−0.3891 · π

T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66_T2.py.txt)

(a, f)

![maleimide, M08-SO (6,6), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_26A.svg)**f** 26A · 0.0000\
−0.2060 · π

![maleimide, M08-SO (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_21A.svg)**a** 21A · 2.0000\
−0.4975 · π

(b, e)

![maleimide, M08-SO (6,6), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_28A.svg)**e** 28A · 0.0000\
−0.0785 · π

![maleimide, M08-SO (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_23A.svg)**b** 23A · 2.0000\
−0.3952 · π

(c, d)

![maleimide, M08-SO (6,6), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_27A.svg)**d** 27A · 0.0000\
−0.0800 · π

![maleimide, M08-SO (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_66_T2_24A.svg)**c** 24A · 2.0000\
−0.3854 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88_S1.py.txt)

(a, h)

![maleimide, M08-SO (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_26A.svg)**h** 26A · 0.0000\
−0.2721 · π

![maleimide, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_21A.svg)**a** 21A · 2.0000\
−0.5268 · π

(b, g)

![maleimide, M08-SO (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_27A.svg)**g** 27A · 0.0000\
−0.2418 · π

![maleimide, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_23A.svg)**b** 23A · 2.0000\
−0.4139 · π

(c, f)

![maleimide, M08-SO (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_28A.svg)**f** 28A · 0.0000\
−0.1905 · π

![maleimide, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_25A.svg)**c** 25A · 2.0000\
−0.3957 · π

(d, e)

![maleimide, M08-SO (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_29A.svg)**e** 29A · 0.0000\
−0.1043 · σ<sup>f</sup>

![maleimide, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S1_24A.svg)**d** 24A · 2.0000\
−0.4038 · σ

S2

SA: PPS1, OSS26 (b→h); triplet configuration T_PPS26 (b→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88_S2.py.txt)

(a, h)

![maleimide, M08-SO (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_26A.svg)**h** 26A · 0.0000\
−0.2733 · π

![maleimide, M08-SO (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_21A.svg)**a** 21A · 2.0000\
−0.5266 · π

(b, g)

![maleimide, M08-SO (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_29A.svg)**g** 29A · 0.0000\
−0.1031 · σ<sup>f</sup>

![maleimide, M08-SO (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_22A.svg)**b** 22A · 2.0000\
−0.4363 · σ

(c, f)

![maleimide, M08-SO (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_27A.svg)**f** 27A · 0.0000\
−0.2390 · π

![maleimide, M08-SO (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_23A.svg)**c** 23A · 2.0000\
−0.4159 · π

(d, e)

![maleimide, M08-SO (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_28A.svg)**e** 28A · 0.0000\
−0.1962 · π

![maleimide, M08-SO (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_S2_24A.svg)**d** 24A · 2.0000\
−0.3943 · π

**T2**

SA: PPS1, OSS11 (c→g). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88.py.txt)

(a, h)

![maleimide, M08-SO (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_29A.svg)**h** 29A · 0.0000\
−0.0849 · σ<sup>f</sup>

![maleimide, M08-SO (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_19A.svg)**a** 19A · 2.0000\
−0.5657 · σ

(b, g)

![maleimide, M08-SO (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_26A.svg)**g** 26A · 0.0000\
−0.2678 · π

![maleimide, M08-SO (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_21A.svg)**b** 21A · 2.0000\
−0.5198 · π

(c, f)

![maleimide, M08-SO (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_28A.svg)**f** 28A · 0.0000\
−0.2207 · π

![maleimide, M08-SO (8,8), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_23A.svg)**c** 23A · 2.0000\
−0.4213 · π

(d, e)

![maleimide, M08-SO (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_27A.svg)**e** 27A · 0.0000\
−0.2216 · π

![maleimide, M08-SO (8,8), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/m08_88_25A.svg)**d** 25A · 2.0000\
−0.3977 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22.py.txt)

(a, b)

![maleimide, ωB97X (2,2), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_26A.svg)**b** 26A · 0.0000\
−0.2481 · π

![maleimide, ωB97X (2,2), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_25A.svg)**a** 25A · 2.0000\
−0.4031 · σ

S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22_S2.py.txt)

(a, b)

![maleimide, ωB97X (2,2), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_S2_26A.svg)**b** 26A · 0.0000\
−0.2517 · π

![maleimide, ωB97X (2,2), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_S2_22A.svg)**a** 22A · 2.0000\
−0.4397 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22_T2.py.txt)

(a, b)

![maleimide, ωB97X (2,2), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_T2_26A.svg)**b** 26A · 0.0000\
−0.2467 · π

![maleimide, ωB97X (2,2), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_22_T2_22A.svg)**a** 22A · 2.0000\
−0.4292 · π

### ωB97X, (4,4)

**S1**, **T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44.py.txt)

(a, d)

![maleimide, ωB97X (4,4), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_27A.svg)**d** 27A · 0.0000\
−0.1376 · π

![maleimide, ωB97X (4,4), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_23A.svg)**a** 23A · 2.0000\
−0.4192 · π

(b, c)

![maleimide, ωB97X (4,4), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_26A.svg)**c** 26A · 0.0000\
−0.2611 · π

![maleimide, ωB97X (4,4), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_25A.svg)**b** 25A · 2.0000\
−0.4073 · σ

**S2**

SA: PPS1, OSS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44_S2.py.txt)

(a, d)

![maleimide, ωB97X (4,4), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_S2_26A.svg)**d** 26A · 0.0000\
−0.2638 · π

![maleimide, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_S2_22A.svg)**a** 22A · 2.0000\
−0.4437 · σ

(b, c)

![maleimide, ωB97X (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_S2_27A.svg)**c** 27A · 0.0000\
−0.1162 · π

![maleimide, ωB97X (4,4), S2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_S2_25A.svg)**b** 25A · 2.0000\
−0.3992 · σ

T2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44_T2.py.txt)

(a, d)

![maleimide, ωB97X (4,4), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_T2_27A.svg)**d** 27A · 0.0000\
−0.1370 · π

![maleimide, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_T2_22A.svg)**a** 22A · 2.0000\
−0.4265 · π

(b, c)

![maleimide, ωB97X (4,4), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_T2_26A.svg)**c** 26A · 0.0000\
−0.2640 · π

![maleimide, ωB97X (4,4), T2, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_44_T2_25A.svg)**b** 25A · 2.0000\
−0.4026 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66.py.txt)

(a, f)

![maleimide, ωB97X (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_26A.svg)**f** 26A · 0.0000\
−0.2695 · π

![maleimide, ωB97X (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_25A.svg)**a** 25A · 2.0000\
−0.4109 · σ

(b, e)

![maleimide, ωB97X (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_27A.svg)**e** 27A · 0.0000\
−0.1624 · π

![maleimide, ωB97X (6,6), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_22A.svg)**b** 22A · 2.0000\
−0.4387 · π

(c, d)

![maleimide, ωB97X (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_28A.svg)**d** 28A · 0.0000\
−0.1327 · π

![maleimide, ωB97X (6,6), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_23A.svg)**c** 23A · 2.0000\
−0.4206 · π

S2

SA: PPS1, OSS1 (a→f); triplet configuration T_PPS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66_S2.py.txt)

(a, f)

![maleimide, ωB97X (6,6), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_26A.svg)**f** 26A · 0.0000\
−0.2705 · π

![maleimide, ωB97X (6,6), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_22A.svg)**a** 22A · 2.0000\
−0.4427 · σ

(b, e)

![maleimide, ωB97X (6,6), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_27A.svg)**e** 27A · 0.0000\
−0.1590 · π

![maleimide, ωB97X (6,6), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_23A.svg)**b** 23A · 2.0000\
−0.4400 · π

(c, d)

![maleimide, ωB97X (6,6), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_28A.svg)**d** 28A · 0.0000\
−0.1355 · π

![maleimide, ωB97X (6,6), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_S2_24A.svg)**c** 24A · 2.0000\
−0.4196 · π

T2

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66_T2.py.txt)

(a, f)

![maleimide, ωB97X (6,6), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_26A.svg)**f** 26A · 0.0000\
−0.2366 · π

![maleimide, ωB97X (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_21A.svg)**a** 21A · 2.0000\
−0.5239 · π

(b, e)

![maleimide, ωB97X (6,6), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_27A.svg)**e** 27A · 0.0000\
−0.1023 · π

![maleimide, ωB97X (6,6), T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_23A.svg)**b** 23A · 2.0000\
−0.4235 · π

(c, d)

![maleimide, ωB97X (6,6), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_28A.svg)**d** 28A · 0.0000\
−0.1016 · π

![maleimide, ωB97X (6,6), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_66_T2_24A.svg)**c** 24A · 2.0000\
−0.4166 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS88 (d→h); triplet configuration T_PPS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88_S1.py.txt)

(a, h)

![maleimide, ωB97X (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_26A.svg)**h** 26A · 0.0000\
−0.3041 · π

![maleimide, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_21A.svg)**a** 21A · 2.0000\
−0.5546 · π

(b, g)

![maleimide, ωB97X (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_27A.svg)**g** 27A · 0.0000\
−0.2738 · π

![maleimide, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_22A.svg)**b** 22A · 2.0000\
−0.4433 · π

(c, f)

![maleimide, ωB97X (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_28A.svg)**f** 28A · 0.0000\
−0.2273 · π

![maleimide, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_25A.svg)**c** 25A · 2.0000\
−0.4276 · π

(d, e)

![maleimide, ωB97X (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_29A.svg)**e** 29A · 0.0000\
−0.1185 · σ<sup>f</sup>

![maleimide, ωB97X (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S1_24A.svg)**d** 24A · 2.0000\
−0.4290 · σ

S2

SA: PPS1, OSS26 (b→h); triplet configuration T_PPS26 (b→h). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88_S2.py.txt)

(a, h)

![maleimide, ωB97X (8,8), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_26A.svg)**h** 26A · 0.0000\
−0.3055 · π

![maleimide, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_21A.svg)**a** 21A · 2.0000\
−0.5544 · π

(b, g)

![maleimide, ωB97X (8,8), S2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_29A.svg)**g** 29A · 0.0000\
−0.1171 · σ<sup>f</sup>

![maleimide, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_22A.svg)**b** 22A · 2.0000\
−0.4617 · σ

(c, f)

![maleimide, ωB97X (8,8), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_27A.svg)**f** 27A · 0.0000\
−0.2715 · π

![maleimide, ωB97X (8,8), S2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_23A.svg)**c** 23A · 2.0000\
−0.4453 · π

(d, e)

![maleimide, ωB97X (8,8), S2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_28A.svg)**e** 28A · 0.0000\
−0.2338 · π

![maleimide, ωB97X (8,8), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_S2_24A.svg)**d** 24A · 2.0000\
−0.4264 · π

**T2**

SA: PPS1, OSS11 (c→g); triplet configuration T_PPS11 (c→g). [Input](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88.py.txt)

(a, h)

![maleimide, ωB97X (8,8), T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_29A.svg)**h** 29A · 0.0000\
−0.0917 · σ<sup>f</sup>

![maleimide, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_19A.svg)**a** 19A · 2.0000\
−0.5910 · σ

(b, g)

![maleimide, ωB97X (8,8), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_26A.svg)**g** 26A · 0.0000\
−0.2843 · π

![maleimide, ωB97X (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_21A.svg)**b** 21A · 2.0000\
−0.5415 · π

(c, f)

![maleimide, ωB97X (8,8), T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_28A.svg)**f** 28A · 0.0000\
−0.2606 · π

![maleimide, ωB97X (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_22A.svg)**c** 22A · 2.0000\
−0.4540 · π

(d, e)

![maleimide, ωB97X (8,8), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_27A.svg)**e** 27A · 0.0000\
−0.2642 · π

![maleimide, ωB97X (8,8), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_maleimide/wb_88_24A.svg)**d** 24A · 2.0000\
−0.4232 · π

[← hexatriene](https://reksstudio.github.io/main/results/quest/quest5-hexatriene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-maleimide) · [naphthalene →](https://reksstudio.github.io/main/results/quest/quest5-naphthalene/index.md)

## Linked files

[inputs/quest/quest5_maleimide_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22_S1.py.txt)

[inputs/quest/quest5_maleimide_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22.py.txt)

[inputs/quest/quest5_maleimide_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_22_T2.py.txt)

[inputs/quest/quest5_maleimide_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_44.py.txt)

[inputs/quest/quest5_maleimide_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_44_S2.py.txt)

[inputs/quest/quest5_maleimide_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66.py.txt)

[inputs/quest/quest5_maleimide_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66_S2.py.txt)

[inputs/quest/quest5_maleimide_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_66_T2.py.txt)

[inputs/quest/quest5_maleimide_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88.py.txt)

[inputs/quest/quest5_maleimide_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88_S2.py.txt)

[inputs/quest/quest5_maleimide_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_bh_88_T2.py.txt)

[inputs/quest/quest5_maleimide_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22_S1.py.txt)

[inputs/quest/quest5_maleimide_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22.py.txt)

[inputs/quest/quest5_maleimide_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_22_T2.py.txt)

[inputs/quest/quest5_maleimide_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44.py.txt)

[inputs/quest/quest5_maleimide_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44_S2.py.txt)

[inputs/quest/quest5_maleimide_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_44_T2.py.txt)

[inputs/quest/quest5_maleimide_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66.py.txt)

[inputs/quest/quest5_maleimide_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66_S2.py.txt)

[inputs/quest/quest5_maleimide_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_66_T2.py.txt)

[inputs/quest/quest5_maleimide_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88_S1.py.txt)

[inputs/quest/quest5_maleimide_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88_S2.py.txt)

[inputs/quest/quest5_maleimide_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_m08_88.py.txt)

[inputs/quest/quest5_maleimide_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22.py.txt)

[inputs/quest/quest5_maleimide_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22_S2.py.txt)

[inputs/quest/quest5_maleimide_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_22_T2.py.txt)

[inputs/quest/quest5_maleimide_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44.py.txt)

[inputs/quest/quest5_maleimide_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44_S2.py.txt)

[inputs/quest/quest5_maleimide_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_44_T2.py.txt)

[inputs/quest/quest5_maleimide_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66.py.txt)

[inputs/quest/quest5_maleimide_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66_S2.py.txt)

[inputs/quest/quest5_maleimide_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_66_T2.py.txt)

[inputs/quest/quest5_maleimide_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88_S1.py.txt)

[inputs/quest/quest5_maleimide_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88_S2.py.txt)

[inputs/quest/quest5_maleimide_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_maleimide_wb_88.py.txt)
