# Large molecules, up to 152 atoms and REKS(10,10) — REKS Studio

HTML: <https://reksstudio.github.io/main/results/large-molecules/>

Psi4 builds of these outputs: d40267fc2 (kk/reks.v42), named on each run line. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# Large molecules, up to 152 atoms and REKS(10,10)

SA-REKS and SI-SA-REKS (SSR) of tetra\[3]trianguleno\[3]rhombene (TTR) along the active-space ladder REKS(4,4)–(10,10), every spin sector and every printed root of each set.

Reference class: TTR: reference on a different object (experiment on a surface, calculation in the gas phase); zethrenes: model vs experiment

8 molecules · up to 152 atoms · 4016 basis functions · REKS(10,10)

[Reach](#map) · [Run sheet](#time) · [Definitions](#definitions) · [Systems](#systems) · [Setup](#setup)

## Atoms and active space of every published run

Atoms against active space for every published REKS Studio run, one dot per dataset and distinct pair, each a link to its molecule or, where several share it, their list; dashed line: largest REKS active space reported before this work, (4,4)

* Dissociation
* QUEST
* Zethrenes
* TTR

One dot per dataset and distinct (atoms, active space) over the dissociation, QUEST, zethrene and large-molecule calculations of this site, coloured by dataset; each dot links to its calculation (to the dataset page where several systems share the dot); the largest run is the larger dot. Dashed: the largest REKS active space reported before this work, (4,4) ([History](https://reksstudio.github.io/main/history/index.md#grown)).

## Run sheet

| Molecule | Basis (n<sub>bf</sub>), functional | Active spaces | Spin sectors | SI configurations per 2S | Jobs |
| - | - | - | - | - | - |
| [Tetra\[3\]trianguleno\[3\]rhombene (TTR)](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md) C<sub>118</sub>H<sub>34</sub> 152 atoms![TTR: carbon skeleton](https://reksstudio.github.io/figures/scale/mol/TTR_skel.svg) | cc-pVTZ (4016) BH\&HLYP | REKS(4,4), (6,6), (8,8), (10,10) | 2S = 0–10 | 2S = 0: 29 0822S = 2: 48 0902S = 4: 31 2752S = 6: 9 6352S = 8: 1 2092S = 10: 1 | SCF+SI 2S = 0–10 · 1 h 43 min · PC-1\* × 96 · 198 GiB |
| | def2-TZVP (3862) BH\&HLYP | REKS(4,4), (6,6), (8,8), (10,10) | 2S = 0–10 | | SCF+SI 2S = 0–10 · 2 h 47 min · PC-1\* × 96 · 201 GiB |
| [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md), 7 compounds 32–70 atoms![HZD: carbon skeleton](https://reksstudio.github.io/figures/zeth/mol/HZD_skel.svg) | cc-pVTZ (up to 1716) BH\&HLYP | REKS(2,2)–(10,10) | per calculation, on the compound pages | up to 29 082 (2S = 0) | 98 calculations, one job eachlongest 1 h 18 min · PC-2\* × 8 |

\* PC-1: 2 × 48-core AMD EPYC 9475F (Zen 5), 96 cores, 384 GB; PC-2: 2 × 18-core Intel Xeon Gold 6240 (Cascade Lake), 36 cores, 754 GB

Jobs of the largest active space of each set: role, wall time, machine × cores, peak resident memory (GiB = 2<sup>30</sup> bytes). SCF+SI: SA-REKS orbitals and FONs, then the state interaction of the listed spin sectors in the converged orbitals, in one job. Carbon skeletons at half the scale of the cards below.

Build: Psi4 branch kk/reks.v42, the commit of each job on its run line; PC-1: conda-forge GCC 15.2, Intel MKL, -march=native.

## Definitions

[Configuration](https://reksstudio.github.io/manual/concepts/index.md#configuration-energy): one antisymmetrized product of the core and one geminal per active electron pair; the SI of a spin sector diagonalizes the Hamiltonian over all configurations of its catalog. SI configurations per 2S: the number the output prints for each spin sector of the job.

## Systems

* ![TTR: carbon skeleton](https://reksstudio.github.io/figures/scale/mol/TTR_skel.svg)

  [TTR](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md "Tetra[3]trianguleno[3]rhombene") C<sub>118</sub>H<sub>34</sub>

  | meV | ΔE<sub>ST</sub> | ΔE<sub>SQ</sub> |
  | - | - | - |
  | cc-pVTZ · BH\&HLYP | +35.2 | +80.2 |
  | def2-TZVP · BH\&HLYP | +35.0 | +79.9 |

Carbon skeletons at the scale of the zethrene cards. ΔE<sub>ST</sub> = E(T1) − E(S0), ΔE<sub>SQ</sub> = E(Q1) − E(S0) / meV at the largest computed active space of each set: TTR SSR(10,10). Each page: SI states (joined across active spaces by excitation pattern), natural occupations, active orbitals and the jobs of every calculation. The [zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md) on their own page.

## Setup and reference

### Setup

Method: SA-REKS(M,M), ensemble PPS + OSSs + all-α determinant; SI-SA-REKS over the full catalog of each spin sector the input lists; every root the output prints

Sets: TTR: cc-pVTZ · BH\&HLYP REKS(4,4), (6,6), (8,8), (10,10); def2-TZVP · BH\&HLYP REKS(4,4), (6,6), (8,8), (10,10)

Starting orbitals: a converged run of the same or a neighbouring active space

Geometries: TTR: butterfly_nanographene.xyz ([Song et al. 2024](https://reksstudio.github.io/manual/reference/index.md#song2024-butterfly)); planar

### Reference

Experiment and models: [Song et al. 2024](https://reksstudio.github.io/manual/reference/index.md#song2024-butterfly).

**Scope:** Calculated values: these calculations, gas phase. Experiment: values as printed in the cited paper, measured on Au(111).

## Run, ask, cite

* Catalogs (2,2), (4,4) and (6,6) are installed; (8,8) and (10,10) on request. Ask via [Contact](https://reksstudio.github.io/docs/index.md#contact).
* [Manual: Start](https://reksstudio.github.io/manual/index.md#overview) · [Install](https://reksstudio.github.io/docs/index.md#install) · [Cite](https://reksstudio.github.io/docs/index.md#cite) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
* [Back to the Results index](https://reksstudio.github.io/main/results/index.md#row-large-molecules)

Other results: [Dissociation](https://reksstudio.github.io/main/results/dissociation/index.md) · [QUEST](https://reksstudio.github.io/main/results/quest/index.md) · [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md) · [C<sub>2</sub>H<sub>4</sub> photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md)
