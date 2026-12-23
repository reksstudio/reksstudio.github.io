# cyanoacetylene — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# cyanoacetylene

QUEST3: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2, T1, T2: order in the TBE list of QUEST3.

[S1](#s1) · [S2](#s2) · [T1](#t1) · [T2](#t2) · [Orbitals](#orbitals)

![cyanoacetylene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanoacetylene.svg)

Computed geometry: explicit hydrogens, no bond orders.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state.

### S1 {#s1}

TBE: Σ<sup>−</sup> 5.80 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22) | 5.275 | −0.525 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.655 | −0.145 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.785** | **−0.014** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 5.755 | −0.045 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22) | 5.546 | −0.254 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 5.894 | +0.094 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66) | **5.824** | **+0.024** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s1) | 5.708 | −0.092 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22) | 5.485 | −0.315 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44) | **5.794** | **−0.006** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 5.767 | −0.033 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s1) | 5.725 | −0.075 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |

### S2 {#s2}

TBE: Δ 6.07 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.275 | −0.795 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 5.442 | −0.628 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.593** | **−0.477** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 5.421 | −0.649 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-s2) | 5.546 | −0.524 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44-s2) | 5.967 | −0.103 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#m08-66-s2) | **6.037** | **−0.033** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.992 | −0.079 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.485 | −0.585 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-s2) | 5.636 | −0.434 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#wb-66) | **5.961** | **−0.109** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.536 | −0.534 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T1 {#t1}

TBE: Σ<sup>+</sup> 4.44 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-t1) | 4.720 | +0.280 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44) | 4.537 | +0.097 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#bh-66) | 4.645 | +0.205 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#bh-88) | **4.528** | **+0.088** | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t1) | 4.996 | +0.556 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#m08-44) | 4.844 | +0.404 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 4.926 | +0.486 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#m08-88) | **4.523** | **+0.083** | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-t1) | 4.885 | +0.445 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#wb-44-t1) | 4.710 | +0.270 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66) | 4.794 | +0.354 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(8,8)**](#wb-88) | **4.442** | **+0.002** | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |

### T2 {#t2}

TBE: Δ 5.21 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character |
| - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s2) | 5.030 | −0.179 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(4,4)](#bh-44-t2) | 5.083 | −0.127 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(6,6)**](#bh-66) | **5.239** | **+0.029** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#bh-88-s1) | 5.042 | −0.168 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| M08-SO | [(2,2)](#m08-22-t2) | 4.996 | −0.214 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(4,4)**](#m08-44) | **5.206** | **−0.004** | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#m08-66-s2) | 5.245 | +0.035 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#m08-88-s2) | 5.173 | −0.037 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| ωB97X | [(2,2)](#wb-22-s2) | 5.187 | −0.023 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [**(4,4)**](#wb-44-t2) | **5.213** | **+0.003** | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(6,6)](#wb-66-s1) | 5.231 | +0.021 | A<sub>1</sub><sup>a</sup> | π→π<sup>\*</sup> |
| | [(8,8)](#wb-88-s2) | 5.155 | −0.055 | A<sub>2</sub><sup>a</sup> | π→π<sup>\*</sup> |

<sup>a</sup> SSR irrep in the abelian subgroup, consistent with the TBE irrep by the correlation C<sub>∞v</sub> → C<sub>2v</sub>.

## Active orbitals

SA-REKS orbitals of the calculations in the tables, linear molecule: slice in a plane through the axis, turned per orbital to its largest lobe; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>; π, σ: symmetry about the molecular axis.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22.py.txt)

(a, b)

![cyanoacetylene, BH\&HLYP (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_14A.svg)**b** 14A · 0.0000\
−0.1800 · π

![cyanoacetylene, BH\&HLYP (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_12A.svg)**a** 12A · 2.0000\
−0.3853 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22_S2.py.txt)

(a, b)

![cyanoacetylene, BH\&HLYP (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_S2_14A.svg)**b** 14A · 0.0000\
−0.1800 · π

![cyanoacetylene, BH\&HLYP (2,2), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_S2_12A.svg)**a** 12A · 2.0000\
−0.3853 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22_T1.py.txt)

(a, b)

![cyanoacetylene, BH\&HLYP (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_T1_14A.svg)**b** 14A · 0.0003\
−0.1529 · π

![cyanoacetylene, BH\&HLYP (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_22_T1_13A.svg)**a** 13A · 1.9997\
−0.3799 · π

### BH\&HLYP, (4,4)

S1, S2, T1

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_44.py.txt)

(a, d)

![cyanoacetylene, BH\&HLYP (4,4), S1 S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_14A.svg)**d** 14A · 0.0010\
−0.2121 · π

![cyanoacetylene, BH\&HLYP (4,4), S1 S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_12A.svg)**a** 12A · 1.9990\
−0.3962 · π

(b, c)

![cyanoacetylene, BH\&HLYP (4,4), S1 S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_15A.svg)**c** 15A · 0.0008\
−0.1921 · π

![cyanoacetylene, BH\&HLYP (4,4), S1 S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_13A.svg)**b** 13A · 1.9992\
−0.3923 · π

T2

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_44_T2.py.txt)

(a, d)

![cyanoacetylene, BH\&HLYP (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_T2_15A.svg)**d** 15A · 0.0003\
−0.1588 · π

![cyanoacetylene, BH\&HLYP (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_T2_13A.svg)**a** 13A · 1.9997\
−0.3844 · π

(b, c)

![cyanoacetylene, BH\&HLYP (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_T2_14A.svg)**c** 14A · 0.0003\
−0.1588 · π

![cyanoacetylene, BH\&HLYP (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_44_T2_12A.svg)**b** 12A · 1.9997\
−0.3844 · π

### BH\&HLYP, (6,6)

**S1**, **S2**, T1, **T2**

SA: PPS1, OSS5 (b→d), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_66.py.txt)

(a, f)

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_16A.svg)**f** 16A · 0.0000\
−0.0897 · σ<sup>f</sup>

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_9A.svg)**a** 9A · 2.0000\
−0.4936 · σ

(b, e)

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_14A.svg)**e** 14A · 0.0004\
−0.2496 · π

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_12A.svg)**b** 12A · 1.9996\
−0.4161 · π

(c, d)

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_15A.svg)**d** 15A · 0.0004\
−0.2496 · π

![cyanoacetylene, BH\&HLYP (6,6), S1 S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_66_13A.svg)**c** 13A · 1.9996\
−0.4161 · π

### BH\&HLYP, (8,8)

S1, S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_88_S1.py.txt)

(a, h)

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_16A.svg)**h** 16A · 0.0000\
−0.0678 · π

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_10A.svg)**a** 10A · 2.0000\
−0.5115 · π

(b, g)

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_17A.svg)**g** 17A · 0.0000\
−0.0612 · π

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_11A.svg)**b** 11A · 2.0000\
−0.5084 · π

(c, f)

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_15A.svg)**f** 15A · 0.0002\
−0.1894 · π

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_12A.svg)**c** 12A · 1.9998\
−0.4209 · π

(d, e)

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_14A.svg)**e** 14A · 0.0004\
−0.2580 · π

![cyanoacetylene, BH\&HLYP (8,8), S1 S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_S1_13A.svg)**d** 13A · 1.9996\
−0.4139 · π

**T1**

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_88.py.txt)

(a, h)

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_16A.svg)**h** 16A · 0.0000\
−0.0665 · π

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_10A.svg)**a** 10A · 2.0000\
−0.5045 · π

(b, g)

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_17A.svg)**g** 17A · 0.0000\
−0.0651 · π

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_11A.svg)**b** 11A · 2.0000\
−0.5007 · π

(c, f)

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_15A.svg)**f** 15A · 0.0003\
−0.1898 · π

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_12A.svg)**c** 12A · 1.9997\
−0.4148 · π

(d, e)

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_14A.svg)**e** 14A · 0.0003\
−0.2292 · π

![cyanoacetylene, BH\&HLYP (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/bh_88_13A.svg)**d** 13A · 1.9997\
−0.4094 · π

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22.py.txt)

(a, b)

![cyanoacetylene, M08-SO (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_14A.svg)**b** 14A · 0.0000\
−0.1868 · π

![cyanoacetylene, M08-SO (2,2), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_13A.svg)**a** 13A · 2.0000\
−0.3931 · π

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_S2.py.txt)

(a, b)

![cyanoacetylene, M08-SO (2,2), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_S2_14A.svg)**b** 14A · 0.0000\
−0.1868 · π

![cyanoacetylene, M08-SO (2,2), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_S2_13A.svg)**a** 13A · 2.0000\
−0.3931 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_T1.py.txt)

(a, b)

![cyanoacetylene, M08-SO (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_T1_14A.svg)**b** 14A · 0.0001\
−0.1657 · π

![cyanoacetylene, M08-SO (2,2), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_T1_13A.svg)**a** 13A · 1.9999\
−0.3889 · π

T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_T2.py.txt)

(a, b)

![cyanoacetylene, M08-SO (2,2), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_T2_14A.svg)**b** 14A · 0.0001\
−0.1657 · π

![cyanoacetylene, M08-SO (2,2), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_22_T2_13A.svg)**a** 13A · 1.9999\
−0.3889 · π

### M08-SO, (4,4)

S1, T1, **T2**

SA: PPS1, OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_44.py.txt)

(a, d)

![cyanoacetylene, M08-SO (4,4), S1 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_15A.svg)**d** 15A · 0.0002\
−0.1998 · π

![cyanoacetylene, M08-SO (4,4), S1 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_13A.svg)**a** 13A · 1.9998\
−0.4034 · π

(b, c)

![cyanoacetylene, M08-SO (4,4), S1 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_14A.svg)**c** 14A · 0.0002\
−0.1998 · π

![cyanoacetylene, M08-SO (4,4), S1 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_12A.svg)**b** 12A · 1.9998\
−0.4034 · π

S2

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_44_S2.py.txt)

(a, d)

![cyanoacetylene, M08-SO (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_S2_14A.svg)**d** 14A · 0.0002\
−0.2226 · π

![cyanoacetylene, M08-SO (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_S2_13A.svg)**a** 13A · 1.9998\
−0.4046 · π

(b, c)

![cyanoacetylene, M08-SO (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_S2_15A.svg)**c** 15A · 0.0002\
−0.1996 · π

![cyanoacetylene, M08-SO (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_44_S2_12A.svg)**b** 12A · 1.9998\
−0.4050 · π

### M08-SO, (6,6)

**S1**

SA: PPS1, OSS2 (b→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_66.py.txt)

(a, f)

![cyanoacetylene, M08-SO (6,6), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_16A.svg)**f** 16A · 0.0000\
−0.1006 · σ<sup>f</sup>

![cyanoacetylene, M08-SO (6,6), S1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_11A.svg)**a** 11A · 2.0000\
−0.4931 · σ

(b, e)

![cyanoacetylene, M08-SO (6,6), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_15A.svg)**e** 15A · 0.0000\
−0.2330 · π

![cyanoacetylene, M08-SO (6,6), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_12A.svg)**b** 12A · 2.0000\
−0.4174 · π

(c, d)

![cyanoacetylene, M08-SO (6,6), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_14A.svg)**d** 14A · 0.0000\
−0.2330 · π

![cyanoacetylene, M08-SO (6,6), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_13A.svg)**c** 13A · 2.0000\
−0.4174 · π

**S2**, T1, T2

SA: PPS1, OSS5 (b→d), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_66_S2.py.txt)

(a, f)

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_16A.svg)**f** 16A · 0.0000\
−0.1011 · σ<sup>f</sup>

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_11A.svg)**a** 11A · 2.0000\
−0.4896 · σ

(b, e)

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_15A.svg)**e** 15A · 0.0001\
−0.2575 · π

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_12A.svg)**b** 12A · 1.9999\
−0.4265 · π

(c, d)

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_14A.svg)**d** 14A · 0.0001\
−0.2575 · π

![cyanoacetylene, M08-SO (6,6), S2 T1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_66_S2_13A.svg)**c** 13A · 1.9999\
−0.4265 · π

### M08-SO, (8,8)

S1

SA: PPS1, OSS3 (c→f), OSS4 (d→e), OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88_S1.py.txt)

(a, h)

![cyanoacetylene, M08-SO (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_17A.svg)**h** 17A · 0.0000\
−0.1223 · π

![cyanoacetylene, M08-SO (8,8), S1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_10A.svg)**a** 10A · 2.0000\
−0.4935 · π

(b, g)

![cyanoacetylene, M08-SO (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_16A.svg)**g** 16A · 0.0000\
−0.1224 · π

![cyanoacetylene, M08-SO (8,8), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_9A.svg)**b** 9A · 2.0000\
−0.4935 · π

(c, f)

![cyanoacetylene, M08-SO (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_15A.svg)**f** 15A · 0.0001\
−0.1972 · π

![cyanoacetylene, M08-SO (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_13A.svg)**c** 13A · 1.9999\
−0.4021 · π

(d, e)

![cyanoacetylene, M08-SO (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_14A.svg)**e** 14A · 0.0001\
−0.1972 · π

![cyanoacetylene, M08-SO (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S1_12A.svg)**d** 12A · 1.9999\
−0.4021 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88_S2.py.txt)

(a, h)

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_16A.svg)**h** 16A · 0.0000\
−0.0812 · π

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_10A.svg)**a** 10A · 2.0000\
−0.5188 · π

(b, g)

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_17A.svg)**g** 17A · 0.0000\
−0.0735 · π

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_11A.svg)**b** 11A · 2.0000\
−0.5151 · π

(c, f)

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_15A.svg)**f** 15A · 0.0000\
−0.1982 · π

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_12A.svg)**c** 12A · 2.0000\
−0.4271 · π

(d, e)

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_14A.svg)**e** 14A · 0.0001\
−0.2609 · π

![cyanoacetylene, M08-SO (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_S2_13A.svg)**d** 13A · 1.9999\
−0.4211 · π

**T1**

SA: PPS1, OSS3 (c→f), OSS4 (d→e), OSS7 (c→e), OSS8 (d→f); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88.py.txt)

(a, h)

![cyanoacetylene, M08-SO (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_17A.svg)**h** 17A · 0.0000\
−0.1220 · π

![cyanoacetylene, M08-SO (8,8), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_10A.svg)**a** 10A · 2.0000\
−0.4895 · π

(b, g)

![cyanoacetylene, M08-SO (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_16A.svg)**g** 16A · 0.0000\
−0.1220 · π

![cyanoacetylene, M08-SO (8,8), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_9A.svg)**b** 9A · 2.0000\
−0.4895 · π

(c, f)

![cyanoacetylene, M08-SO (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_15A.svg)**f** 15A · 0.0001\
−0.1977 · π

![cyanoacetylene, M08-SO (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_13A.svg)**c** 13A · 1.9999\
−0.4042 · π

(d, e)

![cyanoacetylene, M08-SO (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_14A.svg)**e** 14A · 0.0001\
−0.1977 · π

![cyanoacetylene, M08-SO (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/m08_88_12A.svg)**d** 12A · 1.9999\
−0.4042 · π

### ωB97X, (2,2)

S1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22.py.txt)

(a, b)

![cyanoacetylene, ωB97X (2,2), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_14A.svg)**b** 14A · 0.0000\
−0.2208 · π

![cyanoacetylene, ωB97X (2,2), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_12A.svg)**a** 12A · 2.0000\
−0.4323 · π

S2, T2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22_S2.py.txt)

(a, b)

![cyanoacetylene, ωB97X (2,2), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_S2_14A.svg)**b** 14A · 0.0000\
−0.2208 · π

![cyanoacetylene, ωB97X (2,2), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_S2_12A.svg)**a** 12A · 2.0000\
−0.4323 · π

T1

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22_T1.py.txt)

(a, b)

![cyanoacetylene, ωB97X (2,2), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_T1_14A.svg)**b** 14A · 0.0002\
−0.1970 · π

![cyanoacetylene, ωB97X (2,2), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_22_T1_12A.svg)**a** 12A · 1.9998\
−0.4259 · π

### ωB97X, (4,4)

**S1**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44.py.txt)

(a, d)

![cyanoacetylene, ωB97X (4,4), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_15A.svg)**d** 15A · 0.0002\
−0.2057 · π

![cyanoacetylene, ωB97X (4,4), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_13A.svg)**a** 13A · 1.9998\
−0.4331 · π

(b, c)

![cyanoacetylene, ωB97X (4,4), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_14A.svg)**c** 14A · 0.0002\
−0.2057 · π

![cyanoacetylene, ωB97X (4,4), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_12A.svg)**b** 12A · 1.9998\
−0.4331 · π

S2

SA: PPS1, OSS2 (b→c); triplet configurations T_PPS2 (b→c), T_PPS1 (a→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_S2.py.txt)

(a, d)

![cyanoacetylene, ωB97X (4,4), S2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_S2_14A.svg)**d** 14A · 0.0000\
−0.2384 · π

![cyanoacetylene, ωB97X (4,4), S2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_S2_13A.svg)**a** 13A · 2.0000\
−0.4396 · π

(b, c)

![cyanoacetylene, ωB97X (4,4), S2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_S2_15A.svg)**c** 15A · 0.0000\
−0.2302 · π

![cyanoacetylene, ωB97X (4,4), S2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_S2_12A.svg)**b** 12A · 2.0000\
−0.4411 · π

T1

SA: PPS1, OSS3 (a→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_T1.py.txt)

(a, d)

![cyanoacetylene, ωB97X (4,4), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T1_14A.svg)**d** 14A · 0.0005\
−0.2540 · π

![cyanoacetylene, ωB97X (4,4), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T1_12A.svg)**a** 12A · 1.9995\
−0.4420 · π

(b, c)

![cyanoacetylene, ωB97X (4,4), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T1_15A.svg)**c** 15A · 0.0004\
−0.2330 · π

![cyanoacetylene, ωB97X (4,4), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T1_13A.svg)**b** 13A · 1.9996\
−0.4383 · π

**T2**

SA: PPS1, OSS1 (a→d), OSS4 (b→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_T2.py.txt)

(a, d)

![cyanoacetylene, ωB97X (4,4), T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T2_14A.svg)**d** 14A · 0.0002\
−0.2062 · π

![cyanoacetylene, ωB97X (4,4), T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T2_13A.svg)**a** 13A · 1.9998\
−0.4315 · π

(b, c)

![cyanoacetylene, ωB97X (4,4), T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T2_15A.svg)**c** 15A · 0.0002\
−0.2024 · π

![cyanoacetylene, ωB97X (4,4), T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_44_T2_12A.svg)**b** 12A · 1.9998\
−0.4324 · π

### ωB97X, (6,6)

S1, T2

SA: PPS1, OSS2 (b→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_66_S1.py.txt)

(a, f)

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_16A.svg)**f** 16A · 0.0000\
−0.1105 · σ<sup>f</sup>

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_11A.svg)**a** 11A · 2.0000\
−0.5233 · σ

(b, e)

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_14A.svg)**e** 14A · 0.0001\
−0.2610 · π

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_13A.svg)**b** 13A · 1.9999\
−0.4525 · π

(c, d)

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_15A.svg)**d** 15A · 0.0001\
−0.2610 · π

![cyanoacetylene, ωB97X (6,6), S1 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_S1_12A.svg)**c** 12A · 1.9999\
−0.4526 · π

**S2**, T1

SA: PPS1, OSS5 (b→d), OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_66.py.txt)

(a, f)

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_16A.svg)**f** 16A · 0.0000\
−0.1135 · σ<sup>f</sup>

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 11A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_11A.svg)**a** 11A · 2.0000\
−0.5209 · σ

(b, e)

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_14A.svg)**e** 14A · 0.0002\
−0.2895 · π

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_13A.svg)**b** 13A · 1.9998\
−0.4617 · π

(c, d)

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_15A.svg)**d** 15A · 0.0002\
−0.2895 · π

![cyanoacetylene, ωB97X (6,6), S2 T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_66_12A.svg)**c** 12A · 1.9998\
−0.4617 · π

### ωB97X, (8,8)

S1

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e); triplet configurations T_PPS3 (c→f), T_PPS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88_S1.py.txt)

(a, h)

![cyanoacetylene, ωB97X (8,8), S1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_17A.svg)**h** 17A · 0.0000\
−0.0934 · π

![cyanoacetylene, ωB97X (8,8), S1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_9A.svg)**a** 9A · 2.0000\
−0.5467 · π

(b, g)

![cyanoacetylene, ωB97X (8,8), S1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_16A.svg)**g** 16A · 0.0000\
−0.0935 · π

![cyanoacetylene, ωB97X (8,8), S1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_10A.svg)**b** 10A · 2.0000\
−0.5449 · π

(c, f)

![cyanoacetylene, ωB97X (8,8), S1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_15A.svg)**f** 15A · 0.0001\
−0.2313 · π

![cyanoacetylene, ωB97X (8,8), S1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_12A.svg)**c** 12A · 1.9999\
−0.4537 · π

(d, e)

![cyanoacetylene, ωB97X (8,8), S1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_14A.svg)**e** 14A · 0.0001\
−0.2617 · π

![cyanoacetylene, ωB97X (8,8), S1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S1_13A.svg)**d** 13A · 1.9999\
−0.4486 · π

S2, T2

SA: PPS1, OSS1 (a→h), OSS57 (a→f), OSS2 (b→g), OSS10 (b→f), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88_S2.py.txt)

(a, h)

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_16A.svg)**h** 16A · 0.0000\
−0.0933 · π

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_9A.svg)**a** 9A · 2.0000\
−0.5528 · π

(b, g)

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_17A.svg)**g** 17A · 0.0000\
−0.0859 · π

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_10A.svg)**b** 10A · 2.0000\
−0.5502 · π

(c, f)

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_15A.svg)**f** 15A · 0.0001\
−0.2309 · π

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_12A.svg)**c** 12A · 1.9999\
−0.4577 · π

(d, e)

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_14A.svg)**e** 14A · 0.0002\
−0.2881 · π

![cyanoacetylene, ωB97X (8,8), S2 T2, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_S2_13A.svg)**d** 13A · 1.9998\
−0.4526 · π

**T1**

SA: PPS1, OSS3 (c→f), OSS4 (d→e), OSS7 (c→e), OSS8 (d→f). [Input](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88.py.txt)

(a, h)

![cyanoacetylene, ωB97X (8,8), T1, orbital 17A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_17A.svg)**h** 17A · 0.0000\
−0.1439 · π

![cyanoacetylene, ωB97X (8,8), T1, orbital 10A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_10A.svg)**a** 10A · 2.0000\
−0.5287 · π

(b, g)

![cyanoacetylene, ωB97X (8,8), T1, orbital 16A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_16A.svg)**g** 16A · 0.0000\
−0.1439 · π

![cyanoacetylene, ωB97X (8,8), T1, orbital 9A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_9A.svg)**b** 9A · 2.0000\
−0.5287 · π

(c, f)

![cyanoacetylene, ωB97X (8,8), T1, orbital 15A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_15A.svg)**f** 15A · 0.0002\
−0.2280 · π

![cyanoacetylene, ωB97X (8,8), T1, orbital 12A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_12A.svg)**c** 12A · 1.9998\
−0.4371 · π

(d, e)

![cyanoacetylene, ωB97X (8,8), T1, orbital 14A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_14A.svg)**e** 14A · 0.0002\
−0.2280 · π

![cyanoacetylene, ωB97X (8,8), T1, orbital 13A](https://reksstudio.github.io/figures/quest/orb/quest3_cyanoacetylene/wb_88_13A.svg)**d** 13A · 1.9998\
−0.4371 · π

[← butadiene](https://reksstudio.github.io/main/results/quest/quest3-butadiene/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest3-cyanoacetylene) · [cyanoformaldehyde →](https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/index.md)

## Linked files

[inputs/quest/quest3_cyanoacetylene_bh_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_22_T1.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_44.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_44_T2.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_66.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_88_S1.py.txt)

[inputs/quest/quest3_cyanoacetylene_bh_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_bh_88.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_T1.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_22_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_22_T2.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_44.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_44_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_66.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_66_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88_S1.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_m08_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_m08_88.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_22.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_22_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_22_T1.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_44.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_44_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_44_T1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_T1.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_44_T2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_44_T2.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_66_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_66_S1.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_66.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_66.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_88_S1.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88_S1.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_88_S2.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88_S2.py.txt)

[inputs/quest/quest3_cyanoacetylene_wb_88.py](https://reksstudio.github.io/inputs/quest/quest3_cyanoacetylene_wb_88.py.txt)
