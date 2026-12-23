import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("44_T2_reks44.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 0.28955986
C 0.00000000 1.18215089 -0.59082034
C 0.00000000 -1.18215089 -0.59082034
C 0.00000000 0.74411969 -1.86472487
C 0.00000000 -0.74411969 -1.86472487
S 0.00000000 0.00000000 1.92262669
H 0.00000000 2.19382547 -0.22612803
H 0.00000000 -2.19382547 -0.22612803
H 0.00000000 1.34987932 -2.75652754
H 0.00000000 -1.34987932 -2.75652754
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
 'reks': [4, 4],
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS3', 'OSS4', 'OSS2'], ['T_PPS2'], []],
 'sa_reks_extra': [[1, 1, 1, 1, 0, 0, 0, 0]],
 'sa_reks_weights': [0.14285714285714285,
                     0.14285714285714285,
                     0.14285714285714285,
                     0.14285714285714285,
                     0.14285714285714285,
                     0.14285714285714285,
                     0.14285714285714285],
 'sa_reks_2spin': [0, 2, 4],
 'si_reks_configs': [[['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4],
 'si_reks_store_states': [18, 11, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("wb97x", restart_file="cyclopentadienethione_reks44.wfn.npy", return_wfn=True)
wfn.to_file("44_T2_reks44.wfn")
