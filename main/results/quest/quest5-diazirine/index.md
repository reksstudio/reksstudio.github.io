# diazirine — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest5-diazirine/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# diazirine

QUEST5: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST5.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![diazirine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_diazirine.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 25° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: B<sub>1</sub> 4.09 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.643 | −0.447 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **4.121** | **+0.031** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.293 | +0.203 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 4.261 | +0.171 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.855 | −0.235 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **4.112** | **+0.022** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 4.457 | +0.367 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 4.337 | +0.247 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.786 | −0.304 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.102** | **+0.012** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.399 | +0.309 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.245 | +0.155 | B<sub>1</sub> | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 7.27 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 7.023 | −0.247 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s2) | 7.234 | −0.036 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 7.235 | −0.035 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **7.292** | **+0.022** | A<sub>2</sub> | σ→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 7.145 | −0.125 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-s2) | **7.257** | **−0.013** | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 7.297 | +0.027 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 7.350 | +0.080 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 7.043 | −0.227 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-s2) | **7.262** | **−0.008** | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s2) | 7.189 | −0.080 | A<sub>2</sub> | σ→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 7.301 | +0.031 | A<sub>2</sub> | σ→π<sup>\*</sup> |

### T1 {#t1}

TBE: B<sub>1</sub> 3.49 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.007 | −0.483 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.426** | **−0.064** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.645 | +0.155 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 3.573 | +0.083 | B<sub>1</sub> | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.234 | −0.256 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.473** | **−0.017** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.827 | +0.337 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 3.680 | +0.190 | B<sub>1</sub> | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.191 | −0.299 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.502** | **+0.012** | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.801 | +0.311 | B<sub>1</sub> | n→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.611 | +0.121 | B<sub>1</sub> | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: B<sub>2</sub> 5.06 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 4.743 | −0.317 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44-t2) | **5.077** | **+0.017** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 5.801 | +0.741 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t2) | 4.574 | −0.486 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.161 | +0.101 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 5.181 | +0.121 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 5.996 | +0.936 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.971** | **−0.089** | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 4.979 | −0.081 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **5.022** | **−0.038** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 5.847 | +0.787 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 4.806 | −0.254 | B<sub>2</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22.py.txt)

(a, b)

![diazirine, BH\&HLYP (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_12A.svg)**b** 12A · 0.0000\
−0.2061 · π

![diazirine, BH\&HLYP (2,2), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_11A.svg)**a** 11A · 2.0000\
−0.3561 · σ

S2

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22_S2.py.txt)

(a, b)

![diazirine, BH\&HLYP (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_S2_12A.svg)**b** 12A · 0.0000\
−0.2499 · π

![diazirine, BH\&HLYP (2,2), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_S2_9A.svg)**a** 9A · 2.0000\
−0.5090 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22_T2.py.txt)

(a, b)

![diazirine, BH\&HLYP (2,2), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_T2_12A.svg)**b** 12A · 0.0014\
−0.1818 · π

![diazirine, BH\&HLYP (2,2), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_22_T2_10A.svg)**a** 10A · 1.9986\
−0.4304 · π

### BH\&HLYP, (4,4)

**S1**, **T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44.py.txt)

(a, d)

![diazirine, BH\&HLYP (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_13A.svg)**d** 13A · 0.0000\
−0.1005 · σ<sup>f</sup>

![diazirine, BH\&HLYP (4,4), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_10A.svg)**a** 10A · 2.0000\
−0.4696 · π

(b, c)

![diazirine, BH\&HLYP (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_12A.svg)**c** 12A · 0.0000\
−0.2818 · π

![diazirine, BH\&HLYP (4,4), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_11A.svg)**b** 11A · 2.0000\
−0.4172 · σ

S2

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44_S2.py.txt)

(a, d)

![diazirine, BH\&HLYP (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_S2_12A.svg)**d** 12A · 0.0000\
−0.3422 · π

![diazirine, BH\&HLYP (4,4), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_S2_9A.svg)**a** 9A · 2.0000\
−0.5691 · σ

(b, c)

![diazirine, BH\&HLYP (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_S2_13A.svg)**c** 13A · 0.0000\
−0.0986 · σ<sup>f</sup>

![diazirine, BH\&HLYP (4,4), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_S2_10A.svg)**b** 10A · 2.0000\
−0.4703 · π

**T2**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44_T2.py.txt)

(a, d)

![diazirine, BH\&HLYP (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_T2_13A.svg)**d** 13A · 0.0000\
−0.1079 · σ<sup>f</sup>

![diazirine, BH\&HLYP (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_T2_10A.svg)**a** 10A · 2.0000\
−0.4519 · π

(b, c)

![diazirine, BH\&HLYP (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_T2_12A.svg)**c** 12A · 0.0000\
−0.2557 · π

![diazirine, BH\&HLYP (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_44_T2_11A.svg)**b** 11A · 2.0000\
−0.3655 · σ

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66.py.txt)

(a, f)

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_14A.svg)**f** 14A · 0.0000\
−0.0899 · σ<sup>f</sup>

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_9A.svg)**a** 9A · 2.0000\
−0.5515 · σ

(b, e)

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_13A.svg)**e** 13A · 0.0000\
−0.1060 · σ<sup>f</sup>

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_10A.svg)**b** 10A · 2.0000\
−0.4877 · π

(c, d)

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_12A.svg)**d** 12A · 0.0000\
−0.2439 · π

![diazirine, BH\&HLYP (6,6), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_11A.svg)**c** 11A · 2.0000\
−0.4110 · σ

S2

SA: PPS1, OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66_S2.py.txt)

(a, f)

![diazirine, BH\&HLYP (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_13A.svg)**f** 13A · 0.0000\
−0.1482 · σ

![diazirine, BH\&HLYP (6,6), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_9A.svg)**a** 9A · 2.0000\
−0.5428 · σ

(b, e)

![diazirine, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_14A.svg)**e** 14A · 0.0000\
−0.1220 · σ<sup>f</sup>

![diazirine, BH\&HLYP (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_10A.svg)**b** 10A · 2.0000\
−0.4604 · π

(c, d)

![diazirine, BH\&HLYP (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_12A.svg)**d** 12A · 0.0000\
−0.3545 · π

![diazirine, BH\&HLYP (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_S2_11A.svg)**c** 11A · 2.0000\
−0.3764 · σ

T2

SA: PPS1, OSS11 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66_T2.py.txt)

(a, f)

![diazirine, BH\&HLYP (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_13A.svg)**f** 13A · 0.0000\
−0.1519 · σ

![diazirine, BH\&HLYP (6,6), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_9A.svg)**a** 9A · 2.0000\
−0.5109 · σ

(b, e)

![diazirine, BH\&HLYP (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_14A.svg)**e** 14A · 0.0000\
−0.1228 · σ<sup>f</sup>

![diazirine, BH\&HLYP (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_10A.svg)**b** 10A · 2.0000\
−0.4657 · π

(c, d)

![diazirine, BH\&HLYP (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_12A.svg)**d** 12A · 0.0000\
−0.3005 · π

![diazirine, BH\&HLYP (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_66_T2_11A.svg)**c** 11A · 2.0000\
−0.3745 · σ

### BH\&HLYP, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88_S1.py.txt)

(a, h)

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_14A.svg)**h** 14A · 0.0000\
−0.1185 · π

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_7A.svg)**a** 7A · 2.0000\
−0.6372 · π

(b, g)

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_15A.svg)**g** 15A · 0.0000\
−0.1003 · σ<sup>f</sup>

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_9A.svg)**b** 9A · 2.0000\
−0.5013 · σ

(c, f)

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_13A.svg)**f** 13A · 0.0004\
−0.3165 · π

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_10A.svg)**c** 10A · 1.9996\
−0.4586 · π

(d, e)

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_12A.svg)**e** 12A · 0.0002\
−0.3556 · σ

![diazirine, BH\&HLYP (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_S1_11A.svg)**d** 11A · 1.9998\
−0.4109 · σ

**S2**

SA: PPS1, OSS10 (b→f); triplet configuration T_PPS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88.py.txt)

(a, h)

![diazirine, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_14A.svg)**h** 14A · 0.0000\
−0.1237 · π

![diazirine, BH\&HLYP (8,8), S2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_7A.svg)**a** 7A · 2.0000\
−0.6290 · π

(b, g)

![diazirine, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_15A.svg)**g** 15A · 0.0000\
−0.0973 · σ<sup>f</sup>

![diazirine, BH\&HLYP (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_9A.svg)**b** 9A · 2.0000\
−0.5524 · σ

(c, f)

![diazirine, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_13A.svg)**f** 13A · 0.0003\
−0.3428 · π

![diazirine, BH\&HLYP (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_10A.svg)**c** 10A · 1.9997\
−0.4595 · π

(d, e)

![diazirine, BH\&HLYP (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_12A.svg)**e** 12A · 0.0001\
−0.3514 · σ

![diazirine, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_11A.svg)**d** 11A · 1.9999\
−0.3789 · σ

T2

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88_T2.py.txt)

(a, h)

![diazirine, BH\&HLYP (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_14A.svg)**h** 14A · 0.0000\
−0.1210 · π

![diazirine, BH\&HLYP (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_7A.svg)**a** 7A · 2.0000\
−0.6290 · π

(b, g)

![diazirine, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_15A.svg)**g** 15A · 0.0000\
−0.0990 · σ<sup>f</sup>

![diazirine, BH\&HLYP (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_9A.svg)**b** 9A · 2.0000\
−0.5083 · σ

(c, f)

![diazirine, BH\&HLYP (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_13A.svg)**f** 13A · 0.0035\
−0.3006 · π

![diazirine, BH\&HLYP (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_10A.svg)**c** 10A · 1.9965\
−0.4894 · π

(d, e)

![diazirine, BH\&HLYP (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_12A.svg)**e** 12A · 0.0002\
−0.3579 · σ

![diazirine, BH\&HLYP (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/bh_88_T2_11A.svg)**d** 11A · 1.9998\
−0.3773 · σ

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22.py.txt)

(a, b)

![diazirine, M08-SO (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_12A.svg)**b** 12A · 0.0000\
−0.2082 · π

![diazirine, M08-SO (2,2), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_11A.svg)**a** 11A · 2.0000\
−0.3602 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22_S2.py.txt)

(a, b)

![diazirine, M08-SO (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_S2_12A.svg)**b** 12A · 0.0000\
−0.2434 · π

![diazirine, M08-SO (2,2), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_S2_9A.svg)**a** 9A · 2.0000\
−0.4979 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22_T2.py.txt)

(a, b)

![diazirine, M08-SO (2,2), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_T2_12A.svg)**b** 12A · 0.0001\
−0.1940 · π

![diazirine, M08-SO (2,2), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_22_T2_10A.svg)**a** 10A · 1.9999\
−0.4400 · π

### M08-SO, (4,4)

**S1**, **T1**

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44.py.txt)

(a, d)

![diazirine, M08-SO (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_13A.svg)**d** 13A · 0.0000\
−0.1184 · σ<sup>f</sup>

![diazirine, M08-SO (4,4), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_10A.svg)**a** 10A · 2.0000\
−0.4578 · π

(b, c)

![diazirine, M08-SO (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_12A.svg)**c** 12A · 0.0000\
−0.2965 · π

![diazirine, M08-SO (4,4), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_11A.svg)**b** 11A · 2.0000\
−0.3852 · σ

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44_S2.py.txt)

(a, d)

![diazirine, M08-SO (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_S2_12A.svg)**d** 12A · 0.0000\
−0.3070 · π

![diazirine, M08-SO (4,4), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_S2_9A.svg)**a** 9A · 2.0000\
−0.5716 · σ

(b, c)

![diazirine, M08-SO (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_S2_13A.svg)**c** 13A · 0.0000\
−0.1103 · σ<sup>f</sup>

![diazirine, M08-SO (4,4), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_S2_10A.svg)**b** 10A · 2.0000\
−0.4885 · π

T2

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44_T2.py.txt)

(a, d)

![diazirine, M08-SO (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_T2_13A.svg)**d** 13A · 0.0000\
−0.1169 · σ<sup>f</sup>

![diazirine, M08-SO (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_T2_10A.svg)**a** 10A · 2.0000\
−0.4696 · π

(b, c)

![diazirine, M08-SO (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_T2_12A.svg)**c** 12A · 0.0000\
−0.2627 · π

![diazirine, M08-SO (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_44_T2_11A.svg)**b** 11A · 2.0000\
−0.3624 · σ

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66.py.txt)

(a, f)

![diazirine, M08-SO (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_14A.svg)**f** 14A · 0.0000\
−0.1028 · σ<sup>f</sup>

![diazirine, M08-SO (6,6), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_9A.svg)**a** 9A · 2.0000\
−0.5477 · σ

(b, e)

![diazirine, M08-SO (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_13A.svg)**e** 13A · 0.0000\
−0.1145 · σ<sup>f</sup>

![diazirine, M08-SO (6,6), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_10A.svg)**b** 10A · 2.0000\
−0.4925 · π

(c, d)

![diazirine, M08-SO (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_12A.svg)**d** 12A · 0.0000\
−0.2454 · π

![diazirine, M08-SO (6,6), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_11A.svg)**c** 11A · 2.0000\
−0.4130 · σ

S2

SA: PPS1, OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66_S2.py.txt)

(a, f)

![diazirine, M08-SO (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_13A.svg)**f** 13A · 0.0000\
−0.1582 · σ

![diazirine, M08-SO (6,6), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_9A.svg)**a** 9A · 2.0000\
−0.5375 · σ

(b, e)

![diazirine, M08-SO (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_14A.svg)**e** 14A · 0.0000\
−0.1343 · σ<sup>f</sup>

![diazirine, M08-SO (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_10A.svg)**b** 10A · 2.0000\
−0.4653 · π

(c, d)

![diazirine, M08-SO (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_12A.svg)**d** 12A · 0.0000\
−0.3477 · π

![diazirine, M08-SO (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_S2_11A.svg)**c** 11A · 2.0000\
−0.3828 · σ

T2

SA: PPS1, OSS11 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66_T2.py.txt)

(a, f)

![diazirine, M08-SO (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_13A.svg)**f** 13A · 0.0000\
−0.1640 · σ

![diazirine, M08-SO (6,6), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_9A.svg)**a** 9A · 2.0000\
−0.5091 · σ

(b, e)

![diazirine, M08-SO (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_14A.svg)**e** 14A · 0.0000\
−0.1315 · σ<sup>f</sup>

![diazirine, M08-SO (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_10A.svg)**b** 10A · 2.0000\
−0.4719 · π

(c, d)

![diazirine, M08-SO (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_12A.svg)**d** 12A · 0.0000\
−0.3086 · π

![diazirine, M08-SO (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_66_T2_11A.svg)**c** 11A · 2.0000\
−0.3806 · σ

### M08-SO, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88_S1.py.txt)

(a, h)

![diazirine, M08-SO (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_14A.svg)**h** 14A · 0.0000\
−0.1357 · π

![diazirine, M08-SO (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_7A.svg)**a** 7A · 2.0000\
−0.6423 · π

(b, g)

![diazirine, M08-SO (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_15A.svg)**g** 15A · 0.0000\
−0.1138 · σ<sup>f</sup>

![diazirine, M08-SO (8,8), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_9A.svg)**b** 9A · 2.0000\
−0.5038 · σ

(c, f)

![diazirine, M08-SO (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_13A.svg)**f** 13A · 0.0000\
−0.3174 · π

![diazirine, M08-SO (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_10A.svg)**c** 10A · 2.0000\
−0.4641 · π

(d, e)

![diazirine, M08-SO (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_12A.svg)**e** 12A · 0.0001\
−0.3654 · σ

![diazirine, M08-SO (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S1_11A.svg)**d** 11A · 1.9999\
−0.4140 · σ

S2

SA: PPS1, OSS10 (b→f); triplet configuration T_PPS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88_S2.py.txt)

(a, h)

![diazirine, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_14A.svg)**h** 14A · 0.0000\
−0.1414 · π

![diazirine, M08-SO (8,8), S2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_7A.svg)**a** 7A · 2.0000\
−0.6338 · π

(b, g)

![diazirine, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_15A.svg)**g** 15A · 0.0000\
−0.1104 · σ<sup>f</sup>

![diazirine, M08-SO (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_9A.svg)**b** 9A · 2.0000\
−0.5492 · σ

(c, f)

![diazirine, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_13A.svg)**f** 13A · 0.0000\
−0.3417 · π

![diazirine, M08-SO (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_10A.svg)**c** 10A · 2.0000\
−0.4646 · π

(d, e)

![diazirine, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_12A.svg)**e** 12A · 0.0001\
−0.3611 · σ

![diazirine, M08-SO (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_S2_11A.svg)**d** 11A · 1.9999\
−0.3852 · σ

**T2**

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88.py.txt)

(a, h)

![diazirine, M08-SO (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_14A.svg)**h** 14A · 0.0000\
−0.1392 · π

![diazirine, M08-SO (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_7A.svg)**a** 7A · 2.0000\
−0.6337 · π

(b, g)

![diazirine, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_15A.svg)**g** 15A · 0.0000\
−0.1122 · σ<sup>f</sup>

![diazirine, M08-SO (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_9A.svg)**b** 9A · 2.0000\
−0.5090 · σ

(c, f)

![diazirine, M08-SO (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_13A.svg)**f** 13A · 0.0003\
−0.3092 · π

![diazirine, M08-SO (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_10A.svg)**c** 10A · 1.9997\
−0.4956 · π

(d, e)

![diazirine, M08-SO (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_12A.svg)**e** 12A · 0.0001\
−0.3684 · σ

![diazirine, M08-SO (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/m08_88_11A.svg)**d** 11A · 1.9999\
−0.3825 · σ

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22.py.txt)

(a, b)

![diazirine, ωB97X (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_12A.svg)**b** 12A · 0.0000\
−0.2400 · π

![diazirine, ωB97X (2,2), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_11A.svg)**a** 11A · 2.0000\
−0.3992 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22_S2.py.txt)

(a, b)

![diazirine, ωB97X (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_S2_12A.svg)**b** 12A · 0.0000\
−0.2757 · π

![diazirine, ωB97X (2,2), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_S2_9A.svg)**a** 9A · 2.0000\
−0.5317 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22_T2.py.txt)

(a, b)

![diazirine, ωB97X (2,2), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_T2_12A.svg)**b** 12A · 0.0002\
−0.2317 · π

![diazirine, ωB97X (2,2), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_22_T2_10A.svg)**a** 10A · 1.9998\
−0.4760 · π

### ωB97X, (4,4)

**S1**, **T1**

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44.py.txt)

(a, d)

![diazirine, ωB97X (4,4), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_13A.svg)**d** 13A · 0.0000\
−0.1377 · σ<sup>f</sup>

![diazirine, ωB97X (4,4), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_10A.svg)**a** 10A · 2.0000\
−0.4963 · π

(b, c)

![diazirine, ωB97X (4,4), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_12A.svg)**c** 12A · 0.0000\
−0.3034 · π

![diazirine, ωB97X (4,4), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_11A.svg)**b** 11A · 2.0000\
−0.4068 · σ

**S2**

SA: PPS1, OSS2 (b→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44_S2.py.txt)

(a, d)

![diazirine, ωB97X (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_S2_12A.svg)**d** 12A · 0.0000\
−0.3077 · π

![diazirine, ωB97X (4,4), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_S2_9A.svg)**a** 9A · 2.0000\
−0.5634 · σ

(b, c)

![diazirine, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_S2_13A.svg)**c** 13A · 0.0000\
−0.1231 · σ<sup>f</sup>

![diazirine, ωB97X (4,4), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_S2_10A.svg)**b** 10A · 2.0000\
−0.5227 · π

**T2**

SA: PPS1, OSS3 (a→c); triplet configuration T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44_T2.py.txt)

(a, d)

![diazirine, ωB97X (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_T2_13A.svg)**d** 13A · 0.0000\
−0.1346 · σ<sup>f</sup>

![diazirine, ωB97X (4,4), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_T2_10A.svg)**a** 10A · 2.0000\
−0.5045 · π

(b, c)

![diazirine, ωB97X (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_T2_12A.svg)**c** 12A · 0.0000\
−0.2979 · π

![diazirine, ωB97X (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_44_T2_11A.svg)**b** 11A · 2.0000\
−0.3982 · σ

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66.py.txt)

(a, f)

![diazirine, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_14A.svg)**f** 14A · 0.0000\
−0.1232 · σ<sup>f</sup>

![diazirine, ωB97X (6,6), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_9A.svg)**a** 9A · 2.0000\
−0.5794 · σ

(b, e)

![diazirine, ωB97X (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_13A.svg)**e** 13A · 0.0000\
−0.1331 · σ<sup>f</sup>

![diazirine, ωB97X (6,6), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_10A.svg)**b** 10A · 2.0000\
−0.5285 · π

(c, d)

![diazirine, ωB97X (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_12A.svg)**d** 12A · 0.0000\
−0.2821 · π

![diazirine, ωB97X (6,6), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_11A.svg)**c** 11A · 2.0000\
−0.4510 · σ

S2

SA: PPS1, OSS13 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66_S2.py.txt)

(a, f)

![diazirine, ωB97X (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_13A.svg)**f** 13A · 0.0000\
−0.1822 · σ

![diazirine, ωB97X (6,6), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_9A.svg)**a** 9A · 2.0000\
−0.5710 · σ

(b, e)

![diazirine, ωB97X (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_14A.svg)**e** 14A · 0.0000\
−0.1537 · σ<sup>f</sup>

![diazirine, ωB97X (6,6), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_10A.svg)**b** 10A · 2.0000\
−0.4988 · π

(c, d)

![diazirine, ωB97X (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_12A.svg)**d** 12A · 0.0000\
−0.3804 · π

![diazirine, ωB97X (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_S2_11A.svg)**c** 11A · 2.0000\
−0.4187 · σ

T2

SA: PPS1, OSS11 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66_T2.py.txt)

(a, f)

![diazirine, ωB97X (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_13A.svg)**f** 13A · 0.0000\
−0.1861 · σ

![diazirine, ωB97X (6,6), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_9A.svg)**a** 9A · 2.0000\
−0.5393 · σ

(b, e)

![diazirine, ωB97X (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_14A.svg)**e** 14A · 0.0000\
−0.1545 · σ<sup>f</sup>

![diazirine, ωB97X (6,6), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_10A.svg)**b** 10A · 2.0000\
−0.5076 · π

(c, d)

![diazirine, ωB97X (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_12A.svg)**d** 12A · 0.0000\
−0.3458 · π

![diazirine, ωB97X (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_66_T2_11A.svg)**c** 11A · 2.0000\
−0.4166 · σ

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS8 (d→f); triplet configuration T_PPS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88.py.txt)

(a, h)

![diazirine, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_14A.svg)**h** 14A · 0.0000\
−0.1475 · π

![diazirine, ωB97X (8,8), S1 T1, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_7A.svg)**a** 7A · 2.0000\
−0.6725 · π

(b, g)

![diazirine, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_15A.svg)**g** 15A · 0.0000\
−0.1288 · σ<sup>f</sup>

![diazirine, ωB97X (8,8), S1 T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_9A.svg)**b** 9A · 2.0000\
−0.5327 · σ

(c, f)

![diazirine, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_13A.svg)**f** 13A · 0.0001\
−0.3445 · π

![diazirine, ωB97X (8,8), S1 T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_10A.svg)**c** 10A · 1.9999\
−0.4966 · π

(d, e)

![diazirine, ωB97X (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_12A.svg)**e** 12A · 0.0001\
−0.3853 · σ

![diazirine, ωB97X (8,8), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_11A.svg)**d** 11A · 1.9999\
−0.4499 · σ

S2

SA: PPS1, OSS10 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88_S2.py.txt)

(a, h)

![diazirine, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_14A.svg)**h** 14A · 0.0000\
−0.1542 · π

![diazirine, ωB97X (8,8), S2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_7A.svg)**a** 7A · 2.0000\
−0.6793 · π

(b, g)

![diazirine, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_15A.svg)**g** 15A · 0.0000\
−0.1235 · σ<sup>f</sup>

![diazirine, ωB97X (8,8), S2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_9A.svg)**b** 9A · 2.0000\
−0.5839 · σ

(c, f)

![diazirine, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_12A.svg)**f** 12A · 0.0000\
−0.4139 · π

![diazirine, ωB97X (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_10A.svg)**c** 10A · 2.0000\
−0.5129 · π

(d, e)

![diazirine, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_13A.svg)**e** 13A · 0.0000\
−0.3810 · σ

![diazirine, ωB97X (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_S2_11A.svg)**d** 11A · 2.0000\
−0.4350 · σ

T2

SA: PPS1, OSS3 (c→f); triplet configuration T_PPS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88_T2.py.txt)

(a, h)

![diazirine, ωB97X (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_14A.svg)**h** 14A · 0.0000\
−0.1509 · π

![diazirine, ωB97X (8,8), T2, orbital 7A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_7A.svg)**a** 7A · 2.0000\
−0.6669 · π

(b, g)

![diazirine, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_15A.svg)**g** 15A · 0.0000\
−0.1267 · σ<sup>f</sup>

![diazirine, ωB97X (8,8), T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_9A.svg)**b** 9A · 2.0000\
−0.5363 · σ

(c, f)

![diazirine, ωB97X (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_13A.svg)**f** 13A · 0.0005\
−0.3410 · π

![diazirine, ωB97X (8,8), T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_10A.svg)**c** 10A · 1.9995\
−0.5298 · π

(d, e)

![diazirine, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_12A.svg)**e** 12A · 0.0000\
−0.3881 · σ

![diazirine, ωB97X (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest5_diazirine/wb_88_T2_11A.svg)**d** 11A · 2.0000\
−0.4165 · σ

[← cyclopentadienone](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest5-diazirine) · [hexatriene →](https://reksstudio.github.io/main/results/quest/quest5-hexatriene/index.md)

## Linked files

[inputs/quest/quest5_diazirine_bh_22.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22.py.txt)

[inputs/quest/quest5_diazirine_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22_S2.py.txt)

[inputs/quest/quest5_diazirine_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_22_T2.py.txt)

[inputs/quest/quest5_diazirine_bh_44.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44.py.txt)

[inputs/quest/quest5_diazirine_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44_S2.py.txt)

[inputs/quest/quest5_diazirine_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_44_T2.py.txt)

[inputs/quest/quest5_diazirine_bh_66.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66.py.txt)

[inputs/quest/quest5_diazirine_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66_S2.py.txt)

[inputs/quest/quest5_diazirine_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_66_T2.py.txt)

[inputs/quest/quest5_diazirine_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88_S1.py.txt)

[inputs/quest/quest5_diazirine_bh_88.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88.py.txt)

[inputs/quest/quest5_diazirine_bh_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_bh_88_T2.py.txt)

[inputs/quest/quest5_diazirine_m08_22.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22.py.txt)

[inputs/quest/quest5_diazirine_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22_S2.py.txt)

[inputs/quest/quest5_diazirine_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_22_T2.py.txt)

[inputs/quest/quest5_diazirine_m08_44.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44.py.txt)

[inputs/quest/quest5_diazirine_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44_S2.py.txt)

[inputs/quest/quest5_diazirine_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_44_T2.py.txt)

[inputs/quest/quest5_diazirine_m08_66.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66.py.txt)

[inputs/quest/quest5_diazirine_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66_S2.py.txt)

[inputs/quest/quest5_diazirine_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_66_T2.py.txt)

[inputs/quest/quest5_diazirine_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88_S1.py.txt)

[inputs/quest/quest5_diazirine_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88_S2.py.txt)

[inputs/quest/quest5_diazirine_m08_88.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_m08_88.py.txt)

[inputs/quest/quest5_diazirine_wb_22.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22.py.txt)

[inputs/quest/quest5_diazirine_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22_S2.py.txt)

[inputs/quest/quest5_diazirine_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_22_T2.py.txt)

[inputs/quest/quest5_diazirine_wb_44.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44.py.txt)

[inputs/quest/quest5_diazirine_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44_S2.py.txt)

[inputs/quest/quest5_diazirine_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_44_T2.py.txt)

[inputs/quest/quest5_diazirine_wb_66.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66.py.txt)

[inputs/quest/quest5_diazirine_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66_S2.py.txt)

[inputs/quest/quest5_diazirine_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_66_T2.py.txt)

[inputs/quest/quest5_diazirine_wb_88.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88.py.txt)

[inputs/quest/quest5_diazirine_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88_S2.py.txt)

[inputs/quest/quest5_diazirine_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest5_diazirine_wb_88_T2.py.txt)
