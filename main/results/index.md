# Results — REKS Studio

HTML: <https://reksstudio.github.io/main/results/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# Results

Ensemble DFT ([REKS](https://reksstudio.github.io/manual/concepts/index.md#ensemble-fons), [SSR states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states)) for broken bonds, diradicals and excited states, checked three ways.

REKS: ensemble Kohn–Sham orbitals with fractional occupations. SSR (SI-SA-REKS): the adiabatic states built on these orbitals.

[Komarov et al., ChemRxiv 2026](https://doi.org/10.26434/chemrxiv.15008475/v2)

[(6,6) multireference excited states, 1260 basis functions, in less wall time than ORCA TDA and SF-TDA.](#run)

[Install, free](https://reksstudio.github.io/docs/index.md#install)

REKS(10,10) at 152 atoms; largest REKS before this work: (4,4)each dot opens its molecule or, where several share it, their list

REKS(10,10) at 152 atoms; largest REKS before this work: (4,4): atoms (log axis) against REKS active space; shaded rows: from the install, up to (6,6); each mark a link to its molecule or, where several share it, their list

1. [**1** Near-exact theory 140 FCI points S<sub>0</sub>, SSR − FCI in the same basis: H<sub>2</sub>, H<sub>4</sub> +0.8 to +16.6 mE<sub>h</sub> (aug-cc-pVTZ); H<sub>6</sub>, H<sub>8</sub> −95.8 to −8.2 mE<sub>h</sub> (6-31G(d)) 46 SHCI points, C<sub>2</sub>, 4 states](#near-exact)
2. [**2** Benchmark (TBE) 0.07 eV MAE of vertical excitation energies, three functionals; per state the value closest to the TBE among calculations at (2,2)–(8,8) 214 state pairs, 63 molecules](#tbe)
3. [**3** Experiment −0.015 to +0.025 Å Δ R<sub>e</sub>: C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>, C<sub>2</sub>. Δ T<sub>1</sub>, PAHs: −0.01 to +0.08 eV. Δ absorption, 4 bands assigned to H→L: +0.32 to +0.71 eV 3 gas-phase molecules, 7 derivatives of 5 PAHs](#experiment)

[Dissociation](https://reksstudio.github.io/main/results/dissociation/index.md)[QUEST](https://reksstudio.github.io/main/results/quest/index.md)[Large molecules](https://reksstudio.github.io/main/results/large-molecules/index.md)[Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md)[C<sub>2</sub>H<sub>4</sub> photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md)[Cost](#run)[63 molecules](#molecules-list)[Index](#index)

**1** Model vs near-exact theory

## [Bond breaking](https://reksstudio.github.io/main/results/dissociation/index.md) {#near-exact-h}

SSR S<sub>0</sub> against FCI (H<sub>2</sub>–H<sub>8</sub>) and SHCI (C<sub>2</sub>). BH\&HLYP unless stated.

* [H<sub>2</sub>(2,2) · aug-cc-pVTZ H₂ S0 curve, SSR line, RKS dashed, FCI points; scale bar 50 mEh 46 FCI points](https://reksstudio.github.io/main/results/dissociation/h2/index.md)

* [H<sub>4</sub>(4,4) · aug-cc-pVTZ H₄ S0 curve, SSR line, RKS dashed, FCI points; scale bar 50 mEh 11 FCI points](https://reksstudio.github.io/main/results/dissociation/h4/index.md)

* [H<sub>6</sub>(6,6) · 6-31G(d) H₆ S0 curve, SSR line, RKS dashed, FCI points; scale bar 50 mEh 40 FCI points †](https://reksstudio.github.io/main/results/dissociation/h6/index.md)

* [H<sub>8</sub>(8,8) · 6-31G(d) H₈ S0 curve, SSR line, RKS dashed, FCI points; scale bar 50 mEh 43 FCI points †](https://reksstudio.github.io/main/results/dissociation/h8/index.md)

* [H<sub>10</sub>(10,10) · 6-31G(d) H₁₀ S0 curve, SSR line, RKS dashed; scale bar 50 mEh no reference](https://reksstudio.github.io/main/results/dissociation/h10/index.md)

* [C<sub>2</sub>H<sub>4</sub>(4,4) · aug-cc-pVTZ C₂H₄ S0 curve, SSR line, RKS dashed; scale bar 50 mEh no reference](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md)

* [N<sub>2</sub>(6,6) · aug-cc-pVTZ N₂ S0 curve, SSR line, RKS dashed; scale bar 50 mEh no reference](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

* [C<sub>2</sub>H<sub>2</sub>(6,6) · aug-cc-pVTZ C₂H₂ S0 curve, SSR line, RKS dashed; scale bar 50 mEh no reference](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

* [C<sub>2</sub>(6,6) · M08-SO · cc-pV5Z C₂ S0 curve, SSR line, SHCI points; scale bar 50 mEh X<sup>1</sup>Σ<sub>g</sub><sup>+</sup>: 12 of 46 SHCI points, shifted by −89.23 mE<sub>h</sub>](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

* * **Solid line

    SSR S<sub>0</sub>

  * **Dashed line

    RKS, same functional

  * **Circle

    FCI: exact in the panel's basis. SHCI (C<sub>2</sub>): selected CI extrapolated to the frozen-core FCI limit; its points are shifted: shape is compared, not absolute energy

  * **Square

    FCI in a larger basis. H<sub>6</sub>: aug-cc-pVDZ, 1 point; H<sub>8</sub>: cc-pVDZ, 2 points; SSR stays in 6-31G(d)

  * **Bar

    50 mE<sub>h</sub>, drawn to each panel's scale

  * †

    Near the minimum the small basis raises FCI more than SSR \[[Goerigk and Grimme 2011](https://reksstudio.github.io/manual/reference/index.md#goerigk2011-benchmark)] \[[Bursch et al. 2022](https://reksstudio.github.io/manual/reference/index.md#bursch2022-protocols)]. At large R FCI goes to its separate atoms and SSR lies below its own, by 18.6 mE<sub>h</sub> (H<sub>6</sub>) and 27.8 mE<sub>h</sub> (H<sub>8</sub>).

[All dissociation curves](https://reksstudio.github.io/main/results/dissociation/index.md)

**2** Model vs benchmark

## [Excited states against TBE](https://reksstudio.github.io/main/results/quest/index.md) {#tbe-h}

Vertical excitation energies against the theoretical best estimates (TBE) of QUEST3, 5, 6, 7.

0.07 eVmean absolute error by functional

Distribution of delta = E(SSR, value closest to the TBE) minus E(TBE) per state and functional, 0.05 eV bins on a common axis -0.8 to 0.8 eV; S1 BH\&HLYP: MAE 0.065, MSE +0.030 eV; S1 M08-SO: MAE 0.073, MSE −0.005 eV; S1 ωB97X: MAE 0.089, MSE +0.067 eV; S2 BH\&HLYP: MAE 0.092, MSE +0.022 eV; S2 M08-SO: MAE 0.075, MSE +0.022 eV; S2 ωB97X: MAE 0.093, MSE +0.059 eV; T1 BH\&HLYP: MAE 0.044, MSE +0.015 eV; T1 M08-SO: MAE 0.062, MSE +0.046 eV; T1 ωB97X: MAE 0.051, MSE +0.043 eV; T2 BH\&HLYP: MAE 0.055, MSE −0.002 eV; T2 M08-SO: MAE 0.053, MSE +0.028 eV; T2 ωB97X: MAE 0.054, MSE +0.038 eV

Δ = ΔE(SSR) − TBE, eV** mean signed error · bar height: count, common scale · number under each state: pairs

| eV | BH\&HLYP | M08-SO | ωB97X |
| - | - | - | - |
| Mean absolute (MAE) | 0.065 | 0.067 | 0.074 |
| Median absolute | 0.035 | 0.034 | 0.036 |
| Mean signed | +0.018 | +0.020 | +0.053 |
| Root mean square | 0.110 | 0.109 | 0.135 |
| Standard deviation | 0.108 | 0.107 | 0.125 |

* Set

  214 pairs of 63 molecules, SSR in aug-cc-pVTZ; 44 molecules with S<sub>1</sub>, S<sub>2</sub>, T<sub>1</sub> and T<sub>2</sub>

* Orbital character

  π→π<sup>\*</sup> 120, n→π<sup>\*</sup> 70, π→R 15, n→R 2, 2(π→π<sup>\*</sup>) 2, π→σ<sup>\*</sup> 2, σ→π<sup>\*</sup> 1, 2(n→π<sup>\*</sup>) 1, CT 1 (R: Rydberg; CT: dipeptide, by the charge moved); all 24 QUEST6 states are charge-transfer states

* Value

  per state and functional, the closest to the TBE among calculations with different active spaces (2,2)–(8,8), SA ensembles and weights

* Pairing

  each TBE state with an SSR state of the same irrep and excitation class

* Numbering

  S<sub>1</sub>…T<sub>2</sub>: order in the TBE list of the set; QUEST6 lists charge-transfer states only

[QUEST: errors by state](https://reksstudio.github.io/main/results/quest/index.md#errors)[By set](https://reksstudio.github.io/main/results/quest/index.md#sets)[By active space](https://reksstudio.github.io/main/results/quest/index.md#spaces)[Full table](https://reksstudio.github.io/main/results/quest/index.md#table)[All 63 molecules](#molecules-list)

**3** Model vs experiment

## Against experiment {#experiment-h}

Δ = SSR − experiment. Gas-phase molecules: BH\&HLYP/aug-cc-pVTZ unless noted. Each page states which state a value belongs to. Rulers: 0 at the black tick, ends ±0.03 Å, ±0.9 eV.

* ### [C<sub>2</sub>H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md)

  ![C₂H₄](https://reksstudio.github.io/figures/dissociation/c2h4.svg)

  * Δ R<sub>e</sub> / Å

    * +0.002
    * SSR 1.3327 · exp. 1.3305

  rigid R<sub>CC</sub> scan

* ### [N<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

  ![N₂](https://reksstudio.github.io/figures/dissociation/n2.svg)

  * Δ R<sub>e</sub> / Å

    * −0.005
    * SSR 1.0931 · exp. 1.0977

* ### [C<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

  ![C₂](https://reksstudio.github.io/figures/dissociation/c2.svg)

  * Δ R<sub>e</sub> / Å

    * −0.015 to +0.025
    * 4 states

  * Δ T<sub>e</sub> / eV

    * −0.50 to −0.06
    * 3 states

  * D<sub>e</sub> / eV

    * 6.29 vs 6.32 ± 0.2
    * SSR vs exp., atoms SSR(4,4)

  M08-SO/cc-pV5Z

* ### [Zethrenes and related PAHs](https://reksstudio.github.io/main/results/zethrenes/index.md#experiment)

  ![heptazethrene (HZ)](https://reksstudio.github.io/figures/zeth/mol/HZ_skel.svg)

  * Δ T<sub>1</sub> / eV

    * −0.01 to +0.08
    * E(T<sub>1</sub>) at R<sub>T</sub> − E(S<sub>0</sub>) at R<sub>os</sub>, 4 derivatives of 2 parents
    * Δ vertical emission −0.25 to −0.22
    * T<sub>1</sub> change (8,8) → (10,10): HZ +0.07, PF +0.10

  * Δ absorption / eV

    * +0.32 to +0.71
    * 4 molecules, band assigned to H→L in the source

  * Δ 2J / kcal mol<sup>−1</sup>

    * −4.51
    * SSR FP −6.20
    * exp. FP-M −1.69

  Calculation: isolated parent PAH, SSR(10,10), BH\&HLYP/cc-pVTZ. Experiment: substituted derivatives; phosphorescence (T<sub>1</sub>), solution (absorption), SQUID on powder (2J).

* ### [TTR](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md)

  tetra\[3]trianguleno\[3]rhombene, 152 atoms, REKS(10,10)

  ![Tetra\[3\]trianguleno\[3\]rhombene (TTR)](https://reksstudio.github.io/figures/scale/mol/TTR_skel.svg)

  * Measured on Au(111) / mV

    * ±9
    * IETS steps, metal tip; not compared: the calculation is the isolated molecule

Cost

## [(6,6) multireference excited states, 1260 basis functions, in less wall time than ORCA TDA and SF-TDA.](https://reksstudio.github.io/main/cost/index.md) {#run-h}

One hot-start step of the tetracene dimer C<sub>36</sub>H<sub>24</sub>, no gradients: 10 states, BH\&HLYP, 36 cores. Bars: def2-TZVP; all tests: two geometries, two bases.

[Closed shell SI-SA-REKS(6,6)**132.53 sORCA TDA**259.81 s Open shell SI-SA-REKS(6,6)**185.17 sORCA SF-TDA**386.26 s](https://reksstudio.github.io/main/cost/index.md#md-time-resp)

* (2,2)–(6,6)SI-SA-REKS(2,2): 3 states

  Less time than ORCA TDA and SF-TDA on all four tests.

* (8,8)

  def2-TZVP: less on both geometries (closed shell †).6-31G(d): 66.69 s vs ORCA TDA 67.53 s (closed shell).6-31G(d): 87.74 s vs ORCA SF-TDA 75.44 s / TDA 88.12 s (open shell).

* (10,10)

  More time than ORCA on all four tests.

* [Largest run](https://reksstudio.github.io/main/cost/index.md#largest-run)

  Tetra\[3]trianguleno\[3]rhombene, 152 atoms, (10,10), cc-pVTZ, BH\&HLYP.

† REKS at looser SCF thresholds.

[All tests](https://reksstudio.github.io/main/cost/index.md#md-time-resp)

[Install, free](https://reksstudio.github.io/docs/index.md#install) [Talk to the team about your molecule](mailto:reks.studio1@gmail.com?subject=REKS%20Studio%3A%20my%20molecule)

Catalogs (2,2), (4,4) and (6,6) are installed; (8,8) and (10,10) on request.

[First calculation](https://reksstudio.github.io/manual/first-calculation/index.md#first-calculation)[Cite](https://reksstudio.github.io/docs/index.md#cite)

## Index {#index-h}

### Bond breaking {#index-bond-breaking}

#### [Dissociation](https://reksstudio.github.io/main/results/dissociation/index.md) {#row-dissociation}

* [H<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/h2/index.md) [H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/h4/index.md) [H<sub>6</sub>](https://reksstudio.github.io/main/results/dissociation/h6/index.md) [H<sub>8</sub>](https://reksstudio.github.io/main/results/dissociation/h8/index.md)

  curve vs FCI

* [H<sub>10</sub>](https://reksstudio.github.io/main/results/dissociation/h10/index.md) [C<sub>2</sub>H<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

  curve

* [C<sub>2</sub>H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md) [N<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

  R<sub>e</sub> vs experiment

* [C<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

  curve vs SHCI points (shifted); R<sub>e</sub>, T<sub>e</sub>, D<sub>e</sub> vs experiment

### Diradicals and magnetism {#index-diradicals-and-magnetism}

#### [Large molecules](https://reksstudio.github.io/main/results/large-molecules/index.md) {#row-large-molecules}

[TTR](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md)

* [Spin gaps](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md#gaps)
* [Spin sectors](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md#spins)
* [Occupations](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md#occupations)
* [Experiment](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md#experiment)
* [Calculations](https://reksstudio.github.io/main/results/large-molecules/ttr/index.md#calculations)

#### [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md) {#row-zethrenes}

* [Ladder](https://reksstudio.github.io/main/results/zethrenes/index.md#ladder)
* [Occupations](https://reksstudio.github.io/main/results/zethrenes/index.md#occupations)
* [vs experiment](https://reksstudio.github.io/main/results/zethrenes/index.md#experiment)

pages[HZ](https://reksstudio.github.io/main/results/zethrenes/hz/index.md)[HZD](https://reksstudio.github.io/main/results/zethrenes/hzd/index.md)[FP](https://reksstudio.github.io/main/results/zethrenes/fp/index.md)[PIF](https://reksstudio.github.io/main/results/zethrenes/pif/index.md)[IFD](https://reksstudio.github.io/main/results/zethrenes/ifd/index.md)[PF](https://reksstudio.github.io/main/results/zethrenes/pf/index.md)[IF](https://reksstudio.github.io/main/results/zethrenes/if/index.md)inputs[HZ](https://reksstudio.github.io/main/results/zethrenes/hz/index.md#calculations)[HZD](https://reksstudio.github.io/main/results/zethrenes/hzd/index.md#calculations)[FP](https://reksstudio.github.io/main/results/zethrenes/fp/index.md#calculations)[PIF](https://reksstudio.github.io/main/results/zethrenes/pif/index.md#calculations)[IFD](https://reksstudio.github.io/main/results/zethrenes/ifd/index.md#calculations)[PF](https://reksstudio.github.io/main/results/zethrenes/pf/index.md#calculations)[IF](https://reksstudio.github.io/main/results/zethrenes/if/index.md#calculations)

### Photochemistry {#index-photochemistry}

#### [C<sub>2</sub>H<sub>4</sub> photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md) {#row-c2h4-photochemistry}

* [MECI](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md#meci)
* [Torsion TS](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md#ts)
* [Trajectory](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md#trajectory)
* [Worked inputs (Manual: dynamics)](https://reksstudio.github.io/manual/dynamics/index.md#dynamics-inputs)

### Cost {#index-cost}

* [Wall time against ORCA and Q-Chem](https://reksstudio.github.io/main/cost/index.md#md-time-resp)
* [Inside Psi4](https://reksstudio.github.io/main/cost/index.md#psi4)
* [Configuration count](https://reksstudio.github.io/main/cost/index.md#count)
* [Catalog](https://reksstudio.github.io/main/cost/index.md#catalogue)
* [Largest run](https://reksstudio.github.io/main/cost/index.md#largest-run)
* [One dynamics step](https://reksstudio.github.io/main/cost/index.md#dynamics-step)

### Excited states {#index-excited-states}

#### [QUEST](https://reksstudio.github.io/main/results/quest/index.md) {#row-quest}

* [Errors by state](https://reksstudio.github.io/main/results/quest/index.md#errors)
* [By set](https://reksstudio.github.io/main/results/quest/index.md#sets)
* [By active space](https://reksstudio.github.io/main/results/quest/index.md#spaces)
* [Full table](https://reksstudio.github.io/main/results/quest/index.md#table)

All 63 molecules

4 molecules are in two sets: azulene, benzothiadiazole, phthalazine, quinoxaline.

* [acetone](https://reksstudio.github.io/main/results/quest/quest3-acetone/index.md)
* [acrolein](https://reksstudio.github.io/main/results/quest/quest3-acrolein/index.md)
* [aminobenzonitrile](https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/index.md)
* [aniline](https://reksstudio.github.io/main/results/quest/quest6-aniline/index.md)
* [azanaphthalene](https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/index.md)
* [azulene (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md)
* [azulene (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md)
* [benzene](https://reksstudio.github.io/main/results/quest/quest3-benzene/index.md)
* [benzonitrile](https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/index.md)
* [benzoquinone](https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/index.md)
* [benzothiadiazole (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md)
* [benzothiadiazole (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md)
* [benzoxadiazole](https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/index.md)
* [butadiene](https://reksstudio.github.io/main/results/quest/quest3-butadiene/index.md)
* [cyanoacetylene](https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/index.md)
* [cyanoformaldehyde](https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/index.md)
* [cyanogen](https://reksstudio.github.io/main/results/quest/quest3-cyanogen/index.md)
* [cyclopentadiene](https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/index.md)
* [cyclopentadienethione](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/index.md)
* [cyclopentadienone](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/index.md)
* [cyclopropenethione](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/index.md)
* [cyclopropenone](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/index.md)
* [diacetylene](https://reksstudio.github.io/main/results/quest/quest3-diacetylene/index.md)
* [diazirine](https://reksstudio.github.io/main/results/quest/quest5-diazirine/index.md)
* [diketopyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/index.md)
* [dimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/index.md)
* [dipeptide](https://reksstudio.github.io/main/results/quest/quest6-dipeptide/index.md)
* [DMABN](https://reksstudio.github.io/main/results/quest/quest6-dmabn/index.md)
* [furan](https://reksstudio.github.io/main/results/quest/quest3-furan/index.md)
* [furofuran](https://reksstudio.github.io/main/results/quest/quest7-furofuran/index.md)
* [glyoxal](https://reksstudio.github.io/main/results/quest/quest3-glyoxal/index.md)
* [hexatriene](https://reksstudio.github.io/main/results/quest/quest5-hexatriene/index.md)
* [imidazole](https://reksstudio.github.io/main/results/quest/quest3-imidazole/index.md)
* [isobutene](https://reksstudio.github.io/main/results/quest/quest3-isobutene/index.md)
* [maleimide](https://reksstudio.github.io/main/results/quest/quest5-maleimide/index.md)
* [methylenecyclopropene](https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/index.md)
* [N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/index.md)
* [naphthalene](https://reksstudio.github.io/main/results/quest/quest5-naphthalene/index.md)
* [nitroaniline](https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/index.md)
* [nitrobenzene](https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/index.md)
* [nitrodimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/index.md)
* [nitroxyl](https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/index.md)
* [NPNO](https://reksstudio.github.io/main/results/quest/quest6-npno/index.md)
* [octatetraene](https://reksstudio.github.io/main/results/quest/quest5-octatetraene/index.md)
* [phthalazine (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md)
* [phthalazine (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-phthalazine/index.md)
* [propynal](https://reksstudio.github.io/main/results/quest/quest3-propynal/index.md)
* [pyrazine](https://reksstudio.github.io/main/results/quest/quest3-pyrazine/index.md)
* [pyridazine](https://reksstudio.github.io/main/results/quest/quest3-pyridazine/index.md)
* [pyridine](https://reksstudio.github.io/main/results/quest/quest3-pyridine/index.md)
* [pyrimidine](https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/index.md)
* [pyrrole](https://reksstudio.github.io/main/results/quest/quest3-pyrrole/index.md)
* [pyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/index.md)
* [quinoxaline (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/index.md)
* [quinoxaline (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md)
* [streptocyanine-C3](https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/index.md)
* [streptocyanine-C5](https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/index.md)
* [tetrazine](https://reksstudio.github.io/main/results/quest/quest3-tetrazine/index.md)
* [thienothiophene](https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/index.md)
* [thioacetone](https://reksstudio.github.io/main/results/quest/quest3-thioacetone/index.md)
* [thioacrolein](https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/index.md)
* [thiophene](https://reksstudio.github.io/main/results/quest/quest3-thiophene/index.md)
* [thiopropynal](https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/index.md)
* [triazine](https://reksstudio.github.io/main/results/quest/quest3-triazine/index.md)
* [TTF](https://reksstudio.github.io/main/results/quest/quest7-ttf/index.md)
* [twisted DMABN](https://reksstudio.github.io/main/results/quest/quest6-tdmabn/index.md)
* [twisted N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/index.md)

[Manual: hexatriene, 6-31G(d) against the TBE](https://reksstudio.github.io/manual/first-calculation/index.md#first-spin)
