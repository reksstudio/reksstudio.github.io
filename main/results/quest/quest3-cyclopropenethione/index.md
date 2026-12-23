# cyclopropenethione — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyclopropenethione

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyclopropenethione: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopropenethione.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* S

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A<sub>2</sub> 3.41 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.255 | −0.155 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.451** | **+0.041** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.790 | +0.380 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.861 | +0.451 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **3.412** | **+0.002** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 3.424 | +0.014 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.878 | +0.468 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.813 | +0.403 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.312 | −0.098 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 3.510 | +0.100 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.821 | +0.411 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.505** | **+0.095** | A<sub>2</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>1</sub> 3.45 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 3.022 | −0.429 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **3.529** | **+0.079** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 3.157 | −0.293 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.543 | +0.093 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 3.155 | −0.295 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.431** | **−0.019** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.308 | −0.142 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.661 | +0.211 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 3.080 | −0.370 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.469** | **+0.019** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.272 | −0.178 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 3.515 | +0.065 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T1 {#t1}

TBE: A<sub>2</sub> 3.28 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.069 | −0.211 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.238** | **−0.042** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.555 | +0.275 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.648 | +0.368 | A<sub>2</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.182 | −0.098 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t1) | **3.341** | **+0.062** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.590 | +0.310 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.546 | +0.267 | A<sub>2</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.106 | −0.174 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t1) | **3.267** | **−0.013** | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.564 | +0.284 | A<sub>2</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.298 | +0.018 | A<sub>2</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>1</sub> 3.32 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 2.858 | −0.462 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-s2) | **3.376** | **+0.056** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 2.988 | −0.332 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.394 | +0.074 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 2.962 | −0.358 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **3.317** | **−0.003** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 3.114 | −0.206 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 3.470 | +0.150 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 2.904 | −0.416 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.318** | **−0.002** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 3.091 | −0.228 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 3.419 | +0.099 | B<sub>1</sub> | n→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; S coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_22.py.txt)

(a, b)

![cyclopropenethione, BH\&HLYP (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_22_19A.svg)**b** 19A · 0.0000\
−0.1285 · π

![cyclopropenethione, BH\&HLYP (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_22_18A.svg)**a** 18A · 2.0000\
−0.2864 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_22_S2.py.txt)

(a, b)

![cyclopropenethione, BH\&HLYP (2,2), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_22_S2_19A.svg)**b** 19A · 0.0000\
−0.1185 · π

![cyclopropenethione, BH\&HLYP (2,2), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_22_S2_18A.svg)**a** 18A · 2.0000\
−0.2934 · σ

### BH\&HLYP, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_44.py.txt)

(a, d)

![cyclopropenethione, BH\&HLYP (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_20A.svg)**d** 20A · 0.0000\
−0.1074 · π

![cyclopropenethione, BH\&HLYP (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_17A.svg)**a** 17A · 2.0000\
−0.3290 · π

(b, c)

![cyclopropenethione, BH\&HLYP (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_19A.svg)**c** 19A · 0.0000\
−0.1393 · π

![cyclopropenethione, BH\&HLYP (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_18A.svg)**b** 18A · 2.0000\
−0.3064 · σ

**S2**, **T2**

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_44_S2.py.txt)

(a, d)

![cyclopropenethione, BH\&HLYP (4,4), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_S2_20A.svg)**d** 20A · 0.0001\
−0.1362 · π

![cyclopropenethione, BH\&HLYP (4,4), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_S2_17A.svg)**a** 17A · 1.9999\
−0.3542 · π

(b, c)

![cyclopropenethione, BH\&HLYP (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_S2_19A.svg)**c** 19A · 0.0000\
−0.1620 · π

![cyclopropenethione, BH\&HLYP (4,4), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_44_S2_18A.svg)**b** 18A · 2.0000\
−0.2995 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_66.py.txt)

(a, f)

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_21A.svg)**f** 21A · 0.0000\
−0.0935 · σ<sup>f</sup>

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_14A.svg)**a** 14A · 2.0000\
−0.4809 · π

(b, e)

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_19A.svg)**e** 19A · 0.0000\
−0.2459 · π

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_17A.svg)**b** 17A · 2.0000\
−0.3435 · π

(c, d)

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_20A.svg)**d** 20A · 0.0000\
−0.2085 · π

![cyclopropenethione, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_18A.svg)**c** 18A · 2.0000\
−0.3122 · σ

S2, T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_66_S2.py.txt)

(a, f)

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_21A.svg)**f** 21A · 0.0000\
−0.0885 · σ<sup>f</sup>

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_14A.svg)**a** 14A · 2.0000\
−0.4896 · π

(b, e)

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_19A.svg)**e** 19A · 0.0000\
−0.3049 · π

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3492 · π

(c, d)

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_20A.svg)**d** 20A · 0.0000\
−0.1766 · π

![cyclopropenethione, BH\&HLYP (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3153 · σ

### BH\&HLYP, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_88.py.txt)

(a, h)

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_21A.svg)**h** 21A · 0.0000\
−0.2012 · σ

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_16A.svg)**a** 16A · 2.0000\
−0.4639 · σ

(b, g)

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_22A.svg)**g** 22A · 0.0000\
−0.0728 · σ<sup>f</sup>

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_19A.svg)**b** 19A · 2.0000\
−0.3159 · σ

(c, f)

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_18A.svg)**f** 18A · 0.0000\
−0.3411 · π

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_14A.svg)**c** 14A · 2.0000\
−0.4942 · π

(d, e)

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_20A.svg)**e** 20A · 0.0001\
−0.2186 · π

![cyclopropenethione, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/bh_88_17A.svg)**d** 17A · 1.9999\
−0.3423 · π

### M08-SO, (2,2)

**S1**, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_22.py.txt)

(a, b)

![cyclopropenethione, M08-SO (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_22_19A.svg)**b** 19A · 0.0000\
−0.1366 · π

![cyclopropenethione, M08-SO (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_22_18A.svg)**a** 18A · 2.0000\
−0.2930 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_22_S2.py.txt)

(a, b)

![cyclopropenethione, M08-SO (2,2), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_22_S2_19A.svg)**b** 19A · 0.0000\
−0.1287 · π

![cyclopropenethione, M08-SO (2,2), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3009 · σ

### M08-SO, (4,4)

S1

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_S1.py.txt)

(a, d)

![cyclopropenethione, M08-SO (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_S1_19A.svg)**d** 19A · 0.0001\
−0.1657 · π

![cyclopropenethione, M08-SO (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_S1_17A.svg)**a** 17A · 1.9999\
−0.3781 · π

(b, c)

![cyclopropenethione, M08-SO (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_S1_20A.svg)**c** 20A · 0.0000\
−0.1502 · π

![cyclopropenethione, M08-SO (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_S1_18A.svg)**b** 18A · 2.0000\
−0.3058 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44.py.txt)

(a, d)

![cyclopropenethione, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_20A.svg)**d** 20A · 0.0000\
−0.1229 · π

![cyclopropenethione, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_17A.svg)**a** 17A · 2.0000\
−0.3408 · π

(b, c)

![cyclopropenethione, M08-SO (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_19A.svg)**c** 19A · 0.0000\
−0.1531 · π

![cyclopropenethione, M08-SO (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3114 · σ

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_T1.py.txt)

(a, d)

![cyclopropenethione, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T1_20A.svg)**d** 20A · 0.0000\
−0.1220 · π

![cyclopropenethione, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T1_17A.svg)**a** 17A · 2.0000\
−0.3417 · π

(b, c)

![cyclopropenethione, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T1_19A.svg)**c** 19A · 0.0000\
−0.1477 · π

![cyclopropenethione, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3127 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); weights: PPS1 0.300, each other 0.233. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_T2.py.txt)

(a, d)

![cyclopropenethione, M08-SO (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T2_20A.svg)**d** 20A · 0.0000\
−0.1225 · π

![cyclopropenethione, M08-SO (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T2_17A.svg)**a** 17A · 2.0000\
−0.3394 · π

(b, c)

![cyclopropenethione, M08-SO (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T2_19A.svg)**c** 19A · 0.0000\
−0.1538 · π

![cyclopropenethione, M08-SO (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_44_T2_18A.svg)**b** 18A · 2.0000\
−0.3083 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_66.py.txt)

(a, f)

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_21A.svg)**f** 21A · 0.0000\
−0.1117 · σ<sup>f</sup>

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_14A.svg)**a** 14A · 2.0000\
−0.4893 · π

(b, e)

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_19A.svg)**e** 19A · 0.0000\
−0.2477 · π

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_17A.svg)**b** 17A · 2.0000\
−0.3541 · π

(c, d)

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_20A.svg)**d** 20A · 0.0000\
−0.2107 · π

![cyclopropenethione, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_18A.svg)**c** 18A · 2.0000\
−0.3188 · σ

S2, T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_66_S2.py.txt)

(a, f)

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_21A.svg)**f** 21A · 0.0000\
−0.1055 · σ<sup>f</sup>

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_14A.svg)**a** 14A · 2.0000\
−0.4989 · π

(b, e)

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_19A.svg)**e** 19A · 0.0000\
−0.3053 · π

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3592 · π

(c, d)

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_20A.svg)**d** 20A · 0.0000\
−0.1817 · π

![cyclopropenethione, M08-SO (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3221 · σ

### M08-SO, (8,8)

S1, S2, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_88.py.txt)

(a, h)

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_19A.svg)**h** 19A · 0.0000\
−0.2900 · π

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_17A.svg)**a** 17A · 2.0000\
−0.3449 · π

(b, g)

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_22A.svg)**g** 22A · 0.0000\
−0.0824 · σ<sup>f</sup>

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_15A.svg)**b** 15A · 2.0000\
−0.4739 · σ

(c, f)

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_21A.svg)**f** 21A · 0.0000\
−0.1835 · σ

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_16A.svg)**c** 16A · 2.0000\
−0.4617 · σ

(d, e)

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_20A.svg)**e** 20A · 0.0000\
−0.2055 · π

![cyclopropenethione, M08-SO (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/m08_88_18A.svg)**d** 18A · 2.0000\
−0.3217 · σ

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_22.py.txt)

(a, b)

![cyclopropenethione, ωB97X (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_22_19A.svg)**b** 19A · 0.0000\
−0.1726 · π

![cyclopropenethione, ωB97X (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_22_18A.svg)**a** 18A · 2.0000\
−0.3309 · σ

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_22_S2.py.txt)

(a, b)

![cyclopropenethione, ωB97X (2,2), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_22_S2_19A.svg)**b** 19A · 0.0000\
−0.1651 · π

![cyclopropenethione, ωB97X (2,2), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3380 · σ

### ωB97X, (4,4)

S1, **T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_44_T1.py.txt)

(a, d)

![cyclopropenethione, ωB97X (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_T1_19A.svg)**d** 19A · 0.0002\
−0.2052 · π

![cyclopropenethione, ωB97X (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_T1_17A.svg)**a** 17A · 1.9998\
−0.4209 · π

(b, c)

![cyclopropenethione, ωB97X (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_T1_20A.svg)**c** 20A · 0.0000\
−0.1902 · π

![cyclopropenethione, ωB97X (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_T1_18A.svg)**b** 18A · 2.0000\
−0.3386 · σ

**S2**, **T2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); weights: PPS1 0.340, each other 0.220. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_44.py.txt)

(a, d)

![cyclopropenethione, ωB97X (4,4), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_20A.svg)**d** 20A · 0.0000\
−0.1561 · π

![cyclopropenethione, ωB97X (4,4), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_17A.svg)**a** 17A · 2.0000\
−0.3761 · π

(b, c)

![cyclopropenethione, ωB97X (4,4), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_19A.svg)**c** 19A · 0.0000\
−0.1904 · π

![cyclopropenethione, ωB97X (4,4), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_44_18A.svg)**b** 18A · 2.0000\
−0.3417 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_66.py.txt)

(a, f)

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_21A.svg)**f** 21A · 0.0000\
−0.1178 · σ<sup>f</sup>

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_14A.svg)**a** 14A · 2.0000\
−0.5302 · π

(b, e)

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_19A.svg)**e** 19A · 0.0000\
−0.2915 · π

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_17A.svg)**b** 17A · 2.0000\
−0.3937 · π

(c, d)

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_20A.svg)**d** 20A · 0.0000\
−0.2534 · π

![cyclopropenethione, ωB97X (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_18A.svg)**c** 18A · 2.0000\
−0.3573 · σ

S2, T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_66_S2.py.txt)

(a, f)

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_21A.svg)**f** 21A · 0.0000\
−0.1118 · σ<sup>f</sup>

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_14A.svg)**a** 14A · 2.0000\
−0.5407 · π

(b, e)

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_19A.svg)**e** 19A · 0.0000\
−0.3501 · π

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3972 · π

(c, d)

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_20A.svg)**d** 20A · 0.0000\
−0.2232 · π

![cyclopropenethione, ωB97X (6,6), S2 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_66_S2_18A.svg)**c** 18A · 2.0000\
−0.3606 · σ

### ωB97X, (8,8)

**S1**, T1

SA: PPS1, OSS4 (d→e); triplet configuration T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88.py.txt)

(a, h)

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_19A.svg)**h** 19A · 0.0000\
−0.3020 · π

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_17A.svg)**a** 17A · 2.0000\
−0.3758 · π

(b, g)

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_22A.svg)**g** 22A · 0.0000\
−0.0934 · σ<sup>f</sup>

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_15A.svg)**b** 15A · 2.0000\
−0.5033 · σ

(c, f)

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_21A.svg)**f** 21A · 0.0000\
−0.1872 · σ

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_16A.svg)**c** 16A · 2.0000\
−0.4951 · σ

(d, e)

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_20A.svg)**e** 20A · 0.0000\
−0.2103 · π

![cyclopropenethione, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_18A.svg)**d** 18A · 2.0000\
−0.3575 · σ

S2

SA: PPS1, OSS22 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88_S2.py.txt)

(a, h)

![cyclopropenethione, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_22A.svg)**h** 22A · 0.0000\
−0.1116 · σ<sup>f</sup>

![cyclopropenethione, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_16A.svg)**a** 16A · 2.0000\
−0.5136 · σ

(b, g)

![cyclopropenethione, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_21A.svg)**g** 21A · 0.0000\
−0.1374 · σ

![cyclopropenethione, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_19A.svg)**b** 19A · 2.0000\
−0.3605 · σ

(c, f)

![cyclopropenethione, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_18A.svg)**f** 18A · 0.0000\
−0.3663 · π

![cyclopropenethione, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_14A.svg)**c** 14A · 2.0000\
−0.5437 · π

(d, e)

![cyclopropenethione, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_20A.svg)**e** 20A · 0.0001\
−0.2527 · π

![cyclopropenethione, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_S2_17A.svg)**d** 17A · 1.9999\
−0.3868 · π

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88_T2.py.txt)

(a, h)

![cyclopropenethione, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_19A.svg)**h** 19A · 0.0000\
−0.3142 · π

![cyclopropenethione, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_17A.svg)**a** 17A · 2.0000\
−0.3809 · π

(b, g)

![cyclopropenethione, ωB97X (8,8), T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_22A.svg)**g** 22A · 0.0000\
−0.0933 · σ<sup>f</sup>

![cyclopropenethione, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_15A.svg)**b** 15A · 2.0000\
−0.5137 · σ

(c, f)

![cyclopropenethione, ωB97X (8,8), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_21A.svg)**f** 21A · 0.0000\
−0.2001 · σ

![cyclopropenethione, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_16A.svg)**c** 16A · 2.0000\
−0.5052 · σ

(d, e)

![cyclopropenethione, ωB97X (8,8), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_20A.svg)**e** 20A · 0.0000\
−0.2344 · π

![cyclopropenethione, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopropenethione/wb_88_T2_18A.svg)**d** 18A · 2.0000\
−0.3571 · σ

[← cyclopentadiene](https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyclopropenethione) · [cyclopropenone →](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/index.md)

## Linked files

[inputs/quest/quest3_cyclopropenethione_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_22.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_22_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_44.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_44_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_66.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_66_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_bh_88.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_22.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_22_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_S1.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_T1.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_44_T2.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_66.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_66_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_m08_88.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_22.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_22_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_44_T1.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_44.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_66.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_66_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88_S2.py.txt)

[inputs/quest/quest3_cyclopropenethione_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopropenethione_wb_88_T2.py.txt)
