# REKS Studio — Ensemble DFT for strongly correlated systems

HTML: <https://reksstudio.github.io/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

Ensemble DFT, generated not derived

# Strongly correlated chemistry, at DFT cost

REKS Studio automatically derives and compiles the working equations of ensemble density functional theory for any active space — turning a twenty-year manual bottleneck into a binary catalog.

[Explore the method](https://reksstudio.github.io/main/index.md) [Source ↗](https://github.com/psi4/psi4/pull/3708)

The bottleneck

## Every larger space, derived by hand

REKS and its extensions, SA-REKS and SSR, treat strong electron correlation by letting orbitals take fractional occupations across an ensemble of electronic configurations — an accurate, low-cost alternative to expensive wavefunction methods.

But every larger active space needs its own working equations, derived by hand from scratch. The number of configurations and orbital-pairing schemes grows combinatorially with active-space size, so the derivation quickly becomes unmanageable. In practice, that has kept the method at two electrons in two orbitals, three in three (2000) and, since 2016, four in four: (4,4) is the largest REKS reported before this work.

Configurations to derive by hand, schematic — not to scale.

Why it's fast

## One set of integrals, many electronic configurations

The expensive parts of any electronic structure calculation are the two-electron integrals and the DFT quadrature grid. A naive implementation recomputes both for every configuration in the ensemble — which is exactly what makes it unfeasible.

REKS Studio computes them once per calculation and reuses them across every microstate, assembling each configuration's Fock matrix by weighted addition rather than running an independent KS-DFT calculation for it. That reuse, not any single algorithmic trick, is what brings a fully multiconfigurational treatment down to a cost comparable to ordinary DFT.

Making that reuse work for an arbitrary active space still requires the right working equations for each case. Those are generated automatically by a symbolic-algebra engine rather than derived by hand — necessary groundwork, but the speed comes from what happens with the equations afterward.

### Integrals & grids

Computed once per calculation, regardless of how many configurations the active space produces.

→

### Shared across microstates

Every configuration in the ensemble draws on the same integrals and grid, never recomputing them.

→

### Weighted Fock assembly

Configuration energies combine by weighted addition instead of separate SCF calculations.

→

### Ensemble energy

Multiconfigurational accuracy at a cost that tracks ordinary Kohn–Sham DFT.

Tested at scale

## Active spaces up to ten electrons in ten orbitals

63

molecules from QUEST3/5/6/7: 214 S1, S2, T1, T2 excitations against theoretical best estimates

(10,10)

largest active space computed, on molecules of up to 152 atoms (4016 basis functions)

≈ KS-DFT

computational cost, by sharing integrals and grids across all microstates

[H<sub>2</sub> · H<sub>4</sub> · H<sub>6</sub> · H<sub>8</sub> · H<sub>10</sub>](https://reksstudio.github.io/main/results/dissociation/index.md#h-chains)

Bond dissociation against FCI in the same basis; H<sub>10</sub>: no FCI reference computed.

[C<sub>2</sub>H<sub>4</sub> · N<sub>2</sub> · C<sub>2</sub>H<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/index.md#molecules)

Bonds broken along the full curve; R<sub>e</sub> against experiment: C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>.

[C<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

Curves against near-exact reference points; spectroscopic constants against experiment; natural occupations.

[Zethrenes and related PAHs](https://reksstudio.github.io/main/results/zethrenes/index.md)

7 compounds, 20 geometries, (2,2) to (10,10): spin gaps, SI states, natural occupations and active orbitals of 98 calculations.

[Tetra\[3\]trianguleno\[3\]rhombene](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md)

C<sub>118</sub>H<sub>34</sub>, 152 atoms, (4,4)–(10,10): spin gaps, SSR states and natural occupations; see below.

Largest molecule

## Spin states of a 152-atom open-shell nanographene

Tetra\[3]trianguleno\[3]rhombene (TTR, C<sub>118</sub>H<sub>34</sub>), computed as an isolated molecule at REKS(4,4)–(10,10). At (10,10), T1 lies 35.2 meV and Q1 80.2 meV above S0. Every state, orbital and run: [TTR](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md).

* 2S = 0: S0–S5
* 2S = 2: T1–T3
* 2S = 4: Q1

TTR cc-pVTZ · BH\&HLYP: SI states per active space, E − E(lowest) / meV, 0 to 200, joined across active spaces

S2, S3, S4, S5 lie above the chart (1737 to 1875 meV).

| meV | (4,4) | (6,6) | (8,8) | (10,10) |
| - | - | - | - | - |
| S0 | 0.9 | 0.0 | 0.0 | 0.0 |
| T1 | 0.0 | 15.7 | 30.2 | 35.2 |
| Q1 | 14.8 | 52.7 | 88.2 | 80.2 |
| Sp1 | n/a | 1476.4 | 1409.4 | 1298.8 |
| y<sub>0</sub> | 0.8995 | 0.9090 | 0.8974 | 0.9092 |
| y<sub>1</sub> | 0.8995 | 0.9066 | 0.8941 | 0.9061 |

SSR, cc-pVTZ · BH\&HLYP, 4016 basis functions. Energies above the lowest state of each active space. Chart: the low-lying states; a line joins states with the same leading excitation. Table: lowest state per spin, Sp1 with 2S = 6; y<sub>0</sub>, y<sub>1</sub>: natural occupations of the LUNO and LUNO+1 of S0.

Get started

## Build from source, then run any Psi4 input

REKS Studio is a development branch of Psi4, built from source: [build instructions](https://reksstudio.github.io/docs/index.md#install). A complete input:

```text
#! SA-REKS(2,2) and SI-SA-REKS(2,2) of H2, BH&HLYP/cc-pVDZ, default SA and SI pools.

molecule h2 {
0 1
H 0.0 0.0 0.0
H 0.0 0.0 0.74
symmetry c1
}

set {
  basis      cc-pvdz
  reference  reks
  reks       [2, 2]
}

energy('bhhlyp')
```

[reks22_h2.dat and its result](https://reksstudio.github.io/manual/index.md#worked-inputs)

Selected literature

## Key papers behind the REKS/SSR method

REKS Studio automates and scales a method built up over two decades, largely by Michael Filatov and collaborators. The papers below trace it from its restricted-ensemble formulation through the multi-pair extensions and analytic derivatives REKS Studio generalizes.

1999

Filatov, M.; Shaik, S. A spin-restricted ensemble-referenced Kohn–Sham method and its application to diradicaloid situations. *Chem. Phys. Lett.* **1999**, *304*, 429–437.

[doi.org/10.1016/S0009-2614(99)00336-X ↗](https://doi.org/10.1016/S0009-2614\(99\)00336-X)

2000

Filatov, M.; Shaik, S. Artificial symmetry breaking in radicals is avoided by the use of the Ensemble-Referenced Kohn–Sham (REKS) method. *Chem. Phys. Lett.* **2000**, *332*, 409–419.

[doi.org/10.1016/S0009-2614(00)01257-4 ↗](https://doi.org/10.1016/S0009-2614\(00\)01257-4)

2007

Moreira, I. de P. R.; Costa, R.; Filatov, M.; Illas, F. Restricted ensemble-referenced Kohn–Sham versus broken symmetry approaches in density functional theory: Magnetic coupling in Cu binuclear complexes. *J. Chem. Theory Comput.* **2007**, *3*, 764–774.

[doi.org/10.1021/ct7000057 ↗](https://doi.org/10.1021/ct7000057)

2013

Filatov, M. Assessment of density functional methods for obtaining geometries at conical intersections in organic molecules. *J. Chem. Theory Comput.* **2013**, *9*, 4526–4541.

[doi.org/10.1021/ct400598b ↗](https://doi.org/10.1021/ct400598b)

2015

Filatov, M. Spin-restricted ensemble-referenced Kohn–Sham method: basic principles and application to strongly correlated ground and excited states of molecules. *WIREs Comput. Mol. Sci.* **2015**, *5*, 146–167.

[doi.org/10.1002/wcms.1209 ↗](https://doi.org/10.1002/wcms.1209)

2016

Filatov, M. Ensemble DFT approach to excited states of strongly correlated molecular systems. In *Density-Functional Methods for Excited States*; Ferré, N.; Filatov, M.; Huix-Rotllant, M., Eds.; Top. Curr. Chem., Vol. 368; Springer International Publishing: Cham, 2016; pp 97–124.

[doi.org/10.1007/128_2015_630 ↗](https://doi.org/10.1007/128_2015_630)

2016

Filatov, M.; Martínez, T. J.; Kim, K. S. Using the GVB Ansatz to develop ensemble DFT method for describing multiple strongly correlated electron pairs. *Phys. Chem. Chem. Phys.* **2016**, *18*, 21040–21050.

[doi.org/10.1039/C6CP00236F ↗](https://doi.org/10.1039/C6CP00236F)

2016

Filatov, M.; Liu, F.; Kim, K. S.; Martínez, T. J. Self-consistent implementation of ensemble density functional theory method for multiple strongly correlated electron pairs. *J. Chem. Phys.* **2016**, *145*, 244104.

[doi.org/10.1063/1.4972174 ↗](https://doi.org/10.1063/1.4972174)

2017

Filatov, M.; Martínez, T. J.; Kim, K. S. Description of ground and excited electronic states by ensemble density functional method with extended active space. *J. Chem. Phys.* **2017**, *147*, 064104.

[doi.org/10.1063/1.4996873 ↗](https://doi.org/10.1063/1.4996873)

2017

Filatov, M.; Liu, F.; Martínez, T. J. Analytical derivatives of the individual state energies in ensemble density functional theory method. I. General formalism. *J. Chem. Phys.* **2017**, *147*, 034113.

[doi.org/10.1063/1.4994542 ↗](https://doi.org/10.1063/1.4994542)

2020

Filatov, M.; Lee, S.; Choi, C. H. Computation of molecular ionization energies using an ensemble density functional theory method. *J. Chem. Theory Comput.* **2020**, *16*, 4489–4504.

[doi.org/10.1021/acs.jctc.0c00218 ↗](https://doi.org/10.1021/acs.jctc.0c00218)

2020

Filatov, M.; Lee, S.; Nakata, H.; Choi, C. H. Computation of molecular electron affinities using an ensemble density functional theory method. *J. Phys. Chem. A* **2020**, *124*, 7795–7804.

[doi.org/10.1021/acs.jpca.0c06976 ↗](https://doi.org/10.1021/acs.jpca.0c06976)

2021

Liu, F.; Filatov, M.; Martínez, T. J. Analytical derivatives of the individual state energies in ensemble density functional theory. II. Implementation on graphical processing units (GPUs). *J. Chem. Phys.* **2021**, *154*, 104108.

[doi.org/10.1063/5.0041389 ↗](https://doi.org/10.1063/5.0041389)

2021

Filatov, M.; Lee, S.; Choi, C. H. Description of sudden polarization in the excited electronic states with an ensemble density functional theory method. *J. Chem. Theory Comput.* **2021**, *17*, 5123–5139.

[doi.org/10.1021/acs.jctc.1c00479 ↗](https://doi.org/10.1021/acs.jctc.1c00479)

2026

Komarov, K.; Filatov, M.; Min, S. K. Automated Symbolic Derivation Enables Scalable Ensemble DFT for Strongly Correlated Molecules and Materials. *ChemRxiv* **2026**.

[doi.org/10.26434/chemrxiv.15008475/v2 ↗](https://doi.org/10.26434/chemrxiv.15008475/v2)
