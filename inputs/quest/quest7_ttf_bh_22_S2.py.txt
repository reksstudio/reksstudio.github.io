import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("a22_c_bd_reks22.out", False)
psi4.geometry("""
0 1
C -0.67279681 0.00000000 0.00000000
C 0.67279681 0.00000000 0.00000000
C -3.16974110 0.66851916 0.00000000
C -3.16974110 -0.66851916 0.00000000
C 3.16974110 -0.66851916 0.00000000
C 3.16974110 0.66851916 0.00000000
S -1.62498847 1.49243905 0.00000000
S -1.62498847 -1.49243905 0.00000000
S 1.62498847 -1.49243905 0.00000000
S 1.62498847 1.49243905 0.00000000
H -4.05633614 1.27562298 0.00000000
H -4.05633614 -1.27562298 0.00000000
H 4.05633614 -1.27562298 0.00000000
H 4.05633614 1.27562298 0.00000000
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
 'reks': [2, 2],
 'sa_reks_configs': [['PPS1', 'OSS1'], []],
 'sa_reks_extra': [[1, 1, 0, 0]],
 'sa_reks_weights': [0.3333333333333333, 0.3333333333333333, 0.3333333333333333],
 'sa_reks_2spin': [0, 2],
 'si_reks_configs': [[['full']], [['full']]],
 'si_reks_2spin': [0, 2],
 'si_reks_store_states': [3, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="seed.npy", return_wfn=True)
wfn.to_file("a22_c_bd_reks22.wfn")
