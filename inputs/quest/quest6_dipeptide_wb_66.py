import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("d66_bc_reks66.out", False)
psi4.geometry("""
0 1
C 2.11748020 -0.93830732 0.00000000
C 2.53494648 -2.39340024 0.00000000
C 0.24336346 0.61144454 0.00000000
C -1.27658439 0.52128604 0.00000000
C -3.37950625 1.75670168 0.00000000
O 2.92167150 -0.00000119 0.00000000
O -1.87333327 -0.56198592 0.00000000
N 0.77380477 -0.72462802 0.00000000
N -1.92766488 1.70970815 0.00000000
H 0.08848387 -1.47285594 0.00000000
H 2.14911484 -2.90762062 0.88500898
H 2.14911484 -2.90762062 -0.88500898
H 3.62332219 -2.44082160 0.00000000
H 0.59001204 1.17003784 0.87946621
H 0.59001204 1.17003784 -0.87946621
H -1.39757474 2.57026151 0.00000000
H -3.77978350 1.25800341 0.88555230
H -3.77978350 1.25800341 -0.88555230
H -3.69262109 2.80082247 0.00000000
units angstrom
symmetry c1
no_reorient
no_com
""")
psi4.set_options({'basis': 'aug-cc-pvtz',
 'scf_type': 'mem_df',
 'scf_subtype': 'auto',
 'df_scf_guess': False,
 'maxiter': 150,
 'e_convergence': 7,
 'd_convergence': 5,
 'level_shift': 0.5,
 'level_shift_cutoff': 0.0,
 'level_shift_adapt': True,
 'dft_grid_name': 'SG1',
 'guess': 'read',
 'diis': False,
 'soscf': False,
 'reks_gvb_diis': True,
 'reks_diis_formulation': 'ORBITAL',
 'reks_use_trah': False,
 'fail_on_maxiter': False,
 'molden_write': True,
 'reks_molden_for': [],
 'reference': 'reks',
 'reks_report_level': 3,
 'reks': [6, 6],
 'sa_reks_configs': [['PPS1', 'OSS2', 'OSS3', 'OSS5', 'OSS6'], [], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666],
 'sa_reks_2spin': [0, 2, 4, 6],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6],
 'si_reks_store_states': [20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("wb97x", restart_file="seed.npy", return_wfn=True)
wfn.to_file("d66_bc_reks66.wfn")
