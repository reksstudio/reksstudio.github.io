import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("pyrrolopyrrole_reks66.out", False)
psi4.geometry("""
0 1
C 0.01051490 0.69423518 0.00000000
C -0.01051490 -0.69423518 0.00000000
C -1.32323841 1.18020460 0.00000000
C 1.32323841 -1.18020460 0.00000000
C -2.11600950 0.05013477 0.00000000
C 2.11600950 -0.05013477 0.00000000
N 1.32707551 1.08322210 0.00000000
N -1.32707551 -1.08322210 0.00000000
H -1.67840497 2.19218138 0.00000000
H 1.67840497 -2.19218138 0.00000000
H -3.18584633 -0.02994335 0.00000000
H 3.18584633 0.02994335 0.00000000
H 1.67257689 2.02180667 0.00000000
H -1.67257689 -2.02180667 0.00000000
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS16', 'OSS2', 'OSS5', 'OSS18', 'OSS6', 'OSS3'], [], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111,
                     0.1111111111111111],
 'sa_reks_2spin': [0, 2, 4, 6],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6],
 'si_reks_store_states': [20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="pyrrolopyrrole_reks66.wfn.npy", return_wfn=True)
wfn.to_file("pyrrolopyrrole_reks66.wfn")
