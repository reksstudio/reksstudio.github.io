"""S0 torsion of C2H4 as a nudged elastic band, SSR(2,2) BH&HLYP/6-31G(d), with DL-FIND.
python neb_c2h4.py  ->  neb_c2h4_ts.xyz (climbing image), neb_c2h4.out
Seed: first_c2h4_90_reks.wfn.npy of first_c2h4_90.py (90-degree twist) in this directory."""
import numpy as np
import psi4
from reks_neb import neb

psi4.set_output_file("neb_c2h4.out", False)
psi4.set_memory("2 GB")
psi4.set_num_threads(4)
psi4.set_options({"basis": "6-31g(d)", "scf_type": "pk", "maxiter": 300})


def ethylene(twist):
    """S0 minimum geometry with the CH2 of the second C turned by twist (degrees)."""
    x, y = 0.916825 * np.sin(np.radians(twist)), 0.916825 * np.cos(np.radians(twist))
    return psi4.geometry(f"""
    0 1
    C  0.310000  0.170000  0.660992
    C  0.310000  0.170000 -0.660992
    H  0.310000  1.086825  1.229180
    H  0.310000 -0.746825  1.229180
    H  {0.31 + x:.6f}  {0.17 + y:.6f} -1.229180
    H  {0.31 - x:.6f}  {0.17 - y:.6f} -1.229180
    symmetry c1
    no_com
    no_reorient
    """)


frames = [ethylene(0), ethylene(90), ethylene(180)]

# seed orbitals of the planar frames: the density is the same at 0 and 180 degrees
e, wfn = psi4.energy("bhhlyp", molecule=frames[0], return_wfn=True)
wfn.to_file("neb_c2h4_rks.wfn")
seeds = ["neb_c2h4_rks.wfn.npy", "first_c2h4_90_reks.wfn.npy", "neb_c2h4_rks.wfn.npy"]

psi4.set_options({"reference": "reks", "reks": [2, 2], "si_reks_grad": [[0]]})
images = neb("bhhlyp", frames, seeds, nimage=9)

for i, (e, x) in enumerate(images, 1):
    print(f"image {i}: E(S0) = {e:.10f}")
barrier = images[-1][0] - images[0][0]
print(f"barrier = {barrier:.7f} Eh = {barrier * psi4.constants.hartree2ev:.3f} eV")
ts = frames[0]
ts.set_geometry(psi4.core.Matrix.from_array(images[-1][1]))
ts.save_xyz_file("neb_c2h4_ts.xyz", True)
