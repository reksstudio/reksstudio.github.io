# propynal — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-propynal/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# propynal

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![propynal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_propynal.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* O

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: A′′ 3.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 3.421 | −0.379 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.020 | +0.220 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.453 | −0.347 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.860** | **+0.060** | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.645 | −0.155 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.133 | +0.333 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.722 | −0.078 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **3.812** | **+0.012** | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.651 | −0.149 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 4.150 | +0.350 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.706 | −0.094 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **3.790** | **−0.010** | A′′ | n→π<sup>\*</sup> |

### S2 {#s2}

TBE: A′′ 5.54 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 4.831 | −0.709 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 6.845 | +1.305 | A′′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 5.368 | −0.172 | A′′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88-s2) | **5.377** | **−0.163** | A′′ | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.082 | −0.458 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 7.074 | +1.534 | A′′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 5.376 | −0.164 | A′′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-s2) | **5.617** | **+0.077** | A′′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.020 | −0.520 | A′′ | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 7.062 | +1.522 | A′′ | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.503** | **−0.037** | A′′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.473 | −0.067 | A′′ | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: A′′ 3.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 2.983 | −0.487 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 3.541 | +0.071 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 3.019 | −0.451 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **3.450** | **−0.021** | A′′ | n→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s1) | 3.332 | −0.138 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 3.795 | +0.325 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#m08-66) | 3.406 | −0.064 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88-t1) | **3.447** | **−0.023** | A′′ | n→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 3.208 | −0.262 | A′′ | n→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s1) | 3.677 | +0.207 | A′′ | n→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 3.267 | −0.203 | A′′ | n→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88-t1) | **3.483** | **+0.013** | A′′ | n→π<sup>\*</sup> |

### T2 {#t2}

TBE: A′ 4.47 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t2) | 4.221 | −0.248 | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 4.362 | −0.108 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66-s2) | 4.429 | −0.041 | A′ | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.466** | **−0.004** | A′ | π→π<sup>\*</sup> |
| M08-SO | [**(2,2)**](#m08-22) | **4.483** | **+0.013** | A′ | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-t2) | 4.566 | +0.096 | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-t2) | 4.574 | +0.104 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-t1) | 4.672 | +0.202 | A′ | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t2) | 4.398 | −0.072 | A′ | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **4.502** | **+0.032** | A′ | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-t2) | 4.504 | +0.034 | A′ | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88) | 4.579 | +0.109 | A′ | π→π<sup>\*</sup> |

## Active orbitals

SA-REKS orbitals of the calculations in the tables, slice 0.6 Å above the molecular plane; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; O coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: antisymmetric, symmetric with respect to the molecular plane.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22.py.txt)

(a, b)

![propynal, BH\&HLYP (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_15A.svg)**b** 15A · 0.0000\
−0.2290 · π

![propynal, BH\&HLYP (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_12A.svg)**a** 12A · 2.0000\
−0.4060 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22_S2.py.txt)

(a, b)

![propynal, BH\&HLYP (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_S2_15A.svg)**b** 15A · 0.0000\
−0.1925 · π

![propynal, BH\&HLYP (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4011 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22_T2.py.txt)

(a, b)

![propynal, BH\&HLYP (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_T2_15A.svg)**b** 15A · 0.0001\
−0.1676 · π

![propynal, BH\&HLYP (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_22_T2_13A.svg)**a** 13A · 1.9999\
−0.3868 · π

### BH\&HLYP, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_44.py.txt)

(a, d)

![propynal, BH\&HLYP (4,4), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_16A.svg)**d** 16A · 0.0000\
−0.1304 · σ

![propynal, BH\&HLYP (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_13A.svg)**a** 13A · 2.0000\
−0.3832 · π

(b, c)

![propynal, BH\&HLYP (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_15A.svg)**c** 15A · 0.0000\
−0.2441 · π

![propynal, BH\&HLYP (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_12A.svg)**b** 12A · 2.0000\
−0.3958 · σ

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_44_T2.py.txt)

(a, d)

![propynal, BH\&HLYP (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_T2_16A.svg)**d** 16A · 0.0000\
−0.0799 · π

![propynal, BH\&HLYP (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_T2_11A.svg)**a** 11A · 2.0000\
−0.5041 · π

(b, c)

![propynal, BH\&HLYP (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_T2_15A.svg)**c** 15A · 0.0000\
−0.1783 · π

![propynal, BH\&HLYP (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_44_T2_12A.svg)**b** 12A · 2.0000\
−0.4240 · π

### BH\&HLYP, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_66.py.txt)

(a, f)

![propynal, BH\&HLYP (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_15A.svg)**f** 15A · 0.0000\
−0.2419 · π

![propynal, BH\&HLYP (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_12A.svg)**a** 12A · 2.0000\
−0.4054 · σ

(b, e)

![propynal, BH\&HLYP (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_16A.svg)**e** 16A · 0.0010\
−0.1855 · σ

![propynal, BH\&HLYP (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_14A.svg)**b** 14A · 1.9990\
−0.3830 · σ

(c, d)

![propynal, BH\&HLYP (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_17A.svg)**d** 17A · 0.0001\
−0.1161 · π

![propynal, BH\&HLYP (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_13A.svg)**c** 13A · 1.9999\
−0.3923 · π

S2, T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_66_S2.py.txt)

(a, f)

![propynal, BH\&HLYP (6,6), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_17A.svg)**f** 17A · 0.0000\
−0.0663 · π

![propynal, BH\&HLYP (6,6), S2 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_11A.svg)**a** 11A · 2.0000\
−0.4989 · π

(b, e)

![propynal, BH\&HLYP (6,6), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_16A.svg)**e** 16A · 0.0000\
−0.1148 · σ

![propynal, BH\&HLYP (6,6), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_13A.svg)**b** 13A · 2.0000\
−0.4022 · σ

(c, d)

![propynal, BH\&HLYP (6,6), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_15A.svg)**d** 15A · 0.0002\
−0.1905 · π

![propynal, BH\&HLYP (6,6), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_66_S2_12A.svg)**c** 12A · 1.9998\
−0.4026 · π

### BH\&HLYP, (8,8)

**S1**, **T1**, **T2**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS85 (a→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_88.py.txt)

(a, h)

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_17A.svg)**h** 17A · 0.0000\
−0.1110 · σ<sup>f</sup>

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_13A.svg)**a** 13A · 2.0000\
−0.4047 · σ

(b, g)

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_18A.svg)**g** 18A · 0.0000\
−0.0765 · π

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_11A.svg)**b** 11A · 2.0000\
−0.5119 · π

(c, f)

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_16A.svg)**f** 16A · 0.0000\
−0.1340 · σ<sup>f</sup>

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_14A.svg)**c** 14A · 2.0000\
−0.4046 · σ

(d, e)

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_15A.svg)**e** 15A · 0.0002\
−0.2055 · π

![propynal, BH\&HLYP (8,8), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_12A.svg)**d** 12A · 1.9998\
−0.4113 · π

**S2**

SA: PPS1, OSS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_88_S2.py.txt)

(a, h)

![propynal, BH\&HLYP (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1022 · σ<sup>f</sup>

![propynal, BH\&HLYP (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_12A.svg)**a** 12A · 2.0000\
−0.4249 · σ

(b, g)

![propynal, BH\&HLYP (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_16A.svg)**g** 16A · 0.0000\
−0.2768 · π

![propynal, BH\&HLYP (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_11A.svg)**b** 11A · 2.0000\
−0.5215 · π

(c, f)

![propynal, BH\&HLYP (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_17A.svg)**f** 17A · 0.0002\
−0.2448 · σ

![propynal, BH\&HLYP (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_14A.svg)**c** 14A · 1.9998\
−0.4181 · σ

(d, e)

![propynal, BH\&HLYP (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_15A.svg)**e** 15A · 0.0008\
−0.2808 · π

![propynal, BH\&HLYP (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/bh_88_S2_13A.svg)**d** 13A · 1.9992\
−0.4190 · π

### M08-SO, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22_S1.py.txt)

(a, b)

![propynal, M08-SO (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_S1_15A.svg)**b** 15A · 0.0000\
−0.2356 · π

![propynal, M08-SO (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_S1_12A.svg)**a** 12A · 2.0000\
−0.4061 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22_S2.py.txt)

(a, b)

![propynal, M08-SO (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_S2_15A.svg)**b** 15A · 0.0000\
−0.2008 · π

![propynal, M08-SO (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4066 · σ

**T2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22.py.txt)

(a, b)

![propynal, M08-SO (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_15A.svg)**b** 15A · 0.0000\
−0.1813 · π

![propynal, M08-SO (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_22_13A.svg)**a** 13A · 2.0000\
−0.3948 · π

### M08-SO, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_44.py.txt)

(a, d)

![propynal, M08-SO (4,4), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_16A.svg)**d** 16A · 0.0000\
−0.1399 · σ

![propynal, M08-SO (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_13A.svg)**a** 13A · 2.0000\
−0.3909 · π

(b, c)

![propynal, M08-SO (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_15A.svg)**c** 15A · 0.0000\
−0.2498 · π

![propynal, M08-SO (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_12A.svg)**b** 12A · 2.0000\
−0.4000 · σ

T2

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_44_T2.py.txt)

(a, d)

![propynal, M08-SO (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_T2_16A.svg)**d** 16A · 0.0000\
−0.0934 · π

![propynal, M08-SO (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_T2_11A.svg)**a** 11A · 2.0000\
−0.5110 · π

(b, c)

![propynal, M08-SO (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_T2_15A.svg)**c** 15A · 0.0000\
−0.1943 · π

![propynal, M08-SO (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_44_T2_12A.svg)**b** 12A · 2.0000\
−0.4311 · π

### M08-SO, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66.py.txt)

(a, f)

![propynal, M08-SO (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_15A.svg)**f** 15A · 0.0000\
−0.2491 · π

![propynal, M08-SO (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_12A.svg)**a** 12A · 2.0000\
−0.4067 · σ

(b, e)

![propynal, M08-SO (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_16A.svg)**e** 16A · 0.0002\
−0.1990 · σ

![propynal, M08-SO (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_14A.svg)**b** 14A · 1.9998\
−0.3944 · σ

(c, d)

![propynal, M08-SO (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_17A.svg)**d** 17A · 0.0000\
−0.1298 · π

![propynal, M08-SO (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_13A.svg)**c** 13A · 2.0000\
−0.4024 · π

S2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d); triplet configuration T_PPS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66_S2.py.txt)

(a, f)

![propynal, M08-SO (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_17A.svg)**f** 17A · 0.0000\
−0.0834 · π

![propynal, M08-SO (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_11A.svg)**a** 11A · 2.0000\
−0.5101 · π

(b, e)

![propynal, M08-SO (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_16A.svg)**e** 16A · 0.0000\
−0.1258 · σ

![propynal, M08-SO (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_13A.svg)**b** 13A · 2.0000\
−0.4086 · σ

(c, d)

![propynal, M08-SO (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_15A.svg)**d** 15A · 0.0001\
−0.2033 · π

![propynal, M08-SO (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_S2_12A.svg)**c** 12A · 1.9999\
−0.4130 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66_T2.py.txt)

(a, f)

![propynal, M08-SO (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_17A.svg)**f** 17A · 0.0000\
−0.0885 · π

![propynal, M08-SO (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_11A.svg)**a** 11A · 2.0000\
−0.5105 · π

(b, e)

![propynal, M08-SO (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_16A.svg)**e** 16A · 0.0000\
−0.1326 · σ

![propynal, M08-SO (6,6), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_14A.svg)**b** 14A · 2.0000\
−0.4071 · σ

(c, d)

![propynal, M08-SO (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_15A.svg)**d** 15A · 0.0000\
−0.1997 · π

![propynal, M08-SO (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_66_T2_12A.svg)**c** 12A · 2.0000\
−0.4137 · π

### M08-SO, (8,8)

**S1**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88.py.txt)

(a, h)

![propynal, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_17A.svg)**h** 17A · 0.0000\
−0.1254 · σ<sup>f</sup>

![propynal, M08-SO (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_13A.svg)**a** 13A · 2.0000\
−0.4189 · σ

(b, g)

![propynal, M08-SO (8,8), S1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_18A.svg)**g** 18A · 0.0000\
−0.0989 · π

![propynal, M08-SO (8,8), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_11A.svg)**b** 11A · 2.0000\
−0.5286 · π

(c, f)

![propynal, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_16A.svg)**f** 16A · 0.0000\
−0.1456 · σ<sup>f</sup>

![propynal, M08-SO (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_14A.svg)**c** 14A · 2.0000\
−0.4162 · σ

(d, e)

![propynal, M08-SO (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_15A.svg)**e** 15A · 0.0001\
−0.2214 · π

![propynal, M08-SO (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_12A.svg)**d** 12A · 1.9999\
−0.4252 · π

**S2**

SA: PPS1, OSS3 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88_S2.py.txt)

(a, h)

![propynal, M08-SO (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_17A.svg)**h** 17A · 0.0000\
−0.2272 · σ

![propynal, M08-SO (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_12A.svg)**a** 12A · 2.0000\
−0.4413 · σ

(b, g)

![propynal, M08-SO (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_18A.svg)**g** 18A · 0.0000\
−0.1433 · σ<sup>f</sup>

![propynal, M08-SO (8,8), S2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5929 · σ

(c, f)

![propynal, M08-SO (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_15A.svg)**f** 15A · 0.0000\
−0.2694 · π

![propynal, M08-SO (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_14A.svg)**c** 14A · 2.0000\
−0.4269 · σ

(d, e)

![propynal, M08-SO (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_16A.svg)**e** 16A · 0.0000\
−0.2632 · π

![propynal, M08-SO (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_S2_13A.svg)**d** 13A · 2.0000\
−0.4390 · π

**T1**, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS85 (a→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88_T1.py.txt)

(a, h)

![propynal, M08-SO (8,8), T1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_17A.svg)**h** 17A · 0.0000\
−0.1241 · σ<sup>f</sup>

![propynal, M08-SO (8,8), T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_13A.svg)**a** 13A · 2.0000\
−0.4135 · σ

(b, g)

![propynal, M08-SO (8,8), T1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_18A.svg)**g** 18A · 0.0000\
−0.0961 · π

![propynal, M08-SO (8,8), T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_11A.svg)**b** 11A · 2.0000\
−0.5237 · π

(c, f)

![propynal, M08-SO (8,8), T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_16A.svg)**f** 16A · 0.0000\
−0.1452 · σ<sup>f</sup>

![propynal, M08-SO (8,8), T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_14A.svg)**c** 14A · 2.0000\
−0.4118 · σ

(d, e)

![propynal, M08-SO (8,8), T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_15A.svg)**e** 15A · 0.0001\
−0.2165 · π

![propynal, M08-SO (8,8), T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/m08_88_T1_12A.svg)**d** 12A · 1.9999\
−0.4214 · π

### ωB97X, (2,2)

S1, T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22.py.txt)

(a, b)

![propynal, ωB97X (2,2), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_15A.svg)**b** 15A · 0.0000\
−0.2671 · π

![propynal, ωB97X (2,2), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_12A.svg)**a** 12A · 2.0000\
−0.4305 · σ

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22_S2.py.txt)

(a, b)

![propynal, ωB97X (2,2), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_S2_15A.svg)**b** 15A · 0.0000\
−0.2339 · π

![propynal, ωB97X (2,2), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4495 · σ

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22_T2.py.txt)

(a, b)

![propynal, ωB97X (2,2), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_T2_15A.svg)**b** 15A · 0.0001\
−0.2123 · π

![propynal, ωB97X (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_22_T2_13A.svg)**a** 13A · 1.9999\
−0.4330 · π

### ωB97X, (4,4)

S1, S2, T1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_44_S1.py.txt)

(a, d)

![propynal, ωB97X (4,4), S1 S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_S1_16A.svg)**d** 16A · 0.0000\
−0.1715 · σ

![propynal, ωB97X (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_S1_12A.svg)**a** 12A · 2.0000\
−0.4310 · π

(b, c)

![propynal, ωB97X (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_S1_15A.svg)**c** 15A · 0.0000\
−0.2803 · π

![propynal, ωB97X (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_S1_13A.svg)**b** 13A · 2.0000\
−0.4229 · σ

**T2**

SA: PPS1, OSS1 (a→d), OSS3 (a→c), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_44.py.txt)

(a, d)

![propynal, ωB97X (4,4), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_16A.svg)**d** 16A · 0.0000\
−0.1026 · π

![propynal, ωB97X (4,4), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_11A.svg)**a** 11A · 2.0000\
−0.5418 · π

(b, c)

![propynal, ωB97X (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_15A.svg)**c** 15A · 0.0000\
−0.2298 · π

![propynal, ωB97X (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_44_12A.svg)**b** 12A · 2.0000\
−0.4582 · π

### ωB97X, (6,6)

S1, T1

SA: PPS1, OSS1 (a→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66_S1.py.txt)

(a, f)

![propynal, ωB97X (6,6), S1 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_15A.svg)**f** 15A · 0.0000\
−0.2797 · π

![propynal, ωB97X (6,6), S1 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_13A.svg)**a** 13A · 2.0000\
−0.4306 · σ

(b, e)

![propynal, ωB97X (6,6), S1 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_16A.svg)**e** 16A · 0.0004\
−0.2276 · σ

![propynal, ωB97X (6,6), S1 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_14A.svg)**b** 14A · 1.9996\
−0.4305 · σ

(c, d)

![propynal, ωB97X (6,6), S1 T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_17A.svg)**d** 17A · 0.0000\
−0.1572 · π

![propynal, ωB97X (6,6), S1 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_S1_12A.svg)**c** 12A · 2.0000\
−0.4381 · π

**S2**

SA: PPS1, OSS5 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66.py.txt)

(a, f)

![propynal, ωB97X (6,6), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_17A.svg)**f** 17A · 0.0000\
−0.1863 · π

![propynal, ωB97X (6,6), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_11A.svg)**a** 11A · 2.0000\
−0.5443 · π

(b, e)

![propynal, ωB97X (6,6), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_16A.svg)**e** 16A · 0.0004\
−0.2092 · σ

![propynal, ωB97X (6,6), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_12A.svg)**b** 12A · 1.9996\
−0.4533 · σ

(c, d)

![propynal, ωB97X (6,6), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_15A.svg)**d** 15A · 0.0004\
−0.2686 · π

![propynal, ωB97X (6,6), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_13A.svg)**c** 13A · 1.9996\
−0.4502 · π

T2

SA: PPS1, OSS1 (a→f), OSS16 (a→d), OSS2 (b→e), OSS5 (b→d), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66_T2.py.txt)

(a, f)

![propynal, ωB97X (6,6), T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_17A.svg)**f** 17A · 0.0000\
−0.1043 · π

![propynal, ωB97X (6,6), T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_11A.svg)**a** 11A · 2.0000\
−0.5428 · π

(b, e)

![propynal, ωB97X (6,6), T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_16A.svg)**e** 16A · 0.0000\
−0.1569 · σ

![propynal, ωB97X (6,6), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_13A.svg)**b** 13A · 2.0000\
−0.4375 · σ

(c, d)

![propynal, ωB97X (6,6), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_15A.svg)**d** 15A · 0.0001\
−0.2313 · π

![propynal, ωB97X (6,6), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_66_T2_12A.svg)**c** 12A · 1.9999\
−0.4436 · π

### ωB97X, (8,8)

**S1**, T2

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS85 (a→e), T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88.py.txt)

(a, h)

![propynal, ωB97X (8,8), S1 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_17A.svg)**h** 17A · 0.0000\
−0.1446 · σ<sup>f</sup>

![propynal, ωB97X (8,8), S1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_13A.svg)**a** 13A · 2.0000\
−0.4417 · σ

(b, g)

![propynal, ωB97X (8,8), S1 T2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_18A.svg)**g** 18A · 0.0000\
−0.1178 · π

![propynal, ωB97X (8,8), S1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_11A.svg)**b** 11A · 2.0000\
−0.5570 · π

(c, f)

![propynal, ωB97X (8,8), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_16A.svg)**f** 16A · 0.0000\
−0.1619 · σ<sup>f</sup>

![propynal, ωB97X (8,8), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_14A.svg)**c** 14A · 2.0000\
−0.4407 · σ

(d, e)

![propynal, ωB97X (8,8), S1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_15A.svg)**e** 15A · 0.0001\
−0.2490 · π

![propynal, ωB97X (8,8), S1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_12A.svg)**d** 12A · 1.9999\
−0.4531 · π

S2

SA: PPS1, OSS7 (c→e); triplet configuration T_PPS7 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88_S2.py.txt)

(a, h)

![propynal, ωB97X (8,8), S2, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_18A.svg)**h** 18A · 0.0000\
−0.1301 · σ

![propynal, ωB97X (8,8), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_14A.svg)**a** 14A · 2.0000\
−0.4550 · σ

(b, g)

![propynal, ωB97X (8,8), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_15A.svg)**g** 15A · 0.0000\
−0.3178 · π

![propynal, ωB97X (8,8), S2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_11A.svg)**b** 11A · 2.0000\
−0.5503 · π

(c, f)

![propynal, ωB97X (8,8), S2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_16A.svg)**f** 16A · 0.0002\
−0.2905 · σ

![propynal, ωB97X (8,8), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_12A.svg)**c** 12A · 1.9998\
−0.4696 · σ

(d, e)

![propynal, ωB97X (8,8), S2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_17A.svg)**e** 17A · 0.0004\
−0.2878 · π

![propynal, ωB97X (8,8), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_S2_13A.svg)**d** 13A · 1.9996\
−0.4564 · π

**T1**

SA: PPS1, OSS1 (a→h), OSS85 (a→e), OSS2 (b→g), OSS22 (b→e), OSS3 (c→f), OSS7 (c→e), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88_T1.py.txt)

(a, h)

![propynal, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_17A.svg)**h** 17A · 0.0000\
−0.1462 · σ<sup>f</sup>

![propynal, ωB97X (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_13A.svg)**a** 13A · 2.0000\
−0.4471 · σ

(b, g)

![propynal, ωB97X (8,8), T1, orbital 18A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_18A.svg)**g** 18A · 0.0000\
−0.1200 · π

![propynal, ωB97X (8,8), T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_11A.svg)**b** 11A · 2.0000\
−0.5623 · π

(c, f)

![propynal, ωB97X (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_16A.svg)**f** 16A · 0.0000\
−0.1623 · σ<sup>f</sup>

![propynal, ωB97X (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_14A.svg)**c** 14A · 2.0000\
−0.4448 · σ

(d, e)

![propynal, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_15A.svg)**e** 15A · 0.0001\
−0.2537 · π

![propynal, ωB97X (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_propynal/wb_88_T1_12A.svg)**d** 12A · 1.9999\
−0.4570 · π

[← methylenecyclopropene](https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-propynal) · [pyrazine →](https://reksstudio.github.io/main/results/quest/quest3-pyrazine/index.md)

## Linked files

[inputs/quest/quest3_propynal_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22.py.txt)

[inputs/quest/quest3_propynal_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22_S2.py.txt)

[inputs/quest/quest3_propynal_bh_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_22_T2.py.txt)

[inputs/quest/quest3_propynal_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_44.py.txt)

[inputs/quest/quest3_propynal_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_44_T2.py.txt)

[inputs/quest/quest3_propynal_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_66.py.txt)

[inputs/quest/quest3_propynal_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_66_S2.py.txt)

[inputs/quest/quest3_propynal_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_88.py.txt)

[inputs/quest/quest3_propynal_bh_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_bh_88_S2.py.txt)

[inputs/quest/quest3_propynal_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22_S1.py.txt)

[inputs/quest/quest3_propynal_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22_S2.py.txt)

[inputs/quest/quest3_propynal_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_22.py.txt)

[inputs/quest/quest3_propynal_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_44.py.txt)

[inputs/quest/quest3_propynal_m08_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_44_T2.py.txt)

[inputs/quest/quest3_propynal_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66.py.txt)

[inputs/quest/quest3_propynal_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66_S2.py.txt)

[inputs/quest/quest3_propynal_m08_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_66_T2.py.txt)

[inputs/quest/quest3_propynal_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88.py.txt)

[inputs/quest/quest3_propynal_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88_S2.py.txt)

[inputs/quest/quest3_propynal_m08_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_m08_88_T1.py.txt)

[inputs/quest/quest3_propynal_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22.py.txt)

[inputs/quest/quest3_propynal_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22_S2.py.txt)

[inputs/quest/quest3_propynal_wb_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_22_T2.py.txt)

[inputs/quest/quest3_propynal_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_44_S1.py.txt)

[inputs/quest/quest3_propynal_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_44.py.txt)

[inputs/quest/quest3_propynal_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66_S1.py.txt)

[inputs/quest/quest3_propynal_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66.py.txt)

[inputs/quest/quest3_propynal_wb_66_T2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_66_T2.py.txt)

[inputs/quest/quest3_propynal_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88.py.txt)

[inputs/quest/quest3_propynal_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88_S2.py.txt)

[inputs/quest/quest3_propynal_wb_88_T1.py](https://reksstudio.github.io/inputs/quest/quest3_propynal_wb_88_T1.py.txt)
