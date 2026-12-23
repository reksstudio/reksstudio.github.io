import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("nitroaniline_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 -2.14801358
C 1.20688574 0.00000000 -1.43307045
C -1.20688574 0.00000000 -1.43307045
C 0.00000000 0.00000000 0.63048331
C 1.20815565 0.00000000 -0.05123411
C -1.20815565 0.00000000 -0.05123411
N 0.00000000 0.00000000 2.08523739
N 0.00000000 0.00000000 -3.51236894
O 1.08453908 0.00000000 2.65335167
O -1.08453908 0.00000000 2.65335167
H 2.14210473 0.00000000 -1.96957121
H -2.14210473 0.00000000 -1.96957121
H 2.12746468 0.00000000 0.50566732
H -2.12746468 0.00000000 0.50566732
H -0.85796734 0.00000000 -4.02433332
H 0.85796734 0.00000000 -4.02433332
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
 'reks': [8, 8],
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS26', 'OSS2', 'OSS59', 'OSS3', 'OSS88', 'OSS24', 'OSS8', 'OSS4'],
                     [],
                     [],
                     [],
                     []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("m08-so", restart_file="nitroaniline_reks88.wfn.npy", return_wfn=True)
wfn.to_file("nitroaniline_reks88.wfn")
