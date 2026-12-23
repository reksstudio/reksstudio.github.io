# Input — REKS Studio Manual

HTML: <https://reksstudio.github.io/manual/setup/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Manual](https://reksstudio.github.io/manual/index.md) › Input

# Input

Chapters 5–9 of the REKS Studio user manual

## 5. Active Space and Catalog {#catalog}

Configurations come from binary catalogs, one per `(N,M)`, in `<PSIDATADIR>/reks_catalog` (a non-empty environment variable `PSI4_REKS_CATALOG` replaces the directory). A catalog lists every spin-inequivalent configuration of every spin manifold, each with a **name** and a **type**.

| `reks` | Catalog | 2S |
| - | - | - |
| `[2, 2]` | `reks22`, installed | 0, 2 |
| `[4, 4]` | `reks44`, installed | 0, 2, 4 |
| `[6, 6]` | `reks66`, installed | 0, 2, 4, 6 |
| `[8, 8]` | [on request](https://reksstudio.github.io/docs/index.md#contact) | 0, 2, 4, 6, 8 |
| `[10, 10]` | [on request](https://reksstudio.github.io/docs/index.md#contact) | 0, 2, 4, 6, 8, 10 |

An `(N,M)` without a catalog stops the run at catalog load ([Active space fails to load](https://reksstudio.github.io/manual/diagnose/index.md#diag-catalog)).

### Active space {#active-space}

#### `REKS` {#reks}

Active space `[N, M]`: N active electrons in M active orbitals; selects the catalog.

Type: `[N, M]`

Default: — (required)

```python
"reks": [4, 4],
```

```log
REKS requires the canonical symmetric-Ms reference: N=2 implies molecule multiplicity 1 (even N -> 1, odd N -> 2), but the molecule multiplicity is 3. Do not set the multiplicity to 2S+1; keep the canonical value and pick spin manifolds via SA_REKS_2SPIN / SI_REKS_2SPIN.
```

* N active electrons in M active orbitals, exactly two integers; a third element is an input error. Only installed catalogs run ([§5](#catalog)).
* Molecule multiplicity: 1; any other value is the error above. The spin manifolds are chosen by [`SA_REKS_2SPIN`](https://reksstudio.github.io/options/SA_REKS_2SPIN.md) / [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) or the ladder ([§8](#spin-manifolds)).

### Naming convention {#naming-convention}

Every configuration has a name of the form `<TYPE><index>`, e.g. `PPS1`, `OSS2`, `T_PPS3`; a member of a spin-polarized set is named `<TYPE>_<k>`, e.g. `DOSS_SPS_0`, `TT_SPS_0`. A type is a `_`-separated sequence of words; a multiplier letter in front of `OSS` or `DES` counts the geminals (none = 1, `D` = 2, `T` = 3; `Q` = 4 and `Qu` = 5 in the larger catalogs only).

| Prefix family | Meaning |
| - | - |
| `PPS` | The **perfectly-paired singlet**: every geminal Φ<sub>0</sub>. Every `(N,M)` catalog has at least one `PPS` configuration. |
| `OSS`, `DOSS`, `TOSS` | 1, 2, 3 open-shell-singlet (Φ<sub>1</sub>) geminals. Installed: `OSS` in every catalog, `DOSS` in `(6,6)`, as `DOSS_SPS` in `(4,4)`, `TOSS` only as `TOSS_SPS` in `(6,6)`. |
| `DES`, `DDES`, `TDES` | 1, 2, 3 doubly-excited (Φ<sub>2</sub>) geminals. Installed: `TDES` in `(6,6)` only. |
| Compound types (`OSS_DES`, `DOSS_DES`, `OSS_DDES`) | Both kinds of geminals in one configuration. |
| A first word of k letters `T` (`T_PPS3`, `TT_SPS_0`, `TTT_SPS_0`) | k triplet-coupled geminals (a `T` glued to `OSS` or `DES`, as in `TOSS`, is the multiplier 3); manifold 2S = 2k (coupling: [Spin manifold and run sector](https://reksstudio.github.io/manual/concepts/index.md#run-sector)). In `(2,2)` the single 2S = 2 configuration is named `T1`. |
| `SPS` (as in `DOSS_SPS_0`) | A **spin-polarized** configuration; member `k` of the set is orthogonalized to members 0 … k − 1. |

Bulk tokens ([§6](#bulk-tokens)) select configurations without listing names; an unknown token lists every valid type and name of the block's manifold ([Unknown configuration name or type](https://reksstudio.github.io/manual/diagnose/index.md#diag-unknown-token)).

### FON sets {#fon-sets}

The FON set of a configuration (column `FON set` of the SI pool tables) follows its generation, the number of open pairs ([FON set and generation](https://reksstudio.github.io/manual/concepts/index.md#fon-generation)). Option: the lower bound of the free FON of that generation ([`REKS_<L>_FON`](https://reksstudio.github.io/options/REKS_N_FON.md)).

| Set | Generation (open pairs) | Configuration types | Option |
| - | - | - | - |
| `n` | 0 | `PPS`, `DES`, `DDES`, `TDES` | `REKS_N_FON` |
| `m` | 1 | `OSS`, `OSS_DES`, `OSS_DDES`; `T_PPS`, `T_DES`, `T_DDES` | `REKS_M_FON` |
| `u` | 2 | `DOSS`, `DOSS_DES`; `T_OSS`, `T_OSS_DES`, `TT_PPS`, `TT_DES` | `REKS_U_FON` |
| `v`, `w`, `x`, `y`, `z` | 3–7 | none in the installed catalogs; 3 in `(8,8)`, 3 and 4 in `(10,10)` | `REKS_V_FON`, `REKS_W_FON`, `REKS_X_FON`, `REKS_Y_FON`, `REKS_Z_FON` |

The label is the set letter, the pairing-scheme digit (`n0`, `n1`), and `tK` for run sector K > 0 (`m0t1`, [Spin manifold and run sector](https://reksstudio.github.io/manual/concepts/index.md#run-sector)); `FON optimization after the SCF` prints the scheme in its own column (`n`, `mt1`). Configurations with one label and different open pairs belong to different families, each with its own FONs ([FON set and generation](https://reksstudio.github.io/manual/concepts/index.md#fon-generation)). Spin-polarized configurations, whose pairs are all open, have no FON and show `-`.

### Pairing schemes {#pairing-schemes}

No option selects a pairing scheme ([Pairing scheme](https://reksstudio.github.io/manual/concepts/index.md#pairing-scheme)); the configurations of the SA pool do (`single-scheme:N`, `mixed-scheme:N`, [§6](#bulk-tokens)). The setup report prints the schemes:

```log
=> Pairing schemes (geminal orbitals) <=

   Scheme 0: (a,d) & (b,c)
   Scheme 1: (a,c) & (b,d)

[...]
   FON = fractional occupation number n_p of an active orbital (0..2); the FONs of a geminal sum to 2.
```

## 6. Bulk Tokens and Pattern Syntax {#bulk-tokens}

Accepted wherever a configuration name is (SA blocks, SI cassettes, `exclude:`):

| Token | Expands to |
| - | - |
| `"full"` | The entire configuration block of that manifold. |
| A configuration **type** name, e.g. `"PPS"`, `"OSS"`, `"DOSS"` | Every configuration of that type in the manifold. |
| `"single-scheme:N"` (PSithon: `"single-scheme-N"` or `"single-scheme_N"`) | Every configuration of pairing scheme `N` (0 if `:N` is omitted), plus the spin-polarized base configurations, which all schemes share. |
| `"mixed-scheme:N"` | The SSR state set on scheme `N`: that scheme's configurations with at most one excited geminal (Φ<sub>1</sub> or Φ<sub>2</sub>) *plus every open-shell-singlet configuration of the manifold* plus the spin-polarized base configurations. For `REKS(4,4)`, `mixed-scheme:0` = `PPS1, OSS1, OSS2, OSS3, OSS4, DES1, DES2, DOSS_SPS_0, DOSS_SPS_1`. |
| `"sps"` | The spin-polarized base configurations. |
| A pattern with `*` or `?` | Every configuration name it glob-matches. |
| `"exclude:X"` (also `exclude-X` / `exclude_X`) | **SI cassettes only.** Removes what `X` (any form above) selects from the cassette, wherever it stands in the list, e.g. `["full", "exclude:sps"]` = the whole manifold minus the spin-polarized base. |

A scheme token may union several indices: `"single-scheme-1-2-3"`, or `"single-scheme:1,2,3"` in the Python API; a literal `:` cannot be used inside a PSithon `.dat` array element, since the PSithon array parser splits on `:`. The separators `:`, `-`, `_` and `,` are equivalent; a scheme reached twice is an input error. Tokens are case-insensitive. Besides indices, a scheme token accepts scheme classes, defined relative to scheme 0 by the permutation of antibonding partners: `T` (one transposition), `D<k>` (`k` disjoint transpositions, `k ≥ 2`), `C<l>[X<l>…]` (cycles of the listed lengths, each `≥ 2`), e.g. `"single-scheme-T"`.

| | SA block | SI cassette |
| - | - | - |
| Kind | weighted list | set |
| Same configuration twice (directly or by overlapping tokens) | input error; combine overlapping selections into one multi-index token | kept once, at its first position |
| `exclude:` | not accepted | subtracts |

## 7. SA Pool and SI Cassettes {#selecting}

### SA pool {#sa-pool}

#### `SA_REKS_CONFIGS` {#sa_reks_configs}

SA-REKS configuration pool: one block (flat list) or one block per spin manifold (nested list) of names, indices or bulk tokens.

Type: array

Default: PPS + OSS pool of scheme 0 on the lowest manifold, 2S = 0

Alias: `REKS_SA_CONFIGS`

```python
"sa_reks_configs": ["PPS1", "OSS1", "OSS2"],
```

```log
=> SA pool <=

    Cat  Config       SA weight  Definition
   ---------------------------------------------------------------
      0  PPS1          0.333333  A[(core) Phi_0(a,d) * Phi_0(b,c)]
      2  OSS1          0.333333  A[(core) Phi_1(a,d) * Phi_0(b,c)]
      3  OSS2          0.333333  A[(core) Phi_0(a,d) * Phi_1(b,c)]
   ---------------------------------------------------------------
                 sum = 1.000000

   E[SA-REKS] = 0.333333 * E(PPS1)
              + 0.333333 * E(OSS1)
              + 0.333333 * E(OSS2)

   Cat = catalog index of the configuration. A[...] = antisymmetrized product
   of the geminals (pairing schemes above) and the doubly occupied core orbitals (core).
```

* Flat list = one block on one spin manifold, e.g. `["PPS1", "OSS1", "OSS2"]` or by local index `[0, 1, 2]`. Elements: configuration names, local integer indices, or bulk tokens ([§6](#bulk-tokens)).
* A configuration may not repeat within a block: an SA block is a weighted list ([§6](#bulk-tokens)).
* Nested list = one block per spin manifold, e.g. `[["PPS1", "OSS1"], ["T_PPS1"]]`, mapped to manifolds by ladder position or by `SA_REKS_2SPIN` ([§8](#spin-manifolds)).
* Absent: one block on the lowest manifold, 2S = 0: the configurations of pairing scheme 0 with no doubly excited geminal and at most one open-shell-singlet geminal, in catalog order. Defaults: `REKS(2,2)` `[PPS1, OSS1]`, `REKS(4,4)` `[PPS1, OSS1, OSS2]`, `REKS(6,6)` `[PPS1, OSS1, OSS2, OSS3]`.
* Check `sum = 1.000000` and that every `SA_REKS_EXTRA` determinant of the input is listed (`Extra1`, …).

See: [`SA_REKS_WEIGHTS`](https://reksstudio.github.io/options/SA_REKS_WEIGHTS.md), [`SA_REKS_EXTRA`](https://reksstudio.github.io/options/SA_REKS_EXTRA.md), [SA-REKS ensemble and weights](https://reksstudio.github.io/manual/concepts/index.md#sa-ensemble)

#### `SA_REKS_WEIGHTS` {#sa_reks_weights}

Weights of the SA pool entries, configurations first, then the `sa_reks_extra` determinants; non-negative, summing to 1.

Type: array

Default: uniform `1/n`

Alias: `REKS_SA_WEIGHTS`

```python
"sa_reks_weights": [0.5, 0.25, 0.25],
```

* One non-negative weight per SA pool entry, in the order typed (concatenated block order, then the `SA_REKS_EXTRA` determinants), summing to 1.0 (tolerance 10<sup>-8</sup>). Omitted: uniform 1/n.
* A configuration or extra determinant with weight 0 leaves the SA ensemble; a zero-weight configuration that is also an SI member has its SI-only geminals' FONs optimized after the SCF.
* If `SA_REKS_2SPIN` lists manifolds out of ascending-2S order, configurations and weights are re-sorted jointly into ascending 2S; a weight still matches the configuration in the order typed.

#### `SA_REKS_EXTRA` {#sa_reks_extra}

Extra Slater determinants of the SA ensemble, as occupation vectors; each has its own weight, carries no FON and enters no SI cassette.

Type: array of arrays

Default: none

Alias: `REKS_SA_EXTRA`

```python
"sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],
```

```log
=> SA pool <=

    Cat  Config       SA weight  Definition
   --------------------------------------------------------
      0  PPS1          0.250000  A[Phi_0(a,d) * Phi_0(b,c)]
      2  OSS1          0.250000  A[Phi_1(a,d) * Phi_0(b,c)]
      3  OSS2          0.250000  A[Phi_0(a,d) * Phi_1(b,c)]
         Extra1        0.250000  A[|a,b,c,d|]
   --------------------------------------------------------
                 sum = 1.000000
```

* Each element is a Slater determinant given as an occupation vector `[alpha(M) | beta(M)]` of length 2M, 0/1 entries summing to N; the call above is the all-α determinant of REKS(4,4).
* Each determinant joins the SA ensemble with a fixed weight from the tail of `SA_REKS_WEIGHTS`, adds its Kohn–Sham energy to E<sub>SA</sub>, carries no FON, and changes the SA orbitals and with them every SI state. It never enters an SI cassette.
* Recommended: the all-α determinant in every SA-REKS ensemble, for SCF stability and the shape of the orbitals. The code does not add it by default.

### SI cassettes {#si-cassettes}

#### `SI_REKS_CONFIGS` {#si_reks_configs}

SI-SA-REKS cassettes: the configuration sets whose secular equations give the states, in groups per spin manifold.

Type: array

Default: one full-block cassette, lowest manifold

Alias: `REKS_SI_CONFIGS`

```python
"si_reks_configs": [[["PPS1", "PPS2", "OSS1", "OSS2"], ["single-scheme"], ["mixed-scheme"], ["full"]]],
```

```log
=> SI pools <=

   Cassette  Spin          Configs  Method              Wfn storage
   ----------------------------------------------------------------
          0  2S=0 (singlet)     18  18SI-3SA-REKS(4,4)  none
          1  2S=2 (triplet)     11  11SI-3SA-REKS(4,4)  none
   ----------------------------------------------------------------
   kSI-lSA-REKS = SSR over k configurations in the orbitals of the l-configuration SA ensemble;
   Wfn storage = states stored on the wavefunction, written to *.npy by wfn.to_file (SI_REKS_STORE_STATES).
[...]
   Cassette 0, 2S=0 (singlet)
    Cat  Config       FON set  Definition
   -------------------------------------------------------------------------------------------------------
      0  PPS1         n0       A[(core) Phi_0(a,d) * Phi_0(b,c)]
      1  PPS2         n1       A[(core) Phi_0(a,c) * Phi_0(b,d)]
      2  OSS1         m0       A[(core) Phi_1(a,d) * Phi_0(b,c)]
```

```log
==> State interaction: setup over the union of the SI cassettes <==

    Microstates                   37: 18 in the SA ensemble, 19 SI-only
    Spin-string densities         14: 12 from the SCF, 2 built
    Fock matrices, energies       19 SI-only microstates
    FON optimization              3 FON sets, table below
    Active-MO ERIs (pq|rs)        3 active MO pairs pq
    Spin-string densities = densities of the microstate occupation bitmasks.
[...]
==> State interaction: cassette 0, 18SI-3SA-REKS(4,4), 2S=0 (singlet) <==
```

```log
=> Alternative configuration lists <=

   State           E [Eh]  E-E(S0) [eV]  E-E(S0) [kcal/mol]  E-E(own lowest) [eV]  Closest in cassette 0  dE_exc - closest [eV]   Main configurations (w_j in %)
   -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   S0[1]  -2.140622335856        -0.418               -9.63                 0.000  S0 (99 %)                              0.000   PPS1(98.9); DOSS_SPS_1(1.0) 1A(a)->3A(c), 2A(b)->4A(d); DES2(0.1) 2A(b),2A(b)->3A(c),3A(c)
   S1[1]  -1.578546559103        14.877              343.08                15.295  S1 (100 %)                             0.326   OSS2(99.5) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d); OSS_DES1(0.1) 1A(a),1A(a)->4A(d),4A(d), 2A(b)->3A(c)
   S2[1]  -1.311136456215        22.154              510.88                22.571  -                                          -   DES2(94.3) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_1(5.0) 1A(a)->3A(c), 2A(b)->4A(d); DDES1(0.3) 1A(a),1A(a)->4A(d),4A(d), 2A(b),2A(b)->3A(c),3A(c)
   S3[1]  -0.759700282426        37.159              856.91                37.577  S2 (99 %)                              0.269   OSS1(99.0) 1A(a)->4A(d); OSS_DES2(0.7) 1A(a)->4A(d), 2A(b),2A(b)->3A(c),3A(c); OSS2(0.3) 2A(b)->3A(c)
   S4[1]  -0.316996802406        49.206             1134.71                49.623  -                                          -   DOSS_SPS_0(68.2) 1A(a)->4A(d), 2A(b)->3A(c); DOSS_SPS_1(27.9) 1A(a)->3A(c), 2A(b)->4A(d); DES1(2.1) 1A(a),1A(a)->4A(d),4A(d)
   S0[2]  -2.143592670888        -0.499              -11.50                 0.000  S0 (98 %)                              0.000   PPS1(98.5); DOSS_SPS_1(0.9) 1A(a)->3A(c), 2A(b)->4A(d); OSS3(0.3) 1A(a)->3A(c)
   S1[2]  -1.575184105930        14.969              345.19                15.467  S1 (100 %)                             0.499   OSS2(99.7) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d)
   S2[2]  -1.475834553803        17.672              407.53                18.171  -                                          -   OSS3(53.3) 1A(a)->3A(c); DES2(39.0) 2A(b),2A(b)->3A(c),3A(c); OSS4(5.3) 2A(b)->4A(d)
   S3[2]  -1.222179421667        24.574              566.70                25.073  -                                          -   DES2(50.3) 2A(b),2A(b)->3A(c),3A(c); OSS3(43.3) 1A(a)->3A(c); DOSS_SPS_1(3.7) 1A(a)->3A(c), 2A(b)->4A(d)
   S4[2]  -0.949704282396        31.989              737.68                32.487  -                                          -   OSS4(89.2) 2A(b)->4A(d); DES2(4.9) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_0(2.7) 1A(a)->4A(d), 2A(b)->3A(c)
   S0[3]  -2.157804217606        -0.885              -20.41                 0.000  S0 (97 %)                              0.000   PPS1(49.1); PPS2(48.3); DOSS_SPS_1(1.1) 1A(a)->3A(c), 2A(b)->4A(d)
   S1[3]  -1.578546559103        14.877              343.08                15.762  S1 (100 %)                             0.794   OSS2(99.5) 2A(b)->3A(c); OSS1(0.3) 1A(a)->4A(d); OSS_DES1(0.1) 1A(a),1A(a)->4A(d),4A(d), 2A(b)->3A(c)
   S2[3]  -1.556892128760        15.466              356.66                16.352  -                                          -   OSS3(46.2) 1A(a)->3A(c); DES2(35.6) 2A(b),2A(b)->3A(c),3A(c); DES3(7.7) 1A(a),1A(a)->3A(c),3A(c)
   S3[3]  -1.243261461584        24.001              553.47                24.886  -                                          -   OSS3(45.4) 1A(a)->3A(c); DES2(44.7) 2A(b),2A(b)->3A(c),3A(c); OSS4(4.7) 2A(b)->4A(d)
   S4[3]  -0.994944258185        30.758              709.29                31.643  -                                          -   OSS4(77.0) 2A(b)->4A(d); DES2(10.4) 2A(b),2A(b)->3A(c),3A(c); DOSS_SPS_0(4.9) 1A(a)->4A(d), 2A(b)->3A(c)
   -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
   Closest = state of the first list of largest weight overlap sum_j min(w_j(A), w_j(B)) >= 50 %
   (configurations of |S| >= 0.95 merged); dE_exc = E-E(own lowest).
```

* 3-level `[[[...], ...], [[...], ...], ...]`: one group of cassettes per outer entry, each group mapped to a spin manifold like the SA blocks (ladder position or `SI_REKS_2SPIN`). The call above is one group of four cassettes, each with its own states (third fragment; energies: [Explicit SA pool and SI cassettes](https://reksstudio.github.io/manual/index.md#explicit-input)). A cassette is a set of names, indices or bulk tokens ([§6](#bulk-tokens)); a repeated selection is kept at its first position. First two fragments: `[[["full"]], [["full"]]]` with `SI_REKS_2SPIN` `[0, 2]`.
* 2-level `[[...], [...], ...]`: the cassettes of a single group on the run's lowest manifold (or the one `SI_REKS_2SPIN` names); legal only when `SI_REKS_2SPIN` is absent or has length 1. The 3-level form without `SI_REKS_2SPIN` maps group 0 to ladder position 0, the catalog's first spin sector; the two forms coincide when that is the run's lowest manifold, as in the call above.
* Absent: one cassette spanning the whole configuration block of the run's lowest (or `SI_REKS_2SPIN`-chosen) manifold. `[[]]` runs no SI step and sets no `SSR` arrays.
* A flat list of names (`["PPS1", "OSS1"]`) is an input error: `SI_REKS_CONFIGS: scalar elements are not a cassette form; use a list of cassettes [[...], ...] (2-level) or cassette groups [[[...]], ...] (3-level).`
* `Wfn storage` `none` in `SI pools` means no per-state and per-pair variables and no natural-orbital, NTO or NDO Molden files for that cassette ([`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md)).
* Each cassette opens with a `State interaction: cassette e` header; its 2S tag appears when the run has more than one spin manifold.
* Two or more cassettes of one 2S add `Alternative configuration lists` after `State summary` (third fragment): the states of the later cassettes with energies relative to S0 and to their own lowest state, the closest state of the first list by weight overlap, and the main configurations.

See: [SI cassette](https://reksstudio.github.io/manual/concepts/index.md#si-cassette), [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md), [SSR state energies](https://reksstudio.github.io/manual/properties/index.md#ssr-energies)

#### `SI_REKS_REPORT_STATES` {#si_reks_report_states}

States per cassette whose per-state and pair tables are printed; 0 = none, -1 = all.

Type: int

Default: `5`

```python
"si_reks_report_states": -1,
```

* States per cassette listed in the per-state tables; the pair tables list all pairs I \< J among them. `0` = none, `-1` = all, on a Davidson cassette the 50 lowest ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)).
* Properties are computed for max(report, store) states ([`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md)). Counts are clamped to the number of physical states. `Adiabatic states` lists every state with properties or an ordered root.

#### `SI_REKS_STORE_STATES` {#si_reks_store_states}

States per cassette whose properties are stored on the wavefunction (arrays, Molden and cube files); 0 = none, -1 = all.

Type: array of int

Default: all; the first 10 if `M ≥ 6` and > 10 configurations

Alias: `REKS_SI_STORE_STATES`

```python
"si_reks_store_states": [-1, 0],
```

* One integer per cassette, entry t = the t-th cassette in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) ([Cassette order](#cassette-order)): states whose properties are stored on the wavefunction (array variables, Molden and cube files); `0` = none, `-1` = all, on a Davidson cassette the 50 lowest ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)).
* Roots requested in `SI_REKS_GRAD`, `SI_REKS_NAC`, `SI_REKS_PROPERTY_FOR` keep their eigenvectors regardless.

#### `SI_REKS_OVERLAP_CUTOFF` {#si_reks_overlap_cutoff}

Overlap eigenvalues <code>s ≤ cutoff · s<sub>max</sub></code> of the SI basis are treated as null space and dropped.

Type: double

Default: `1e-10`

```python
"si_reks_overlap_cutoff": 1e-8,
```

* Eigenvectors of the SI overlap with s ≤ cutoff · s<sub>max</sub> form the null space and are removed before diagonalization ([SI Hamiltonian and overlap](https://reksstudio.github.io/manual/properties/index.md#si-matrices)).
* Ghost roots (configurations with s just above the cutoff): [Adiabatic (SSR) states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states).
* The printed σ = cutoff · s<sub>max</sub>: `Regularization … sigma = σ: the N configurations span r dimensions (K overlap null modes removed)`. A larger cutoff removes more modes; the number of roots is capped by r.
* Large active spaces, spurious lowest root: signs and the value 1e-4 in [Ghost states and a collapsed SI spectrum](https://reksstudio.github.io/manual/diagnose/index.md#diag-ghost-states).

#### `SI_REKS_SOLVER` {#si_reks_solver}

Eigensolver of each SI cassette: LAPACK on every root, or Davidson on the lowest roots.

Type: `AUTO`|`DIRECT`|`DAVIDSON`

Default: `AUTO`

```python
"si_reks_solver": "DAVIDSON",
```

```log
==> SI Davidson solver (cassette 0) <==

    Roots                 7 (3 requested + 4 margin) of 115
    Convergence           1.000e-12

    Iter      Mean |R|       Max |R|   Remain   Applications   Time [s]
    -------------------------------------------------------------------
       1     8.721e-16     1.177e-15        0              8       0.01
    -------------------------------------------------------------------
    7 roots converged in 1 iterations, 22 operator applications.
[...]
    Computed states       7 of 115 (lowest roots, Davidson)
```

* `DIRECT`: every root, LAPACK on the dense Hamiltonian of the cassette. `DAVIDSON`: the lowest roots, block Davidson on the sparse Hamiltonian; how many: [SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver). `AUTO`: per cassette, `DIRECT` up to 4000 configurations, `DAVIDSON` above; the catalogs shipped with Psi4 stay below.
* On a Davidson cassette `SSR TOTAL ENERGIES (IN CASSETTE e)` holds the computed roots, and a count `-1` in `SI_REKS_REPORT_STATES`, `SI_REKS_STORE_STATES`, `SI_REKS_GRAD` or `SI_REKS_PROPERTY_FOR` stands for the 50 lowest roots.

#### `SI_REKS_DAVIDSON_R_CONVERGENCE` {#si_reks_davidson_r_convergence}

Residual norm in E_h each Davidson root of the SI problem converges to.

Type: double

Default: `1e-12`

```python
"si_reks_davidson_r_convergence": 1e-10,
```

* Residual norm ‖(A − θ) x‖<sub>2</sub> (E<sub>h</sub>) every Davidson root converges to, A the SI Hamiltonian in the orthonormalized configuration basis ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)). A root whose residual stalls at the rounding level of its product is accepted there, and that level is printed.
* A value ≤ 0 stops the run: `SI_REKS_DAVIDSON_R_CONVERGENCE is …; it must be positive (residual norm in Eh, default 1e-12).`

#### `SI_REKS_DH` {#si_reks_dh}

Adds to the SI Hamiltonian the second-order effect of one-electron transfers between geminals.

Type: bool

Default: `false`

```python
"si_reks_dh": True,
```

* Inter-geminal dressing of every SI cassette, for HF and DFT. The determinants q, outside the configurations, have one electron moved from one geminal of pairing scheme 0 to another; H<sub>QQ</sub> is block-diagonal in q. E<sub>PPS</sub> is the energy of the scheme-0 PPS configuration, which the SA pool has to hold. The overlap and the number of configurations stay the same.
* Gradients, couplings and relaxed properties contain the response of the dressing; unrelaxed properties are those of the configurations. The SI-only FONs are relaxed without it. Not combined with `SI_REKS_ENV_STATE`.
* From `REKS_REPORT_LEVEL` 3, up to 8 active orbitals, `SSR CONFIGURATION DRESSING (IN CASSETTE e)` holds the correction and `SSR CONFIGURATION HAMILTONIAN (IN CASSETTE e)` the sum H′.

$$
\mathbf H' = \mathbf H + \mathbf W\,\mathbf G\,\mathbf W^{\mathsf T}, \qquad W_{iq} = \langle\Psi_i|\hat H|q\rangle, \qquad \mathbf G = \big(E_{\mathrm{PPS}}\mathbf 1 - \mathbf H_{QQ}\big)^{-1}
$$

#### `SI_REKS_DH_SOURCE` {#si_reks_dh_source}

Zero-order energy of the `si_reks_dh` correction, one name per cassette: E_PPS, or the SI roots of a window (`SPECTRAL`).

Type: array of str

Default: `SCALAR` for every cassette

```python
"si_reks_dh_source": ["SPECTRAL"],
```

* One name per cassette, in the order of [Cassette order](#cassette-order); needs `SI_REKS_DH`. `SCALAR`: the zero-order energy is E<sub>PPS</sub> for every configuration, as in the formula of [`SI_REKS_DH`](https://reksstudio.github.io/options/SI_REKS_DH.md).
* `SPECTRAL`: the zero-order energies are the SI roots E<sub>m</sub> themselves. The k lowest roots ([`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/options/SI_REKS_DH_ROOTS.md)) are corrected by Δ, q the eigenstates and λ<sub>q</sub> the eigenvalues of H<sub>QQ</sub>; the states of the cassette are the k eigenstates of H<sub>eff</sub>.

$$
\mathbf H_{\mathrm{eff}} = \mathrm{diag}(E_m) + \boldsymbol\Delta, \qquad \Delta_{mn} = \tfrac12\sum_q V_{mq}V_{qn}\Big(\frac{1}{E_m - \lambda_q} + \frac{1}{E_n - \lambda_q}\Big)
$$

#### `SI_REKS_DH_ROOTS` {#si_reks_dh_roots}

Number k of lowest SI roots that a `SPECTRAL` cassette corrects.

Type: array of int

Default: —

```python
"si_reks_dh_roots": [5],
```

* One integer per cassette, required with a `SPECTRAL` cassette: k ≥ 1, or `-1` = every physical root (on a Davidson cassette the 50 lowest); `0` for a `SCALAR` cassette. k grows over every next root within `REKS_GRAD_DEGEN_TOL` of its neighbour.
* An explicit `SI_REKS_STORE_STATES` entry above k is an input error.

## 8. Spin Manifolds (2S) and Multi-Sector Runs {#spin-manifolds}

All sectors of a run ([Spin manifold and run sector](https://reksstudio.github.io/manual/concepts/index.md#run-sector)) share one SCF. Without `SA_REKS_CONFIGS` the SA ensemble is the default pool ([`SA_REKS_CONFIGS`](https://reksstudio.github.io/options/SA_REKS_CONFIGS.md)).

| Mode | When | Block or group i | Empty block `[]` |
| - | - | - | - |
| Ladder | `SA_REKS_2SPIN` / `SI_REKS_2SPIN` absent | the i-th manifold of the catalog, ascending 2S (0-based, order typed) | skips that rung |
| Explicit | `SA_REKS_2SPIN` / `SI_REKS_2SPIN` given | the manifold named by entry i | declares the manifold: it participates with no configurations |

#### `SA_REKS_2SPIN` {#sa_reks_2spin}

Spin manifold 2S of each SA block, one integer per block.

Type: array

Default: ladder, lowest manifold

Alias: `REKS_SA_2SPIN`

```python
"sa_reks_2spin": [0, 2],
```

* One integer 2S per SA block (explicit mode, [§8](#spin-manifolds)). Entries are pairwise distinct, in any order (re-sorted ascending).
* Without `SA_REKS_CONFIGS` only `[0]` is accepted; any other value is an input error. States of higher 2S on the default ensemble: [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md).

#### `SI_REKS_2SPIN` {#si_reks_2spin}

2S of each SI group; more than one entry requires the 3-level `si_reks_configs` form.

Type: array

Default: ladder, lowest manifold

Alias: `REKS_SI_2SPIN`

```python
"si_reks_2spin": [0, 2],
```

* One integer 2S per SI group (explicit mode, [§8](#spin-manifolds)), pairwise distinct, in any order; more than one entry requires the 3-level `si_reks_configs` form. The 2-level form is one group of cassettes on one manifold. Two entries with a 2-level `si_reks_configs` stop the run: `REKS input error: SI_REKS_2SPIN has 2 labels (one per SI group), which requires the 3-level SI_REKS_CONFIGS form [[[...]], ...] (one group of cassettes per label); got a 2-level list of cassettes.`
* `[x]` alone: the default SA ensemble on 2S = 0 and the default SI cassette on 2S = x ([Input patterns](#input-patterns)).
* Sets the order of the SI cassettes: the spin groups follow this list, the cassettes of a group the order of its `SI_REKS_CONFIGS` block. The per-cassette lists [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md), [`SI_REKS_NAC`](https://reksstudio.github.io/options/SI_REKS_NAC.md), [`SI_REKS_PROPERTY_FOR`](https://reksstudio.github.io/options/SI_REKS_PROPERTY_FOR.md) and [`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md) take their entries in this order: with `[2, 0]` entry 0 is the triplet cassette. The printed cassette index and the `(IN CASSETTE e)` names run in ascending 2S (the triplet is cassette 1). Without the option (ladder) both orders are ascending 2S ([Cassette order](#cassette-order)).

### Input patterns {#input-patterns}

Recommended SA ensemble for states on several spin manifolds: the default 2S = 0 pool (PPS and the OSS configurations of pairing scheme 0); the T_PPS configurations that lead T1/T2 may be added, nothing of higher spin. The all-α determinant is added for SCF stability ([`SA_REKS_EXTRA`](https://reksstudio.github.io/options/SA_REKS_EXTRA.md)).

Linear H₄ (R = 1.6 Å), BH\&HLYP/6-31G. In all three the SA ensemble is the default 2S = 0 pool of REKS(4,4), `PPS1`, `OSS1`, `OSS2`. The input adds the all-α determinant (`sa_reks_extra`): four SA members, weights 1/4 each; one SCF, E<sub>SA</sub> = −1.8826103083 E<sub>h</sub> in every case.

**Triplet states only**

```python
"reks": [4, 4],
"sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],   # all-alpha determinant in SA
"si_reks_2spin": [2],
```

`SI_REKS_CONFIGS` is absent, so the single SI cassette is the whole 2S = 2 block: 11 configurations (`T_PPS1`–`4`, `T_DES1`–`4`, `T_OSS_SPS_0`–`2`), 11 triplet roots, printed as cassette 0. No singlet SI states are computed.

**Singlet and triplet states**

```python
"reks": [4, 4],
"sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],
"si_reks_configs": [[["full"]], [["full"]]],   # 2S = 0, 2S = 2
```

Two SI groups without `SI_REKS_2SPIN` take the ladder: group 0 → 2S = 0, group 1 → 2S = 2. Cassette 0: 18 singlet configurations, 16 roots (2 overlap null modes); cassette 1: the 11 triplet configurations, the same 11 roots as above. Adding `"si_reks_2spin": [0, 2]` gives the identical run; `SI_REKS_2SPIN` is needed only to skip a manifold or to change the cassette order ([Cassette order](#cassette-order)).

**Singlet, triplet and quintet states**

```python
"reks": [4, 4],
"sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]],
"si_reks_configs": [[["full"]], [["full"]], [["full"]]],   # 2S = 0, 2, 4
```

The third group of the ladder is 2S = 4: one configuration, `TT_SPS_0`, one quintet root. The singlet and triplet cassettes are those of the previous pattern, with the same roots.

### State labels {#state-labels}

| 2S | 0 | 2 | 4 | 6 | 8 | 10 |
| - | - | - | - | - | - | - |
| Root 0, 1, … | `S0`, `S1`, … | `T1`, `T2`, … | `Q1`, … | `Sp1`, … | `N1`, … | `U1` |

The lowest manifold counts from 0, every other from 1. `SI_REKS_PROPERTY_FOR` accepts these labels, `SI_REKS_GRAD` takes 0-based root indices; Molden and cube file names use the labels.

### Output {#output}

With SI states on two or more manifolds the report prints [Spin-state gaps and Heisenberg J](https://reksstudio.github.io/manual/properties/index.md#spin-state-energetics). Stored variables name the cassette ([Variable names](https://reksstudio.github.io/manual/properties/index.md#variable-names)).

### Cassette order {#cassette-order}

`SI_REKS_2SPIN` sets the order of the SI cassettes: spin groups as listed, the cassettes of a group in the order of its `SI_REKS_CONFIGS` block. The per-cassette lists `SI_REKS_GRAD`, `SI_REKS_NAC`, `SI_REKS_PROPERTY_FOR` and `SI_REKS_STORE_STATES` take one entry per cassette in this order. The cassette blocks are printed in this order, and state energies are given relative to the lowest state of its first cassette. The cassette index in headers and in the `(IN CASSETTE e)` names runs in ascending 2S. Without `SI_REKS_2SPIN` (ladder) both orders are ascending 2S.

```python
"si_reks_2spin":        [2, 0],
"si_reks_configs":      [[[0]], [[0, 1]]],   # triplet, singlet
"si_reks_grad":         [[0], []],           # T1: SSR ROOT 0 (IN CASSETTE 1) TOTAL GRADIENT
"si_reks_store_states": [1, 0],              # 1 triplet state stored, no singlet
```

H₂ REKS(2,2): with `[2, 0]` the gradient and the stored state go to the triplet (cassette 1), the triplet block is printed first and energies are given as `E-E(T1)`; with `[0, 2]` the same lists select the singlet (cassette 0).

## 9. Properties, Gradients, Couplings {#response}

Relaxed properties, gradients and couplings are computed from one coupled-perturbed REKS (CP-REKS, Z-vector) solve. List-of-lists options mirror `SI_REKS_CONFIGS`: inner list `t` refers to the t-th cassette in the order of [Cassette order](#cassette-order); roots as in [Adiabatic (SSR) states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states).

### State properties {#state-properties}

`SI_REKS_ANALYSIS` selects the property blocks of the SSR states (unrelaxed densities), `SI_REKS_PROPERTY_FOR` the states that also get relaxed properties, `REKS_EKT` ionization energies of those states. `State analysis` in the setup block lists every block; struck-through names are not computed.

```python
psi4.set_options({
    # + TRANSITION_DIPOLE, NO_OCCUPATIONS (always on)
    "si_reks_analysis": ["DIPOLE", "RADICAL", "NTO", "MULTIPOLE(3)"],
    # relaxed properties and EKT of S0, S1 of cassette 0
    "si_reks_property_for": [["S0..1"], []],
    "reks_ekt": True,
})
```

#### `SI_REKS_ANALYSIS` {#si_reks_analysis}

State-property blocks of the SI states to compute, print and store (moments, charges, bond indices, NTO, exciton, …).

Type: array

Default: `TRANSITION_DIPOLE`, `NO_OCCUPATIONS`, `E_TDM_VEL`, `M_TDM`, `DENSITIES`, `FRAGMENT_COUPLINGS`

```python
"si_reks_analysis": ["all"],
```

```log
=> State analysis [PROPERTIES] <=

   DENSITIES               active 1-RDMs of the states and the adiabatic 1-RDM (stored)
   DIPOLE                  permanent and difference dipoles of the states
   E_TDM_VEL               velocity transition moments, oscillator strengths f_vel
   EXCITON                 exciton and CT descriptors, hole/electron populations; NDOs (stored)
   FRAGMENT_COUPLINGS      FCD and FED (FSD for 2S > 0) fragment couplings
   LOWDIN_CHARGES          Lowdin charges of the states
   LOWDIN_SPINS            Lowdin spin populations of the 2S > 0 states
   M_TDM                   magnetic transition moments, rotatory strengths
   MAYER_INDICES           Mayer bond indices of the states
   MULLIKEN_CHARGES        Mulliken charges of the states
   MULLIKEN_SPINS          Mulliken spin populations of the 2S > 0 states
   M̶U̶L̶T̶I̶P̶O̶L̶E̶(̶n̶)̶            multipoles of order 3..n of the states and transitions
   NO_OCCUPATIONS          natural occupation numbers and natural orbitals of the states
   NTO                     NTO weights and participation ratios; natural transition orbitals (stored)
   QUADRUPOLE              quadrupoles of the states, full Cartesian and traceless
   RADICAL                 radical indices; unpaired atomic populations (stored)
   REKS_EKT                ionization energies and Dyson orbitals (EKT) of the states below
   SI_REKS_PROPERTY_FOR    relaxed dipole, quadrupole and atomic charges (density P^r) of the states below
   TRANSITION_CHARGES      Mulliken and Lowdin transition charges
   TRANSITION_DIPOLE       transition dipoles, oscillator strengths f_len
   TRANSITION_QUADRUPOLE   transition second moments, trace included
   WIBERG_LOWDIN_INDICES   Wiberg-Lowdin bond indices of the states

   Cassette  States
   ----------------
          0  S1, S2
   ----------------
```

* Property blocks to compute, print and store. Unset: the six blocks of the default. `[]`: `TRANSITION_DIPOLE` and `NO_OCCUPATIONS`. A list: these two plus the listed names.
* Names: `DIPOLE`, `QUADRUPOLE`, `MULTIPOLE(n)`, `TRANSITION_DIPOLE`, `TRANSITION_QUADRUPOLE`, `E_TDM_VEL`, `M_TDM`, `MULLIKEN_CHARGES`, `LOWDIN_CHARGES`, `MULLIKEN_SPINS`, `LOWDIN_SPINS`, `TRANSITION_CHARGES`, `MAYER_INDICES`, `WIBERG_LOWDIN_INDICES`, `NO_OCCUPATIONS`, `DENSITIES`, `RADICAL`, `NTO`, `EXCITON`, `FRAGMENT_COUPLINGS`, `ALL`, case-insensitive; each property entry names its switch ([§15](https://reksstudio.github.io/manual/properties/index.md#properties)). `MULLIKEN_SPINS`, `LOWDIN_SPINS` act on 2S > 0 cassettes ([Atomic spin populations of the states (2S > 0)](https://reksstudio.github.io/manual/properties/index.md#atomic-spins)).
* A block another selected block needs is computed without being printed or stored: `FRAGMENT_COUPLINGS` needs the state and transition charges and, in a 2S > 0 cassette, the Löwdin spins; `NTO` the Ω of `EXCITON`.
* `MULTIPOLE(n)` adds `DIPOLE` and `TRANSITION_DIPOLE`, for n ≥ 2 `QUADRUPOLE` and `TRANSITION_QUADRUPOLE`, for n ≥ 3 the multipoles of order 3..n. `ALL` switches on every name except `MULTIPOLE(n)`: `["ALL", "MULTIPOLE(4)"]` adds both.
* `State analysis [PROPERTIES]` lists every name, `SI_REKS_PROPERTY_FOR` and `REKS_EKT` in alphabetical order (`_` read as a space) with a description, names not run struck through; with `SI_REKS_PROPERTY_FOR` it adds the states of each cassette that receive relaxed properties (and EKT when `REKS_EKT` is true).

#### `SI_REKS_ANALYSIS_CHANGE_MIN` {#si_reks_analysis_change_min}

Smallest state-to-state change of a charge or bond index that is printed.

Type: double

Default: `0.1`

```python
"si_reks_analysis_change_min": 0.05,
```

* Smallest state-to-state change of a charge, spin population or bond index that is printed ([Atomic charges of the states (unrelaxed)](https://reksstudio.github.io/manual/properties/index.md#atomic-charges), [Atomic spin populations of the states (2S > 0)](https://reksstudio.github.io/manual/properties/index.md#atomic-spins)).

#### `SI_REKS_PROPERTY_FOR` {#si_reks_property_for}

States, per cassette, whose dipole, quadrupole, charges and bond indices are evaluated with the relaxed (CP-REKS) density.

Type: array of arrays

Default: `[]`

```python
"si_reks_property_for": [["S1,S2"], []],
```

* States evaluated with the relaxed density: dipole, quadrupole, Mulliken/Löwdin charges, Mayer/Wiberg indices ([Relaxed dipole, quadrupole and atomic charges](https://reksstudio.github.io/manual/properties/index.md#relaxed-properties), [Bond indices of the relaxed density](https://reksstudio.github.io/manual/properties/index.md#relaxed-bond-indices)).
* Entries: indices or labels, ranges, lists (`"S0..5"`, `"T1"`), inside the per-cassette inner lists (`[["S0..1"]]`), in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) ([Cassette order](#cassette-order)); a flat list is rejected.

#### `REKS_EKT` {#reks_ekt}

Enables EKT: ionization energies, pole strengths and Dyson orbitals of the `si_reks_property_for` states or of the SA ensemble.

Type: bool

Default: `false`

```python
"reks_ekt": True,
```

* Extended Koopmans ionization energies, pole strengths and Dyson orbitals for the `SI_REKS_PROPERTY_FOR` states ([EKT ionization energies, pole strengths and Dyson orbitals of SI states](https://reksstudio.github.io/manual/properties/index.md#ekt-states)), otherwise for the SA ensemble ([EKT ionization energies of the SA-REKS ensemble](https://reksstudio.github.io/manual/properties/index.md#ekt-ensemble)).

#### `REKS_EKT_OCC_TOL` {#reks_ekt_occ_tol}

Cutoff on the density eigenvalues: those at or below it are dropped from the EKT metric.

Type: double

Default: `1e-6`

```python
"reks_ekt_occ_tol": 1e-8,
```

* Density eigenvalues at or below this are dropped from the EKT metric.

### Gradients and couplings {#gradients-couplings}

Worked call, optimization and dynamics: [§4](https://reksstudio.github.io/manual/dynamics/index.md#opt-dynamics).

#### `SI_REKS_GRAD` {#si_reks_grad}

Roots whose analytic gradients are computed, per cassette; the first listed root is followed (`CURRENT ENERGY`, returned gradient).

Type: array of arrays

Default: `[]` (SA ensemble)

```python
"si_reks_grad": [[1, 2]],
```

```log
=> Gradient request <=

   Cassette  States    NAC pairs
   -----------------------------
          0  S1 *, S2  S1/S2
   -----------------------------
   States = SI states whose nuclear gradient is computed. * = followed state, returned by gradient().
```

* Roots whose gradients are computed, one inner list per cassette; inner list t = the t-th cassette in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) ([Cassette order](#cassette-order); with `si_reks_2spin` `[2, 0]` list 0 is the triplet cassette); roots as in [Adiabatic (SSR) states](https://reksstudio.github.io/manual/concepts/index.md#ssr-states). Inner list `[-1]` = all roots of that cassette (`[[-1]]`), on a Davidson cassette the 50 lowest; a flat `[-1]` is an input error. More inner lists than SI cassettes stop the run before the SCF: `REKS input error: SI_REKS_GRAD: 2 order list(s) for 1 SI cassette(s).`
* The followed root, marked `*` in `Gradient request`, is the first entry of the first non-empty inner list (`-1` → root 0). Without `SI_REKS_GRAD` it is the lowest root index in the pairs of the first non-empty `SI_REKS_NAC` list.
* With a followed root, `CURRENT ENERGY` is its energy in `energy()` and `gradient()`; `gradient()` returns its gradient ([Nuclear gradients of SSR states](https://reksstudio.github.io/manual/properties/index.md#state-gradient)). Without a followed root: [Explicit SA pool and SI cassettes](https://reksstudio.github.io/manual/index.md#explicit-input).
* `CURRENT DIPOLE` is the relaxed dipole of the followed root when `SI_REKS_PROPERTY_FOR` lists that root, and is unset otherwise.
* Triplet gradient of `reks [2, 2]`: the triplet-gradient worked input ([Worked inputs](https://reksstudio.github.io/manual/index.md#worked-inputs)), with `si_reks_grad` `[[], [0]]` following T1 of cassette 1.

#### `SI_REKS_NAC` {#si_reks_nac}

Root pairs `[I, J]` per cassette whose nonadiabatic couplings and conical-intersection topography are computed.

Type: array

Default: `[]`

```python
"si_reks_nac": [[[1, 2]]],
```

* Pairs `[I, J]` per SI cassette, in the spin order of [`SI_REKS_2SPIN`](https://reksstudio.github.io/options/SI_REKS_2SPIN.md) ([Cassette order](#cassette-order)), `[[[I, J], ...], ...]`; `"ALL"` in place of the pair list of a cassette = every pair of its `SI_REKS_GRAD` roots. The call above couples S1 and S2 of cassette 0. Computed in `gradient()`; the roots of each pair join the gradient targets.
* Stores `SSR ROOT <I> -> ROOT <J> NONADIABATIC COUPLING` (1/a<sub>0</sub>, [Nonadiabatic coupling vectors](https://reksstudio.github.io/manual/properties/index.md#nac)) and `SSR ROOT <I> -> ROOT <J> CONICAL INTERSECTION TOPOGRAPHY` ([Conical-intersection topography](https://reksstudio.github.io/manual/properties/index.md#ci-topography)); cassette names: [Variable names](https://reksstudio.github.io/manual/properties/index.md#variable-names).
* Without `SI_REKS_GRAD` the followed root: [`SI_REKS_GRAD`](https://reksstudio.github.io/options/SI_REKS_GRAD.md).

#### `REKS_CPREKS_CONV` {#reks_cpreks_conv}

Residual threshold of the CP-REKS (Z-vector) solver. `reks_cpreks_maxiter` (200) bounds its rounds.

Type: double

Default: `1e-9`

```python
"reks_cpreks_conv": 1e-10,
```

```log
==> Coupled-perturbed REKS (CP-REKS, Z-vector) solver <==

    For                   relaxed properties of S1, S2 (cassette 0);
                          gradients of S1, S2 (cassette 0);
                          NAC S1/S2 (cassette 0)
    Equations             3: 2 states + 1 for NAC S1/S2 (cassette 0)
    Maxiter               200
    Convergence           1.000e-09
    Orbital rotations     310

    Iter      Mean |R|       Max |R|   Remain   Time [s]
    ----------------------------------------------------
       1     7.779e-02     1.070e-01        3       0.02
       2     3.164e-02     3.980e-02        3       0.04
[...]
      15     1.705e-09     1.705e-09        1       0.22
      16     1.057e-10     1.057e-10        0       0.24
    ----------------------------------------------------
    Z-vectors converged in 16 iterations.
```

```log
==> CP-REKS: SCF convergence error of the target energies <==

    State     Cassette    E error [eV]
    ----------------------------------
    S0               0       +2.34e-11
    S1               0       -1.62e-09
    ----------------------------------

    Pair      Cassette    Gap [eV]    Gap error [eV]
    ------------------------------------------------
    S0/S1            0       6.896         -1.64e-09
    ------------------------------------------------
    E error = E - E(stationary SA-REKS orbitals) = -Z.g to first order; Z: CP-REKS solution of the state,
    g: SA-REKS orbital gradient at the returned orbitals, |g|_F/nmo = 8.7e-11.
    Gap error of pair I/J = E error(J) - E error(I).
```

* CP-REKS (Z-vector) residual threshold, relative to max(1, ‖b‖). One solve serves the relaxed properties, gradients and NACs of the run.
* The solver block is printed when `SI_REKS_PROPERTY_FOR` names states, or in `gradient()` with `SI_REKS_GRAD` or `SI_REKS_NAC`, at `REKS_REPORT_LEVEL` ≥ 2 and Psi4 `PRINT` ≥ 1 (defaults).
* Converged: `Remain` reaches 0 and the block ends with `Z-vectors converged in N iterations.`. Non-convergence ends the run with `no convergence in N rounds`.
* A target t closes at max(threshold, 10 ε ‖A‖ ‖Z<sub>t</sub>‖), ε the machine epsilon, ‖A‖ = max(max<sub>i</sub> |A<sub>ii</sub>|, max ‖A d‖ over the unit search directions d): below that the residual is roundoff of the operator. Targets closed at this floor are counted after the converged line (`N target(s) closed at the roundoff floor 10 eps |A| |Z|`). When the explicit residual of a target exceeds this bound, every open target continues from its explicit residual in a new search space.
* Second block: the error of each target energy, and of the gap of each NAC pair, from the finite SCF convergence, to first order E − E(stationary SA-REKS orbitals) = −Z · g, g the SA-REKS orbital gradient at the returned orbitals. Too large an error: a smaller `D_CONVERGENCE`.

#### `REKS_CPREKS_MAXITER` {#reks_cpreks_maxiter}

Maximum number of rounds of the CP-REKS (Z-vector) solver; exceeding it stops the run with the residual reached.

Type: int

Default: `200`

```python
"reks_cpreks_maxiter": 400,
```

* CP-REKS rounds before an error is raised.

#### `REKS_GRAD_DEGEN_TOL` {#reks_grad_degen_tol}

Gap below which a requested root is flagged as quasi-degenerate.

Type: double

Default: `1e-6`

```python
"reks_grad_degen_tol": 1e-5,
```

* Gap (E<sub>h</sub>) below which a requested root is computed with a quasi-degeneracy warning.
* On a Davidson cassette the computed set also grows over every next root within this gap of its neighbour ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)); the window of a `SPECTRAL` cassette grows the same way ([`SI_REKS_DH_ROOTS`](https://reksstudio.github.io/options/SI_REKS_DH_ROOTS.md)).

#### `REKS_CI_TOPOGRAPHY_GAP` {#reks_ci_topography_gap}

Largest gap at which the topography table of a NAC pair is printed.

Type: double

Default: `5e-3`

```python
"reks_ci_topography_gap": 1e-2,
```

* Largest pair gap (E<sub>h</sub>) at which the topography table of a NAC pair is printed ([Conical-intersection topography](https://reksstudio.github.io/manual/properties/index.md#ci-topography)).

#### `REKS_GRAD_FD_FALLBACK` {#reks_grad_fd_fallback}

Permits finite differences of energies in `gradient()` when the analytic gradient is not available.

Type: bool

Default: `false`

```python
"reks_grad_fd_fallback": True,
```

* Without an analytic gradient `gradient()` stops and lists the reasons: an `SCF_TYPE` other than `PK`, `DIRECT`, `OUT_OF_CORE`, `DF`, `MEM_DF`, `DISK_DF`; `RELATIVISTIC`; `PERTURB_WITH` `SPHERE` or `DX`; an environment term without nuclear derivative ([Environment terms](#environment-terms)); for SI states also an empty `SI_REKS_CONFIGS` or a missing gradient catalog.
* True: `gradient()` prints the reasons and differentiates energies by finite differences, for the followed root only, without couplings. `gradient(..., dertype=0)` does the same whatever this option.

#### `REKS_HESS_FD` {#reks_hess_fd}

Permits `hessian()` and `frequency()` by finite differences.

Type: bool

Default: `false`

```python
"reks_hess_fd": True,
```

* REKS has no analytic Hessian: `hessian()` and `frequency()` stop unless this option is true or `dertype` is given. SA-REKS differentiates analytic gradients (energies when they are not available), SI-SA-REKS energies.
* `dertype=1` (SA-REKS only) or `dertype=0` runs the finite differences whatever this option.

### Environment terms {#environment-terms}

A polarizable environment enters the SCF as a term with energy $U[D]$ and potential $V[D]$, $D$ the SA-REKS density or the density of one SI state ([`SI_REKS_ENV_STATE`](https://reksstudio.github.io/options/SI_REKS_ENV_STATE.md)). Every SI state is an eigenstate in this one potential.

| Term | Input | Nuclear derivative | Response kernel |
| - | - | - | - |
| Continuum solvent, polarizable embedding | `PCM`, `DDX` or `PE` true, with Psi4's own options | no | yes |
| Sites with charges $\mathbf q = -\mathbf R\,\boldsymbol\phi$, $U = \tfrac12\,\mathbf q\cdot\boldsymbol\phi$ ($\boldsymbol\phi$ the potential of the molecule at the sites) | `environment=[{"sites": xyz, "response": R}]` (`xyz` in a₀) in `energy()`, `gradient()` | yes | yes |
| Python functions of the total AO density | `environment=[{"name": …, "potential": f, "kernel": g, "gradient": h}]` | with `gradient` | with `kernel` |

An SA-REKS gradient needs the nuclear derivative of every term, SI gradients and couplings also the kernel, relaxed properties the kernel, `REKS_USE_TRAH` the kernel. With `PCM`, `DDX` or `PE` a gradient is a finite difference ([`REKS_GRAD_FD_FALLBACK`](https://reksstudio.github.io/options/REKS_GRAD_FD_FALLBACK.md)).

#### `SI_REKS_ENV_STATE` {#si_reks_env_state}

SI state whose density, in place of the SA density, polarizes the environment.

Type: array of arrays

Default: `[]` (SA density)

```python
"si_reks_env_state": [["S1"]],
```

* The SI state whose density polarizes the environment terms ([Environment terms](#environment-terms)) in place of the SA density: one inner list per cassette as in `SI_REKS_PROPERTY_FOR`, one state in total, by root index or label.
* Orbitals and FONs of the SA ensemble are optimized in the potential of that state's density, and every SI state is an eigenstate in the same potential. The state is chosen by energy at the start and then followed by overlap.
* It is the followed state (`CURRENT ENERGY`) and, in `gradient()`, a gradient target.
* Not combined with `REKS_GEMINAL_DELOC` or `SI_REKS_DH`; gradients, couplings and relaxed properties need a response kernel of every term.
