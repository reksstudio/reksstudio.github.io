# cyclopentadienethione — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyclopentadienethione

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyclopentadienethione: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_cyclopentadienethione.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>2</sub> 1.70 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **1.703** | **+0.003** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 1.788 | +0.088 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 2.202 | +0.502 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 2.009 | +0.309 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **1.704** | **+0.004** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 1.513 | −0.187 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 2.261 | +0.561 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 2.194 | +0.494 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22) | **1.698** | **−0.002** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 1.762 | +0.062 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 2.167 | +0.467 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 2.048 | +0.348 | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>2</sub> 2.63 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 2.261 | −0.369 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **2.642** | **+0.012** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 2.912 | +0.282 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 3.015 | +0.385 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 2.304 | −0.326 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **2.698** | **+0.068** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 2.903 | +0.273 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 3.014 | +0.384 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 2.281 | −0.349 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **2.611** | **−0.019** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 2.856 | +0.226 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 2.996 | +0.366 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A<sub>2</sub> 1.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22-t1) | **1.464** | **−0.006** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 1.504 | +0.034 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 1.844 | +0.374 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 1.649 | +0.179 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22-t1) | **1.470** | **+0.000** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t1) | 1.646 | +0.176 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 1.924 | +0.454 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 1.835 | +0.365 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [**(2,2)**](#wb-22-t1) | **1.470** | **+0.000** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 1.492 | +0.022 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 1.822 | +0.352 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 1.683 | +0.213 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>2</sub> 1.88 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 1.468 | −0.412 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **1.872** | **−0.008** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 1.970 | +0.090 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s2) | 2.037 | +0.157 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 1.653 | −0.227 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **1.871** | **−0.008** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 2.030 | +0.150 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 2.161 | +0.281 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 1.588 | −0.292 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **1.863** | **−0.017** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 1.953 | +0.073 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 2.106 | +0.226 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.470, each other 0.265. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22.py.txt)

(a, b)

![cyclopentadienethione, BH\&HLYP (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_26A.svg)**b** 26A · 0.0000\
−0.2322 · π

![cyclopentadienethione, BH\&HLYP (2,2), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_24A.svg)**a** 24A · 2.0000\
−0.3087 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22_S2.py.txt)

(a, b)

![cyclopentadienethione, BH\&HLYP (2,2), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_S2_26A.svg)**b** 26A · 0.0000\
−0.2066 · π

![cyclopentadienethione, BH\&HLYP (2,2), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_S2_24A.svg)**a** 24A · 2.0000\
−0.3046 · π

**T1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.550, each other 0.225. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22_T1.py.txt)

(a, b)

![cyclopentadienethione, BH\&HLYP (2,2), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_T1_26A.svg)**b** 26A · 0.0000\
−0.2329 · π

![cyclopentadienethione, BH\&HLYP (2,2), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_22_T1_24A.svg)**a** 24A · 2.0000\
−0.3046 · σ

### BH\&HLYP, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_44_S1.py.txt)

(a, d)

![cyclopentadienethione, BH\&HLYP (4,4), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_S1_27A.svg)**d** 27A · 0.0000\
−0.0283 · π

![cyclopentadienethione, BH\&HLYP (4,4), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_S1_25A.svg)**a** 25A · 2.0000\
−0.2906 · π

(b, c)

![cyclopentadienethione, BH\&HLYP (4,4), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_S1_26A.svg)**c** 26A · 0.0000\
−0.2255 · π

![cyclopentadienethione, BH\&HLYP (4,4), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_S1_24A.svg)**b** 24A · 2.0000\
−0.2988 · σ

**S2**, **T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c); weights: PPS1 0.210, each other 0.132. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_44.py.txt)

(a, d)

![cyclopentadienethione, BH\&HLYP (4,4), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_27A.svg)**d** 27A · 0.0000\
−0.0783 · σ<sup>f</sup>

![cyclopentadienethione, BH\&HLYP (4,4), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_22A.svg)**a** 22A · 2.0000\
−0.4633 · σ

(b, c)

![cyclopentadienethione, BH\&HLYP (4,4), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_26A.svg)**c** 26A · 0.0000\
−0.2312 · π

![cyclopentadienethione, BH\&HLYP (4,4), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_44_24A.svg)**b** 24A · 2.0000\
−0.3228 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_66.py.txt)

(a, f)

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_26A.svg)**f** 26A · 0.0000\
−0.2302 · π

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_24A.svg)**a** 24A · 2.0000\
−0.3001 · σ

(b, e)

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_27A.svg)**e** 27A · 0.0000\
−0.0642 · π

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_21A.svg)**b** 21A · 2.0000\
−0.4555 · π

(c, d)

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_28A.svg)**d** 28A · 0.0000\
−0.0448 · π

![cyclopentadienethione, BH\&HLYP (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_25A.svg)**c** 25A · 2.0000\
−0.2993 · π

S2, T2

SA: PPS1, OSS1 (a→f), OSS7 (a→e), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_66_S2.py.txt)

(a, f)

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_27A.svg)**f** 27A · 0.0000\
−0.0653 · π

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_21A.svg)**a** 21A · 2.0000\
−0.4587 · π

(b, e)

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_26A.svg)**e** 26A · 0.0035\
−0.2118 · π

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_23A.svg)**b** 23A · 1.9965\
−0.3455 · π

(c, d)

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_28A.svg)**d** 28A · 0.0000\
−0.0644 · π

![cyclopentadienethione, BH\&HLYP (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_66_S2_24A.svg)**c** 24A · 2.0000\
−0.3031 · π

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_88.py.txt)

(a, h)

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_27A.svg)**h** 27A · 0.0000\
−0.1636 · π

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_21A.svg)**a** 21A · 2.0000\
−0.4604 · π

(b, g)

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_29A.svg)**g** 29A · 0.0000\
−0.0823 · σ

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_24A.svg)**b** 24A · 2.0000\
−0.3308 · σ

(c, f)

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_26A.svg)**f** 26A · 0.0265\
−0.2851 · π

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_23A.svg)**c** 23A · 1.9735\
−0.3749 · π

(d, e)

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_28A.svg)**e** 28A · 0.0000\
−0.1433 · π

![cyclopentadienethione, BH\&HLYP (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_25A.svg)**d** 25A · 2.0000\
−0.3002 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_88_S2.py.txt)

(a, h)

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_28A.svg)**h** 28A · 0.0000\
−0.0894 · π

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_21A.svg)**a** 21A · 2.0000\
−0.4782 · π

(b, g)

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_29A.svg)**g** 29A · 0.0000\
−0.0622 · σ<sup>f</sup>

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_22A.svg)**b** 22A · 2.0000\
−0.4641 · σ

(c, f)

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_26A.svg)**f** 26A · 0.0057\
−0.2287 · π

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_23A.svg)**c** 23A · 1.9943\
−0.3591 · π

(d, e)

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_27A.svg)**e** 27A · 0.0000\
−0.1038 · π

![cyclopentadienethione, BH\&HLYP (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/bh_88_S2_24A.svg)**d** 24A · 2.0000\
−0.3158 · π

### M08-SO, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.390, each other 0.305. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22.py.txt)

(a, b)

![cyclopentadienethione, M08-SO (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_26A.svg)**b** 26A · 0.0000\
−0.2410 · π

![cyclopentadienethione, M08-SO (2,2), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_24A.svg)**a** 24A · 2.0000\
−0.3213 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22_S2.py.txt)

(a, b)

![cyclopentadienethione, M08-SO (2,2), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_S2_26A.svg)**b** 26A · 0.0000\
−0.2196 · π

![cyclopentadienethione, M08-SO (2,2), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_S2_24A.svg)**a** 24A · 2.0000\
−0.3165 · π

**T1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.450, each other 0.275. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22_T1.py.txt)

(a, b)

![cyclopentadienethione, M08-SO (2,2), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_T1_26A.svg)**b** 26A · 0.0000\
−0.2415 · π

![cyclopentadienethione, M08-SO (2,2), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_22_T1_24A.svg)**a** 24A · 2.0000\
−0.3184 · σ

### M08-SO, (4,4)

S1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_S1.py.txt)

(a, d)

![cyclopentadienethione, M08-SO (4,4), S1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_S1_27A.svg)**d** 27A · 0.0000\
−0.0698 · π

![cyclopentadienethione, M08-SO (4,4), S1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_S1_25A.svg)**a** 25A · 2.0000\
−0.3059 · π

(b, c)

![cyclopentadienethione, M08-SO (4,4), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_S1_26A.svg)**c** 26A · 0.0000\
−0.2529 · π

![cyclopentadienethione, M08-SO (4,4), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_S1_24A.svg)**b** 24A · 2.0000\
−0.3266 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44.py.txt)

(a, d)

![cyclopentadienethione, M08-SO (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_27A.svg)**d** 27A · 0.0000\
−0.0884 · σ<sup>f</sup>

![cyclopentadienethione, M08-SO (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_22A.svg)**a** 22A · 2.0000\
−0.4761 · σ

(b, c)

![cyclopentadienethione, M08-SO (4,4), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_26A.svg)**c** 26A · 0.0000\
−0.2468 · π

![cyclopentadienethione, M08-SO (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_24A.svg)**b** 24A · 2.0000\
−0.3392 · π

T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_T1.py.txt)

(a, d)

![cyclopentadienethione, M08-SO (4,4), T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T1_27A.svg)**d** 27A · 0.0000\
−0.0456 · π

![cyclopentadienethione, M08-SO (4,4), T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T1_25A.svg)**a** 25A · 2.0000\
−0.3044 · π

(b, c)

![cyclopentadienethione, M08-SO (4,4), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T1_26A.svg)**c** 26A · 0.0000\
−0.2363 · π

![cyclopentadienethione, M08-SO (4,4), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T1_24A.svg)**b** 24A · 2.0000\
−0.3111 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_T2.py.txt)

(a, d)

![cyclopentadienethione, M08-SO (4,4), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T2_27A.svg)**d** 27A · 0.0000\
−0.0887 · σ<sup>f</sup>

![cyclopentadienethione, M08-SO (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T2_22A.svg)**a** 22A · 2.0000\
−0.4698 · σ

(b, c)

![cyclopentadienethione, M08-SO (4,4), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T2_26A.svg)**c** 26A · 0.0000\
−0.2391 · π

![cyclopentadienethione, M08-SO (4,4), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_44_T2_24A.svg)**b** 24A · 2.0000\
−0.3411 · π

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_66.py.txt)

(a, f)

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_26A.svg)**f** 26A · 0.0000\
−0.2427 · π

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_24A.svg)**a** 24A · 2.0000\
−0.3127 · σ

(b, e)

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_27A.svg)**e** 27A · 0.0000\
−0.0834 · π

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_21A.svg)**b** 21A · 2.0000\
−0.4676 · π

(c, d)

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_28A.svg)**d** 28A · 0.0000\
−0.0624 · π

![cyclopentadienethione, M08-SO (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_25A.svg)**c** 25A · 2.0000\
−0.3125 · π

S2, T2

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_66_S2.py.txt)

(a, f)

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_27A.svg)**f** 27A · 0.0000\
−0.1451 · π

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_19A.svg)**a** 19A · 2.0000\
−0.4818 · π

(b, e)

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_26A.svg)**e** 26A · 0.0019\
−0.2583 · π

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_23A.svg)**b** 23A · 1.9981\
−0.3603 · π

(c, d)

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_28A.svg)**d** 28A · 0.0000\
−0.1313 · π

![cyclopentadienethione, M08-SO (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_66_S2_24A.svg)**c** 24A · 2.0000\
−0.3271 · π

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_88.py.txt)

(a, h)

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_27A.svg)**h** 27A · 0.0000\
−0.2146 · π

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_21A.svg)**a** 21A · 2.0000\
−0.4803 · π

(b, g)

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_29A.svg)**g** 29A · 0.0000\
−0.1001 · σ<sup>f</sup>

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_24A.svg)**b** 24A · 2.0000\
−0.3482 · σ

(c, f)

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_26A.svg)**f** 26A · 0.0000\
−0.3166 · π

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_23A.svg)**c** 23A · 2.0000\
−0.3861 · π

(d, e)

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_28A.svg)**e** 28A · 0.0000\
−0.1816 · π

![cyclopentadienethione, M08-SO (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_25A.svg)**d** 25A · 2.0000\
−0.3181 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_88_S2.py.txt)

(a, h)

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_28A.svg)**h** 28A · 0.0000\
−0.1069 · π

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_20A.svg)**a** 20A · 2.0000\
−0.4914 · π

(b, g)

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_29A.svg)**g** 29A · 0.0000\
−0.0701 · σ<sup>f</sup>

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_22A.svg)**b** 22A · 2.0000\
−0.4656 · σ

(c, f)

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_26A.svg)**f** 26A · 0.0018\
−0.2407 · π

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_23A.svg)**c** 23A · 1.9982\
−0.3695 · π

(d, e)

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_27A.svg)**e** 27A · 0.0000\
−0.1217 · π

![cyclopentadienethione, M08-SO (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/m08_88_S2_24A.svg)**d** 24A · 2.0000\
−0.3298 · π

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.450, each other 0.275. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22.py.txt)

(a, b)

![cyclopentadienethione, ωB97X (2,2), S1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_26A.svg)**b** 26A · 0.0000\
−0.2783 · π

![cyclopentadienethione, ωB97X (2,2), S1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_24A.svg)**a** 24A · 2.0000\
−0.3556 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22_S2.py.txt)

(a, b)

![cyclopentadienethione, ωB97X (2,2), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_S2_26A.svg)**b** 26A · 0.0000\
−0.2556 · π

![cyclopentadienethione, ωB97X (2,2), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_S2_24A.svg)**a** 24A · 2.0000\
−0.3572 · π

**T1**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.530, each other 0.235. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22_T1.py.txt)

(a, b)

![cyclopentadienethione, ωB97X (2,2), T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_T1_26A.svg)**b** 26A · 0.0000\
−0.2788 · π

![cyclopentadienethione, ωB97X (2,2), T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_22_T1_24A.svg)**a** 24A · 2.0000\
−0.3517 · σ

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44_S1.py.txt)

(a, d)

![cyclopentadienethione, ωB97X (4,4), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_S1_27A.svg)**d** 27A · 0.0000\
−0.0679 · π

![cyclopentadienethione, ωB97X (4,4), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_S1_25A.svg)**a** 25A · 2.0000\
−0.3405 · π

(b, c)

![cyclopentadienethione, ωB97X (4,4), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_S1_26A.svg)**c** 26A · 0.0000\
−0.2723 · π

![cyclopentadienethione, ωB97X (4,4), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_S1_24A.svg)**b** 24A · 2.0000\
−0.3441 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c); weights: PPS1 0.210, each other 0.132. [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44.py.txt)

(a, d)

![cyclopentadienethione, ωB97X (4,4), S2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_27A.svg)**d** 27A · 0.0000\
−0.0964 · σ<sup>f</sup>

![cyclopentadienethione, ωB97X (4,4), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_22A.svg)**a** 22A · 2.0000\
−0.5043 · σ

(b, c)

![cyclopentadienethione, ωB97X (4,4), S2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_26A.svg)**c** 26A · 0.0000\
−0.2785 · π

![cyclopentadienethione, ωB97X (4,4), S2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_24A.svg)**b** 24A · 2.0000\
−0.3767 · π

**T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44_T2.py.txt)

(a, d)

![cyclopentadienethione, ωB97X (4,4), T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_T2_27A.svg)**d** 27A · 0.0000\
−0.0962 · σ<sup>f</sup>

![cyclopentadienethione, ωB97X (4,4), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_T2_22A.svg)**a** 22A · 2.0000\
−0.5083 · σ

(b, c)

![cyclopentadienethione, ωB97X (4,4), T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_T2_26A.svg)**c** 26A · 0.0000\
−0.2768 · π

![cyclopentadienethione, ωB97X (4,4), T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_44_T2_24A.svg)**b** 24A · 2.0000\
−0.3823 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_66.py.txt)

(a, f)

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_26A.svg)**f** 26A · 0.0000\
−0.2781 · π

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_25A.svg)**a** 25A · 2.0000\
−0.3458 · σ

(b, e)

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_27A.svg)**e** 27A · 0.0000\
−0.1057 · π

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_20A.svg)**b** 20A · 2.0000\
−0.5063 · π

(c, d)

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_28A.svg)**d** 28A · 0.0000\
−0.0831 · π

![cyclopentadienethione, ωB97X (6,6), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_24A.svg)**c** 24A · 2.0000\
−0.3488 · π

S2, T2

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_66_S2.py.txt)

(a, f)

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_27A.svg)**f** 27A · 0.0000\
−0.1763 · π

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_19A.svg)**a** 19A · 2.0000\
−0.5224 · π

(b, e)

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_26A.svg)**e** 26A · 0.0074\
−0.2957 · π

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_23A.svg)**b** 23A · 1.9926\
−0.3985 · π

(c, d)

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_28A.svg)**d** 28A · 0.0000\
−0.1608 · π

![cyclopentadienethione, ωB97X (6,6), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_66_S2_24A.svg)**c** 24A · 2.0000\
−0.3659 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_88.py.txt)

(a, h)

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_27A.svg)**h** 27A · 0.0000\
−0.2536 · π

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_21A.svg)**a** 21A · 2.0000\
−0.5147 · π

(b, g)

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_29A.svg)**g** 29A · 0.0000\
−0.1084 · σ<sup>f</sup>

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_24A.svg)**b** 24A · 2.0000\
−0.3880 · σ

(c, f)

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 25A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_25A.svg)**f** 25A · 0.0000\
−0.3583 · π

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_23A.svg)**c** 23A · 2.0000\
−0.4329 · π

(d, e)

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_28A.svg)**e** 28A · 0.0000\
−0.2174 · π

![cyclopentadienethione, ωB97X (8,8), S1 T1, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_26A.svg)**d** 26A · 2.0000\
−0.3563 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_88_S2.py.txt)

(a, h)

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 28A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_28A.svg)**h** 28A · 0.0000\
−0.1347 · π

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_20A.svg)**a** 20A · 2.0000\
−0.5339 · π

(b, g)

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 29A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_29A.svg)**g** 29A · 0.0000\
−0.0769 · σ<sup>f</sup>

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_22A.svg)**b** 22A · 2.0000\
−0.5031 · σ

(c, f)

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 26A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_26A.svg)**f** 26A · 0.0069\
−0.2757 · π

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 23A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_23A.svg)**c** 23A · 1.9931\
−0.4055 · π

(d, e)

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 27A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_27A.svg)**e** 27A · 0.0000\
−0.1511 · π

![cyclopentadienethione, ωB97X (8,8), S2 T2, orbital 24A](https://reksstudio.github.io/figures/quest/orb/quest5_cyclopentadienethione/wb_88_S2_24A.svg)**d** 24A · 2.0000\
−0.3685 · π

[← benzoquinone](https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-cyclopentadienethione) · [cyclopentadienone →](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/index.md)

## Linked files

[inputs/quest/quest5_cyclopentadienethione_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_22_T1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_44_S1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_44.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_66.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_88.py.txt)

[inputs/quest/quest5_cyclopentadienethione_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_bh_88_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_22_T1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_S1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_T1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_44_T2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_66.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_88.py.txt)

[inputs/quest/quest5_cyclopentadienethione_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_m08_88_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_22_T1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44_S1.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_44_T2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_66.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_66_S2.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_88.py.txt)

[inputs/quest/quest5_cyclopentadienethione_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_cyclopentadienethione_wb_88_S2.py.txt)
