# cyclopentadiene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyclopentadiene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyclopentadiene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopentadiene.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 30° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state (R: Rydberg).

### S1 {#s1}

TBE: B<sub>2</sub> 5.54 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.282 | −0.258 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-s1) | 5.508 | −0.032 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.529** | **−0.011** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 5.991 | +0.451 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 4.975 | −0.565 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 5.104 | −0.436 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.530** | **−0.010** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88) | 5.518 | −0.022 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.196 | −0.344 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 5.367 | −0.173 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.501** | **−0.039** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 5.585 | +0.045 | B<sub>2</sub> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: A<sub>2</sub> 5.78 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.230 | −0.550 | A<sub>2</sub> | π→R |
| | [(4,4)](#bh-44-s2) | 5.197 | −0.583 | A<sub>2</sub> | π→R |
| | [**(6,6)**](#bh-66-s2) | **5.801** | **+0.021** | A<sub>2</sub> | π→R |
| | [(8,8)](#bh-88) | 7.486 | +1.705 | A<sub>2</sub> | π→R |
| M08-SO | [(2,2)](#m08-22-s2) | 5.380 | −0.400 | A<sub>2</sub> | π→R |
| | [(4,4)](#m08-44-s2) | 5.364 | −0.416 | A<sub>2</sub> | π→R |
| | [**(6,6)**](#m08-66-s2) | **5.630** | **−0.150** | A<sub>2</sub> | π→R |
| | [(8,8)](#m08-88-s2) | 6.545 | +0.765 | A<sub>2</sub> | π→R |
| ωB97X | [(2,2)](#wb-22-s2) | 5.690 | −0.090 | A<sub>2</sub> | π→R |
| | [(4,4)](#wb-44-s2) | 5.679 | −0.101 | A<sub>2</sub> | π→R |
| | [**(6,6)**](#wb-66-s2) | **5.752** | **−0.028** | A<sub>2</sub> | π→R |
| | [(8,8)](#wb-88-s2) | 5.658 | −0.122 | A<sub>2</sub> | π→R |

### T1 {#t1}

TBE: B<sub>2</sub> 3.31 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.353 | +0.043 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#bh-44) | **3.289** | **−0.021** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.283 | −0.027 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88) | 3.357 | +0.047 | B<sub>2</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 3.546 | +0.236 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **3.329** | **+0.018** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.361 | +0.051 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 3.461 | +0.151 | B<sub>2</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.504 | +0.194 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44) | 3.331 | +0.021 | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66-s2) | **3.302** | **−0.008** | B<sub>2</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 3.439 | +0.129 | B<sub>2</sub> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: A<sub>1</sub> 5.11 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 5.958 | +0.848 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.049 | −0.061 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.998 | −0.112 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **5.059** | **−0.051** | A<sub>1</sub> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 5.986 | +0.876 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44-t2) | **5.109** | **−0.001** | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 5.094 | −0.016 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.163 | +0.053 | A<sub>1</sub> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 6.035 | +0.925 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t2) | 5.065 | −0.045 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 5.072 | −0.038 | A<sub>1</sub> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **5.120** | **+0.010** | A<sub>1</sub> | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22.py.txt)

(a, b)

![cyclopentadiene, BH\&HLYP (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_19A.svg)**b** 19A · 0.0004\
−0.1066 · π

![cyclopentadiene, BH\&HLYP (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_18A.svg)**a** 18A · 1.9996\
−0.2712 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22_S2.py.txt)

(a, b)

![cyclopentadiene, BH\&HLYP (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0805 · σ<sup>f</sup>

![cyclopentadiene, BH\&HLYP (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3128 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22_T2.py.txt)

(a, b)

![cyclopentadiene, BH\&HLYP (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_T2_19A.svg)**b** 19A · 0.0000\
−0.1044 · π

![cyclopentadiene, BH\&HLYP (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_22_T2_17A.svg)**a** 17A · 2.0000\
−0.3642 · π

### BH\&HLYP, (4,4)

S1

SA: PPS1, OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44_S1.py.txt)

(a, d)

![cyclopentadiene, BH\&HLYP (4,4), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S1_20A.svg)**d** 20A · 0.0000\
−0.0389 · π

![cyclopentadiene, BH\&HLYP (4,4), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S1_17A.svg)**a** 17A · 2.0000\
−0.3680 · π

(b, c)

![cyclopentadiene, BH\&HLYP (4,4), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S1_19A.svg)**c** 19A · 0.0007\
−0.1316 · π

![cyclopentadiene, BH\&HLYP (4,4), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S1_18A.svg)**b** 18A · 1.9993\
−0.2774 · π

S2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44_S2.py.txt)

(a, d)

![cyclopentadiene, BH\&HLYP (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0808 · σ<sup>f</sup>

![cyclopentadiene, BH\&HLYP (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S2_17A.svg)**a** 17A · 2.0000\
−0.4152 · π

(b, c)

![cyclopentadiene, BH\&HLYP (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S2_19A.svg)**c** 19A · 0.0012\
−0.2608 · π

![cyclopentadiene, BH\&HLYP (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_S2_18A.svg)**b** 18A · 1.9988\
−0.3225 · π

**T1**, T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c); weights: PPS1 0.700, each other 0.060. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44.py.txt)

(a, d)

![cyclopentadiene, BH\&HLYP (4,4), T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_20A.svg)**d** 20A · 0.0000\
−0.0330 · π

![cyclopentadiene, BH\&HLYP (4,4), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_17A.svg)**a** 17A · 2.0000\
−0.3566 · π

(b, c)

![cyclopentadiene, BH\&HLYP (4,4), T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_19A.svg)**c** 19A · 0.0004\
−0.1168 · π

![cyclopentadiene, BH\&HLYP (4,4), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_44_18A.svg)**b** 18A · 1.9996\
−0.2661 · π

### BH\&HLYP, (6,6)

**S1**, T1, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); weights: PPS1 0.200, each other 0.100. [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_66.py.txt)

(a, f)

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_20A.svg)**f** 20A · 0.0000\
−0.0827 · σ<sup>f</sup>

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_11A.svg)**a** 11A · 2.0000\
−0.6215 · σ

(b, e)

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_21A.svg)**e** 21A · 0.0000\
−0.0559 · π

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_17A.svg)**b** 17A · 2.0000\
−0.3847 · π

(c, d)

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_19A.svg)**d** 19A · 0.0005\
−0.1304 · π

![cyclopentadiene, BH\&HLYP (6,6), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_18A.svg)**c** 18A · 1.9995\
−0.2911 · π

**S2**

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_66_S2.py.txt)

(a, f)

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_20A.svg)**f** 20A · 0.0000\
−0.0825 · σ<sup>f</sup>

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_11A.svg)**a** 11A · 2.0000\
−0.6261 · σ

(b, e)

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_21A.svg)**e** 21A · 0.0000\
−0.0545 · π

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_17A.svg)**b** 17A · 2.0000\
−0.3896 · π

(c, d)

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_19A.svg)**d** 19A · 0.0005\
−0.1286 · π

![cyclopentadiene, BH\&HLYP (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_66_S2_18A.svg)**c** 18A · 1.9995\
−0.2961 · π

### BH\&HLYP, (8,8)

S1, S2, T1, **T2**

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_88.py.txt)

(a, h)

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_22A.svg)**h** 22A · 0.0000\
−0.0432 · σ<sup>f</sup>

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_15A.svg)**a** 15A · 2.0000\
−0.4546 · σ

(b, g)

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_21A.svg)**g** 21A · 0.0000\
−0.0522 · σ

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_16A.svg)**b** 16A · 2.0000\
−0.4452 · σ

(c, f)

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_20A.svg)**f** 20A · 0.0000\
−0.1869 · π

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_17A.svg)**c** 17A · 2.0000\
−0.3915 · π

(d, e)

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_19A.svg)**e** 19A · 0.0000\
−0.2353 · π

![cyclopentadiene, BH\&HLYP (8,8), S1 S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/bh_88_18A.svg)**d** 18A · 2.0000\
−0.2940 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22.py.txt)

(a, b)

![cyclopentadiene, M08-SO (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_19A.svg)**b** 19A · 0.0001\
−0.1264 · π

![cyclopentadiene, M08-SO (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_18A.svg)**a** 18A · 1.9999\
−0.2870 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22_S2.py.txt)

(a, b)

![cyclopentadiene, M08-SO (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0890 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3260 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22_T2.py.txt)

(a, b)

![cyclopentadiene, M08-SO (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_T2_19A.svg)**b** 19A · 0.0000\
−0.1200 · π

![cyclopentadiene, M08-SO (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_22_T2_17A.svg)**a** 17A · 2.0000\
−0.3758 · π

### M08-SO, (4,4)

S1, **T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44_T2.py.txt)

(a, d)

![cyclopentadiene, M08-SO (4,4), S1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_T2_20A.svg)**d** 20A · 0.0000\
−0.0501 · π

![cyclopentadiene, M08-SO (4,4), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_T2_17A.svg)**a** 17A · 2.0000\
−0.3790 · π

(b, c)

![cyclopentadiene, M08-SO (4,4), S1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_T2_19A.svg)**c** 19A · 0.0000\
−0.1308 · π

![cyclopentadiene, M08-SO (4,4), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_T2_18A.svg)**b** 18A · 2.0000\
−0.2924 · π

S2

SA: PPS1, OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44_S2.py.txt)

(a, d)

![cyclopentadiene, M08-SO (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_S2_20A.svg)**d** 20A · 0.0000\
−0.0899 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_S2_17A.svg)**a** 17A · 2.0000\
−0.4262 · π

(b, c)

![cyclopentadiene, M08-SO (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_S2_19A.svg)**c** 19A · 0.0002\
−0.2690 · π

![cyclopentadiene, M08-SO (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_S2_18A.svg)**b** 18A · 1.9998\
−0.3340 · π

**T1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44.py.txt)

(a, d)

![cyclopentadiene, M08-SO (4,4), T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_20A.svg)**d** 20A · 0.0000\
−0.1115 · π

![cyclopentadiene, M08-SO (4,4), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_17A.svg)**a** 17A · 2.0000\
−0.4103 · π

(b, c)

![cyclopentadiene, M08-SO (4,4), T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_19A.svg)**c** 19A · 0.0000\
−0.1456 · π

![cyclopentadiene, M08-SO (4,4), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_44_18A.svg)**b** 18A · 2.0000\
−0.3261 · π

### M08-SO, (6,6)

**S1**, T1

SA: PPS1, OSS18 (c→f); triplet configuration T_PPS18 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66.py.txt)

(a, f)

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_21A.svg)**f** 21A · 0.0000\
−0.0896 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_11A.svg)**a** 11A · 2.0000\
−0.6633 · σ

(b, e)

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_20A.svg)**e** 20A · 0.0000\
−0.2086 · π

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_17A.svg)**b** 17A · 2.0000\
−0.4409 · π

(c, d)

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_19A.svg)**d** 19A · 0.0003\
−0.2921 · π

![cyclopentadiene, M08-SO (6,6), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_18A.svg)**c** 18A · 1.9997\
−0.3509 · π

**S2**

SA: PPS1, OSS18 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66_S2.py.txt)

(a, f)

![cyclopentadiene, M08-SO (6,6), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_21A.svg)**f** 21A · 0.0000\
−0.0899 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_11A.svg)**a** 11A · 2.0000\
−0.6527 · σ

(b, e)

![cyclopentadiene, M08-SO (6,6), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_20A.svg)**e** 20A · 0.0000\
−0.2113 · π

![cyclopentadiene, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_17A.svg)**b** 17A · 2.0000\
−0.4340 · π

(c, d)

![cyclopentadiene, M08-SO (6,6), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_19A.svg)**d** 19A · 0.0002\
−0.2961 · π

![cyclopentadiene, M08-SO (6,6), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_S2_18A.svg)**c** 18A · 1.9998\
−0.3412 · π

T2

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66_T2.py.txt)

(a, f)

![cyclopentadiene, M08-SO (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_21A.svg)**f** 21A · 0.0000\
−0.0948 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_11A.svg)**a** 11A · 2.0000\
−0.6163 · σ

(b, e)

![cyclopentadiene, M08-SO (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_19A.svg)**e** 19A · 0.0000\
−0.2216 · π

![cyclopentadiene, M08-SO (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_17A.svg)**b** 17A · 2.0000\
−0.3969 · π

(c, d)

![cyclopentadiene, M08-SO (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_20A.svg)**d** 20A · 0.0001\
−0.1942 · π

![cyclopentadiene, M08-SO (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_66_T2_18A.svg)**c** 18A · 1.9999\
−0.3140 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_88.py.txt)

(a, h)

![cyclopentadiene, M08-SO (8,8), S1, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_22A.svg)**h** 22A · 0.0000\
−0.1173 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_16A.svg)**a** 16A · 2.0000\
−0.4662 · σ

(b, g)

![cyclopentadiene, M08-SO (8,8), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_21A.svg)**g** 21A · 0.0000\
−0.1492 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_11A.svg)**b** 11A · 2.0000\
−0.6295 · σ

(c, f)

![cyclopentadiene, M08-SO (8,8), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_19A.svg)**f** 19A · 0.0000\
−0.2887 · π

![cyclopentadiene, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_17A.svg)**c** 17A · 2.0000\
−0.4119 · π

(d, e)

![cyclopentadiene, M08-SO (8,8), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_20A.svg)**e** 20A · 0.0002\
−0.2262 · π

![cyclopentadiene, M08-SO (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_18A.svg)**d** 18A · 1.9998\
−0.3177 · π

S2, T1, T2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_88_S2.py.txt)

(a, h)

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_22A.svg)**h** 22A · 0.0000\
−0.1162 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_16A.svg)**a** 16A · 2.0000\
−0.4712 · σ

(b, g)

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_21A.svg)**g** 21A · 0.0000\
−0.1486 · σ<sup>f</sup>

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_11A.svg)**b** 11A · 2.0000\
−0.6318 · σ

(c, f)

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_19A.svg)**f** 19A · 0.0000\
−0.2921 · π

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_17A.svg)**c** 17A · 2.0000\
−0.4052 · π

(d, e)

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_20A.svg)**e** 20A · 0.0001\
−0.2298 · π

![cyclopentadiene, M08-SO (8,8), S2 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/m08_88_S2_18A.svg)**d** 18A · 1.9999\
−0.3296 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22.py.txt)

(a, b)

![cyclopentadiene, ωB97X (2,2), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_19A.svg)**b** 19A · 0.0002\
−0.1578 · π

![cyclopentadiene, ωB97X (2,2), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_18A.svg)**a** 18A · 1.9998\
−0.3232 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22_S2.py.txt)

(a, b)

![cyclopentadiene, ωB97X (2,2), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_S2_19A.svg)**b** 19A · 0.0000\
−0.0973 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (2,2), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_S2_18A.svg)**a** 18A · 2.0000\
−0.3664 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22_T2.py.txt)

(a, b)

![cyclopentadiene, ωB97X (2,2), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_T2_19A.svg)**b** 19A · 0.0000\
−0.1501 · π

![cyclopentadiene, ωB97X (2,2), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_22_T2_17A.svg)**a** 17A · 2.0000\
−0.4128 · π

### ωB97X, (4,4)

S1, T1

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44.py.txt)

(a, d)

![cyclopentadiene, ωB97X (4,4), S1 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_20A.svg)**d** 20A · 0.0000\
−0.1441 · π

![cyclopentadiene, ωB97X (4,4), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_17A.svg)**a** 17A · 2.0000\
−0.4227 · π

(b, c)

![cyclopentadiene, ωB97X (4,4), S1 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_19A.svg)**c** 19A · 0.0001\
−0.1808 · π

![cyclopentadiene, ωB97X (4,4), S1 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_18A.svg)**b** 18A · 1.9999\
−0.3318 · π

S2

SA: PPS1, OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44_S2.py.txt)

(a, d)

![cyclopentadiene, ωB97X (4,4), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_S2_19A.svg)**d** 19A · 0.0000\
−0.2185 · π

![cyclopentadiene, ωB97X (4,4), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_S2_17A.svg)**a** 17A · 2.0000\
−0.4639 · π

(b, c)

![cyclopentadiene, ωB97X (4,4), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_S2_20A.svg)**c** 20A · 0.0000\
−0.0984 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (4,4), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_S2_18A.svg)**b** 18A · 2.0000\
−0.3743 · π

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44_T2.py.txt)

(a, d)

![cyclopentadiene, ωB97X (4,4), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_T2_20A.svg)**d** 20A · 0.0000\
−0.0732 · π

![cyclopentadiene, ωB97X (4,4), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_T2_17A.svg)**a** 17A · 2.0000\
−0.4127 · π

(b, c)

![cyclopentadiene, ωB97X (4,4), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_T2_19A.svg)**c** 19A · 0.0001\
−0.1599 · π

![cyclopentadiene, ωB97X (4,4), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_44_T2_18A.svg)**b** 18A · 1.9999\
−0.3258 · π

### ωB97X, (6,6)

**S1**

SA: PPS1, OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66.py.txt)

(a, f)

![cyclopentadiene, ωB97X (6,6), S1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_21A.svg)**f** 21A · 0.0000\
−0.1003 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (6,6), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_11A.svg)**a** 11A · 2.0000\
−0.6523 · σ

(b, e)

![cyclopentadiene, ωB97X (6,6), S1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_19A.svg)**e** 19A · 0.0000\
−0.2601 · π

![cyclopentadiene, ωB97X (6,6), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_17A.svg)**b** 17A · 2.0000\
−0.4333 · π

(c, d)

![cyclopentadiene, ωB97X (6,6), S1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_20A.svg)**d** 20A · 0.0002\
−0.2295 · π

![cyclopentadiene, ωB97X (6,6), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_18A.svg)**c** 18A · 1.9998\
−0.3508 · π

**S2**, **T1**

SA: PPS1, OSS18 (c→f); triplet configuration T_PPS18 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66_S2.py.txt)

(a, f)

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_21A.svg)**f** 21A · 0.0000\
−0.0965 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_11A.svg)**a** 11A · 2.0000\
−0.7020 · σ

(b, e)

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_20A.svg)**e** 20A · 0.0000\
−0.2454 · π

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_17A.svg)**b** 17A · 2.0000\
−0.4797 · π

(c, d)

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_19A.svg)**d** 19A · 0.0005\
−0.3292 · π

![cyclopentadiene, ωB97X (6,6), S2 T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_S2_18A.svg)**c** 18A · 1.9995\
−0.3911 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66_T2.py.txt)

(a, f)

![cyclopentadiene, ωB97X (6,6), T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_21A.svg)**f** 21A · 0.0000\
−0.0988 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_11A.svg)**a** 11A · 2.0000\
−0.6624 · σ

(b, e)

![cyclopentadiene, ωB97X (6,6), T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_20A.svg)**e** 20A · 0.0000\
−0.1019 · π

![cyclopentadiene, ωB97X (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_17A.svg)**b** 17A · 2.0000\
−0.4384 · π

(c, d)

![cyclopentadiene, ωB97X (6,6), T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_19A.svg)**d** 19A · 0.0002\
−0.1769 · π

![cyclopentadiene, ωB97X (6,6), T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_66_T2_18A.svg)**c** 18A · 1.9998\
−0.3470 · π

### ωB97X, (8,8)

S1, T1, **T2**

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_88.py.txt)

(a, h)

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_22A.svg)**h** 22A · 0.0000\
−0.1473 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_15A.svg)**a** 15A · 2.0000\
−0.5110 · σ

(b, g)

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_21A.svg)**g** 21A · 0.0000\
−0.1758 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_11A.svg)**b** 11A · 2.0000\
−0.6689 · σ

(c, f)

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_19A.svg)**f** 19A · 0.0000\
−0.3294 · π

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_17A.svg)**c** 17A · 2.0000\
−0.4414 · π

(d, e)

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_20A.svg)**e** 20A · 0.0002\
−0.2642 · π

![cyclopentadiene, ωB97X (8,8), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_18A.svg)**d** 18A · 1.9998\
−0.3653 · π

S2

SA: PPS1, OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_88_S2.py.txt)

(a, h)

![cyclopentadiene, ωB97X (8,8), S2, orbital 21A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_21A.svg)**h** 21A · 0.0000\
−0.1476 · π<sup>f</sup>

![cyclopentadiene, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_12A.svg)**a** 12A · 2.0000\
−0.6084 · π

(b, g)

![cyclopentadiene, ωB97X (8,8), S2, orbital 20A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_20A.svg)**g** 20A · 0.0000\
−0.1739 · σ

![cyclopentadiene, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_16A.svg)**b** 16A · 2.0000\
−0.5312 · σ

(c, f)

![cyclopentadiene, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_18A.svg)**f** 18A · 0.0000\
−0.3984 · π

![cyclopentadiene, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_17A.svg)**c** 17A · 2.0000\
−0.4694 · π

(d, e)

![cyclopentadiene, ωB97X (8,8), S2, orbital 22A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_22A.svg)**e** 22A · 0.0000\
−0.1242 · σ<sup>f</sup>

![cyclopentadiene, ωB97X (8,8), S2, orbital 19A](https://reksstudio.github.io/figures/quest/orb/quest3_cyclopentadiene/wb_88_S2_19A.svg)**d** 19A · 2.0000\
−0.3871 · π

[← cyanogen](https://reksstudio.github.io/main/results/quest/quest3-cyanogen/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyclopentadiene) · [cyclopropenethione →](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/index.md)

## Linked files

[inputs/quest/quest3_cyclopentadiene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_22_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44_S1.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_44.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_66.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_66_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_bh_88.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_22_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_44.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_66_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_88.py.txt)

[inputs/quest/quest3_cyclopentadiene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_m08_88_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_22_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_44_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66_S2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_66_T2.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_88.py.txt)

[inputs/quest/quest3_cyclopentadiene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyclopentadiene_wb_88_S2.py.txt)
