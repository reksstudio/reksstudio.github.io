"""S0 torsion transition state of C2H4, SSR(2,2) BH&HLYP/6-31G(d), with DL-FIND.
python ts_c2h4.py prfo   ->  ts_c2h4_prfo.xyz, ts_c2h4_prfo.out
python ts_c2h4.py dimer  ->  ts_c2h4_dimer.xyz, ts_c2h4_dimer.out
Seed: first_c2h4_90_reks.wfn.npy of first_c2h4_90.py (90-degree twist) in this directory."""
import sys

import psi4
from reks_dlfind import optimize

# DL-FIND options: P-RFO from a finite-difference Hessian, or the dimer method with L-BFGS
search = {"prfo": {"iopt": 10, "inithessian": 2, "update": 2},
          "dimer": {"icoord": 203, "maxcycle": 200}}
name = sys.argv[1]

psi4.set_output_file(f"ts_c2h4_{name}.out", False)
psi4.set_memory("2 GB")
psi4.set_num_threads(4)

planar = psi4.geometry("""
0 1
C    0.310000    0.170000    0.660992
C    0.310000    0.170000   -0.660992
H    0.310000    1.086825    1.229180
H    0.310000   -0.746825    1.229180
H    0.310000    1.086825   -1.229180
H    0.310000   -0.746825   -1.229180
symmetry c1
no_com
no_reorient
""")
# start of the search: 81-degree twist
twisted = psi4.geometry("""
0 1
C    0.310000    0.170000    0.720056
C    0.310000    0.170000   -0.719206
H   -0.145320    0.966670    1.288259
H    0.765320   -0.626670    1.288259
H    1.025980    0.742170   -1.288684
H   -0.405980   -0.402170   -1.288684
symmetry c1
no_com
no_reorient
""")

psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk", "maxiter": 300})
e, wfn = psi4.energy("bhhlyp", molecule=planar, return_wfn=True)
wfn.to_file("ts_c2h4_rks.wfn")

# S0 minimum, then the transition state
psi4.set_options({"reference": "reks", "reks": [2, 2], "si_reks_grad": [[0]]})
e_min, wfn = optimize("bhhlyp", planar, restart_file="ts_c2h4_rks.wfn.npy")
e_ts, wfn = optimize("bhhlyp", twisted, restart_file="first_c2h4_90_reks.wfn.npy", **search[name])
twisted.save_xyz_file(f"ts_c2h4_{name}.xyz", True)
wfn.to_file(f"ts_c2h4_{name}_reks.wfn")

# finite-difference Hessian: a transition state has one negative eigenvalue
# (no masses are passed: the printed frequencies are not physical, only the signs count)
optimize("bhhlyp", twisted, restart_file=f"ts_c2h4_{name}_reks.wfn.npy", icoord=0, iopt=11, inithessian=2, maxcycle=1)

print(f"E(min) = {e_min:.10f}  E(TS) = {e_ts:.10f}")
print(f"barrier = {e_ts - e_min:.7f} Eh = {(e_ts - e_min) * psi4.constants.hartree2ev:.3f} eV")
