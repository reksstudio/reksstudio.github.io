# twisted N-phenylpyrrole — QUEST — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# twisted N-phenylpyrrole

QUEST6: SSR vertical excitation energies of every active space against the TBE; BH\&HLYP / M08-SO / ωB97X; aug-cc-pVTZ.

S1, S2: order in the TBE list of QUEST6, which holds intramolecular charge-transfer states only; S1 is in general not the lowest singlet.

[S1](#s1) · [S2](#s2) · [Orbitals](#orbitals)

![twisted N-phenylpyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_twisted-n-phenylpyrrole.svg)

Computed geometry: explicit hydrogens, no bond orders; seen at 45° to the normal of the heavy-atom plane, so that no atom hides another.

* C
* H
* N

## States by active space

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. Bold: the best agreement with the TBE. Active space: link to the orbitals of the calculation. Character: excitation class of the state. q: charge moved between donor and acceptor.

### S1 {#s1}

TBE: B<sub>2</sub> 5.58 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [(2,2)](#bh-22-s1) | 5.996 | +0.416 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.43 |
| | [**(4,4)**](#bh-44) | **5.437** | **−0.143** | –<sup>m</sup> | π→π<sup>\*</sup> | 0.65 |
| | [(6,6)](#bh-66) | 6.065 | +0.485 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.84 |
| | [(8,8)](#bh-88) | 5.956 | +0.376 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.79 |
| M08-SO | [(2,2)](#m08-22-s1) | 6.003 | +0.423 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.38 |
| | [**(4,4)**](#m08-44) | **5.420** | **−0.160** | –<sup>m</sup> | π→π<sup>\*</sup> | 0.84 |
| | [(6,6)](#m08-66) | 6.348 | +0.768 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.89 |
| | [(8,8)](#m08-88) | 6.374 | +0.794 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.85 |
| ωB97X | [**(2,2)**](#wb-22) | **5.620** | **+0.040** | B<sub>2</sub> | π→π<sup>\*</sup> | 0.69 |
| | [(4,4)](#wb-44-s1) | 5.390 | −0.190 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.84 |
| | [(6,6)](#wb-66) | 6.369 | +0.788 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.64 |
| | [(8,8)](#wb-88) | 6.684 | +1.104 | B<sub>2</sub> | π→π<sup>\*</sup> | 0.85 |

### S2 {#s2}

TBE: A<sub>1</sub> 5.64 eV

| Functional | Active space | SSR / eV | Δ / eV | SSR irrep | Character | q / e |
| - | - | - | - | - | - | - |
| BH\&HLYP | [**(2,2)**](#bh-22) | **5.733** | **+0.093** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.65 |
| | [(4,4)](#bh-44) | 5.772 | +0.132 | –<sup>m</sup> | π→π<sup>\*</sup> | 0.65 |
| | [(6,6)](#bh-66-s2) | 6.601 | +0.961 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.90 |
| | [(8,8)](#bh-88) | 5.887 | +0.247 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.64 |
| M08-SO | [**(2,2)**](#m08-22) | **5.650** | **+0.010** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.61 |
| | [(4,4)](#m08-44) | 5.633 | −0.007 | –<sup>m</sup> | π→π<sup>\*</sup> | 0.48 |
| | [(6,6)](#m08-66-s2) | 6.941 | +1.301 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.85 |
| | [(8,8)](#m08-88) | 6.039 | +0.399 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.36 |
| ωB97X | [(2,2)](#wb-22-s2) | 5.712 | +0.072 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.75 |
| | [**(4,4)**](#wb-44) | **5.654** | **+0.014** | A<sub>1</sub> | π→π<sup>\*</sup> | 0.87 |
| | [(6,6)](#wb-66-s2) | 6.552 | +0.912 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.77 |
| | [(8,8)](#wb-88) | 6.853 | +1.213 | A<sub>1</sub> | π→π<sup>\*</sup> | 0.71 |

<sup>m</sup> No irrep assigned to the SSR state (–).

## Active orbitals

SA-REKS orbitals of the calculations in the tables, non-planar molecule: slice 0.6 Å above the best plane of the heavy atoms; the frame widens with the orbital. Blue + / copper −; contours 0.03, 0.06, 0.12 a<sub>0</sub><sup>−3/2</sup>, orbitals marked <sup>f</sup>: 0.01, 0.02, 0.04; N coloured as in the drawing. One column per pair of pairing scheme 0: the weakly occupied orbital above, the strongly occupied one below; slot, MO, FON, ε / E<sub>h</sub>.

Caption: the states taken from the calculation, bold where the value is used on the QUEST page; SA: its state-averaged ensemble, equal weights unless given. The all-α determinant is part of the average in every calculation. Input: geometry, options and ensemble; the file of start orbitals it reads is not on this site.

Terms: [SA ensemble](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble) · [configurations PPS, OSS](https://reksstudio.github.io/manual/setup/index.md#catalog) · [FON](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons) · [pairing scheme, slots](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme).

* [BH\&HLYP](#qt-bh)
* [M08-SO](#qt-m08)
* [ωB97X](#qt-wb)

### BH\&HLYP, (2,2)

S1

SA: PPS1, OSS1 (a→b); weights: PPS1 0.450, OSS1 (a→b) 0.450, all-α 0.100. [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22_S1.py.txt)

(a, b)

![twisted N-phenylpyrrole, BH\&HLYP (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_22_S1_39A.svg)**b** 39A · 0.0000\
−0.0567

![twisted N-phenylpyrrole, BH\&HLYP (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_22_S1_37A.svg)**a** 37A · 2.0000\
−0.2901

**S2**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22.py.txt)

(a, b)

![twisted N-phenylpyrrole, BH\&HLYP (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_22_39A.svg)**b** 39A · 0.0000\
−0.0465

![twisted N-phenylpyrrole, BH\&HLYP (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_22_36A.svg)**a** 36A · 2.0000\
−0.2941

### BH\&HLYP, (4,4)

**S1**, S2

SA: PPS1, OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_44.py.txt)

(a, d)

![twisted N-phenylpyrrole, BH\&HLYP (4,4), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_44_40A.svg)**d** 40A · 0.0000\
−0.0662

![twisted N-phenylpyrrole, BH\&HLYP (4,4), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_44_37A.svg)**a** 37A · 2.0000\
−0.2954

(b, c)

![twisted N-phenylpyrrole, BH\&HLYP (4,4), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_44_39A.svg)**c** 39A · 0.0000\
−0.0730

![twisted N-phenylpyrrole, BH\&HLYP (4,4), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_44_38A.svg)**b** 38A · 2.0000\
−0.2865

### BH\&HLYP, (6,6)

S1

SA: PPS1, OSS1 (a→f), OSS8 (b→f), OSS2 (b→e), OSS18 (c→f), OSS6 (c→e), OSS3 (c→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66.py.txt)

(a, f)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_39A.svg)**f** 39A · 0.0001\
−0.0829

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_36A.svg)**a** 36A · 1.9999\
−0.3005

(b, e)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_40A.svg)**e** 40A · 0.0000\
−0.0798

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_37A.svg)**b** 37A · 2.0000\
−0.2962

(c, d)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_41A.svg)**d** 41A · 0.0000\
−0.0565<sup>f</sup>

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_38A.svg)**c** 38A · 2.0000\
−0.2808

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66_S2.py.txt)

(a, f)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_39A.svg)**f** 39A · 0.0002\
−0.1570

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_35A.svg)**a** 35A · 1.9998\
−0.3139

(b, e)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_40A.svg)**e** 40A · 0.0000\
−0.0947

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_37A.svg)**b** 37A · 2.0000\
−0.3023

(c, d)

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_41A.svg)**d** 41A · 0.0000\
−0.0903

![twisted N-phenylpyrrole, BH\&HLYP (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_66_S2_38A.svg)**c** 38A · 2.0000\
−0.2856

### BH\&HLYP, (8,8)

S1, S2

SA: PPS1, OSS88 (d→h), OSS24 (d→g). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_88.py.txt)

(a, h)

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_40A.svg)**h** 40A · 0.0002\
−0.1044

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_36A.svg)**a** 36A · 1.9998\
−0.2995

(b, g)

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_41A.svg)**g** 41A · 0.0000\
−0.1022

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_37A.svg)**b** 37A · 2.0000\
−0.2954

(c, f)

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_42A.svg)**f** 42A · 0.0000\
−0.0851

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_35A.svg)**c** 35A · 2.0000\
−0.3305

(d, e)

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_39A.svg)**e** 39A · 0.0000\
−0.1224

![twisted N-phenylpyrrole, BH\&HLYP (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/bh_88_38A.svg)**d** 38A · 2.0000\
−0.2922

### M08-SO, (2,2)

S1

SA: PPS1, OSS1 (a→b); weights: PPS1 0.450, OSS1 (a→b) 0.450, all-α 0.100. [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22_S1.py.txt)

(a, b)

![twisted N-phenylpyrrole, M08-SO (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_22_S1_39A.svg)**b** 39A · 0.0000\
−0.0757

![twisted N-phenylpyrrole, M08-SO (2,2), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_22_S1_37A.svg)**a** 37A · 2.0000\
−0.3072

**S2**

SA: PPS1, OSS1 (a→b); triplet configuration T1 (a→b); weights: PPS1 0.290, each other 0.237. [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22.py.txt)

(a, b)

![twisted N-phenylpyrrole, M08-SO (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_22_39A.svg)**b** 39A · 0.0000\
−0.0675

![twisted N-phenylpyrrole, M08-SO (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_22_36A.svg)**a** 36A · 2.0000\
−0.3119

### M08-SO, (4,4)

**S1**, S2

SA: PPS1, OSS3 (a→c), OSS4 (b→d). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_44.py.txt)

(a, d)

![twisted N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_44_40A.svg)**d** 40A · 0.0000\
−0.0863

![twisted N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_44_37A.svg)**a** 37A · 2.0000\
−0.3105

(b, c)

![twisted N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_44_39A.svg)**c** 39A · 0.0000\
−0.0897

![twisted N-phenylpyrrole, M08-SO (4,4), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_44_38A.svg)**b** 38A · 2.0000\
−0.3013

### M08-SO, (6,6)

S1

SA: PPS1, OSS8 (b→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66.py.txt)

(a, f)

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_40A.svg)**f** 40A · 0.0000\
−0.1155

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_35A.svg)**a** 35A · 2.0000\
−0.3251

(b, e)

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_39A.svg)**e** 39A · 0.0000\
−0.1672

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_36A.svg)**b** 36A · 2.0000\
−0.3206

(c, d)

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_41A.svg)**d** 41A · 0.0000\
−0.1052

![twisted N-phenylpyrrole, M08-SO (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_38A.svg)**c** 38A · 2.0000\
−0.3009

S2

SA: PPS1, OSS2 (b→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66_S2.py.txt)

(a, f)

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_39A.svg)**f** 39A · 0.0000\
−0.1661

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_35A.svg)**a** 35A · 2.0000\
−0.3335

(b, e)

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_40A.svg)**e** 40A · 0.0000\
−0.1172

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_36A.svg)**b** 36A · 2.0000\
−0.3245

(c, d)

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_41A.svg)**d** 41A · 0.0000\
−0.1063

![twisted N-phenylpyrrole, M08-SO (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_66_S2_38A.svg)**c** 38A · 2.0000\
−0.2940

### M08-SO, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_88.py.txt)

(a, h)

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_39A.svg)**h** 39A · 0.0000\
−0.1077

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_36A.svg)**a** 36A · 2.0000\
−0.3167

(b, g)

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_41A.svg)**g** 41A · 0.0000\
−0.0910

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_37A.svg)**b** 37A · 2.0000\
−0.3149

(c, f)

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_42A.svg)**f** 42A · 0.0000\
−0.0363

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_35A.svg)**c** 35A · 2.0000\
−0.3260

(d, e)

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_40A.svg)**e** 40A · 0.0000\
−0.0915<sup>f</sup>

![twisted N-phenylpyrrole, M08-SO (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/m08_88_38A.svg)**d** 38A · 2.0000\
−0.2974

### ωB97X, (2,2)

**S1**

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22.py.txt)

(a, b)

![twisted N-phenylpyrrole, ωB97X (2,2), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_22_39A.svg)**b** 39A · 0.0000\
−0.0936

![twisted N-phenylpyrrole, ωB97X (2,2), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_22_36A.svg)**a** 36A · 2.0000\
−0.3465

S2

SA: PPS1, OSS1 (a→b). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22_S2.py.txt)

(a, b)

![twisted N-phenylpyrrole, ωB97X (2,2), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_22_S2_39A.svg)**b** 39A · 0.0000\
−0.0835

![twisted N-phenylpyrrole, ωB97X (2,2), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_22_S2_36A.svg)**a** 36A · 2.0000\
−0.3483

### ωB97X, (4,4)

S1

SA: PPS1, OSS1 (a→d), OSS2 (b→c). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44_S1.py.txt)

(a, d)

![twisted N-phenylpyrrole, ωB97X (4,4), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_S1_40A.svg)**d** 40A · 0.0000\
−0.0969

![twisted N-phenylpyrrole, ωB97X (4,4), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_S1_36A.svg)**a** 36A · 2.0000\
−0.3436

(b, c)

![twisted N-phenylpyrrole, ωB97X (4,4), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_S1_39A.svg)**c** 39A · 0.0000\
−0.1038

![twisted N-phenylpyrrole, ωB97X (4,4), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_S1_38A.svg)**b** 38A · 2.0000\
−0.3338

**S2**

SA: PPS1, OSS1 (a→d), OSS2 (b→c), OSS4 (b→d); weights: PPS1 0.230, each other 0.193. [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44.py.txt)

(a, d)

![twisted N-phenylpyrrole, ωB97X (4,4), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_39A.svg)**d** 39A · 0.0000\
−0.1005

![twisted N-phenylpyrrole, ωB97X (4,4), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_36A.svg)**a** 36A · 2.0000\
−0.3406

(b, c)

![twisted N-phenylpyrrole, ωB97X (4,4), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_40A.svg)**c** 40A · 0.0000\
−0.0978

![twisted N-phenylpyrrole, ωB97X (4,4), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_44_38A.svg)**b** 38A · 2.0000\
−0.3330

### ωB97X, (6,6)

S1

SA: PPS1, OSS12 (c→f). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66.py.txt)

(a, f)

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_40A.svg)**f** 40A · 0.0001\
−0.1330

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_36A.svg)**a** 36A · 1.9999\
−0.3454

(b, e)

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_39A.svg)**e** 39A · 0.0001\
−0.2095

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_37A.svg)**b** 37A · 1.9999\
−0.3436

(c, d)

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_41A.svg)**d** 41A · 0.0001\
−0.1229

![twisted N-phenylpyrrole, ωB97X (6,6), S1, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_38A.svg)**c** 38A · 1.9999\
−0.3434

S2

SA: PPS1, OSS6 (c→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66_S2.py.txt)

(a, f)

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_39A.svg)**f** 39A · 0.0001\
−0.2098

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_36A.svg)**a** 36A · 1.9999\
−0.3490

(b, e)

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_40A.svg)**e** 40A · 0.0001\
−0.1279

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_38A.svg)**b** 38A · 1.9999\
−0.3393

(c, d)

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_41A.svg)**d** 41A · 0.0001\
−0.1221

![twisted N-phenylpyrrole, ωB97X (6,6), S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_66_S2_37A.svg)**c** 37A · 1.9999\
−0.3439

### ωB97X, (8,8)

S1, S2

SA: PPS1, OSS1 (a→h), OSS25 (a→g), OSS2 (b→g), OSS11 (c→g), OSS3 (c→f), OSS88 (d→h), OSS24 (d→g), OSS8 (d→f), OSS4 (d→e). [Input](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_88.py.txt)

(a, h)

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 39A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_39A.svg)**h** 39A · 0.0001\
−0.1348

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 36A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_36A.svg)**a** 36A · 1.9999\
−0.3470

(b, g)

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 40A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_40A.svg)**g** 40A · 0.0000\
−0.1170

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 37A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_37A.svg)**b** 37A · 2.0000\
−0.3453

(c, f)

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 42A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_42A.svg)**f** 42A · 0.0000\
−0.0486

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 35A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_35A.svg)**c** 35A · 2.0000\
−0.3639

(d, e)

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 41A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_41A.svg)**e** 41A · 0.0000\
−0.1135

![twisted N-phenylpyrrole, ωB97X (8,8), S1 S2, orbital 38A](https://reksstudio.github.io/figures/quest/orb/quest6_twisted-n-phenylpyrrole/wb_88_38A.svg)**d** 38A · 2.0000\
−0.3338

[← twisted DMABN](https://reksstudio.github.io/main/results/quest/quest6-tdmabn/index.md) · [Back to the gallery](https://reksstudio.github.io/main/results/quest/index.md#m-quest6-twisted-n-phenylpyrrole) · [azulene (QUEST7) →](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md)

## Linked files

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22_S1.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_22.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_44.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_44.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_66_S2.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_bh_88.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_bh_88.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22_S1.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22_S1.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_22.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_44.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_44.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_66_S2.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_m08_88.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_m08_88.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22_S2.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_22_S2.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44_S1.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44_S1.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_44.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66_S2.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_66_S2.py.txt)

[inputs/quest/quest6_twisted-n-phenylpyrrole_wb_88.py](https://reksstudio.github.io/inputs/quest/quest6_twisted-n-phenylpyrrole_wb_88.py.txt)
