# QUEST vertical excitations — REKS Studio

HTML: <https://reksstudio.github.io/main/results/quest/>

Psi4 commit of these outputs: baff8fb12 (kk/reks.v42). Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# QUEST vertical excitations

S1, S2, T1 and T2 vertical excitation energies of 63 molecules from QUEST3/5/6/7 against theoretical best estimates (TBE): 214 state pairs (120 singlet, 94 triplet); SSR with BH\&HLYP, M08-SO and ωB97X, aug-cc-pVTZ.

MAE 0.065 / 0.067 / 0.074 eV (BH\&HLYP / M08-SO / ωB97X); median absolute error 0.035 / 0.034 / 0.036 eV.

|Δ| ≤ 0.1 eV for 175 / 176 / 171 of 214 state pairs; largest |Δ| 0.477 / 0.474 / 0.764 eV (same order of functionals).

One value per state, chosen as the closest to the TBE among converged calculations with different active spaces (2,2)–(8,8), SA ensembles and weights.

QUEST3: medium-sized molecules; QUEST5: additional molecules; QUEST6: intramolecular charge transfer; QUEST7: bicyclic systems.

S1, S2, T1, T2: order in the TBE list of the set. QUEST6 lists charge-transfer states only; its S1 is in general not the lowest singlet.

[Errors by state](#errors) · [By QUEST set](#sets) · [By active space](#spaces) · [SSR against TBE](#parity) · [Molecules](#molecules) · [Full table](#table) · [Setup and reference](#setup)

## Errors by state

Δ = E<sub>SSR</sub> − E<sub>TBE</sub>. MAE: mean absolute error; MSE: mean signed error; RMSD: root mean square of Δ; SDE: standard deviation of Δ; MedAE: median absolute error.

S1, N = 67: Δ = E(SSR) − E(TBE) per state pair; BH\&HLYP MAE 0.065 eV, MSE +0.030 eV; M08-SO MAE 0.073 eV, MSE −0.005 eV; ωB97X MAE 0.089 eV, MSE +0.067 eV

S2, N = 53: Δ = E(SSR) − E(TBE) per state pair; BH\&HLYP MAE 0.092 eV, MSE +0.022 eV; M08-SO MAE 0.075 eV, MSE +0.022 eV; ωB97X MAE 0.093 eV, MSE +0.059 eV

T1, N = 50: Δ = E(SSR) − E(TBE) per state pair; BH\&HLYP MAE 0.044 eV, MSE +0.015 eV; M08-SO MAE 0.062 eV, MSE +0.046 eV; ωB97X MAE 0.051 eV, MSE +0.043 eV

T2, N = 44: Δ = E(SSR) − E(TBE) per state pair; BH\&HLYP MAE 0.055 eV, MSE −0.002 eV; M08-SO MAE 0.053 eV, MSE +0.028 eV; ωB97X MAE 0.054 eV, MSE +0.038 eV

Δ / eV, common axis for all panels. One dot per state pair, linked to its molecule page; vertical bar: mean signed error (MSE); right: MAE / eV. Blue: singlets, orange: triplets.

All sets, per state

| States | Functional | N | MAE / eV | MSE / eV | RMSD / eV | SDE / eV | MedAE / eV |
| - | - | - | - | - | - | - | - |
| S1 | BH\&HLYP | 67 | 0.065 | +0.030 | 0.102 | 0.098 | 0.041 |
| | M08-SO | 67 | 0.073 | −0.005 | 0.121 | 0.122 | 0.032 |
| | ωB97X | 67 | 0.089 | +0.067 | 0.148 | 0.133 | 0.056 |
| S2 | BH\&HLYP | 53 | 0.092 | +0.022 | 0.157 | 0.157 | 0.035 |
| | M08-SO | 53 | 0.075 | +0.022 | 0.125 | 0.124 | 0.034 |
| | ωB97X | 53 | 0.093 | +0.059 | 0.179 | 0.170 | 0.033 |
| T1 | BH\&HLYP | 50 | 0.044 | +0.015 | 0.066 | 0.065 | 0.025 |
| | M08-SO | 50 | 0.062 | +0.046 | 0.086 | 0.073 | 0.055 |
| | ωB97X | 50 | 0.051 | +0.043 | 0.088 | 0.077 | 0.026 |
| T2 | BH\&HLYP | 44 | 0.055 | −0.002 | 0.089 | 0.090 | 0.030 |
| | M08-SO | 44 | 0.053 | +0.028 | 0.088 | 0.085 | 0.030 |
| | ωB97X | 44 | 0.054 | +0.038 | 0.092 | 0.085 | 0.034 |
| S1 + S2 | BH\&HLYP | 120 | 0.077 | +0.026 | 0.129 | 0.127 | 0.037 |
| | M08-SO | 120 | 0.074 | +0.007 | 0.123 | 0.123 | 0.034 |
| | ωB97X | 120 | 0.091 | +0.063 | 0.162 | 0.150 | 0.042 |
| T1 + T2 | BH\&HLYP | 94 | 0.049 | +0.007 | 0.078 | 0.078 | 0.028 |
| | M08-SO | 94 | 0.058 | +0.037 | 0.087 | 0.079 | 0.037 |
| | ωB97X | 94 | 0.053 | +0.041 | 0.090 | 0.080 | 0.029 |
| all | BH\&HLYP | 214 | 0.065 | +0.018 | 0.110 | 0.108 | 0.035 |
| | M08-SO | 214 | 0.067 | +0.020 | 0.109 | 0.107 | 0.034 |
| | ωB97X | 214 | 0.074 | +0.053 | 0.135 | 0.125 | 0.036 |

## By QUEST set

Per QUEST set, all states

| Set | Functional | N | MAE / eV | MSE / eV | RMSD / eV | SDE / eV | MedAE / eV |
| - | - | - | - | - | - | - | - |
| QUEST3 | BH\&HLYP | 104 | 0.057 | +0.002 | 0.101 | 0.101 | 0.029 |
| | M08-SO | 104 | 0.055 | +0.020 | 0.084 | 0.082 | 0.031 |
| | ωB97X | 104 | 0.041 | +0.022 | 0.069 | 0.065 | 0.024 |
| QUEST5 | BH\&HLYP | 46 | 0.076 | +0.033 | 0.125 | 0.122 | 0.040 |
| | M08-SO | 46 | 0.083 | +0.021 | 0.145 | 0.146 | 0.029 |
| | ωB97X | 46 | 0.097 | +0.067 | 0.186 | 0.175 | 0.037 |
| QUEST6 | BH\&HLYP | 24 | 0.073 | +0.034 | 0.122 | 0.120 | 0.038 |
| | M08-SO | 24 | 0.074 | −0.005 | 0.116 | 0.118 | 0.042 |
| | ωB97X | 24 | 0.098 | +0.075 | 0.154 | 0.137 | 0.060 |
| QUEST7 | BH\&HLYP | 40 | 0.067 | +0.031 | 0.104 | 0.101 | 0.037 |
| | M08-SO | 40 | 0.075 | +0.036 | 0.111 | 0.107 | 0.054 |
| | ωB97X | 40 | 0.119 | +0.106 | 0.178 | 0.145 | 0.076 |

Singlets and triplets per set

Per QUEST set, singlets and triplets

| Set, states | Functional | N | MAE / eV | MSE / eV | RMSD / eV | SDE / eV | MedAE / eV |
| - | - | - | - | - | - | - | - |
| QUEST3, S1 + S2 | BH\&HLYP | 53 | 0.064 | −0.002 | 0.120 | 0.121 | 0.025 |
| | M08-SO | 53 | 0.052 | +0.002 | 0.081 | 0.082 | 0.027 |
| | ωB97X | 53 | 0.048 | +0.018 | 0.081 | 0.080 | 0.028 |
| QUEST3, T1 + T2 | BH\&HLYP | 51 | 0.050 | +0.007 | 0.076 | 0.076 | 0.038 |
| | M08-SO | 51 | 0.059 | +0.039 | 0.087 | 0.078 | 0.036 |
| | ωB97X | 51 | 0.033 | +0.026 | 0.052 | 0.046 | 0.022 |
| QUEST5, S1 + S2 | BH\&HLYP | 23 | 0.104 | +0.058 | 0.158 | 0.151 | 0.053 |
| | M08-SO | 23 | 0.119 | +0.026 | 0.192 | 0.195 | 0.030 |
| | ωB97X | 23 | 0.126 | +0.089 | 0.238 | 0.226 | 0.047 |
| QUEST5, T1 + T2 | BH\&HLYP | 23 | 0.048 | +0.008 | 0.078 | 0.079 | 0.026 |
| | M08-SO | 23 | 0.048 | +0.016 | 0.074 | 0.073 | 0.029 |
| | ωB97X | 23 | 0.067 | +0.045 | 0.110 | 0.103 | 0.035 |
| QUEST6, S1 + S2 | BH\&HLYP | 24 | 0.073 | +0.034 | 0.122 | 0.120 | 0.038 |
| | M08-SO | 24 | 0.074 | −0.005 | 0.116 | 0.118 | 0.042 |
| | ωB97X | 24 | 0.098 | +0.075 | 0.154 | 0.137 | 0.060 |
| QUEST6, T1 + T2 | – | 0 | – | – | – | – | – |
| QUEST7, S1 + S2 | BH\&HLYP | 20 | 0.085 | +0.057 | 0.123 | 0.112 | 0.046 |
| | M08-SO | 20 | 0.082 | +0.014 | 0.121 | 0.123 | 0.057 |
| | ωB97X | 20 | 0.154 | +0.141 | 0.217 | 0.169 | 0.105 |
| QUEST7, T1 + T2 | BH\&HLYP | 20 | 0.048 | +0.006 | 0.081 | 0.083 | 0.018 |
| | M08-SO | 20 | 0.068 | +0.058 | 0.101 | 0.084 | 0.052 |
| | ωB97X | 20 | 0.084 | +0.071 | 0.130 | 0.111 | 0.045 |

## By active space

The same choice within one active space: per state, the value closest to the TBE among its SA ensembles and weights. Not a convergence series: orbitals and ensembles differ between the spaces. At (2,2) one SSR state stands for two TBE states of a molecule in 14 cases; 14 of the 2568 values have another excitation class than the value used. Both are seen on the molecule pages.

All sets, all states

| Active space | Functional | N | MAE / eV | MSE / eV | RMSD / eV | SDE / eV | MedAE / eV |
| - | - | - | - | - | - | - | - |
| (2,2) | BH\&HLYP | 214 | 0.332 | +0.052 | 0.472 | 0.470 | 0.258 |
| | M08-SO | 214 | 0.281 | +0.093 | 0.436 | 0.427 | 0.178 |
| | ωB97X | 214 | 0.311 | +0.157 | 0.495 | 0.470 | 0.229 |
| (4,4) | BH\&HLYP | 214 | 0.170 | +0.045 | 0.266 | 0.263 | 0.086 |
| | M08-SO | 214 | 0.189 | +0.077 | 0.288 | 0.279 | 0.097 |
| | ωB97X | 214 | 0.217 | +0.148 | 0.322 | 0.286 | 0.139 |
| (6,6) | BH\&HLYP | 214 | 0.292 | +0.174 | 0.492 | 0.461 | 0.203 |
| | M08-SO | 214 | 0.278 | +0.190 | 0.433 | 0.390 | 0.159 |
| | ωB97X | 214 | 0.288 | +0.241 | 0.473 | 0.408 | 0.185 |
| (8,8) | BH\&HLYP | 214 | 0.321 | +0.217 | 0.512 | 0.465 | 0.209 |
| | M08-SO | 214 | 0.316 | +0.233 | 0.510 | 0.454 | 0.219 |
| | ωB97X | 214 | 0.331 | +0.285 | 0.545 | 0.466 | 0.213 |

## SSR against TBE

BH\&HLYP: SSR against TBE excitation energy, 214 state pairs, TBE 0.88–8.15 eV; MAE 0.065 eV

M08-SO: SSR against TBE excitation energy, 214 state pairs, TBE 0.88–8.15 eV; MAE 0.067 eV

ωB97X: SSR against TBE excitation energy, 214 state pairs, TBE 0.88–8.15 eV; MAE 0.074 eV

* S1 (dot), S2 (ring)
* T1 (dot), T2 (ring)
* dashed: SSR = TBE

## Molecules

Drawings of the computed geometries: explicit hydrogens, no bond orders, one scale for all molecules. Δ / eV per state and functional; –: no pair for this state. A card opens the molecule page: every active space per state, SA ensembles, active orbitals and inputs.

* C
* H
* N
* O
* S

4 molecules are in two sets: azulene, benzothiadiazole, phthalazine, quinoxaline.

### QUEST3: 27 molecules {#quest3}

* ![acetone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_acetone.svg)

  [acetone](https://reksstudio.github.io/main/results/quest/quest3-acetone/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.115 | +0.064 | +0.049 |
  | S2 | +0.003 | +0.011 | −0.003 |
  | T1 | +0.016 | +0.061 | +0.001 |
  | T2 | +0.050 | −0.089 | −0.035 |

* ![acrolein: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_acrolein.svg)

  [acrolein](https://reksstudio.github.io/main/results/quest/quest3-acrolein/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.066 | −0.083 | +0.077 |
  | S2 | −0.032 | +0.100 | −0.009 |
  | T1 | −0.081 | −0.085 | +0.026 |
  | T2 | +0.007 | +0.009 | −0.012 |

* ![benzene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_benzene.svg)

  [benzene](https://reksstudio.github.io/main/results/quest/quest3-benzene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.212 | +0.232 | +0.314 |
  | S2 | −0.006 | −0.024 | −0.051 |
  | T1 | −0.002 | +0.129 | +0.070 |
  | T2 | +0.001 | −0.047 | +0.018 |

* ![butadiene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_butadiene.svg)

  [butadiene](https://reksstudio.github.io/main/results/quest/quest3-butadiene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.057 | −0.220 | +0.029 |
  | S2 | −0.014 | +0.007 | −0.021 |
  | T1 | +0.001 | +0.016 | −0.002 |
  | T2 | +0.021 | −0.013 | +0.036 |

* ![cyanoacetylene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanoacetylene.svg)

  [cyanoacetylene](https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.014 | +0.024 | −0.006 |
  | S2 | −0.477 | −0.033 | −0.109 |
  | T1 | +0.088 | +0.083 | +0.002 |
  | T2 | +0.029 | −0.004 | +0.003 |

* ![cyanoformaldehyde: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanoformaldehyde.svg)

  [cyanoformaldehyde](https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.045 | +0.032 | +0.049 |
  | S2 | +0.038 | −0.075 | −0.033 |
  | T1 | +0.011 | +0.072 | +0.029 |
  | T2 | −0.122 | +0.031 | +0.001 |

* ![cyanogen: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyanogen.svg)

  [cyanogen](https://reksstudio.github.io/main/results/quest/quest3-cyanogen/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.003 | −0.027 | +0.001 |
  | S2 | −0.453 | +0.051 | −0.040 |
  | T1 | −0.072 | +0.098 | −0.013 |
  | T2 | – | – | – |

* ![cyclopentadiene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopentadiene.svg)

  [cyclopentadiene](https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.011 | −0.010 | −0.039 |
  | S2 | +0.021 | −0.150 | −0.028 |
  | T1 | −0.021 | +0.018 | −0.008 |
  | T2 | −0.051 | −0.001 | +0.010 |

* ![cyclopropenethione: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopropenethione.svg)

  [cyclopropenethione](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.041 | +0.002 | +0.095 |
  | S2 | +0.079 | −0.019 | +0.019 |
  | T1 | −0.042 | +0.062 | −0.013 |
  | T2 | +0.056 | −0.003 | −0.002 |

* ![cyclopropenone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_cyclopropenone.svg)

  [cyclopropenone](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.002 | +0.080 | +0.010 |
  | S2 | +0.025 | −0.008 | +0.005 |
  | T1 | +0.012 | +0.029 | +0.006 |
  | T2 | −0.121 | −0.008 | −0.004 |

* ![diacetylene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_diacetylene.svg)

  [diacetylene](https://reksstudio.github.io/main/results/quest/quest3-diacetylene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.001 | +0.022 | −0.012 |
  | S2 | −0.087 | +0.076 | +0.012 |
  | T1 | +0.093 | +0.326 | +0.232 |
  | T2 | +0.003 | +0.003 | +0.012 |

* ![furan: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_furan.svg)

  [furan](https://reksstudio.github.io/main/results/quest/quest3-furan/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.001 | +0.008 | +0.031 |
  | S2 | −0.016 | +0.012 | −0.075 |
  | T1 | +0.012 | +0.024 | +0.084 |
  | T2 | −0.056 | +0.084 | +0.058 |

* ![glyoxal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_glyoxal.svg)

  [glyoxal](https://reksstudio.github.io/main/results/quest/quest3-glyoxal/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.131 | −0.012 | +0.015 |
  | S2 | −0.049 | −0.233 | −0.013 |
  | T1 | +0.086 | +0.089 | −0.015 |
  | T2 | +0.152 | +0.213 | +0.126 |

* ![imidazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_imidazole.svg)

  [imidazole](https://reksstudio.github.io/main/results/quest/quest3-imidazole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.023 | −0.006 | −0.074 |
  | S2 | −0.010 | −0.015 | −0.018 |
  | T1 | −0.002 | +0.074 | +0.022 |
  | T2 | +0.006 | +0.006 | −0.006 |

* ![isobutene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_isobutene.svg)

  [isobutene](https://reksstudio.github.io/main/results/quest/quest3-isobutene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.002 | +0.005 | +0.195 |
  | S2 | −0.035 | −0.067 | +0.021 |
  | T1 | +0.008 | +0.007 | +0.028 |
  | T2 | – | – | – |

* ![methylenecyclopropene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_methylenecyclopropene.svg)

  [methylenecyclopropene](https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.024 | −0.012 | +0.066 |
  | S2 | −0.007 | +0.041 | +0.042 |
  | T1 | −0.049 | −0.039 | +0.013 |
  | T2 | −0.207 | +0.057 | −0.048 |

* ![propynal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_propynal.svg)

  [propynal](https://reksstudio.github.io/main/results/quest/quest3-propynal/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.060 | +0.012 | −0.010 |
  | S2 | −0.163 | +0.077 | −0.037 |
  | T1 | −0.021 | −0.023 | +0.013 |
  | T2 | −0.004 | +0.013 | +0.032 |

* ![pyrazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrazine.svg)

  [pyrazine](https://reksstudio.github.io/main/results/quest/quest3-pyrazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.031 | −0.003 | −0.006 |
  | S2 | +0.002 | −0.031 | −0.035 |
  | T1 | +0.135 | +0.036 | +0.042 |
  | T2 | −0.058 | +0.174 | +0.041 |

* ![pyridazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyridazine.svg)

  [pyridazine](https://reksstudio.github.io/main/results/quest/quest3-pyridazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.003 | +0.011 | −0.022 |
  | S2 | +0.001 | +0.027 | +0.000 |
  | T1 | +0.024 | −0.022 | −0.013 |
  | T2 | −0.045 | −0.042 | +0.046 |

* ![pyridine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyridine.svg)

  [pyridine](https://reksstudio.github.io/main/results/quest/quest3-pyridine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.042 | −0.039 | −0.046 |
  | S2 | +0.232 | +0.279 | +0.332 |
  | T1 | −0.039 | +0.165 | +0.081 |
  | T2 | −0.038 | −0.008 | +0.032 |

* ![pyrimidine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrimidine.svg)

  [pyrimidine](https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.021 | −0.019 | +0.021 |
  | S2 | +0.027 | −0.047 | −0.031 |
  | T1 | +0.043 | −0.081 | +0.029 |
  | T2 | −0.007 | +0.152 | +0.058 |

* ![pyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_pyrrole.svg)

  [pyrrole](https://reksstudio.github.io/main/results/quest/quest3-pyrrole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.006 | +0.000 | −0.027 |
  | S2 | +0.007 | +0.000 | −0.012 |
  | T1 | +0.052 | +0.087 | +0.059 |
  | T2 | +0.021 | −0.005 | +0.022 |

* ![tetrazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_tetrazine.svg)

  [tetrazine](https://reksstudio.github.io/main/results/quest/quest3-tetrazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.153 | −0.032 | −0.002 |
  | S2 | +0.323 | +0.090 | +0.049 |
  | T1 | +0.127 | +0.018 | +0.010 |
  | T2 | +0.300 | +0.068 | +0.022 |

* ![thioacetone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thioacetone.svg)

  [thioacetone](https://reksstudio.github.io/main/results/quest/quest3-thioacetone/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.019 | −0.064 | +0.097 |
  | S2 | +0.024 | −0.002 | −0.003 |
  | T1 | −0.034 | +0.011 | +0.001 |
  | T2 | +0.002 | +0.001 | −0.008 |

* ![thiophene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thiophene.svg)

  [thiophene](https://reksstudio.github.io/main/results/quest/quest3-thiophene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.009 | +0.096 | +0.118 |
  | S2 | +0.061 | +0.034 | −0.022 |
  | T1 | −0.014 | +0.109 | +0.026 |
  | T2 | +0.004 | −0.019 | +0.000 |

* ![thiopropynal: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_thiopropynal.svg)

  [thiopropynal](https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.030 | −0.070 | +0.017 |
  | S2 | – | – | – |
  | T1 | +0.043 | −0.005 | +0.094 |
  | T2 | – | – | – |

* ![triazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest3_triazine.svg)

  [triazine](https://reksstudio.github.io/main/results/quest/quest3-triazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.053 | +0.019 | +0.088 |
  | S2 | +0.017 | −0.019 | −0.014 |
  | T1 | +0.006 | +0.149 | +0.106 |
  | T2 | +0.043 | +0.024 | +0.037 |

### QUEST5: 13 molecules {#quest5}

* ![azanaphthalene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_azanaphthalene.svg)

  [azanaphthalene](https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.180 | −0.004 | +0.047 |
  | S2 | +0.403 | +0.419 | +0.695 |
  | T1 | +0.198 | +0.024 | +0.079 |
  | T2 | +0.000 | −0.060 | −0.067 |

* ![benzoquinone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_benzoquinone.svg)

  [benzoquinone](https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.053 | +0.044 | +0.006 |
  | S2 | −0.024 | +0.022 | +0.096 |
  | T1 | −0.082 | −0.008 | −0.006 |
  | T2 | −0.036 | +0.060 | +0.085 |

* ![cyclopentadienethione: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_cyclopentadienethione.svg)

  [cyclopentadienethione](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.003 | +0.004 | −0.002 |
  | S2 | +0.012 | +0.068 | −0.019 |
  | T1 | −0.006 | +0.000 | +0.000 |
  | T2 | −0.008 | −0.008 | −0.017 |

* ![cyclopentadienone: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_cyclopentadienone.svg)

  [cyclopentadienone](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.098 | +0.009 | −0.137 |
  | S2 | −0.018 | +0.016 | +0.015 |
  | T1 | −0.026 | −0.013 | −0.062 |
  | T2 | −0.002 | +0.025 | +0.062 |

* ![diazirine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_diazirine.svg)

  [diazirine](https://reksstudio.github.io/main/results/quest/quest5-diazirine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.031 | +0.022 | +0.012 |
  | S2 | +0.022 | −0.013 | −0.008 |
  | T1 | −0.064 | −0.017 | +0.012 |
  | T2 | +0.017 | −0.089 | −0.038 |

* ![hexatriene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_hexatriene.svg)

  [hexatriene](https://reksstudio.github.io/main/results/quest/quest5-hexatriene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.225 | −0.445 | +0.000 |
  | S2 | −0.044 | −0.004 | −0.003 |
  | T1 | +0.006 | +0.055 | +0.104 |
  | T2 | −0.058 | +0.054 | +0.032 |

* ![maleimide: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_maleimide.svg)

  [maleimide](https://reksstudio.github.io/main/results/quest/quest5-maleimide/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.060 | −0.051 | +0.073 |
  | S2 | +0.233 | +0.146 | −0.218 |
  | T1 | +0.021 | +0.029 | +0.035 |
  | T2 | +0.000 | +0.002 | +0.015 |

* ![naphthalene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_naphthalene.svg)

  [naphthalene](https://reksstudio.github.io/main/results/quest/quest5-naphthalene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.442 | +0.474 | +0.764 |
  | S2 | −0.014 | −0.209 | +0.000 |
  | T1 | +0.048 | +0.096 | +0.111 |
  | T2 | +0.227 | +0.276 | +0.375 |

* ![nitroxyl: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_nitroxyl.svg)

  [nitroxyl](https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.190 | +0.026 | −0.031 |
  | S2 | −0.087 | +0.025 | +0.116 |
  | T1 | +0.136 | −0.086 | −0.027 |
  | T2 | −0.095 | +0.031 | +0.014 |

* ![octatetraene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_octatetraene.svg)

  [octatetraene](https://reksstudio.github.io/main/results/quest/quest5-octatetraene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.052 | −0.308 | −0.016 |
  | S2 | +0.053 | +0.003 | +0.071 |
  | T1 | −0.044 | +0.062 | +0.091 |
  | T2 | −0.009 | −0.049 | +0.276 |

* ![streptocyanine-C3: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_strepto-c3.svg)

  [streptocyanine-C3](https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.035 | +0.156 | +0.157 |
  | S2 | – | – | – |
  | T1 | −0.002 | −0.016 | −0.020 |
  | T2 | – | – | – |

* ![streptocyanine-C5: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_strepto-c5.svg)

  [streptocyanine-C5](https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.009 | +0.231 | +0.315 |
  | S2 | – | – | – |
  | T1 | −0.003 | +0.013 | +0.001 |
  | T2 | – | – | – |

* ![thioacrolein: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest5_thioacrolein.svg)

  [thioacrolein](https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.100 | −0.030 | +0.106 |
  | S2 | – | – | – |
  | T1 | −0.027 | −0.020 | −0.019 |
  | T2 | – | – | – |

### QUEST6: 17 molecules {#quest6}

* ![aminobenzonitrile: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_aminobenzonitrile.svg)

  [aminobenzonitrile](https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.037 | +0.078 | +0.068 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![aniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_aniline.svg)

  [aniline](https://reksstudio.github.io/main/results/quest/quest6-aniline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.014 | −0.034 | +0.078 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![azulene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_azulene.svg)

  [azulene](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.039 | −0.200 | +0.061 |
  | S2 | +0.465 | +0.400 | +0.574 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![benzonitrile: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzonitrile.svg)

  [benzonitrile](https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.011 | +0.032 | +0.072 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![benzothiadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzothiadiazole.svg)

  [benzothiadiazole](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.045 | −0.057 | +0.128 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![dimethylaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dimethylaniline.svg)

  [dimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.206 | +0.124 | +0.218 |
  | S2 | −0.018 | −0.005 | +0.059 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![dipeptide: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dipeptide.svg)

  [dipeptide](https://reksstudio.github.io/main/results/quest/quest6-dipeptide/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.031 | −0.037 | −0.027 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![DMABN: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_dmabn.svg)

  [DMABN](https://reksstudio.github.io/main/results/quest/quest6-dmabn/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.007 | +0.004 | +0.128 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![N-phenylpyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_n-phenylpyrrole.svg)

  [N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.053 | −0.012 | −0.111 |
  | S2 | −0.079 | +0.008 | +0.042 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![nitroaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitroaniline.svg)

  [nitroaniline](https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.005 | −0.003 | +0.001 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![nitrobenzene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitrobenzene.svg)

  [nitrobenzene](https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.065 | −0.158 | +0.047 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![nitrodimethylaniline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_nitrodimethylaniline.svg)

  [nitrodimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.023 | +0.007 | +0.048 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![NPNO: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_npno.svg)

  [NPNO](https://reksstudio.github.io/main/results/quest/quest6-npno/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.136 | −0.094 | +0.056 |
  | S2 | – | – | – |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![phthalazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_phthalazine.svg)

  [phthalazine](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.014 | −0.109 | −0.082 |
  | S2 | +0.012 | +0.047 | −0.020 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![quinoxaline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_quinoxaline.svg)

  [quinoxaline](https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.019 | +0.000 | +0.039 |
  | S2 | +0.171 | +0.110 | +0.301 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![twisted DMABN: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_tdmabn.svg)

  [twisted DMABN](https://reksstudio.github.io/main/results/quest/quest6-tdmabn/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.043 | −0.090 | +0.099 |
  | S2 | +0.026 | +0.008 | −0.037 |
  | T1 | – | – | – |
  | T2 | – | – | – |

* ![twisted N-phenylpyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_twisted-n-phenylpyrrole.svg)

  [twisted N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.143 | −0.160 | +0.040 |
  | S2 | +0.093 | +0.010 | +0.014 |
  | T1 | – | – | – |
  | T2 | – | – | – |

### QUEST7: 10 molecules {#quest7}

* ![azulene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_azulene.svg)

  [azulene](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.170 | +0.245 | +0.152 |
  | S2 | −0.038 | −0.200 | +0.062 |
  | T1 | +0.054 | +0.113 | +0.085 |
  | T2 | +0.198 | +0.322 | +0.240 |

* ![benzothiadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_benzothiadiazole.svg)

  [benzothiadiazole](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.044 | −0.058 | +0.127 |
  | S2 | +0.036 | −0.010 | +0.181 |
  | T1 | +0.000 | +0.130 | +0.073 |
  | T2 | −0.032 | −0.009 | −0.035 |

* ![benzoxadiazole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_benzoxadiazole.svg)

  [benzoxadiazole](https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.048 | +0.011 | −0.014 |
  | S2 | −0.004 | +0.072 | +0.109 |
  | T1 | −0.016 | +0.046 | +0.022 |
  | T2 | −0.029 | +0.006 | −0.024 |

* ![diketopyrrolopyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_diketopyrrolopyrrole.svg)

  [diketopyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.057 | −0.011 | +0.159 |
  | S2 | −0.084 | −0.128 | −0.032 |
  | T1 | +0.004 | +0.014 | +0.010 |
  | T2 | +0.014 | −0.004 | +0.017 |

* ![furofuran: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_furofuran.svg)

  [furofuran](https://reksstudio.github.io/main/results/quest/quest7-furofuran/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.008 | +0.032 | +0.090 |
  | S2 | +0.061 | +0.059 | +0.016 |
  | T1 | −0.052 | +0.000 | −0.007 |
  | T2 | −0.128 | −0.031 | +0.037 |

* ![phthalazine: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_phthalazine.svg)

  [phthalazine](https://reksstudio.github.io/main/results/quest/quest7-phthalazine/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.002 | −0.097 | −0.070 |
  | S2 | +0.020 | −0.050 | −0.012 |
  | T1 | +0.001 | +0.055 | +0.079 |
  | T2 | −0.112 | −0.049 | −0.040 |

* ![pyrrolopyrrole: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_pyrrolopyrrole.svg)

  [pyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.044 | +0.055 | +0.101 |
  | S2 | −0.094 | +0.000 | +0.036 |
  | T1 | +0.008 | +0.094 | +0.101 |
  | T2 | −0.041 | +0.054 | +0.137 |

* ![quinoxaline: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest6_quinoxaline.svg)

  [quinoxaline](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | −0.011 | −0.044 | +0.009 |
  | S2 | +0.285 | +0.356 | +0.587 |
  | T1 | −0.007 | +0.059 | +0.020 |
  | T2 | +0.020 | −0.003 | −0.022 |

* ![thienothiophene: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_thienothiophene.svg)

  [thienothiophene](https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.201 | −0.001 | +0.330 |
  | S2 | +0.258 | −0.010 | +0.343 |
  | T1 | +0.010 | +0.076 | +0.133 |
  | T2 | −0.002 | +0.029 | +0.115 |

* ![TTF: drawing of the computed geometry](https://reksstudio.github.io/figures/quest/mol/quest7_ttf.svg)

  [TTF](https://reksstudio.github.io/main/results/quest/quest7-ttf/index.md)

  | Δ | BH\&HLYP | M08-SO | ωB97X |
  | - | - | - | - |
  | S1 | +0.232 | +0.121 | +0.422 |
  | S2 | +0.010 | −0.071 | +0.224 |
  | T1 | +0.232 | +0.179 | +0.436 |
  | T2 | −0.008 | +0.079 | +0.051 |

## Full table

Per functional: E<sub>SSR</sub>, Δ and the active space of the value. Irrep: of the TBE state; in parentheses of the SSR state where the label differs, one per functional where the three differ.

Functional

\[x] BH\&HLYP \[ ] M08-SO \[ ] ωB97X

| Molecule | State | TBE / eV | BH\&HLYP / eV | Δ / eV | Active space | M08-SO / eV | Δ / eV | Active space | ωB97X / eV | Δ / eV | Active space | Character | Irrep |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| [acetone](https://reksstudio.github.io/main/results/quest/quest3-acetone/index.md) | S1 | 4.47 | 4.585 | +0.115 | (4,4) | 4.534 | +0.064 | (4,4) | 4.519 | +0.049 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 6.46 | 6.463 | +0.003 | (4,4) | 6.471 | +0.011 | (4,4) | 6.457 | −0.003 | (8,8) | n→R | B<sub>2</sub> |
| | T1 | 4.13 | 4.146 | +0.016 | (4,4) | 4.191 | +0.061 | (6,6) | 4.131 | +0.001 | (6,6) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T2 | 6.25 | 6.300 | +0.050 | (6,6) | 6.161 | −0.089 | (2,2) | 6.215 | −0.035 | (2,2) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [acrolein](https://reksstudio.github.io/main/results/quest/quest3-acrolein/index.md) | S1 | 3.78 | 3.846 | +0.066 | (4,4) | 3.697 | −0.083 | (4,4) | 3.857 | +0.077 | (8,8) | n→π<sup>\*</sup> | A′′ |
| | S2 | 6.69 | 6.658 | −0.032 | (2,2) | 6.790 | +0.100 | (6,6) | 6.681 | −0.009 | (8,8) | π→π<sup>\*</sup> | A′ |
| | T1 | 3.51 | 3.429 | −0.081 | (4,4) | 3.425 | −0.085 | (4,4) | 3.536 | +0.026 | (8,8) | n→π<sup>\*</sup> | A′′ |
| | T2 | 3.94 | 3.947 | +0.007 | (8,8) | 3.949 | +0.009 | (4,4) | 3.928 | −0.012 | (4,4) | π→π<sup>\*</sup> | A′ |
| [benzene](https://reksstudio.github.io/main/results/quest/quest3-benzene/index.md) | S1 | 5.06 | 5.272 | +0.212 | (6,6) | 5.292 | +0.232 | (6,6) | 5.374 | +0.314 | (6,6) | π→π<sup>\*</sup> | B<sub>2u</sub> (B<sub>3u</sub><sup>a</sup>) |
| | S2 | 6.45 | 6.444 | −0.006 | (6,6) | 6.426 | −0.024 | (2,2) | 6.399 | −0.051 | (8,8) | π→π<sup>\*</sup> | B<sub>1u</sub> (B<sub>2u</sub><sup>a</sup>) |
| | T1 | 4.16 | 4.158 | −0.002 | (6,6) | 4.289 | +0.129 | (6,6) | 4.230 | +0.070 | (6,6) | π→π<sup>\*</sup> | B<sub>1u</sub> (B<sub>2u</sub><sup>a</sup>) |
| | T2 | 4.85 | 4.851 | +0.001 | (6,6) | 4.803 | −0.047 | (2,2) | 4.868 | +0.018 | (6,6) | π→π<sup>\*</sup> | E<sub>1u</sub> (B<sub>2u</sub><sup>a</sup>) |
| [butadiene](https://reksstudio.github.io/main/results/quest/quest3-butadiene/index.md) | S1 | 6.22 | 6.163 | −0.057 | (6,6) | 6.000 | −0.220 | (8,8) | 6.248 | +0.029 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | S2 | 6.33 | 6.316 | −0.014 | (2,2) | 6.337 | +0.007 | (2,2) | 6.309 | −0.021 | (2,2) | π→R | B<sub>g</sub> |
| | T1 | 3.36 | 3.361 | +0.001 | (4,4) | 3.376 | +0.016 | (4,4) | 3.358 | −0.002 | (4,4) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 5.20 | 5.221 | +0.021 | (8,8) | 5.187 | −0.013 | (6,6) | 5.236 | +0.036 | (6,6) | π→π<sup>\*</sup> | A<sub>g</sub> |
| [cyanoacetylene](https://reksstudio.github.io/main/results/quest/quest3-cyanoacetylene/index.md) | S1 | 5.80 | 5.785 | −0.014 | (6,6) | 5.824 | +0.024 | (6,6) | 5.794 | −0.006 | (4,4) | π→π<sup>\*</sup> | Σ<sup>−</sup> (A<sub>2</sub><sup>a</sup>) |
| | S2 | 6.07 | 5.593 | −0.477 | (6,6) | 6.037 | −0.033 | (6,6) | 5.961 | −0.109 | (6,6) | π→π<sup>\*</sup> | Δ (A<sub>2</sub><sup>a</sup>) |
| | T1 | 4.44 | 4.528 | +0.088 | (8,8) | 4.523 | +0.083 | (8,8) | 4.442 | +0.002 | (8,8) | π→π<sup>\*</sup> | Σ<sup>+</sup> (A<sub>1</sub><sup>a</sup>) |
| | T2 | 5.21 | 5.239 | +0.029 | (6,6) | 5.206 | −0.004 | (4,4) | 5.213 | +0.003 | (4,4) | π→π<sup>\*</sup> | Δ (A<sub>2</sub><sup>a</sup> / A<sub>1</sub><sup>a</sup> / A<sub>2</sub><sup>a</sup>) |
| [cyanoformaldehyde](https://reksstudio.github.io/main/results/quest/quest3-cyanoformaldehyde/index.md) | S1 | 3.81 | 3.765 | −0.045 | (4,4) | 3.842 | +0.032 | (4,4) | 3.859 | +0.049 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | S2 | 6.46 | 6.498 | +0.038 | (6,6) | 6.385 | −0.075 | (6,6) | 6.427 | −0.033 | (6,6) | π→π<sup>\*</sup> | A′′ |
| | T1 | 3.44 | 3.451 | +0.011 | (4,4) | 3.512 | +0.072 | (4,4) | 3.469 | +0.029 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | T2 | 5.01 | 4.888 | −0.122 | (2,2) | 5.041 | +0.031 | (6,6) | 5.011 | +0.001 | (2,2) | π→π<sup>\*</sup> | A′ |
| [cyanogen](https://reksstudio.github.io/main/results/quest/quest3-cyanogen/index.md) | S1 | 6.39 | 6.387 | −0.003 | (6,6) | 6.362 | −0.027 | (8,8) | 6.391 | +0.001 | (6,6) | π→π<sup>\*</sup> | Σ<sub>u</sub><sup>−</sup> (A<sub>u</sub><sup>a</sup>) |
| | S2 | 6.66 | 6.207 | −0.453 | (6,6) | 6.711 | +0.051 | (6,6) | 6.620 | −0.040 | (6,6) | π→π<sup>\*</sup> | Δ<sub>u</sub> (A<sub>u</sub><sup>a</sup>) |
| | T1 | 4.91 | 4.838 | −0.072 | (8,8) | 5.008 | +0.098 | (8,8) | 4.897 | −0.013 | (8,8) | π→π<sup>\*</sup> | Σ<sub>u</sub><sup>+</sup> (B<sub>1u</sub><sup>a</sup>) |
| [cyclopentadiene](https://reksstudio.github.io/main/results/quest/quest3-cyclopentadiene/index.md) | S1 | 5.54 | 5.529 | −0.011 | (6,6) | 5.530 | −0.010 | (6,6) | 5.501 | −0.039 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 5.78 | 5.801 | +0.021 | (6,6) | 5.630 | −0.150 | (6,6) | 5.752 | −0.028 | (6,6) | π→R | A<sub>2</sub> |
| | T1 | 3.31 | 3.289 | −0.021 | (4,4) | 3.329 | +0.018 | (4,4) | 3.302 | −0.008 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 5.11 | 5.059 | −0.051 | (8,8) | 5.109 | −0.001 | (4,4) | 5.120 | +0.010 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [cyclopropenethione](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenethione/index.md) | S1 | 3.41 | 3.451 | +0.041 | (4,4) | 3.412 | +0.002 | (2,2) | 3.505 | +0.095 | (8,8) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 3.45 | 3.529 | +0.079 | (4,4) | 3.431 | −0.019 | (4,4) | 3.469 | +0.019 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T1 | 3.28 | 3.238 | −0.042 | (4,4) | 3.341 | +0.062 | (4,4) | 3.267 | −0.013 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T2 | 3.32 | 3.376 | +0.056 | (4,4) | 3.317 | −0.003 | (4,4) | 3.318 | −0.002 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| [cyclopropenone](https://reksstudio.github.io/main/results/quest/quest3-cyclopropenone/index.md) | S1 | 4.26 | 4.262 | +0.002 | (6,6) | 4.340 | +0.080 | (6,6) | 4.270 | +0.010 | (6,6) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 5.55 | 5.575 | +0.025 | (4,4) | 5.542 | −0.008 | (4,4) | 5.555 | +0.005 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T1 | 3.93 | 3.942 | +0.012 | (6,6) | 3.959 | +0.029 | (6,6) | 3.936 | +0.006 | (6,6) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T2 | 4.88 | 4.759 | −0.121 | (2,2) | 4.872 | −0.008 | (4,4) | 4.876 | −0.004 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [diacetylene](https://reksstudio.github.io/main/results/quest/quest3-diacetylene/index.md) | S1 | 5.33 | 5.329 | −0.001 | (6,6) | 5.352 | +0.022 | (6,6) | 5.318 | −0.012 | (6,6) | π→π<sup>\*</sup> | Σ<sub>u</sub><sup>−</sup> (A<sub>u</sub><sup>a</sup>) |
| | S2 | 5.61 | 5.523 | −0.087 | (6,6) | 5.686 | +0.076 | (6,6) | 5.622 | +0.012 | (6,6) | π→π<sup>\*</sup> | Δ<sub>u</sub> (A<sub>u</sub><sup>a</sup>) |
| | T1 | 4.10 | 4.192 | +0.093 | (8,8) | 4.426 | +0.326 | (8,8) | 4.332 | +0.232 | (8,8) | π→π<sup>\*</sup> | Σ<sub>u</sub><sup>+</sup> (B<sub>1u</sub><sup>a</sup>) |
| | T2 | 4.78 | 4.784 | +0.003 | (6,6) | 4.783 | +0.003 | (8,8) | 4.792 | +0.012 | (4,4) | π→π<sup>\*</sup> | Δ<sub>u</sub> (A<sub>u</sub><sup>a</sup> / A<sub>u</sub><sup>a</sup> / B<sub>1u</sub><sup>a</sup>) |
| [furan](https://reksstudio.github.io/main/results/quest/quest3-furan/index.md) | S1 | 6.09 | 6.091 | +0.001 | (2,2) | 6.098 | +0.008 | (2,2) | 6.121 | +0.031 | (2,2) | π→R | A<sub>2</sub> |
| | S2 | 6.37 | 6.354 | −0.016 | (2,2) | 6.382 | +0.012 | (8,8) | 6.295 | −0.075 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 4.20 | 4.212 | +0.012 | (2,2) | 4.224 | +0.024 | (4,4) | 4.284 | +0.084 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 5.46 | 5.404 | −0.056 | (4,4) | 5.544 | +0.084 | (6,6) | 5.518 | +0.058 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [glyoxal](https://reksstudio.github.io/main/results/quest/quest3-glyoxal/index.md) | S1 | 2.88 | 2.749 | −0.131 | (8,8) | 2.868 | −0.012 | (2,2) | 2.895 | +0.015 | (2,2) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | S2 | 4.24 | 4.191 | −0.049 | (8,8) | 4.007 | −0.233 | (4,4) | 4.227 | −0.013 | (8,8) | n→π<sup>\*</sup> | B<sub>g</sub> |
| | T1 | 2.49 | 2.576 | +0.086 | (2,2) | 2.579 | +0.089 | (2,2) | 2.475 | −0.015 | (2,2) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | T2 | 3.89 | 4.042 | +0.152 | (4,4) | 4.103 | +0.213 | (8,8) | 4.016 | +0.126 | (8,8) | n→π<sup>\*</sup> | B<sub>g</sub> |
| [imidazole](https://reksstudio.github.io/main/results/quest/quest3-imidazole/index.md) | S1 | 5.71 | 5.687 | −0.023 | (4,4) | 5.704 | −0.006 | (4,4) | 5.636 | −0.074 | (2,2) | π→R | A′′ |
| | S2 | 6.41 | 6.400 | −0.010 | (4,4) | 6.395 | −0.015 | (2,2) | 6.392 | −0.018 | (6,6) | π→π<sup>\*</sup> | A′ |
| | T1 | 4.73 | 4.729 | −0.002 | (2,2) | 4.804 | +0.074 | (2,2) | 4.752 | +0.022 | (2,2) | π→π<sup>\*</sup> | A′ |
| | T2 | 5.66 | 5.666 | +0.006 | (4,4) | 5.666 | +0.006 | (4,4) | 5.654 | −0.006 | (2,2) | π→R | A′′ |
| [isobutene](https://reksstudio.github.io/main/results/quest/quest3-isobutene/index.md) | S1 | 6.46 | 6.458 | −0.002 | (4,4) | 6.465 | +0.005 | (4,4) | 6.655 | +0.195 | (2,2) | π→R | B<sub>1</sub> |
| | S2 | 7.01 | 6.975 | −0.035 | (2,2) | 6.943 | −0.067 | (2,2) | 7.031 | +0.021 | (2,2) | π→R | A<sub>1</sub> |
| | T1 | 4.53 | 4.538 | +0.008 | (6,6) | 4.537 | +0.007 | (4,4) | 4.558 | +0.028 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [methylenecyclopropene](https://reksstudio.github.io/main/results/quest/quest3-methylenecyclopropene/index.md) | S1 | 4.28 | 4.256 | −0.024 | (6,6) | 4.268 | −0.012 | (2,2) | 4.346 | +0.066 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 5.44 | 5.433 | −0.007 | (8,8) | 5.481 | +0.041 | (8,8) | 5.482 | +0.042 | (8,8) | π→R | B<sub>1</sub> |
| | T1 | 3.49 | 3.441 | −0.049 | (4,4) | 3.451 | −0.039 | (2,2) | 3.503 | +0.013 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 4.74 | 4.533 | −0.207 | (2,2) | 4.797 | +0.057 | (2,2) | 4.692 | −0.048 | (2,2) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [propynal](https://reksstudio.github.io/main/results/quest/quest3-propynal/index.md) | S1 | 3.80 | 3.860 | +0.060 | (8,8) | 3.812 | +0.012 | (8,8) | 3.790 | −0.010 | (8,8) | n→π<sup>\*</sup> | A′′ |
| | S2 | 5.54 | 5.377 | −0.163 | (8,8) | 5.617 | +0.077 | (8,8) | 5.503 | −0.037 | (6,6) | π→π<sup>\*</sup> | A′′ |
| | T1 | 3.47 | 3.450 | −0.021 | (8,8) | 3.447 | −0.023 | (8,8) | 3.483 | +0.013 | (8,8) | n→π<sup>\*</sup> | A′′ |
| | T2 | 4.47 | 4.466 | −0.004 | (8,8) | 4.483 | +0.013 | (2,2) | 4.502 | +0.032 | (4,4) | π→π<sup>\*</sup> | A′ |
| [pyrazine](https://reksstudio.github.io/main/results/quest/quest3-pyrazine/index.md) | S1 | 4.15 | 4.181 | +0.031 | (4,4) | 4.147 | −0.003 | (4,4) | 4.144 | −0.006 | (4,4) | n→π<sup>\*</sup> | B<sub>3u</sub> |
| | S2 | 4.98 | 4.982 | +0.002 | (4,4) | 4.949 | −0.031 | (6,6) | 4.945 | −0.035 | (4,4) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | T1 | 3.59 | 3.725 | +0.135 | (4,4) | 3.626 | +0.036 | (4,4) | 3.632 | +0.042 | (4,4) | n→π<sup>\*</sup> | B<sub>3u</sub> |
| | T2 | 4.35 | 4.292 | −0.058 | (8,8) | 4.524 | +0.174 | (6,6) | 4.391 | +0.041 | (6,6) | π→π<sup>\*</sup> | B<sub>1u</sub> |
| [pyridazine](https://reksstudio.github.io/main/results/quest/quest3-pyridazine/index.md) | S1 | 3.83 | 3.833 | +0.003 | (6,6) | 3.841 | +0.011 | (4,4) | 3.808 | −0.022 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 4.37 | 4.371 | +0.001 | (4,4) | 4.397 | +0.027 | (6,6) | 4.370 | +0.000 | (6,6) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T1 | 3.19 | 3.214 | +0.024 | (4,4) | 3.167 | −0.022 | (2,2) | 3.177 | −0.013 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T2 | 4.11 | 4.065 | −0.045 | (4,4) | 4.068 | −0.042 | (2,2) | 4.157 | +0.046 | (6,6) | n→π<sup>\*</sup> | A<sub>2</sub> |
| [pyridine](https://reksstudio.github.io/main/results/quest/quest3-pyridine/index.md) | S1 | 4.95 | 4.908 | −0.042 | (2,2) | 4.911 | −0.039 | (2,2) | 4.904 | −0.046 | (2,2) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 5.14 | 5.372 | +0.232 | (6,6) | 5.419 | +0.279 | (6,6) | 5.472 | +0.332 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 4.30 | 4.261 | −0.039 | (6,6) | 4.465 | +0.165 | (6,6) | 4.381 | +0.081 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | T2 | 4.46 | 4.422 | −0.038 | (6,6) | 4.452 | −0.008 | (8,8) | 4.492 | +0.032 | (6,6) | n→π<sup>\*</sup> | B<sub>1</sub> |
| [pyrimidine](https://reksstudio.github.io/main/results/quest/quest3-pyrimidine/index.md) | S1 | 4.44 | 4.419 | −0.021 | (6,6) | 4.421 | −0.019 | (4,4) | 4.461 | +0.021 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 4.85 | 4.877 | +0.027 | (4,4) | 4.803 | −0.047 | (4,4) | 4.819 | −0.031 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T1 | 4.09 | 4.133 | +0.043 | (4,4) | 4.009 | −0.081 | (6,6) | 4.119 | +0.029 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T2 | 4.51 | 4.503 | −0.007 | (6,6) | 4.662 | +0.152 | (6,6) | 4.568 | +0.058 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [pyrrole](https://reksstudio.github.io/main/results/quest/quest3-pyrrole/index.md) | S1 | 5.24 | 5.246 | +0.006 | (2,2) | 5.240 | +0.000 | (2,2) | 5.213 | −0.027 | (2,2) | π→R | A<sub>2</sub> |
| | S2 | 6.00 | 6.007 | +0.007 | (2,2) | 6.000 | +0.000 | (2,2) | 5.988 | −0.012 | (2,2) | π→R | A<sub>2</sub> |
| | T1 | 4.51 | 4.562 | +0.052 | (2,2) | 4.597 | +0.087 | (2,2) | 4.569 | +0.059 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 5.21 | 5.231 | +0.021 | (2,2) | 5.205 | −0.005 | (2,2) | 5.232 | +0.022 | (2,2) | π→R | A<sub>2</sub> |
| [tetrazine](https://reksstudio.github.io/main/results/quest/quest3-tetrazine/index.md) | S1 | 2.47 | 2.623 | +0.153 | (6,6) | 2.438 | −0.032 | (6,6) | 2.469 | −0.002 | (6,6) | n→π<sup>\*</sup> | B<sub>3u</sub> |
| | S2 | 3.69 | 4.013 | +0.323 | (6,6) | 3.780 | +0.090 | (6,6) | 3.739 | +0.049 | (6,6) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | T1 | 1.85 | 1.977 | +0.127 | (6,6) | 1.868 | +0.018 | (6,6) | 1.861 | +0.010 | (6,6) | n→π<sup>\*</sup> | B<sub>3u</sub> |
| | T2 | 3.45 | 3.750 | +0.300 | (6,6) | 3.518 | +0.068 | (6,6) | 3.472 | +0.022 | (6,6) | n→π<sup>\*</sup> | A<sub>u</sub> |
| [thioacetone](https://reksstudio.github.io/main/results/quest/quest3-thioacetone/index.md) | S1 | 2.53 | 2.549 | +0.019 | (4,4) | 2.466 | −0.064 | (2,2) | 2.627 | +0.097 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 5.56 | 5.584 | +0.024 | (4,4) | 5.558 | −0.002 | (4,4) | 5.557 | −0.003 | (8,8) | n→R | B<sub>2</sub> |
| | T1 | 2.33 | 2.296 | −0.034 | (4,4) | 2.341 | +0.011 | (4,4) | 2.331 | +0.001 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T2 | 3.45 | 3.452 | +0.002 | (4,4) | 3.451 | +0.001 | (2,2) | 3.442 | −0.008 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [thiophene](https://reksstudio.github.io/main/results/quest/quest3-thiophene/index.md) | S1 | 5.64 | 5.649 | +0.009 | (4,4) | 5.736 | +0.096 | (4,4) | 5.758 | +0.118 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | S2 | 5.98 | 6.042 | +0.061 | (2,2) | 6.014 | +0.034 | (4,4) | 5.958 | −0.022 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 3.97 | 3.957 | −0.014 | (2,2) | 4.079 | +0.109 | (2,2) | 3.996 | +0.026 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 4.76 | 4.764 | +0.004 | (4,4) | 4.741 | −0.019 | (2,2) | 4.760 | +0.000 | (2,2) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [thiopropynal](https://reksstudio.github.io/main/results/quest/quest3-thiopropynal/index.md) | S1 | 2.03 | 2.000 | −0.030 | (4,4) | 1.960 | −0.070 | (2,2) | 2.047 | +0.017 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | T1 | 1.80 | 1.843 | +0.043 | (4,4) | 1.795 | −0.005 | (6,6) | 1.894 | +0.094 | (4,4) | n→π<sup>\*</sup> | A′′ |
| [triazine](https://reksstudio.github.io/main/results/quest/quest3-triazine/index.md) | S1 | 4.72 | 4.772 | +0.053 | (4,4) | 4.739 | +0.019 | (4,4) | 4.808 | +0.088 | (4,4) | n→π<sup>\*</sup> | A<sub>1</sub>′′ (A<sub>2</sub><sup>a</sup>) |
| | S2 | 4.75 | 4.767 | +0.017 | (6,6) | 4.731 | −0.019 | (4,4) | 4.736 | −0.014 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub>′′ (B<sub>1</sub><sup>a</sup>) |
| | T1 | 4.33 | 4.336 | +0.006 | (6,6) | 4.479 | +0.149 | (4,4) | 4.436 | +0.106 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub>′′ (B<sub>1</sub><sup>a</sup>) |
| | T2 | 4.51 | 4.553 | +0.043 | (4,4) | 4.534 | +0.024 | (4,4) | 4.547 | +0.037 | (6,6) | n→π<sup>\*</sup> | E′′ (A<sub>2</sub><sup>a</sup> / A<sub>2</sub><sup>a</sup> / B<sub>1</sub><sup>a</sup>) |
| [azanaphthalene](https://reksstudio.github.io/main/results/quest/quest5-azanaphthalene/index.md) | S1 | 3.14 | 3.321 | +0.180 | (6,6) | 3.136 | −0.004 | (6,6) | 3.187 | +0.047 | (6,6) | n→π<sup>\*</sup> | B<sub>3g</sub> |
| | S2 | 4.28 | 4.683 | +0.403 | (8,8) | 4.699 | +0.419 | (8,8) | 4.975 | +0.695 | (8,8) | π→π<sup>\*</sup> | B<sub>2u</sub> |
| | T1 | 2.82 | 3.018 | +0.198 | (6,6) | 2.844 | +0.024 | (6,6) | 2.898 | +0.079 | (6,6) | n→π<sup>\*</sup> | B<sub>3g</sub> |
| | T2 | 3.67 | 3.670 | +0.000 | (4,4) | 3.610 | −0.060 | (2,2) | 3.603 | −0.067 | (2,2) | π→π<sup>\*</sup> | B<sub>2u</sub> |
| [benzoquinone](https://reksstudio.github.io/main/results/quest/quest5-benzoquinone/index.md) | S1 | 2.82 | 2.767 | −0.053 | (4,4) | 2.864 | +0.044 | (4,4) | 2.826 | +0.006 | (4,4) | n→π<sup>\*</sup> | B<sub>1g</sub> |
| | S2 | 2.96 | 2.936 | −0.024 | (4,4) | 2.982 | +0.022 | (4,4) | 3.056 | +0.096 | (4,4) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | T1 | 2.58 | 2.498 | −0.082 | (4,4) | 2.572 | −0.008 | (4,4) | 2.574 | −0.006 | (4,4) | n→π<sup>\*</sup> | B<sub>1g</sub> |
| | T2 | 2.72 | 2.684 | −0.036 | (4,4) | 2.780 | +0.060 | (4,4) | 2.805 | +0.085 | (4,4) | n→π<sup>\*</sup> | A<sub>u</sub> |
| [cyclopentadienethione](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienethione/index.md) | S1 | 1.70 | 1.703 | +0.003 | (2,2) | 1.704 | +0.004 | (2,2) | 1.698 | −0.002 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 2.63 | 2.642 | +0.012 | (4,4) | 2.698 | +0.068 | (4,4) | 2.611 | −0.019 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 1.47 | 1.464 | −0.006 | (2,2) | 1.470 | +0.000 | (2,2) | 1.470 | +0.000 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T2 | 1.88 | 1.872 | −0.008 | (4,4) | 1.871 | −0.008 | (4,4) | 1.863 | −0.017 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [cyclopentadienone](https://reksstudio.github.io/main/results/quest/quest5-cyclopentadienone/index.md) | S1 | 2.94 | 3.038 | +0.098 | (4,4) | 2.949 | +0.009 | (4,4) | 2.803 | −0.137 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 3.58 | 3.562 | −0.018 | (8,8) | 3.596 | +0.016 | (8,8) | 3.595 | +0.015 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 2.29 | 2.264 | −0.026 | (4,4) | 2.277 | −0.013 | (8,8) | 2.228 | −0.062 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 2.65 | 2.648 | −0.002 | (4,4) | 2.675 | +0.025 | (4,4) | 2.712 | +0.062 | (8,8) | n→π<sup>\*</sup> | A<sub>2</sub> |
| [diazirine](https://reksstudio.github.io/main/results/quest/quest5-diazirine/index.md) | S1 | 4.09 | 4.121 | +0.031 | (4,4) | 4.112 | +0.022 | (4,4) | 4.102 | +0.012 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 7.27 | 7.292 | +0.022 | (8,8) | 7.257 | −0.013 | (4,4) | 7.262 | −0.008 | (4,4) | σ→π<sup>\*</sup> | A<sub>2</sub> |
| | T1 | 3.49 | 3.426 | −0.064 | (4,4) | 3.473 | −0.017 | (4,4) | 3.502 | +0.012 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T2 | 5.06 | 5.077 | +0.017 | (4,4) | 4.971 | −0.089 | (8,8) | 5.022 | −0.038 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [hexatriene](https://reksstudio.github.io/main/results/quest/quest5-hexatriene/index.md) | S1 | 5.37 | 5.145 | −0.225 | (8,8) | 4.925 | −0.445 | (8,8) | 5.370 | +0.000 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | S2 | 5.62 | 5.576 | −0.044 | (8,8) | 5.616 | −0.004 | (8,8) | 5.617 | −0.003 | (4,4) | 2(π→π<sup>\*</sup>) | A<sub>g</sub> |
| | T1 | 2.73 | 2.736 | +0.006 | (8,8) | 2.785 | +0.055 | (6,6) | 2.834 | +0.104 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 4.36 | 4.302 | −0.058 | (4,4) | 4.414 | +0.054 | (4,4) | 4.393 | +0.032 | (6,6) | π→π<sup>\*</sup> | A<sub>g</sub> |
| [maleimide](https://reksstudio.github.io/main/results/quest/quest5-maleimide/index.md) | S1 | 3.80 | 3.860 | +0.060 | (4,4) | 3.749 | −0.051 | (4,4) | 3.873 | +0.073 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 4.52 | 4.753 | +0.233 | (2,2) | 4.665 | +0.146 | (2,2) | 4.302 | −0.218 | (4,4) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | T1 | 3.57 | 3.591 | +0.021 | (4,4) | 3.599 | +0.029 | (4,4) | 3.605 | +0.035 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T2 | 3.74 | 3.740 | +0.000 | (4,4) | 3.743 | +0.002 | (8,8) | 3.755 | +0.015 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [naphthalene](https://reksstudio.github.io/main/results/quest/quest5-naphthalene/index.md) | S1 | 4.27 | 4.712 | +0.442 | (8,8) | 4.744 | +0.474 | (8,8) | 5.034 | +0.764 | (8,8) | π→π<sup>\*</sup> | B<sub>3u</sub> |
| | S2 | 4.90 | 4.886 | −0.014 | (2,2) | 4.691 | −0.209 | (8,8) | 4.900 | +0.000 | (4,4) | π→π<sup>\*</sup> | B<sub>2u</sub> |
| | T1 | 3.17 | 3.218 | +0.048 | (8,8) | 3.266 | +0.096 | (8,8) | 3.281 | +0.111 | (8,8) | π→π<sup>\*</sup> | B<sub>2u</sub> |
| | T2 | 4.16 | 4.387 | +0.227 | (2,2) | 4.436 | +0.276 | (2,2) | 4.535 | +0.375 | (2,2) | π→π<sup>\*</sup> | B<sub>3u</sub> |
| [nitroxyl](https://reksstudio.github.io/main/results/quest/quest5-nitroxyl/index.md) | S1 | 1.74 | 1.930 | +0.190 | (4,4) | 1.766 | +0.026 | (4,4) | 1.709 | −0.031 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | S2 | 4.33 | 4.244 | −0.087 | (4,4) | 4.355 | +0.025 | (2,2) | 4.446 | +0.116 | (2,2) | 2(n→π<sup>\*</sup>) | A′ |
| | T1 | 0.88 | 1.016 | +0.136 | (4,4) | 0.794 | −0.086 | (2,2) | 0.853 | −0.027 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | T2 | 5.61 | 5.515 | −0.095 | (8,8) | 5.641 | +0.031 | (2,2) | 5.624 | +0.014 | (4,4) | π→π<sup>\*</sup> | A′ |
| [octatetraene](https://reksstudio.github.io/main/results/quest/quest5-octatetraene/index.md) | S1 | 4.78 | 4.728 | −0.052 | (8,8) | 4.472 | −0.308 | (8,8) | 4.764 | −0.016 | (8,8) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | S2 | 4.90 | 4.954 | +0.053 | (6,6) | 4.903 | +0.003 | (6,6) | 4.971 | +0.071 | (4,4) | 2(π→π<sup>\*</sup>) | A<sub>g</sub> |
| | T1 | 2.36 | 2.316 | −0.044 | (8,8) | 2.422 | +0.062 | (8,8) | 2.451 | +0.091 | (8,8) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 3.73 | 3.721 | −0.009 | (8,8) | 3.681 | −0.049 | (8,8) | 4.006 | +0.276 | (8,8) | π→π<sup>\*</sup> | A<sub>g</sub> |
| [streptocyanine-C3](https://reksstudio.github.io/main/results/quest/quest5-strepto-c3/index.md) | S1 | 4.82 | 4.855 | +0.035 | (4,4) | 4.976 | +0.156 | (4,4) | 4.977 | +0.157 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 3.44 | 3.438 | −0.002 | (4,4) | 3.424 | −0.016 | (4,4) | 3.420 | −0.020 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [streptocyanine-C5](https://reksstudio.github.io/main/results/quest/quest5-strepto-c5/index.md) | S1 | 3.64 | 3.631 | −0.009 | (6,6) | 3.871 | +0.231 | (6,6) | 3.955 | +0.315 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T1 | 2.47 | 2.467 | −0.003 | (4,4) | 2.483 | +0.013 | (4,4) | 2.471 | +0.001 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [thioacrolein](https://reksstudio.github.io/main/results/quest/quest5-thioacrolein/index.md) | S1 | 2.11 | 2.210 | +0.100 | (4,4) | 2.080 | −0.030 | (2,2) | 2.216 | +0.106 | (4,4) | n→π<sup>\*</sup> | A′′ |
| | T1 | 1.91 | 1.883 | −0.027 | (4,4) | 1.890 | −0.020 | (4,4) | 1.891 | −0.019 | (4,4) | n→π<sup>\*</sup> | A′′ |
| [aminobenzonitrile](https://reksstudio.github.io/main/results/quest/quest6-aminobenzonitrile/index.md) | S1 | 5.09 | 5.127 | +0.037 | (4,4) | 5.168 | +0.078 | (2,2) | 5.158 | +0.068 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [aniline](https://reksstudio.github.io/main/results/quest/quest6-aniline/index.md) | S1 | 5.50 | 5.514 | +0.014 | (6,6) | 5.466 | −0.034 | (8,8) | 5.578 | +0.078 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [azulene (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-azulene/index.md) | S1 | 3.85 | 3.889 | +0.039 | (4,4) | 3.650 | −0.200 | (4,4) | 3.911 | +0.061 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | S2 | 4.50 | 4.965 | +0.465 | (2,2) | 4.900 | +0.400 | (4,4) | 5.074 | +0.574 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [benzonitrile](https://reksstudio.github.io/main/results/quest/quest6-benzonitrile/index.md) | S1 | 7.05 | 7.061 | +0.011 | (4,4) | 7.082 | +0.032 | (4,4) | 7.122 | +0.072 | (4,4) | π→π<sup>\*</sup> | A<sub>2</sub> |
| [benzothiadiazole (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-benzothiadiazole/index.md) | S1 | 4.29 | 4.335 | +0.045 | (2,2) | 4.233 | −0.057 | (2,2) | 4.418 | +0.128 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| [dimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-dimethylaniline/index.md) | S1 | 4.39 | 4.596 | +0.206 | (6,6) | 4.514 | +0.124 | (6,6) | 4.608 | +0.218 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 5.40 | 5.382 | −0.018 | (6,6) | 5.395 | −0.005 | (6,6) | 5.459 | +0.059 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [dipeptide](https://reksstudio.github.io/main/results/quest/quest6-dipeptide/index.md) | S1 | 8.15 | 8.181 | +0.031 | (4,4) | 8.113 | −0.037 | (4,4) | 8.123 | −0.027 | (4,4) | CT | A′′ |
| [DMABN](https://reksstudio.github.io/main/results/quest/quest6-dmabn/index.md) | S1 | 4.86 | 4.853 | −0.007 | (6,6) | 4.864 | +0.004 | (4,4) | 4.988 | +0.128 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-n-phenylpyrrole/index.md) | S1 | 5.32 | 5.373 | +0.053 | (4,4) | 5.308 | −0.012 | (2,2) | 5.209 | −0.111 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 5.85 | 5.771 | −0.079 | (6,6) | 5.858 | +0.008 | (4,4) | 5.892 | +0.042 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [nitroaniline](https://reksstudio.github.io/main/results/quest/quest6-nitroaniline/index.md) | S1 | 4.40 | 4.395 | −0.005 | (4,4) | 4.397 | −0.003 | (2,2) | 4.401 | +0.001 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [nitrobenzene](https://reksstudio.github.io/main/results/quest/quest6-nitrobenzene/index.md) | S1 | 5.41 | 5.345 | −0.065 | (4,4) | 5.252 | −0.158 | (4,4) | 5.457 | +0.047 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [nitrodimethylaniline](https://reksstudio.github.io/main/results/quest/quest6-nitrodimethylaniline/index.md) | S1 | 4.14 | 4.163 | +0.023 | (4,4) | 4.147 | +0.007 | (4,4) | 4.188 | +0.048 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [NPNO](https://reksstudio.github.io/main/results/quest/quest6-npno/index.md) | S1 | 4.10 | 3.964 | −0.136 | (4,4) | 4.006 | −0.094 | (4,4) | 4.156 | +0.056 | (2,2) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [phthalazine (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-phthalazine/index.md) | S1 | 3.91 | 3.896 | −0.014 | (4,4) | 3.801 | −0.109 | (4,4) | 3.829 | −0.082 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 4.31 | 4.322 | +0.012 | (4,4) | 4.357 | +0.047 | (4,4) | 4.290 | −0.020 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| [quinoxaline (QUEST6)](https://reksstudio.github.io/main/results/quest/quest6-quinoxaline/index.md) | S1 | 4.64 | 4.659 | +0.019 | (8,8) | 4.640 | +0.000 | (2,2) | 4.679 | +0.039 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 5.66 | 5.832 | +0.171 | (8,8) | 5.770 | +0.110 | (8,8) | 5.961 | +0.301 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [twisted DMABN](https://reksstudio.github.io/main/results/quest/quest6-tdmabn/index.md) | S1 | 4.11 | 4.153 | +0.043 | (4,4) | 4.020 | −0.090 | (4,4) | 4.209 | +0.099 | (4,4) | π→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 4.74 | 4.766 | +0.026 | (4,4) | 4.748 | +0.008 | (4,4) | 4.703 | −0.037 | (4,4) | π→π<sup>\*</sup> | B<sub>1</sub> |
| [twisted N-phenylpyrrole](https://reksstudio.github.io/main/results/quest/quest6-twisted-n-phenylpyrrole/index.md) | S1 | 5.58 | 5.437 | −0.143 | (4,4) | 5.420 | −0.160 | (4,4) | 5.620 | +0.040 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> (–<sup>m</sup> / –<sup>m</sup> / B<sub>2</sub>) |
| | S2 | 5.64 | 5.733 | +0.093 | (2,2) | 5.650 | +0.010 | (2,2) | 5.654 | +0.014 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [azulene (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-azulene/index.md) | S1 | 2.161 | 2.331 | +0.170 | (2,2) | 2.406 | +0.245 | (2,2) | 2.313 | +0.152 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 3.849 | 3.811 | −0.038 | (4,4) | 3.650 | −0.200 | (4,4) | 3.911 | +0.062 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | T1 | 2.18 | 2.234 | +0.054 | (4,4) | 2.293 | +0.113 | (4,4) | 2.265 | +0.085 | (4,4) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 2.46 | 2.658 | +0.198 | (2,2) | 2.782 | +0.322 | (2,2) | 2.700 | +0.240 | (2,2) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [benzothiadiazole (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-benzothiadiazole/index.md) | S1 | 4.291 | 4.335 | +0.044 | (2,2) | 4.233 | −0.058 | (2,2) | 4.418 | +0.127 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 4.371 | 4.407 | +0.036 | (6,6) | 4.362 | −0.010 | (6,6) | 4.552 | +0.181 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | T1 | 2.82 | 2.820 | +0.000 | (2,2) | 2.950 | +0.130 | (2,2) | 2.893 | +0.073 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 3.485 | 3.453 | −0.032 | (4,4) | 3.476 | −0.009 | (4,4) | 3.450 | −0.035 | (4,4) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [benzoxadiazole](https://reksstudio.github.io/main/results/quest/quest7-benzoxadiazole/index.md) | S1 | 4.606 | 4.654 | +0.048 | (6,6) | 4.617 | +0.011 | (4,4) | 4.592 | −0.014 | (2,2) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | S2 | 4.911 | 4.907 | −0.004 | (4,4) | 4.983 | +0.072 | (6,6) | 5.019 | +0.109 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | T1 | 2.739 | 2.723 | −0.016 | (6,6) | 2.785 | +0.046 | (6,6) | 2.761 | +0.022 | (6,6) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 4.084 | 4.055 | −0.029 | (2,2) | 4.090 | +0.006 | (2,2) | 4.060 | −0.024 | (6,6) | π→π<sup>\*</sup> | A<sub>1</sub> |
| [diketopyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-diketopyrrolopyrrole/index.md) | S1 | 3.568 | 3.625 | +0.057 | (4,4) | 3.557 | −0.011 | (2,2) | 3.727 | +0.159 | (4,4) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | S2 | 3.899 | 3.815 | −0.084 | (4,4) | 3.771 | −0.128 | (4,4) | 3.867 | −0.032 | (4,4) | n→π<sup>\*</sup> | A<sub>u</sub> |
| | T1 | 1.927 | 1.931 | +0.004 | (4,4) | 1.942 | +0.014 | (4,4) | 1.937 | +0.010 | (4,4) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 3.743 | 3.757 | +0.014 | (4,4) | 3.739 | −0.004 | (6,6) | 3.760 | +0.017 | (4,4) | π→π<sup>\*</sup> | A<sub>g</sub> |
| [furofuran](https://reksstudio.github.io/main/results/quest/quest7-furofuran/index.md) | S1 | 5.434 | 5.426 | −0.008 | (4,4) | 5.466 | +0.032 | (4,4) | 5.524 | +0.090 | (2,2) | π→R | A<sub>u</sub> |
| | S2 | 5.489 | 5.550 | +0.061 | (6,6) | 5.548 | +0.059 | (8,8) | 5.505 | +0.016 | (2,2) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T1 | 3.578 | 3.526 | −0.052 | (8,8) | 3.578 | +0.000 | (8,8) | 3.571 | −0.007 | (8,8) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 4.869 | 4.741 | −0.128 | (6,6) | 4.838 | −0.031 | (6,6) | 4.905 | +0.037 | (8,8) | π→π<sup>\*</sup> | A<sub>g</sub> |
| [phthalazine (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-phthalazine/index.md) | S1 | 3.898 | 3.896 | −0.002 | (4,4) | 3.801 | −0.097 | (4,4) | 3.829 | −0.070 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| | S2 | 4.302 | 4.322 | +0.020 | (4,4) | 4.252 | −0.050 | (4,4) | 4.290 | −0.012 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | T1 | 3.43 | 3.431 | +0.001 | (8,8) | 3.485 | +0.055 | (8,8) | 3.509 | +0.079 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 3.626 | 3.514 | −0.112 | (4,4) | 3.577 | −0.049 | (2,2) | 3.586 | −0.040 | (2,2) | n→π<sup>\*</sup> | A<sub>2</sub> |
| [pyrrolopyrrole](https://reksstudio.github.io/main/results/quest/quest7-pyrrolopyrrole/index.md) | S1 | 4.536 | 4.492 | −0.044 | (4,4) | 4.591 | +0.055 | (8,8) | 4.637 | +0.101 | (2,2) | π→R | A<sub>u</sub> |
| | S2 | 4.739 | 4.645 | −0.094 | (4,4) | 4.739 | +0.000 | (4,4) | 4.775 | +0.036 | (2,2) | π→R | B<sub>g</sub> |
| | T1 | 3.841 | 3.849 | +0.008 | (2,2) | 3.935 | +0.094 | (8,8) | 3.942 | +0.101 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 4.524 | 4.483 | −0.041 | (4,4) | 4.578 | +0.054 | (8,8) | 4.661 | +0.137 | (2,2) | π→R | A<sub>u</sub> |
| [quinoxaline (QUEST7)](https://reksstudio.github.io/main/results/quest/quest7-quinoxaline/index.md) | S1 | 3.80 | 3.789 | −0.011 | (4,4) | 3.756 | −0.044 | (4,4) | 3.809 | +0.009 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| | S2 | 4.248 | 4.533 | +0.285 | (8,8) | 4.604 | +0.356 | (8,8) | 4.835 | +0.587 | (8,8) | π→π<sup>\*</sup> | A<sub>1</sub> |
| | T1 | 3.255 | 3.248 | −0.007 | (8,8) | 3.314 | +0.059 | (8,8) | 3.275 | +0.020 | (8,8) | π→π<sup>\*</sup> | B<sub>2</sub> |
| | T2 | 3.352 | 3.372 | +0.020 | (4,4) | 3.349 | −0.003 | (4,4) | 3.330 | −0.022 | (4,4) | n→π<sup>\*</sup> | B<sub>1</sub> |
| [thienothiophene](https://reksstudio.github.io/main/results/quest/quest7-thienothiophene/index.md) | S1 | 4.965 | 5.166 | +0.201 | (8,8) | 4.964 | −0.001 | (6,6) | 5.295 | +0.330 | (8,8) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | S2 | 5.243 | 5.502 | +0.258 | (6,6) | 5.234 | −0.010 | (6,6) | 5.586 | +0.343 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T1 | 3.465 | 3.474 | +0.010 | (6,6) | 3.541 | +0.076 | (6,6) | 3.598 | +0.133 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| | T2 | 4.261 | 4.259 | −0.002 | (2,2) | 4.290 | +0.029 | (4,4) | 4.376 | +0.115 | (6,6) | π→π<sup>\*</sup> | B<sub>u</sub> |
| [TTF](https://reksstudio.github.io/main/results/quest/quest7-ttf/index.md) | S1 | 2.80 | 3.032 | +0.232 | (2,2) | 2.921 | +0.121 | (2,2) | 3.222 | +0.422 | (2,2) | π→σ<sup>\*</sup> | B<sub>3u</sub> |
| | S2 | 3.773 | 3.783 | +0.010 | (2,2) | 3.703 | −0.071 | (8,8) | 3.997 | +0.224 | (4,4) | π→π<sup>\*</sup> | B<sub>2u</sub> |
| | T1 | 2.652 | 2.884 | +0.232 | (2,2) | 2.831 | +0.179 | (2,2) | 3.088 | +0.436 | (2,2) | π→σ<sup>\*</sup> | B<sub>3u</sub> |
| | T2 | 2.993 | 2.985 | −0.008 | (4,4) | 3.071 | +0.079 | (4,4) | 3.044 | +0.051 | (4,4) | π→π<sup>\*</sup> | B<sub>1u</sub> |

Irreps: TBE in the molecular point group, SSR in an abelian subgroup (the calculations run without symmetry, C<sub>1</sub>). <sup>a</sup> SSR irrep differs from the TBE irrep; the two are consistent with the correlation tables D<sub>6h</sub> → D<sub>2h</sub>, D<sub>3h</sub> → C<sub>2v</sub>, C<sub>∞v</sub> → C<sub>2v</sub>, D<sub>∞h</sub> → D<sub>2h</sub>. <sup>m</sup> no irrep assigned to the SSR state (–).

## Setup and reference

### Setup

Method: SSR, active spaces (2,2), (4,4), (6,6), (8,8)

Functionals: BH\&HLYP \[[Becke 1993](https://reksstudio.github.io/manual/reference/index.md#becke1993-half-and-half), [Becke 1988](https://reksstudio.github.io/manual/reference/index.md#becke1988-b88), [Lee et al. 1988](https://reksstudio.github.io/manual/reference/index.md#lee1988-lyp)]; M08-SO \[[Zhao and Truhlar 2008](https://reksstudio.github.io/manual/reference/index.md#zhao2008-m08)]; ωB97X \[[Chai and Head-Gordon 2008](https://reksstudio.github.io/manual/reference/index.md#chai2008-wb97x)]; evaluated by Libxc \[[Lehtola et al. 2018](https://reksstudio.github.io/manual/reference/index.md#lehtola2018-libxc)]

Basis: aug-cc-pVTZ \[[Dunning 1989](https://reksstudio.github.io/manual/reference/index.md#dunning1989-cc), [Kendall et al. 1992](https://reksstudio.github.io/manual/reference/index.md#kendall1992-aug-cc), [Woon and Dunning 1993](https://reksstudio.github.io/manual/reference/index.md#woon1993-cc-al-ar)]; the TBE of dipeptide is in cc-pVTZ

Integrals: density fitting of J and K, aug-cc-pVTZ-JKFIT auxiliary basis \[[Weigend 2002](https://reksstudio.github.io/manual/reference/index.md#weigend2002-jkfit)]

Grid: SG-1 \[[Gill et al. 1993](https://reksstudio.github.io/manual/reference/index.md#gill1993-sg1)]

Geometries: QUEST geometries (QUESTDB); dipeptide is not in the database

Symmetry: none in the calculation (C<sub>1</sub>); SSR irreps assigned in an abelian subgroup afterwards

Value per state: the closest to the TBE among the converged calculations, per functional; for 3 of the 642 values another active space is closer: twisted N-phenylpyrrole S2 (M08-SO), thienothiophene S2 (BH\&HLYP), thienothiophene S2 (ωB97X). The only π→π\* singlet of thienothiophene at (2,2) is S1 and is not used for S2

Pairs: for every value used, the SSR state of the TBE irrep whose leading configurations carry the excitation class of the TBE state: of the first two such states of a calculation, the one closer to the TBE. Charge-transfer states with a donor | acceptor cut: by the charge moved. Twisted N-phenylpyrrole S1 (BH\&HLYP, M08-SO): localized orbitals, no irrep

SA ensembles: given for every calculation on the molecule pages; the PPS configuration has a weight not below that of any other member

Code: REKS Studio module of Psi4 \[[Smith et al. 2020](https://reksstudio.github.io/manual/reference/index.md#smith2020-psi4)], commit baff8fb12

### Reference

TBE: values of the original publications of the sets.

* QUEST3: Loos, P.-F.; Lipparini, F.; Boggio-Pasqua, M.; Scemama, A.; Jacquemin, D. A mountaineering strategy to excited states: Highly accurate energies and benchmarks for medium sized molecules. *J. Chem. Theory Comput.* **2020**, *16*, 1711–1741. [doi:10.1021/acs.jctc.9b01216](https://doi.org/10.1021/acs.jctc.9b01216)
* QUEST5 and the database: Véril, M.; Scemama, A.; Caffarel, M.; Lipparini, F.; Boggio-Pasqua, M.; Jacquemin, D.; Loos, P.-F. QUESTDB: A database of highly accurate excitation energies for the electronic structure community. *WIREs Comput. Mol. Sci.* **2021**, *11*, e1517. [doi:10.1002/wcms.1517](https://doi.org/10.1002/wcms.1517)
* QUEST6: Loos, P.-F.; Comin, M.; Blase, X.; Jacquemin, D. Reference energies for intramolecular charge-transfer excitations. *J. Chem. Theory Comput.* **2021**, *17*, 3666–3686. [doi:10.1021/acs.jctc.1c00226](https://doi.org/10.1021/acs.jctc.1c00226)
* QUEST7: Loos, P.-F.; Jacquemin, D. A mountaineering strategy to excited states: Highly accurate energies and benchmarks for bicyclic systems. *J. Phys. Chem. A* **2021**, *125*, 10174–10188. [doi:10.1021/acs.jpca.1c08524](https://doi.org/10.1021/acs.jpca.1c08524)

**Scope:** N = 67 / 53 / 50 / 44 (S1 / S2 / T1 / T2); 44 molecules have all four. Orbital character of the states: π→π<sup>\*</sup> 120, n→π<sup>\*</sup> 70, π→R 15, n→R 2, 2(π→π<sup>\*</sup>) 2, π→σ<sup>\*</sup> 2, σ→π<sup>\*</sup> 1, 2(n→π<sup>\*</sup>) 1, CT 1 (R: Rydberg; CT: dipeptide, by the charge moved). The 24 QUEST6 states are charge-transfer states whatever their orbital character. 4 excitations are in both QUEST6 and QUEST7 and count in both: azulene A<sub>1</sub>, benzothiadiazole B<sub>2</sub>, phthalazine A<sub>2</sub> and B<sub>1</sub>.

## Run, ask, cite

* Catalogs (2,2), (4,4) and (6,6) are installed; (8,8) and (10,10) on request. Ask via [Contact](https://reksstudio.github.io/docs/index.md#contact).
* Manual: [worked inputs and checks](https://reksstudio.github.io/manual/first-calculation/index.md#first-calculation)
* [Manual: Start](https://reksstudio.github.io/manual/index.md#overview) · [Install](https://reksstudio.github.io/docs/index.md#install) · [Cite](https://reksstudio.github.io/docs/index.md#cite) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
* [Back to the Results index](https://reksstudio.github.io/main/results/index.md#row-quest)

Other results: [Dissociation](https://reksstudio.github.io/main/results/dissociation/index.md) · [Large molecules](https://reksstudio.github.io/main/results/large-molecules/index.md) · [Zethrenes](https://reksstudio.github.io/main/results/zethrenes/index.md) · [C<sub>2</sub>H<sub>4</sub> photochemistry](https://reksstudio.github.io/main/results/c2h4-photochemistry/index.md)
