# Bond dissociation: H2–H10, C2H4, N2, C2H2, C2 — REKS Studio

HTML: <https://reksstudio.github.io/main/results/dissociation/>

Psi4 builds of these outputs: d651cd634 (kk/reks.v42) H₂, H₄, H₆, H₈, C₂H₄, N₂, C₂H₂, C₂; 0f8741657 (kk/reks.v22) H₁₀. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# Bond dissociation: H<sub>2</sub>–H<sub>10</sub>, C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>, C<sub>2</sub>H<sub>2</sub>, C<sub>2</sub>

SSR states along the bond coordinate against FCI in the same basis (H<sub>2</sub>–H<sub>8</sub>), near-exact reference points (C<sub>2</sub>) and experiment (C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>, C<sub>2</sub>), with their natural occupations.

Reference class: model vs near-exact theory (FCI); secondary: model vs experiment

9 systems · SSR(2,2)–(10,10) · 879 computed points along R

[Result](#result) · [Systems](#systems) · [Hydrogen chains](#h-chains) · [H<sub>10</sub>](#far-chains) · [Molecules](#molecules) · [Setup and reference](#setup)

## Result

Stretching a bond turns the single dominant electronic configuration of equilibrium into a multiconfigurational structure at dissociation, a long-standing stress test for computational methods. In the hydrogen chains all bonds are stretched at once. SSR − FCI in the same basis along R: H<sub>2</sub> +7.4 to +16.6 mE<sub>h</sub>, H<sub>4</sub> +0.8 to +13.1 mE<sub>h</sub>, H<sub>6</sub> −67.7 to −8.2 mE<sub>h</sub>, H<sub>8</sub> −95.8 to −11.9 mE<sub>h</sub>.

SSR(4,4) and SSR(6,6) break ethylene's carbon-carbon double bond, nitrogen's triple bond, and acetylene's triple bond. In acetylene two dissociation pathways meet in an avoided crossing \[[Siegbahn 1981](https://reksstudio.github.io/manual/reference/index.md#siegbahn1981-acetylene)]. S0 at the largest R minus the energy of its ground-state fragments: C<sub>2</sub>H<sub>4</sub> +4.3 mE<sub>h</sub> (+0.12 eV) at 5.00 Å, N<sub>2</sub> +26.3 mE<sub>h</sub> (+0.71 eV) at 4.00 Å, C<sub>2</sub>H<sub>2</sub> −5.4 mE<sub>h</sub> (−0.15 eV) at 5.00 Å, C<sub>2</sub> −20.8 mE<sub>h</sub> (−0.57 eV) at 5.00 Å, H<sub>10</sub> −47.6 mE<sub>h</sub> (−1.29 eV) at 4.80 Å.

The carbon dimer C<sub>2</sub>, with its quadruple bond, is a long-standing challenge in electronic structure theory \[[Shaik et al. 2013](https://reksstudio.github.io/manual/reference/index.md#shaik2013-c2)]. Mean/maximum |SSR − SHCI| \[[Holmes et al. 2017](https://reksstudio.github.io/manual/reference/index.md#holmes2017-shci)] in mE<sub>h</sub>: X 7.6/16.5, a 5.3/21.2, A 13.6/39.4, B 14.4/23.9. The SHCI points are shifted (Reference, below): the deviations measure shape and spacing, not absolute energy. R<sub>e</sub> is 1.268 Å, +0.025 Å from the experimental 1.2425 Å \[[Martin 1992](https://reksstudio.github.io/manual/reference/index.md#martin1992-c2)]; D<sub>e</sub> is 6.29 eV from separate atoms, experiment 6.32 ± 0.2 eV \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)]. One functional and one rule for the SA ensemble serve the chains, C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub> and C<sub>2</sub>H<sub>2</sub>; C<sub>2</sub> uses M08-SO and four triplet configurations more.

## Systems

* [![H₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/h2.svg)](https://reksstudio.github.io/main/results/dissociation/h2/index.md)

  [H<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/h2/index.md) SSR(2,2)

  H₂: SSR S0 and FCI in the same basis along R

  SSR vs FCI, same basis

* [![H₄: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/h4.svg)](https://reksstudio.github.io/main/results/dissociation/h4/index.md)

  [H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/h4/index.md) SSR(4,4)

  H₄: SSR S0 and FCI in the same basis along R

  SSR vs FCI, same basis

* [![H₆: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/h6.svg)](https://reksstudio.github.io/main/results/dissociation/h6/index.md)

  [H<sub>6</sub>](https://reksstudio.github.io/main/results/dissociation/h6/index.md) SSR(6,6)

  H₆: SSR S0 and FCI in the same basis along R

  SSR vs FCI, same basis

* [![H₈: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/h8.svg)](https://reksstudio.github.io/main/results/dissociation/h8/index.md)

  [H<sub>8</sub>](https://reksstudio.github.io/main/results/dissociation/h8/index.md) SSR(8,8)

  H₈: SSR S0 and FCI in the same basis along R

  SSR vs FCI, same basis

* [![H₁₀: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/h10.svg)](https://reksstudio.github.io/main/results/dissociation/h10/index.md)

  [H<sub>10</sub>](https://reksstudio.github.io/main/results/dissociation/h10/index.md) SSR(10,10)

  H₁₀: SSR S0 along R

  SSR; no FCI computed

* [![C₂H₄: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/c2h4.svg)](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md)

  [C<sub>2</sub>H<sub>4</sub>](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md) SSR(4,4)

  | | SSR | exp. |
  | - | - | - |
  | R<sub>e</sub> Å | 1.333 | 1.3305 |

* [![N₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/n2.svg)](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

  [N<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/n2/index.md) SSR(6,6)

  | | SSR | exp. |
  | - | - | - |
  | R<sub>e</sub> Å | 1.093 | 1.0977 |

* [![C₂H₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/c2h2.svg)](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

  [C<sub>2</sub>H<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md) SSR(6,6)

  | | SSR |
  | - | - |
  | R<sub>e</sub> Å | 1.205 |

* [![C₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/c2.svg)](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

  [C<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/c2/index.md) SSR(6,6)

  | | SSR | exp. |
  | - | - | - |
  | R<sub>e</sub> Å | 1.268 | 1.2425 |
  | D<sub>e</sub> eV | 6.29 | 6.32 ± 0.2 |

- C
- N
- H

Each card leads to its curve; each system page draws the SI states of its energy window and lists the per-point data.

## Hydrogen chains against FCI in the same basis

H2: active orbitals along the dissociation

H<sub>2</sub>: both active orbitals

H8: active orbitals along the dissociation

H<sub>8</sub>: frontier pair (d, e)

Active SA-REKS orbitals along the bond coordinate, R = 1.0–4.5 Å: contour slices through the chain axis (±0.03, ±0.06, ±0.12 a.u.; blue +, copper −); right: n of S0 of the natural orbital each orbital dominates.

[H₂ SSR(2,2): S0 energy along R(H–H) from 0.5 to 5 Å with FCI in the same basis; natural occupations below](https://reksstudio.github.io/main/results/dissociation/h2/index.md)

BH\&HLYP/aug-cc-pVTZ · 3SI-3SA-REKS(2,2) · R 0.50–5.00 Å · 91 points · FCI 46

[H<sub>2</sub>: 1 of 3 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/h2/index.md)

[H₄ SSR(4,4): S0 energy along R(H–H) from 0.5 to 5 Å with FCI in the same basis; natural occupations below](https://reksstudio.github.io/main/results/dissociation/h4/index.md)

BH\&HLYP/aug-cc-pVTZ · 18SI-4SA-REKS(4,4) · R 0.50–5.00 Å · 92 points · FCI 11

[H<sub>4</sub>: 3 of 16 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/h4/index.md)

[H₆ SSR(6,6): S0 energy along R(H–H) from 0.7 to 4.65 Å with FCI in the same basis; natural occupations below](https://reksstudio.github.io/main/results/dissociation/h6/index.md)

BH\&HLYP/6-31G(d) · 161SI-5SA-REKS(6,6) · R 0.70–4.65 Å · 80 points · FCI 40

[H<sub>6</sub>: 7 of 115 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/h6/index.md)

[H₈ SSR(8,8): S0 energy along R(H–H) from 0.7 to 4.925 Å with FCI in the same basis; natural occupations below](https://reksstudio.github.io/main/results/dissociation/h8/index.md)

BH\&HLYP/6-31G(d) · 1934SI-6SA-REKS(8,8) · R 0.70–4.925 Å · 171 points · FCI 43

[H<sub>8</sub>: 30 of 996 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/h8/index.md)

Concerted dissociation of the H–H bonds in H<sub>n</sub>: S0 of SSR(n,n)/BH\&HLYP (solid line), KS DFT (dashed grey), FCI in the same basis (circles); short dashed segment: energy of the isolated atoms. Squares: single-point FCI in larger sets, aug-cc-pVDZ (H<sub>6</sub>) and cc-pVDZ (H<sub>8</sub>), SSR stays in 6-31G(d); a full FCI curve in a larger set was not computed. Near the minimum the small basis raises FCI more than SSR \[[Goerigk and Grimme 2011](https://reksstudio.github.io/manual/reference/index.md#goerigk2011-benchmark)] \[[Bursch et al. 2022](https://reksstudio.github.io/manual/reference/index.md#bursch2022-protocols)]. At large R FCI goes to its separate atoms and SSR lies below its own, by 18.6 mE<sub>h</sub> (H<sub>6</sub>) and 27.8 mE<sub>h</sub> (H<sub>8</sub>). Lower panels: natural occupations n<sub>i</sub> of S0; dotted: R<sub>e</sub> of S0.

| | R<sub>e</sub> SSR / Å | R<sub>e</sub> FCI / Å | D<sub>e</sub> SSR / eV | D<sub>e</sub> FCI / eV |
| - | - | - | - | - |
| H<sub>2</sub> | 0.752 | 0.743 | 4.59 | 4.71 |
| H<sub>4</sub> | 0.888 | 0.888 | 7.39 | 7.61 |
| H<sub>6</sub> | 0.919 | 0.935 | 10.61 | 9.31 |
| H<sub>8</sub> | 0.938 | 0.953 | 13.88 | 12.17 |

D<sub>e</sub> of S0: last point of the curve (R 4.60–5.00 Å) minus its minimum. Spacing of the FCI points around the minimum: H<sub>2</sub>, H<sub>6</sub>, H<sub>8</sub> 0.1 Å; H<sub>4</sub> 0.05 Å.

## H<sub>10</sub>: SSR(10,10)

[H₁₀ SSR(10,10): S0 energy along R(H–H) from 0.7 to 4.8 Å; natural occupations below](https://reksstudio.github.io/main/results/dissociation/h10/index.md)

BH\&HLYP/6-31G(d) · 29082SI-7SA-REKS(10,10) · R 0.70–4.80 Å · 83 points · no FCI reference computed

[H<sub>10</sub>: 81 of 9744 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/h10/index.md)

## Molecules

[C₂H₄ SSR(4,4): S0 energy along R(C–C) from 0.8 to 5 Å, states A¹B2g, B¹B1u, C¹Ag, D¹Ag; natural occupations below](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md)

R<sub>e</sub> 1.333 Å (rigid R<sub>CC</sub> scan) · exp. 1.3305 Å (r<sub>e</sub>)

BH\&HLYP/aug-cc-pVTZ · 18SI-4SA-REKS(4,4) · R 0.80–5.00 Å · 43 points

CH<sub>2</sub> limits: <sup>3</sup>B<sub>1</sub> ROKS −78.278 · <sup>1</sup>A<sub>1</sub> SSR(2,2) −78.236 · <sup>1</sup>B<sub>1</sub> SSR(2,2) −78.189 E<sub>h</sub>

SSR(4,4) singlet states of C<sub>2</sub>H<sub>4</sub> along the C=C stretch, CH<sub>2</sub> groups fixed at the experimental geometry \[[Craig et al. 2006](https://reksstudio.github.io/manual/reference/index.md#craig2006-ethylene)]. Named states: <sup>1</sup>A<sub>g</sub> (blue), <sup>1</sup>B<sub>1u</sub> (red), <sup>1</sup>B<sub>2g</sub> (green); KS DFT (dashed grey). Short dashed segments: energies of two CH<sub>2</sub> fragments (<sup>3</sup>B<sub>1</sub>, <sup>1</sup>A<sub>1</sub>, <sup>1</sup>B<sub>1</sub>). Grey arrow: vertical B<sup>1</sup>B<sub>1u</sub> ← X<sup>1</sup>A<sub>g</sub> excitation at R<sub>e</sub>, with the theoretical best estimate (TBE) \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)].

[C<sub>2</sub>H<sub>4</sub>: 7 of 16 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/c2h4/index.md)

[N₂ SSR(6,6): S0 energy along R(N–N) from 0.8 to 4 Å; natural occupations below](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

R<sub>e</sub> 1.093 Å · exp. 1.0977 Å (r<sub>e</sub>)

BH\&HLYP/aug-cc-pVTZ · 161SI-5SA-REKS(6,6) · R 0.80–4.00 Å · 65 points

SSR(6,6) singlet states of N<sub>2</sub>: ground state X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> (solid), excited states without assignment (thin), KS DFT (dashed grey). Short dashed segment: energy of two ground-state (<sup>4</sup>S) N atoms. Grey arrow: vertical excitation to <sup>1</sup>Σ<sub>u</sub><sup>−</sup> at R<sub>e</sub>, with the TBE \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)]. Experimental R<sub>e</sub>: \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)].

[N<sub>2</sub>: 43 of 256 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

[C₂H₂ SSR(6,6): S0 energy along R(C–C) from 0.8 to 5 Å, states S1; natural occupations below](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

R<sub>e</sub> 1.205 Å (rigid R<sub>CC</sub> scan)

BH\&HLYP/aug-cc-pVTZ · 161SI-5SA-REKS(6,6) · R 0.80–5.00 Å · 85 points

SSR(6,6) singlet states of acetylene along the C≡C stretch, C–H bonds fixed at the experimental length \[[Kuchitsu 1998](https://reksstudio.github.io/manual/reference/index.md#kuchitsu1998-structures)]. Short dashed segments: energies of two CH fragments in the ground (<sup>2</sup>Π) and the lowest excited (<sup>4</sup>Σ<sup>−</sup>) state. Lower panel: natural occupations of S0 (solid) and S1 (dashed). Thin vertical lines: S0 changes state; dashed ticks: S1.

[C<sub>2</sub>H<sub>2</sub>: 48 of 256 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/c2h2/index.md)

### C<sub>2</sub>

* S0 (X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> at R<sub>e</sub>)
* a<sup>3</sup>Π<sub>u</sub>
* A<sup>1</sup>Π<sub>u</sub>
* B<sup>1</sup>Δ<sub>g</sub>
* ○ △ reference points (SHCI)
* ◇ experiment

[C₂ SSR(6,6): S0 energy along R(C–C) from 0.9 to 2.55 Å with near-exact reference points, states a³Πu, A¹Πu, B¹Δg; natural occupations below](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

| Quantity | SSR | Experiment |
| - | - | - |
| R<sub>e</sub> X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> / Å | 1.268 | 1.2425 |
| R<sub>e</sub> a<sup>3</sup>Π<sub>u</sub> / Å | 1.315 | 1.3119 |
| R<sub>e</sub> A<sup>1</sup>Π<sub>u</sub> / Å | 1.303 | 1.3184 |
| R<sub>e</sub> B<sup>1</sup>Δ<sub>g</sub> / Å | 1.378 | 1.3855 |
| T<sub>e</sub> a<sup>3</sup>Π<sub>u</sub> / eV | 0.03 | 0.09 |
| T<sub>e</sub> A<sup>1</sup>Π<sub>u</sub> / eV | 0.92 | 1.04 |
| T<sub>e</sub> B<sup>1</sup>Δ<sub>g</sub> / eV | 1.00 | 1.50 |
| D<sub>e</sub> X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> / eV | 6.29 | 6.32 ± 0.2 |

M08-SO/cc-pV5Z · 161SI-9SA-REKS(6,6) · R 0.80–5.00 Å · 169 points · reference points 46

[C<sub>2</sub>: 13 of 256 SI states and the per-point data →](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

SSR(6,6) states of C<sub>2</sub>, shown for R 0.90–2.55 Å: S0 (bold, X<sup>1</sup>Σ<sub>g</sub><sup>+</sup> at R<sub>e</sub>), a<sup>3</sup>Π<sub>u</sub> (magenta), A<sup>1</sup>Π<sub>u</sub> (red), B<sup>1</sup>Δ<sub>g</sub> (green), higher singlets without assignment (thin). Lower panel: natural occupations of the active orbitals in S0; dotted: R<sub>e</sub> of S0. Table: R<sub>e</sub> and T<sub>e</sub> against experiment \[[Martin 1992](https://reksstudio.github.io/manual/reference/index.md#martin1992-c2)], D<sub>e</sub> against \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)]. Thin vertical lines: S0 changes state.

## Setup and reference

### Definitions

R<sub>e</sub>, E<sub>min</sub>: minimum of the quartic through the 5 grid points around the lowest one.

T<sub>e</sub> = E<sub>min</sub>(state) − E<sub>min</sub>(S0)

D<sub>e</sub>(C<sub>2</sub>) = 2 E(C <sup>3</sup>P) − E<sub>min</sub>(S0)

E(C <sup>3</sup>P): SSR(4,4)/M08-SO/cc-pV5Z, 2 E(C) = −75.6661374 E<sub>h</sub> \[[Komarov et al. 2026](https://reksstudio.github.io/manual/reference/index.md#2026_komarov_automated), SI].

Separated fragments n E(H): the chain at R<sub>max</sub> with the high-spin determinant alone (ROKS), computed in the REKS module of Psi4; molecules: on each system page.

n<sub>i</sub>: natural occupations of the SSR state (eigenvalues of its active one-particle density, unrelaxed; [Manual, natural orbitals](https://reksstudio.github.io/manual/properties/index.md#natural-orbitals)). FON: fractional occupation of an SA-REKS orbital. Energies in E<sub>h</sub>, T<sub>e</sub> and D<sub>e</sub> in eV, R in Å.

### Setup

SA pool: PPS1 + OSS1…OSS(M/2) + all-α determinant, equal weights: H<sub>2</sub>, H<sub>4</sub>, H<sub>6</sub>, H<sub>8</sub>, H<sub>10</sub>, C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>, C<sub>2</sub>H<sub>2</sub>; C<sub>2</sub>: 9 members, equal weights, listed on its page

SI: N<sub>2</sub>, C<sub>2</sub>H<sub>2</sub>, C<sub>2</sub>: 2S = 0, 2, 4, 6 with 161 / 153 / 41 / 1 configurations. Configurations of different pairing schemes overlap; the SI has one state per linearly independent configuration: H<sub>4</sub>, C<sub>2</sub>H<sub>4</sub> 18 → 16, H<sub>6</sub> 161 → 115, H<sub>8</sub> 1934 → 996, H<sub>10</sub> 29082 → 9744, N<sub>2</sub>, C<sub>2</sub>H<sub>2</sub>, C<sub>2</sub> 356 → 256

Psi4: d651cd634 (kk/reks.v42): H<sub>2</sub>, H<sub>4</sub>, H<sub>6</sub>, H<sub>8</sub>, C<sub>2</sub>H<sub>4</sub>, N<sub>2</sub>, C<sub>2</sub>H<sub>2</sub>, C<sub>2</sub>; 0f8741657 (kk/reks.v22): H<sub>10</sub>

### Reference

FCI in the basis of each chain: detci, all MOs.

FCI single points: cc-pVDZ (H<sub>6</sub>, R 0.95 Å), aug-cc-pVDZ (H<sub>6</sub>, R 0.95 Å), 6-311G (H<sub>8</sub>, R 1.00 Å), cc-pVDZ (H<sub>8</sub>, R 0.80, 1.00 Å); detci, all MOs.

C<sub>2</sub>: Reference points: SHCI extrapolated to the FCI limit, frozen core, cc-pV5Z \[[Holmes et al. 2017](https://reksstudio.github.io/manual/reference/index.md#holmes2017-shci)], all shifted by −89.23 mE<sub>h</sub>.

Experiment: C<sub>2</sub>H<sub>4</sub> R<sub>e</sub> \[[Craig et al. 2006](https://reksstudio.github.io/manual/reference/index.md#craig2006-ethylene)]; N<sub>2</sub> R<sub>e</sub>, C<sub>2</sub> D<sub>e</sub> \[[Huber and Herzberg 1979](https://reksstudio.github.io/manual/reference/index.md#huber1979-diatomic)]; C<sub>2</sub> R<sub>e</sub>, T<sub>e</sub> \[[Martin 1992](https://reksstudio.github.io/manual/reference/index.md#martin1992-c2)].

Vertical excitation, TBE: C<sub>2</sub>H<sub>4</sub> <sup>1</sup>B<sub>1u</sub> 7.93 eV; N<sub>2</sub> <sup>1</sup>Σ<sub>u</sub><sup>−</sup> 9.88 eV, <sup>1</sup>Π<sub>g</sub> 9.34 eV \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)]. C<sub>2</sub>H<sub>4</sub> KS DFT and CH<sub>2</sub> limits: Fig. 3 \[[Komarov et al. 2026](https://reksstudio.github.io/manual/reference/index.md#2026_komarov_automated)].

## Run, ask, cite

* (8,8) and (10,10) catalogs are not installed; their inputs run on request. Ask via [Contact](https://reksstudio.github.io/docs/index.md#contact).
* [Manual: Start](https://reksstudio.github.io/manual/index.md#overview) · [Install](https://reksstudio.github.io/docs/index.md#install) · [Cite](https://reksstudio.github.io/docs/index.md#cite) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
* [Back to the Results index](https://reksstudio.github.io/main/results/index.md#row-dissociation)

Other results: [QUEST](https://reksstudio.github.io/main/results/quest/index.md) · [Large molecules](https://reksstudio.github.io/main/results/large-molecules/index.md) · [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md) · [C<sub>2</sub>H<sub>4</sub> photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md)
