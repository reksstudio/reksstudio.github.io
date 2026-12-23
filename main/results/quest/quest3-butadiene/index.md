# butadiene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-butadiene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# butadiene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![butadiene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_butadiene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: B<sub>u</sub> 6.22 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.776 | −0.444 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 6.305 | +0.085 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **6.163** | **−0.057** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 6.308 | +0.088 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 5.529 | −0.691 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 5.984 | −0.236 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 5.891 | −0.329 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **6.000** | **−0.220** | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 5.954 | −0.266 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 6.165 | −0.055 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **6.248** | **+0.029** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 6.409 | +0.189 | B<sub>u</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: B<sub>g</sub> 6.33 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **6.316** | **−0.014** | B<sub>g</sub> | π→R |
| | [(4,4)](#bh-44-s2) | 5.700 | −0.630 | B<sub>g</sub> | π→R |
| | [(6,6)](#bh-66-s2) | 9.084 | +2.754 | B<sub>g</sub> | π→R |
| | [(8,8)](#bh-88-s2) | 6.652 | +0.322 | B<sub>g</sub> | π→R |
| M08-SO | [**(2,2)**](#m08-22) | **6.337** | **+0.007** | B<sub>g</sub> | π→R |
| | [(4,4)](#m08-44-s2) | 5.850 | −0.480 | B<sub>g</sub> | π→R |
| | [(6,6)](#m08-66-s2) | 6.143 | −0.187 | B<sub>g</sub> | π→R |
| | [(8,8)](#m08-88-s2) | 6.082 | −0.248 | B<sub>g</sub> | π→R |
| ωB97X | [**(2,2)**](#wb-22) | **6.309** | **−0.021** | B<sub>g</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 6.152 | −0.178 | B<sub>g</sub> | π→R |
| | [(6,6)](#wb-66-s2) | 6.473 | +0.143 | B<sub>g</sub> | π→R |
| | [(8,8)](#wb-88-s2) | 6.236 | −0.094 | B<sub>g</sub> | π→R |

### T1 {#t1}

TBE: B<sub>u</sub> 3.36 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 3.534 | +0.174 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.361** | **+0.001** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.365 | +0.005 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-t1) | 3.414 | +0.054 | B<sub>u</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.710 | +0.350 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.376** | **+0.016** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.454 | +0.094 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t1) | 3.582 | +0.222 | B<sub>u</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s1) | 3.707 | +0.347 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **3.358** | **−0.002** | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 3.557 | +0.197 | B<sub>u</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.616 | +0.256 | B<sub>u</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>g</sub> 5.20 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 6.226 | +1.026 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 5.087 | −0.113 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-t2) | 5.045 | −0.155 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.221** | **+0.021** | A<sub>g</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 6.320 | +1.120 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s1) | 5.175 | −0.025 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.187** | **−0.013** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t2) | 5.218 | +0.018 | A<sub>g</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 6.432 | +1.232 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 5.245 | +0.045 | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.236** | **+0.036** | A<sub>g</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-t2) | 5.291 | +0.091 | A<sub>g</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22_S1.py.txt)

(a, b)

![butadiene, BH\&HLYP (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_S1_16A.svg)**b** 16A · 0.0008\
−0.1121 · π

![butadiene, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_S1_15A.svg)**a** 15A · 1.9992\
−0.2875 · π

**S2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.700, each other 0.150. [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22.py.txt)

(a, b)

![butadiene, BH\&HLYP (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_16A.svg)**b** 16A · 0.0000\
−0.0795 · σ<sup>f</sup>

![butadiene, BH\&HLYP (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_15A.svg)**a** 15A · 2.0000\
−0.2934 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22_T2.py.txt)

(a, b)

![butadiene, BH\&HLYP (2,2), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_T2_16A.svg)**b** 16A · 0.0000\
−0.1217 · π

![butadiene, BH\&HLYP (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_22_T2_14A.svg)**a** 14A · 2.0000\
−0.3943 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS4 (b→d); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_S1.py.txt)

(a, d)

![butadiene, BH\&HLYP (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S1_17A.svg)**d** 17A · 0.0000\
−0.0661 · π

![butadiene, BH\&HLYP (4,4), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S1_14A.svg)**a** 14A · 2.0000\
−0.3973 · π

(b, c)

![butadiene, BH\&HLYP (4,4), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S1_16A.svg)**c** 16A · 0.0047\
−0.1889 · π

![butadiene, BH\&HLYP (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S1_15A.svg)**b** 15A · 1.9953\
−0.3151 · π

S2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_S2.py.txt)

(a, d)

![butadiene, BH\&HLYP (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S2_17A.svg)**d** 17A · 0.0000\
−0.0791 · σ<sup>f</sup>

![butadiene, BH\&HLYP (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S2_14A.svg)**a** 14A · 2.0000\
−0.4441 · π

(b, c)

![butadiene, BH\&HLYP (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S2_16A.svg)**c** 16A · 0.0025\
−0.2804 · π

![butadiene, BH\&HLYP (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_S2_15A.svg)**b** 15A · 1.9975\
−0.3414 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); triplet configurations T_PPS4 (b→d), T_PPS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44.py.txt)

(a, d)

![butadiene, BH\&HLYP (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_17A.svg)**d** 17A · 0.0000\
−0.0563 · π

![butadiene, BH\&HLYP (4,4), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_14A.svg)**a** 14A · 2.0000\
−0.4022 · π

(b, c)

![butadiene, BH\&HLYP (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_16A.svg)**c** 16A · 0.0008\
−0.1295 · π

![butadiene, BH\&HLYP (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_15A.svg)**b** 15A · 1.9992\
−0.3000 · π

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_T2.py.txt)

(a, d)

![butadiene, BH\&HLYP (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_T2_17A.svg)**d** 17A · 0.0000\
−0.0560 · π

![butadiene, BH\&HLYP (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_T2_14A.svg)**a** 14A · 2.0000\
−0.3993 · π

(b, c)

![butadiene, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_T2_16A.svg)**c** 16A · 0.0008\
−0.1236 · π

![butadiene, BH\&HLYP (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_44_T2_15A.svg)**b** 15A · 1.9992\
−0.3000 · π

### BH\&HLYP, (6,6)

**S1**, T1

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66.py.txt)

(a, f)

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_18A.svg)**f** 18A · 0.0000\
−0.0803 · σ<sup>f</sup>

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_13A.svg)**a** 13A · 2.0000\
−0.4355 · σ

(b, e)

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_16A.svg)**e** 16A · 0.0000\
−0.2210 · π

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_14A.svg)**b** 14A · 2.0000\
−0.4103 · π

(c, d)

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_17A.svg)**d** 17A · 0.0009\
−0.1865 · π

![butadiene, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_15A.svg)**c** 15A · 1.9991\
−0.3143 · π

S2

SA: PPS1, OSS8 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66_S2.py.txt)

(a, f)

![butadiene, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_18A.svg)**f** 18A · 0.0000\
−0.0736 · σ<sup>f</sup>

![butadiene, BH\&HLYP (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_13A.svg)**a** 13A · 2.0000\
−0.4722 · σ

(b, e)

![butadiene, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_17A.svg)**e** 17A · 0.0000\
−0.2131 · π

![butadiene, BH\&HLYP (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_14A.svg)**b** 14A · 2.0000\
−0.4507 · π

(c, d)

![butadiene, BH\&HLYP (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_16A.svg)**d** 16A · 0.0022\
−0.3104 · π

![butadiene, BH\&HLYP (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_S2_15A.svg)**c** 15A · 1.9978\
−0.3453 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66_T2.py.txt)

(a, f)

![butadiene, BH\&HLYP (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_18A.svg)**f** 18A · 0.0000\
−0.0744 · σ<sup>f</sup>

![butadiene, BH\&HLYP (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_13A.svg)**a** 13A · 2.0000\
−0.4483 · σ

(b, e)

![butadiene, BH\&HLYP (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_17A.svg)**e** 17A · 0.0000\
−0.0781 · π

![butadiene, BH\&HLYP (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_14A.svg)**b** 14A · 2.0000\
−0.4192 · π

(c, d)

![butadiene, BH\&HLYP (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_16A.svg)**d** 16A · 0.0011\
−0.1410 · π

![butadiene, BH\&HLYP (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_66_T2_15A.svg)**c** 15A · 1.9989\
−0.3141 · π

### BH\&HLYP, (8,8)

S1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_S1.py.txt)

(a, h)

![butadiene, BH\&HLYP (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_19A.svg)**h** 19A · 0.0000\
−0.0701 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_12A.svg)**a** 12A · 2.0000\
−0.4916 · σ

(b, g)

![butadiene, BH\&HLYP (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_18A.svg)**g** 18A · 0.0000\
−0.1205 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_13A.svg)**b** 13A · 2.0000\
−0.4492 · σ

(c, f)

![butadiene, BH\&HLYP (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_16A.svg)**f** 16A · 0.0000\
−0.2757 · π

![butadiene, BH\&HLYP (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_14A.svg)**c** 14A · 2.0000\
−0.4186 · π

(d, e)

![butadiene, BH\&HLYP (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_17A.svg)**e** 17A · 0.0011\
−0.2159 · π

![butadiene, BH\&HLYP (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S1_15A.svg)**d** 15A · 1.9989\
−0.3270 · π

S2

SA: PPS1, OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_S2.py.txt)

(a, h)

![butadiene, BH\&HLYP (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_19A.svg)**h** 19A · 0.0000\
−0.1225 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_11A.svg)**a** 11A · 2.0000\
−0.5126 · σ

(b, g)

![butadiene, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_17A.svg)**g** 17A · 0.0000\
−0.1271 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_13A.svg)**b** 13A · 2.0000\
−0.4473 · σ

(c, f)

![butadiene, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_18A.svg)**f** 18A · 0.0000\
−0.1257 · π

![butadiene, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_14A.svg)**c** 14A · 2.0000\
−0.4212 · π

(d, e)

![butadiene, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_15A.svg)**e** 15A · 0.0039\
−0.3924 · π

![butadiene, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_S2_16A.svg)**d** 16A · 1.9961\
−0.3333 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_T1.py.txt)

(a, h)

![butadiene, BH\&HLYP (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_19A.svg)**h** 19A · 0.0000\
−0.1202 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_11A.svg)**a** 11A · 2.0000\
−0.5069 · σ

(b, g)

![butadiene, BH\&HLYP (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_18A.svg)**g** 18A · 0.0000\
−0.1247 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_13A.svg)**b** 13A · 2.0000\
−0.4455 · σ

(c, f)

![butadiene, BH\&HLYP (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_16A.svg)**f** 16A · 0.0000\
−0.2884 · π

![butadiene, BH\&HLYP (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_14A.svg)**c** 14A · 2.0000\
−0.4188 · π

(d, e)

![butadiene, BH\&HLYP (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_17A.svg)**e** 17A · 0.0011\
−0.2176 · π

![butadiene, BH\&HLYP (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_T1_15A.svg)**d** 15A · 1.9989\
−0.3272 · π

**T2**

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88.py.txt)

(a, h)

![butadiene, BH\&HLYP (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_19A.svg)**h** 19A · 0.0000\
−0.0933 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_11A.svg)**a** 11A · 2.0000\
−0.5417 · σ

(b, g)

![butadiene, BH\&HLYP (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_18A.svg)**g** 18A · 0.0000\
−0.1263 · σ<sup>f</sup>

![butadiene, BH\&HLYP (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_13A.svg)**b** 13A · 2.0000\
−0.4777 · σ

(c, f)

![butadiene, BH\&HLYP (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_17A.svg)**f** 17A · 0.0000\
−0.2974 · π

![butadiene, BH\&HLYP (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_14A.svg)**c** 14A · 2.0000\
−0.4558 · π

(d, e)

![butadiene, BH\&HLYP (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_15A.svg)**e** 15A · 0.0030\
−0.3979 · π

![butadiene, BH\&HLYP (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/bh_88_16A.svg)**d** 16A · 1.9970\
−0.3598 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22_S1.py.txt)

(a, b)

![butadiene, M08-SO (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_S1_16A.svg)**b** 16A · 0.0002\
−0.1299 · π

![butadiene, M08-SO (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_S1_15A.svg)**a** 15A · 1.9998\
−0.3024 · π

**S2**

SA: PPS1, OSS1 (a→b); weights: PPS1 0.600, each other 0.200. [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22.py.txt)

(a, b)

![butadiene, M08-SO (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_16A.svg)**b** 16A · 0.0000\
−0.0883 · σ<sup>f</sup>

![butadiene, M08-SO (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_15A.svg)**a** 15A · 2.0000\
−0.3151 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22_T2.py.txt)

(a, b)

![butadiene, M08-SO (2,2), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_T2_16A.svg)**b** 16A · 0.0000\
−0.1390 · π

![butadiene, M08-SO (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_22_T2_14A.svg)**a** 14A · 2.0000\
−0.4082 · π

### M08-SO, (4,4)

S1, T2

SA: PPS1, OSS4 (b→d); weights: PPS1 0.900, each other 0.050. [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44_S1.py.txt)

(a, d)

![butadiene, M08-SO (4,4), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S1_17A.svg)**d** 17A · 0.0000\
−0.0829 · π

![butadiene, M08-SO (4,4), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S1_14A.svg)**a** 14A · 2.0000\
−0.4010 · π

(b, c)

![butadiene, M08-SO (4,4), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S1_16A.svg)**c** 16A · 0.0005\
−0.2432 · π

![butadiene, M08-SO (4,4), S1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S1_15A.svg)**b** 15A · 1.9995\
−0.2984 · π

S2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44_S2.py.txt)

(a, d)

![butadiene, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S2_17A.svg)**d** 17A · 0.0000\
−0.0886 · σ<sup>f</sup>

![butadiene, M08-SO (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S2_14A.svg)**a** 14A · 2.0000\
−0.4562 · π

(b, c)

![butadiene, M08-SO (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S2_16A.svg)**c** 16A · 0.0006\
−0.2883 · π

![butadiene, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_S2_15A.svg)**b** 15A · 1.9994\
−0.3526 · π

**T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44.py.txt)

(a, d)

![butadiene, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_17A.svg)**d** 17A · 0.0000\
−0.1279 · π

![butadiene, M08-SO (4,4), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_14A.svg)**a** 14A · 2.0000\
−0.4062 · π

(b, c)

![butadiene, M08-SO (4,4), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_16A.svg)**c** 16A · 0.0003\
−0.1583 · π

![butadiene, M08-SO (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_44_15A.svg)**b** 15A · 1.9997\
−0.3173 · π

### M08-SO, (6,6)

S1, T1, **T2**

SA: PPS1, OSS3 (c→d); triplet configuration T_PPS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_66.py.txt)

(a, f)

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_18A.svg)**f** 18A · 0.0000\
−0.0936 · σ<sup>f</sup>

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_13A.svg)**a** 13A · 2.0000\
−0.4293 · σ

(b, e)

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_16A.svg)**e** 16A · 0.0000\
−0.2265 · π

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_14A.svg)**b** 14A · 2.0000\
−0.4137 · π

(c, d)

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_17A.svg)**d** 17A · 0.0003\
−0.1835 · π

![butadiene, M08-SO (6,6), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_15A.svg)**c** 15A · 1.9997\
−0.3297 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_66_S2.py.txt)

(a, f)

![butadiene, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_16A.svg)**f** 16A · 0.0000\
−0.3171 · π

![butadiene, M08-SO (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_13A.svg)**a** 13A · 2.0000\
−0.4698 · σ

(b, e)

![butadiene, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_17A.svg)**e** 17A · 0.0000\
−0.2260 · π

![butadiene, M08-SO (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_14A.svg)**b** 14A · 2.0000\
−0.4613 · π

(c, d)

![butadiene, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_18A.svg)**d** 18A · 0.0000\
−0.0896 · σ<sup>f</sup>

![butadiene, M08-SO (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_66_S2_15A.svg)**c** 15A · 2.0000\
−0.3574 · π

### M08-SO, (8,8)

**S1**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88.py.txt)

(a, h)

![butadiene, M08-SO (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_19A.svg)**h** 19A · 0.0000\
−0.1297 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_11A.svg)**a** 11A · 2.0000\
−0.5096 · σ

(b, g)

![butadiene, M08-SO (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_18A.svg)**g** 18A · 0.0000\
−0.1350 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_13A.svg)**b** 13A · 2.0000\
−0.4450 · σ

(c, f)

![butadiene, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_16A.svg)**f** 16A · 0.0000\
−0.2890 · π

![butadiene, M08-SO (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_14A.svg)**c** 14A · 2.0000\
−0.4305 · π

(d, e)

![butadiene, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_17A.svg)**e** 17A · 0.0002\
−0.2294 · π

![butadiene, M08-SO (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_15A.svg)**d** 15A · 1.9998\
−0.3402 · π

S2

SA: PPS1, OSS88 (d→h). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_S2.py.txt)

(a, h)

![butadiene, M08-SO (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_19A.svg)**h** 19A · 0.0000\
−0.1016 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_11A.svg)**a** 11A · 2.0000\
−0.5437 · σ

(b, g)

![butadiene, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_18A.svg)**g** 18A · 0.0000\
−0.1377 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_13A.svg)**b** 13A · 2.0000\
−0.4775 · σ

(c, f)

![butadiene, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_17A.svg)**f** 17A · 0.0000\
−0.2961 · π

![butadiene, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_14A.svg)**c** 14A · 2.0000\
−0.4671 · π

(d, e)

![butadiene, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_15A.svg)**e** 15A · 0.0007\
−0.3943 · π

![butadiene, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_S2_16A.svg)**d** 16A · 1.9993\
−0.3694 · π

T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_T1.py.txt)

(a, h)

![butadiene, M08-SO (8,8), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_19A.svg)**h** 19A · 0.0000\
−0.0810 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_12A.svg)**a** 12A · 2.0000\
−0.4904 · σ

(b, g)

![butadiene, M08-SO (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_18A.svg)**g** 18A · 0.0000\
−0.1371 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_13A.svg)**b** 13A · 2.0000\
−0.4471 · σ

(c, f)

![butadiene, M08-SO (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_16A.svg)**f** 16A · 0.0000\
−0.2762 · π

![butadiene, M08-SO (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_14A.svg)**c** 14A · 2.0000\
−0.4301 · π

(d, e)

![butadiene, M08-SO (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_17A.svg)**e** 17A · 0.0002\
−0.2276 · π

![butadiene, M08-SO (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T1_15A.svg)**d** 15A · 1.9998\
−0.3399 · π

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_T2.py.txt)

(a, h)

![butadiene, M08-SO (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_19A.svg)**h** 19A · 0.0000\
−0.1287 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_12A.svg)**a** 12A · 2.0000\
−0.4965 · σ

(b, g)

![butadiene, M08-SO (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_17A.svg)**g** 17A · 0.0000\
−0.1339 · σ<sup>f</sup>

![butadiene, M08-SO (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_13A.svg)**b** 13A · 2.0000\
−0.4490 · σ

(c, f)

![butadiene, M08-SO (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_15A.svg)**f** 15A · 0.0000\
−0.3848 · π

![butadiene, M08-SO (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_14A.svg)**c** 14A · 2.0000\
−0.4317 · π

(d, e)

![butadiene, M08-SO (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_18A.svg)**e** 18A · 0.0000\
−0.1335 · π

![butadiene, M08-SO (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/m08_88_T2_16A.svg)**d** 16A · 2.0000\
−0.3461 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22_S1.py.txt)

(a, b)

![butadiene, ωB97X (2,2), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_S1_16A.svg)**b** 16A · 0.0006\
−0.1563 · π

![butadiene, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_S1_15A.svg)**a** 15A · 1.9994\
−0.3376 · π

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22.py.txt)

(a, b)

![butadiene, ωB97X (2,2), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_16A.svg)**b** 16A · 0.0000\
−0.0950 · σ<sup>f</sup>

![butadiene, ωB97X (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_15A.svg)**a** 15A · 2.0000\
−0.3804 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22_T2.py.txt)

(a, b)

![butadiene, ωB97X (2,2), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_T2_16A.svg)**b** 16A · 0.0000\
−0.1711 · π

![butadiene, ωB97X (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_22_T2_14A.svg)**a** 14A · 2.0000\
−0.4483 · π

### ωB97X, (4,4)

S1, **T1**

SA: PPS1, OSS2 (b→c); triplet configuration T_PPS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44.py.txt)

(a, d)

![butadiene, ωB97X (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_17A.svg)**d** 17A · 0.0000\
−0.1566 · π

![butadiene, ωB97X (4,4), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_14A.svg)**a** 14A · 2.0000\
−0.4432 · π

(b, c)

![butadiene, ωB97X (4,4), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_16A.svg)**c** 16A · 0.0009\
−0.1881 · π

![butadiene, ωB97X (4,4), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_15A.svg)**b** 15A · 1.9991\
−0.3528 · π

S2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44_S2.py.txt)

(a, d)

![butadiene, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_S2_17A.svg)**d** 17A · 0.0000\
−0.0971 · σ<sup>f</sup>

![butadiene, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_S2_14A.svg)**a** 14A · 2.0000\
−0.4987 · π

(b, c)

![butadiene, ωB97X (4,4), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_S2_16A.svg)**c** 16A · 0.0015\
−0.3269 · π

![butadiene, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_S2_15A.svg)**b** 15A · 1.9985\
−0.3923 · π

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44_T2.py.txt)

(a, d)

![butadiene, ωB97X (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_T2_17A.svg)**d** 17A · 0.0000\
−0.0950 · π

![butadiene, ωB97X (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_T2_14A.svg)**a** 14A · 2.0000\
−0.4479 · π

(b, c)

![butadiene, ωB97X (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_T2_16A.svg)**c** 16A · 0.0006\
−0.1719 · π

![butadiene, ωB97X (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_44_T2_15A.svg)**b** 15A · 1.9994\
−0.3465 · π

### ωB97X, (6,6)

**S1**, T1, **T2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_66.py.txt)

(a, f)

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_18A.svg)**f** 18A · 0.0000\
−0.0927 · σ<sup>f</sup>

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_13A.svg)**a** 13A · 2.0000\
−0.4830 · σ

(b, e)

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_17A.svg)**e** 17A · 0.0000\
−0.1213 · π

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_14A.svg)**b** 14A · 2.0000\
−0.4713 · π

(c, d)

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_16A.svg)**d** 16A · 0.0008\
−0.1882 · π

![butadiene, ωB97X (6,6), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_15A.svg)**c** 15A · 1.9992\
−0.3628 · π

S2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_66_S2.py.txt)

(a, f)

![butadiene, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_16A.svg)**f** 16A · 0.0000\
−0.3571 · π

![butadiene, ωB97X (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_13A.svg)**a** 13A · 2.0000\
−0.5087 · σ

(b, e)

![butadiene, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_17A.svg)**e** 17A · 0.0000\
−0.2624 · π

![butadiene, ωB97X (6,6), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_14A.svg)**b** 14A · 2.0000\
−0.5020 · π

(c, d)

![butadiene, ωB97X (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_18A.svg)**d** 18A · 0.0000\
−0.0969 · σ<sup>f</sup>

![butadiene, ωB97X (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_66_S2_15A.svg)**c** 15A · 2.0000\
−0.3953 · π

### ωB97X, (8,8)

S1, T1

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88.py.txt)

(a, h)

![butadiene, ωB97X (8,8), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_19A.svg)**h** 19A · 0.0000\
−0.1127 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_12A.svg)**a** 12A · 2.0000\
−0.5271 · σ

(b, g)

![butadiene, ωB97X (8,8), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_18A.svg)**g** 18A · 0.0000\
−0.1388 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_13A.svg)**b** 13A · 2.0000\
−0.4840 · σ

(c, f)

![butadiene, ωB97X (8,8), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_16A.svg)**f** 16A · 0.0000\
−0.3175 · π

![butadiene, ωB97X (8,8), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_14A.svg)**c** 14A · 2.0000\
−0.4678 · π

(d, e)

![butadiene, ωB97X (8,8), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_17A.svg)**e** 17A · 0.0006\
−0.2620 · π

![butadiene, ωB97X (8,8), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_15A.svg)**d** 15A · 1.9994\
−0.3758 · π

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88_S2.py.txt)

(a, h)

![butadiene, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1633 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_12A.svg)**a** 12A · 2.0000\
−0.5692 · σ

(b, g)

![butadiene, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_17A.svg)**g** 17A · 0.0000\
−0.1894 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_13A.svg)**b** 13A · 2.0000\
−0.5301 · σ

(c, f)

![butadiene, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_15A.svg)**f** 15A · 0.0000\
−0.4591 · π

![butadiene, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_14A.svg)**c** 14A · 2.0000\
−0.5099 · π

(d, e)

![butadiene, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_19A.svg)**e** 19A · 0.0000\
−0.1319 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_S2_16A.svg)**d** 16A · 2.0000\
−0.4128 · π

T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88_T2.py.txt)

(a, h)

![butadiene, ωB97X (8,8), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_19A.svg)**h** 19A · 0.0000\
−0.1144 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_12A.svg)**a** 12A · 2.0000\
−0.5328 · σ

(b, g)

![butadiene, ωB97X (8,8), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_18A.svg)**g** 18A · 0.0000\
−0.1408 · σ<sup>f</sup>

![butadiene, ωB97X (8,8), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_13A.svg)**b** 13A · 2.0000\
−0.4876 · σ

(c, f)

![butadiene, ωB97X (8,8), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_15A.svg)**f** 15A · 0.0000\
−0.4298 · π

![butadiene, ωB97X (8,8), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_14A.svg)**c** 14A · 2.0000\
−0.4704 · π

(d, e)

![butadiene, ωB97X (8,8), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_17A.svg)**e** 17A · 0.0000\
−0.1668 · π

![butadiene, ωB97X (8,8), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_butadiene/wb_88_T2_16A.svg)**d** 16A · 2.0000\
−0.3820 · π

[← benzene](https://reksstudio.github.io/main/results/quest/quest3-benzene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-butadiene) · [cyanoacetylene →](https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/index.md)

## Linked files

[inputs/quest/quest3_butadiene_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22_S1.py.txt)

[inputs/quest/quest3_butadiene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22.py.txt)

[inputs/quest/quest3_butadiene_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_22_T2.py.txt)

[inputs/quest/quest3_butadiene_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_S1.py.txt)

[inputs/quest/quest3_butadiene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_S2.py.txt)

[inputs/quest/quest3_butadiene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44.py.txt)

[inputs/quest/quest3_butadiene_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_44_T2.py.txt)

[inputs/quest/quest3_butadiene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66.py.txt)

[inputs/quest/quest3_butadiene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66_S2.py.txt)

[inputs/quest/quest3_butadiene_bh_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_66_T2.py.txt)

[inputs/quest/quest3_butadiene_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_S1.py.txt)

[inputs/quest/quest3_butadiene_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_S2.py.txt)

[inputs/quest/quest3_butadiene_bh_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88_T1.py.txt)

[inputs/quest/quest3_butadiene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_bh_88.py.txt)

[inputs/quest/quest3_butadiene_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22_S1.py.txt)

[inputs/quest/quest3_butadiene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22.py.txt)

[inputs/quest/quest3_butadiene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_22_T2.py.txt)

[inputs/quest/quest3_butadiene_m08_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44_S1.py.txt)

[inputs/quest/quest3_butadiene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44_S2.py.txt)

[inputs/quest/quest3_butadiene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_44.py.txt)

[inputs/quest/quest3_butadiene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_66.py.txt)

[inputs/quest/quest3_butadiene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_66_S2.py.txt)

[inputs/quest/quest3_butadiene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88.py.txt)

[inputs/quest/quest3_butadiene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_S2.py.txt)

[inputs/quest/quest3_butadiene_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_T1.py.txt)

[inputs/quest/quest3_butadiene_m08_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_m08_88_T2.py.txt)

[inputs/quest/quest3_butadiene_wb_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22_S1.py.txt)

[inputs/quest/quest3_butadiene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22.py.txt)

[inputs/quest/quest3_butadiene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_22_T2.py.txt)

[inputs/quest/quest3_butadiene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44.py.txt)

[inputs/quest/quest3_butadiene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44_S2.py.txt)

[inputs/quest/quest3_butadiene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_44_T2.py.txt)

[inputs/quest/quest3_butadiene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_66.py.txt)

[inputs/quest/quest3_butadiene_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_66_S2.py.txt)

[inputs/quest/quest3_butadiene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88.py.txt)

[inputs/quest/quest3_butadiene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88_S2.py.txt)

[inputs/quest/quest3_butadiene_wb_88_T2.py](https://reksstudio.github.io/inputs/quest/quest3_butadiene_wb_88_T2.py.txt)
