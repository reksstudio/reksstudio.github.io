# `SI_REKS_REPORT_STATES`

HTML: <https://reksstudio.github.io/manual/setup/#si_reks_report_states>

Chapter: [7. SA Pool and SI Cassettes](https://reksstudio.github.io/manual/setup/index.md#selecting)

Psi4 d651cd634, 2026-12-22: the commit the manual describes; an output or number of another commit names it. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

States per cassette whose per-state and pair tables are printed; 0 = none, -1 = all.

Type: int

Default: `5`

```python
"si_reks_report_states": -1,
```

* States per cassette listed in the per-state tables; the pair tables list all pairs I \< J among them. `0` = none, `-1` = all, on a Davidson cassette the 50 lowest ([SI eigensolver](https://reksstudio.github.io/manual/concepts/index.md#si-solver)).
* Properties are computed for max(report, store) states ([`SI_REKS_STORE_STATES`](https://reksstudio.github.io/options/SI_REKS_STORE_STATES.md)). Counts are clamped to the number of physical states. `Adiabatic states` lists every state with properties or an ordered root.
