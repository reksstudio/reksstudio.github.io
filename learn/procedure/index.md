# Procedure — REKS Studio Learn

HTML: <https://reksstudio.github.io/learn/procedure/>

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

[Learn](https://reksstudio.github.io/learn/index.md) › Procedure

# Procedure

## Procedure {#procedure}

Choose the pairs → seed → window → start REKS → check. Without a seed, the active slots are the MOs (N<sub>core</sub>+1)A … (N<sub>core</sub>+M)A (1-based labels) of the guess Fock matrix in energy order. A cold start of 90° C₂H₄ converges to n = 2/0 ([P3. Seed orbitals](https://reksstudio.github.io/learn/path/p3/index.md#p3)), of s-trans-butadiene to a pair with a σ orbital ([Check the solution](#check-solution)).

### Which active space? {#which-active-space}

No rule fixes it for every molecule. REKS reduces it to whole pairs. In CASSCF, the active orbitals and electrons are chosen one by one, e.g., the full π system; a REKS active space is a set of pairs, each the bonding and antibonding orbital of one bond that breaks, twists or is excited, and it grows or shrinks by one pair.

### Choose the pairs {#choose-pairs}

Each pair of REKS(M,M) ([Pairing scheme](https://reksstudio.github.io/learn/concepts/index.md#pairing-scheme)) is a bonding orbital and its antibonding partner.

| Molecule | Active space | Pairs |
| - | - | - |
| C₂H₄, 90° twist | (2,2) | (π, π\*): in-phase and out-of-phase combination of the two C 2p orbitals of the twisted bond |
| s-trans-butadiene | (4,4) | (π₁, π₄\*) & (π₂, π₃\*) |
| all-trans-hexatriene | (6,6) | (π₁, π₆\*) & (π₂, π₅\*) & (π₃, π₄\*) |
| 1-azabutadiene, n→π\* states | (4,4) | (n, π\*) & (π, π\*), n the lone pair of N |

S1, T1, … are the lowest states within the chosen pairs. For n→π\* states (carbonyls, imines) the lone pair and a π\* orbital are a pair of the active space: S1 of 1-azabutadiene, BH\&HLYP/6-31G(d), lies at 6.53 eV (π→π\*, f<sub>len</sub> 0.911) with the two π pairs and at 5.29 eV (n→π\*, f<sub>len</sub> 0.008) with n in place of the lower π orbital.

Scheme 0 ([Pairing scheme](https://reksstudio.github.io/learn/concepts/index.md#pairing-scheme)) sets the token order of a window: the bonding orbitals first, their partners in reverse order:

$$
\left[\, \varphi_1, \dots, \varphi_P, \varphi_P^{*}, \dots, \varphi_1^{*} \,\right]
$$

REKS(4,4) of butadiene: tokens HOMO-1, HOMO, LUMO, LUMO+1 fill slots a, b, c, d; scheme 0 pairs a with d and b with c

Butadiene REKS(4,4): token k fills slot k; scheme 0 pairs (a,d) and (b,c).

Token k of [`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/run-control/index.md#guess_active_window) fills slot k ([Start REKS](#start-reks)); the window lists the orbitals in slot order a, b, c, …, not pair by pair. The first slot of each pair holds the bonding orbital, doubly occupied in the seed.

### Seed orbitals {#seed-orbitals}

A closed-shell RKS run with the functional and basis of the REKS run, `scf_type` stated, writes the seed and a Molden file:

```python
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk", "molden_write": True})
e, wfn = psi4.energy("bhhlyp", return_wfn=True)
wfn.to_file("first_c2h4_90_rks.wfn")          # first_c2h4_90_rks.wfn.npy
```

Check the seed: the frontier orbitals are spread equally over symmetry-equivalent atoms. Mulliken population of MO i on atom A, $q_A^{(i)} = \sum_{\mu \in A} C_{\mu i}\,(\mathbf{S}\mathbf{C})_{\mu i}$:

```python
C, S, bs = wfn.Ca().np, wfn.S().np, wfn.basisset()
i = wfn.nalpha() - 1                                   # HOMO; i + 1 is LUMO
q = C[:, i] * (S @ C[:, i])
print([q[[mu for mu in range(bs.nbf()) if bs.function_to_center(mu) == A]].sum() for A in (0, 1)])
```

Measured seeds of 90° C₂H₄, localized and spread: [Seeds and cold start, measured](https://reksstudio.github.io/learn/path/p3/index.md#seeds-measured).

### Inspect the orbitals {#inspect-orbitals}

Open the RKS Molden file in a viewer, name the M orbitals by character and note their 0-based columns: MO `kA` is column k − 1. Without a viewer, the population of the p functions normal to the molecular plane (a coordinate plane) separates π from σ; `C`, `S`, `bs` as in [Seed orbitals](#seed-orbitals):

```python
n = wfn.molecule().geometry().np.std(axis=0).argmin()  # axis normal to the plane: 0 x, 1 y, 2 z
k = (n + 1) % 3 if bs.has_puream() else n              # p functions: z, x, y (spherical) or x, y, z (Cartesian)
p = [bs.shell(s).function_index + k for s in range(bs.nshell()) if bs.shell(s).am == 1]
for i in range(wfn.nalpha() - 4, wfn.nalpha() + 4):    # HOMO-3 ... LUMO+3
    print(f"{i + 1}A", (C[:, i] * (S @ C[:, i]))[p].sum().round(3))
```

s-trans-Butadiene: 14A–17A 0.985–0.995, the other four 0.000 in 6-31G(d) (Cartesian); in cc-pVDZ (spherical) the π orbitals are 14A, 15A, 16A and 19A (0.974–0.990).

(a, d)

(b, c)

![s-trans-butadiene RKS orbital 17A, pi4\*](https://reksstudio.github.io/figures/bd_rks_17A.svg)**d** 17A LUMO+1 π₄\* · 0.1441

![s-trans-butadiene RKS orbital 16A, pi3\*](https://reksstudio.github.io/figures/bd_rks_16A.svg)**c** 16A LUMO π₃\* · 0.0268

![s-trans-butadiene RKS orbital 14A, pi1](https://reksstudio.github.io/figures/bd_rks_14A.svg)**a** 14A HOMO−1 π₁ · −0.3718

![s-trans-butadiene RKS orbital 15A, pi2](https://reksstudio.github.io/figures/bd_rks_15A.svg)**b** 15A HOMO π₂ · −0.2689

s-trans-butadiene, RKS BH\&HLYP/6-31G(d), slice 0.6 Å above the molecular plane, blue + / copper −. One column per pair of scheme 0: antibonding partner above, bonding orbital below; slot, MO, character, ε / E<sub>h</sub>. 13A HOMO−2 (−0.4075) is σ.

Diffuse basis: the valence antibonding orbital can lie far above the LUMO; give its column as an integer token. Butadiene, aug-cc-pVDZ: LUMO is π₃\*; LUMO+1 … LUMO+5 are σ, the largest π₄\* component is LUMO+6 (column 21); `["HOMO-1", "HOMO", "LUMO", 21]` prints `swaps [(16, 21)]`.

Degenerate orbitals: π of a linear molecule. The rotation within a degenerate RKS pair is arbitrary between runs; at the first SCF iteration from a non-REKS guess REKS rotates the degenerate antibonding orbitals to the largest exchange integral with their partners, so that the result does not follow it. N₂ 1.60 Å, REKS(6,6), one window `['HOMO-2', 'HOMO-1', 'HOMO', 'LUMO+1', 'LUMO', 'LUMO+2']`, RKS seeds on 1, 3 and 4 threads: π FON 1.651573 in all three.

### Start REKS {#start-reks}

```python
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk",      # as in the seed run
                  "reference": "reks", "reks": [4, 4],
                  "guess_active_window": ["HOMO-1", "HOMO", "LUMO", "LUMO+1"],
                  "sa_reks_extra": [[1, 1, 1, 1, 0, 0, 0, 0]]})      # for SCF stability
e_sa, wfn = psi4.energy("bhhlyp", return_wfn=True, restart_file="first_butadiene_rks.wfn.npy")
```

The seed run above, for butadiene, writes `first_butadiene_rks.wfn`. This call gives E<sub>SA</sub> = −155.632884 E<sub>h</sub> ([Two pairs: butadiene, REKS(4,4)](https://reksstudio.github.io/learn/path/p4/index.md#case-butadiene-44)); [`first_butadiene.py`](https://reksstudio.github.io/inputs/first_butadiene.py.txt), the same without the [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) line, gives −155.670331 E<sub>h</sub>, the value in [Check the solution](#check-solution).

Seed: `restart_file` sets `GUESS READ` ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart)); an RKS restart file is reported as `SCF Guess: REKS orbitals restored from previous computation.`

Slots: token k = 0 … M−1 fills slot k, MO column N<sub>core</sub> + k (0-based, [Inspect the orbitals](#inspect-orbitals)); token order sets the pairs ([Choose the pairs](#choose-pairs)). Without a window, the slots are the read columns N<sub>core</sub> … N<sub>core</sub>+M−1 (C₂H₄ above: HOMO, LUMO).

Report: `MO columns` lists the active columns; `swaps [(c, j)]`: MO j moved into active column c ([`GUESS_ACTIVE_WINDOW`](https://reksstudio.github.io/learn/reference/run-control/index.md#guess_active_window)).

Butadiene with the π window and with a σ orbital in it: [Window, measured](https://reksstudio.github.io/learn/path/p4/index.md#window-measured).

### Check the solution {#check-solution}

Convergence: `Energy and wave function converged.` is necessary only: every wrong solution on this page converged. Otherwise [SCF hits MAXITER or continues unconverged](https://reksstudio.github.io/learn/diagnose/index.md#diag-maxiter).

Active set: every index of `Pairing scheme 0` in `Post-Iterations` ([Fractional occupation numbers of the SA-REKS ensemble](https://reksstudio.github.io/learn/reference/properties/index.md#sa-fons)) belongs to the inspected set, compared as a set: setup `8A(a), 9A(b)`, pair printed `(9A,8A)` (`Active MO indices` gives columns, `Pairing scheme` energy ranks). Otherwise [SCF converges instantly to a wrong energy after a restart](https://reksstudio.github.io/learn/diagnose/index.md#diag-wrong-window).

Symmetry: S0 has equal charges on symmetry-equivalent atoms ([Atomic charges of the states (unrelaxed)](https://reksstudio.github.io/learn/reference/properties/index.md#atomic-charges)) and a dipole allowed by the point group ([Permanent and difference dipole moments (unrelaxed)](https://reksstudio.github.io/learn/reference/properties/index.md#permanent-dipole)); request them by [`"si_reks_analysis": ["MULLIKEN_CHARGES", "DIPOLE"]`](https://reksstudio.github.io/learn/reference/options/index.md#row-si_reks_analysis). Otherwise [FON 2.000000 / 0.000000 where 1 / 1 is expected, pinned at a bound](https://reksstudio.github.io/learn/diagnose/index.md#diag-fon-pinned).

FONs: a pair at n ≈ 2/0 is not by itself an error: the outer π pair of butadiene has n<sub>a</sub> = 1.999999.

E<sub>SA</sub> of different starts is not a criterion:

| Molecule | Intended solution | Other solution | E<sub>SA</sub>(intended) − E<sub>SA</sub>(other) |
| - | - | - | - |
| C₂H₄, 90° | RKS seed, n 1/1: −78.364394 | cold start, n 2/0: −78.353499 | −10.9 mE<sub>h</sub> |
| s-trans-butadiene, without [`sa_reks_extra`](https://reksstudio.github.io/learn/reference/options/index.md#row-sa_reks_extra) | π window: −155.670331 | cold start, 13A in the pair of 17A: −155.671558 | +1.2 mE<sub>h</sub> |

### Scans {#first-scans}

Anchor: converge and check one point ([Check the solution](#check-solution)); every further point reads the REKS wavefunction of the previous one ([Restart mechanism](https://reksstudio.github.io/learn/reference/run-control/index.md#restart)). 90° C₂H₄ seeded by RKS at 60°, then 60° → 75° → 90°: n<sub>a</sub> 1.942501, 1.637928, 1.000000. Optimizations and trajectories chain the points in the same way ([Optimization and dynamics](https://reksstudio.github.io/learn/branch/dynamics/index.md#opt-dynamics)).

Basis: converge in the small basis, then read into the large one ([Small basis first: 6-31G(d) to cc-pVTZ](https://reksstudio.github.io/learn/branch/solvers/index.md#case-basis-c2h4)). `BASIS_GUESS` stops a REKS run: `BASIS_GUESS is not available with REKS. Converge REKS in the smaller basis and read its orbitals (GUESS READ / restart_file): they are projected onto the target basis pair by pair.` 90° C₂H₄, 6-31G(d) REKS file read into cc-pVTZ: `Computing basis projection from 6-31G(D) to CC-PVTZ`, n 1.000000 / 1.000000, E<sub>SA</sub> = −78.402409150180 E<sub>h</sub>.

### If the SCF does not converge {#no-convergence}

Inspect the window first ([Inspect the orbitals](#inspect-orbitals)), then [The three engines](https://reksstudio.github.io/learn/reference/run-control/index.md#engines), [SCF hits MAXITER or continues unconverged](https://reksstudio.github.io/learn/diagnose/index.md#diag-maxiter), [SCF oscillates or cycles](https://reksstudio.github.io/learn/diagnose/index.md#diag-oscillation).

## Linked files

[inputs/first_butadiene.py](https://reksstudio.github.io/inputs/first_butadiene.py.txt)
