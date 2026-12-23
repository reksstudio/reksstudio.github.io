# N₂: SSR(6,6) dissociation — REKS Studio

HTML: <https://reksstudio.github.io/main/results/dissociation/n2/>

Psi4 builds of these outputs: d651cd634 (kk/reks.v42) H₂, H₄, H₆, H₈, C₂H₄, N₂, C₂H₂, C₂; 0f8741657 (kk/reks.v22) H₁₀. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# N<sub>2</sub>: SSR(6,6) dissociation

SSR(6,6)/BH\&HLYP gives R<sub>e</sub> 1.093 Å, experiment 1.0977 Å \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)]. S0 stays smooth and symmetric while the triple bond breaks; S0 minus two ground-state (<sup>4</sup>S) nitrogen atoms at 4.00 Å: +26.3 mE<sub>h</sub> (+0.71 eV). Vertical excitations at R<sub>e</sub>: <sup>1</sup>Σ<sub>u</sub><sup>−</sup> 9.55 eV, TBE 9.88 eV; <sup>1</sup>Π<sub>g</sub> 9.97 eV, TBE 9.34 eV \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)]. SSR places <sup>1</sup>Σ<sub>u</sub><sup>−</sup> below <sup>1</sup>Π<sub>g</sub>, the TBE the reverse.

BH\&HLYP/aug-cc-pVTZ · 161SI-5SA-REKS(6,6) · R 0.80–4.00 Å · 65 points

[Curves](#curves) · [Numbers](#numbers) · [Calculations](#calculations)

![N₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/n2.svg)

Geometry at R<sub>e</sub> of S0.

* N

## Curves

N₂ SSR(6,6): S0 energy along R(N–N) from 0.8 to 4 Å; natural occupations below

N₂ SSR(6,6): S0 energy along R(N–N) from 0.8 to 4 Å; natural occupations below

SSR(6,6) singlet states of N<sub>2</sub>: ground state X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> (solid), excited states without assignment (thin), KS DFT (dashed grey). Short dashed segment: energy of two ground-state (<sup>4</sup>S) N atoms. Grey arrow: vertical excitation to <sup>1</sup>Σ<sub>u</sub><sup>−</sup> at R<sub>e</sub>, with the TBE \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)]. Experimental R<sub>e</sub>: \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)].

## Numbers

R<sub>e</sub> 1.093 Å · exp. 1.0977 Å (r<sub>e</sub>)

Table: S0 and n<sub>i</sub> of S0 at every R

| R / Å | E(S0) / E<sub>h</sub> | n(3σ<sub>g</sub>) | n(1π<sub>u</sub>) | n(1π<sub>u</sub>) | n(1π<sub>g</sub>) | n(1π<sub>g</sub>) | n(3σ<sub>u</sub>) |
| - | - | - | - | - | - | - | - |
| 0.800 | -109.00021766 | 1.99826 | 1.99570 | 1.99570 | 0.00516 | 0.00516 | 0.00001 |
| 0.850 | -109.21051927 | 1.99805 | 1.99398 | 1.99398 | 0.00699 | 0.00699 | 0.00001 |
| 0.900 | -109.35041952 | 1.99786 | 1.99174 | 1.99174 | 0.00933 | 0.00933 | 0.00001 |
| 0.950 | -109.43897859 | 1.99767 | 1.98883 | 1.98883 | 0.01234 | 0.01234 | 0.00001 |
| 1.000 | -109.49029031 | 1.99750 | 1.98505 | 1.98505 | 0.01620 | 0.01620 | 0.00001 |
| 1.050 | -109.51486369 | 1.99734 | 1.98013 | 1.98013 | 0.02120 | 0.02120 | 0.00000 |
| 1.100 | -109.52047991 | 1.99720 | 1.97381 | 1.97381 | 0.02759 | 0.02759 | 0.00001 |
| 1.150 | -109.51285967 | 1.99708 | 1.96603 | 1.96603 | 0.03543 | 0.03543 | 0.00001 |
| 1.200 | -109.49651115 | 1.99700 | 1.95642 | 1.95642 | 0.04507 | 0.04507 | 0.00002 |
| 1.250 | -109.47539836 | 1.99698 | 1.94338 | 1.94338 | 0.05810 | 0.05810 | 0.00005 |
| 1.300 | -109.45169769 | 1.99697 | 1.92650 | 1.92650 | 0.07493 | 0.07493 | 0.00016 |
| 1.350 | -109.42603258 | 1.99679 | 1.90870 | 1.90870 | 0.09266 | 0.09266 | 0.00049 |
| 1.400 | -109.39970400 | 1.99612 | 1.89027 | 1.89027 | 0.11099 | 0.11099 | 0.00136 |
| 1.450 | -109.37370533 | 1.99459 | 1.87053 | 1.87053 | 0.13060 | 0.13060 | 0.00315 |
| 1.500 | -109.34870069 | 1.99198 | 1.84903 | 1.84903 | 0.15196 | 0.15196 | 0.00604 |
| 1.550 | -109.32511339 | 1.98836 | 1.82557 | 1.82557 | 0.17530 | 0.17530 | 0.00989 |
| 1.600 | -109.30321504 | 1.98388 | 1.79985 | 1.79985 | 0.20092 | 0.20092 | 0.01457 |
| 1.650 | -109.28318238 | 1.97837 | 1.77135 | 1.77135 | 0.22935 | 0.22935 | 0.02024 |
| 1.700 | -109.26509417 | 1.97124 | 1.73976 | 1.73976 | 0.26087 | 0.26087 | 0.02749 |
| 1.750 | -109.24897482 | 1.96126 | 1.70572 | 1.70572 | 0.29485 | 0.29485 | 0.03761 |
| 1.800 | -109.23509803 | 1.94500 | 1.67110 | 1.67110 | 0.32937 | 0.32937 | 0.05404 |
| 1.850 | -109.22380554 | 1.91835 | 1.63282 | 1.63282 | 0.36753 | 0.36753 | 0.08094 |
| 1.900 | -109.21360108 | 1.88938 | 1.58621 | 1.58621 | 0.41405 | 0.41405 | 0.11009 |
| 1.950 | -109.20448348 | 1.85832 | 1.53405 | 1.53405 | 0.46616 | 0.46616 | 0.14126 |
| 2.000 | -109.19651964 | 1.82458 | 1.47917 | 1.47920 | 0.52101 | 0.52095 | 0.17508 |
| 2.050 | -109.18973134 | 1.78788 | 1.42349 | 1.42350 | 0.57667 | 0.57663 | 0.21184 |
| 2.100 | -109.18401984 | 1.74754 | 1.37033 | 1.37032 | 0.62982 | 0.62981 | 0.25218 |
| 2.150 | -109.17932875 | 1.70397 | 1.32146 | 1.32146 | 0.67872 | 0.67869 | 0.29570 |
| 2.200 | -109.17549651 | 1.65823 | 1.27678 | 1.27682 | 0.72344 | 0.72338 | 0.34135 |
| 2.250 | -109.17246244 | 1.61224 | 1.23681 | 1.23686 | 0.76339 | 0.76330 | 0.38739 |
| 2.300 | -109.17006870 | 1.56751 | 1.20226 | 1.20231 | 0.79791 | 0.79779 | 0.43223 |
| 2.350 | -109.16817296 | 1.52476 | 1.17283 | 1.17286 | 0.82730 | 0.82718 | 0.47507 |
| 2.400 | -109.16665263 | 1.48433 | 1.14791 | 1.14789 | 0.85218 | 0.85209 | 0.51560 |
| 2.450 | -109.16523841 | 1.44765 | 1.12744 | 1.12739 | 0.87256 | 0.87250 | 0.55245 |
| 2.500 | -109.16390316 | 1.41522 | 1.11059 | 1.11054 | 0.88935 | 0.88930 | 0.58500 |
| 2.550 | -109.16271301 | 1.38531 | 1.09628 | 1.09622 | 0.90363 | 0.90359 | 0.61497 |
| 2.600 | -109.16163722 | 1.35755 | 1.08404 | 1.08399 | 0.91586 | 0.91582 | 0.64274 |
| 2.650 | -109.16065394 | 1.33180 | 1.07352 | 1.07347 | 0.92637 | 0.92634 | 0.66850 |
| 2.700 | -109.15974570 | 1.30790 | 1.06442 | 1.06439 | 0.93547 | 0.93543 | 0.69238 |
| 2.750 | -109.15891941 | 1.28566 | 1.05652 | 1.05650 | 0.94339 | 0.94334 | 0.71458 |
| 2.800 | -109.15820086 | 1.26492 | 1.04964 | 1.04962 | 0.95030 | 0.95025 | 0.73527 |
| 2.850 | -109.15756819 | 1.24569 | 1.04365 | 1.04364 | 0.95630 | 0.95625 | 0.75446 |
| 2.900 | -109.15697867 | 1.22792 | 1.03845 | 1.03845 | 0.96152 | 0.96147 | 0.77219 |
| 2.950 | -109.15641580 | 1.21154 | 1.03392 | 1.03392 | 0.96607 | 0.96601 | 0.78855 |
| 3.000 | -109.15586958 | 1.19641 | 1.02996 | 1.02997 | 0.97004 | 0.96998 | 0.80364 |
| 3.050 | -109.15533893 | 1.18245 | 1.02651 | 1.02652 | 0.97350 | 0.97344 | 0.81758 |
| 3.100 | -109.15482844 | 1.16952 | 1.02349 | 1.02351 | 0.97653 | 0.97646 | 0.83049 |
| 3.150 | -109.15433903 | 1.15754 | 1.02085 | 1.02088 | 0.97918 | 0.97910 | 0.84246 |
| 3.200 | -109.15387162 | 1.14641 | 1.01852 | 1.01856 | 0.98150 | 0.98143 | 0.85358 |
| 3.250 | -109.15342337 | 1.13608 | 1.01647 | 1.01652 | 0.98355 | 0.98347 | 0.86391 |
| 3.300 | -109.15299676 | 1.12647 | 1.01466 | 1.01471 | 0.98537 | 0.98528 | 0.87352 |
| 3.350 | -109.15258622 | 1.11753 | 1.01305 | 1.01311 | 0.98697 | 0.98688 | 0.88246 |
| 3.400 | -109.15219452 | 1.10921 | 1.01162 | 1.01170 | 0.98839 | 0.98829 | 0.89078 |
| 3.450 | -109.15181676 | 1.10147 | 1.01036 | 1.01043 | 0.98965 | 0.98955 | 0.89853 |
| 3.500 | -109.15145552 | 1.09427 | 1.00923 | 1.00931 | 0.99078 | 0.99067 | 0.90574 |
| 3.550 | -109.15110665 | 1.08756 | 1.00822 | 1.00831 | 0.99178 | 0.99167 | 0.91246 |
| 3.600 | -109.15077097 | 1.08132 | 1.00732 | 1.00742 | 0.99268 | 0.99256 | 0.91871 |
| 3.650 | -109.15044828 | 1.07551 | 1.00651 | 1.00662 | 0.99348 | 0.99335 | 0.92453 |
| 3.700 | -109.15013596 | 1.07010 | 1.00579 | 1.00590 | 0.99420 | 0.99407 | 0.92995 |
| 3.750 | -109.14983507 | 1.06507 | 1.00514 | 1.00526 | 0.99484 | 0.99470 | 0.93499 |
| 3.800 | -109.14954333 | 1.06039 | 1.00456 | 1.00468 | 0.99542 | 0.99528 | 0.93968 |
| 3.850 | -109.14926132 | 1.05604 | 1.00403 | 1.00416 | 0.99594 | 0.99579 | 0.94405 |
| 3.900 | -109.14898727 | 1.05199 | 1.00356 | 1.00370 | 0.99640 | 0.99625 | 0.94810 |
| 3.950 | -109.14872173 | 1.04822 | 1.00313 | 1.00328 | 0.99682 | 0.99666 | 0.95188 |
| 4.000 | -109.14846382 | 1.04472 | 1.00290 | 1.00275 | 0.99703 | 0.99720 | 0.95540 |

## Calculations

SA ensemble of five: PPS1, OSS1, OSS2, OSS3 and the high-spin determinant; the SI holds the complete configuration set. N atom: high-spin ROKS in a development build of Psi4 that has a ROKS reference (released Psi4 has none). BH\&HLYP/aug-cc-pVTZ throughout. Scan at an increment of 0.05 Å.

Method: SI-SA-REKS(6,6) = SSR(6,6); 161SI-5SA-REKS(6,6)

SA pool: PPS1 0.200000, OSS1 0.200000, OSS2 0.200000, OSS3 0.200000, all-α determinant 0.200000

SI: catalog configuration set full; 2S = 0: 161 configurations; 2S = 2: 153 configurations; 2S = 4: 41 configurations; 2S = 6: 1 configuration. Configurations of different pairing schemes overlap; the SI has one state per linearly independent configuration: 356 configurations, 256 states

Functional, basis: BH\&HLYP/aug-cc-pVTZ

SCF: DF, energy/density thresholds 1.00e-07/1.00e-05, grid 75 × 302

Orbital solver: GVB-DIIS

Coordinate: R(N–N); N–N distance

R window: R 0.800–4.000 Å, 65 points

Psi4: d651cd634 (kk/reks.v42)

[← C<sub>2</sub>H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md) · [Back to the curves](https://reksstudio.github.io/main/results/dissociation/index.md#n2) · [C<sub>2</sub>H<sub>2</sub> →](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

[Install](https://reksstudio.github.io/docs/index.md#install) · [Manual: first calculation](https://reksstudio.github.io/manual/first-calculation/index.md#first-calculation) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
