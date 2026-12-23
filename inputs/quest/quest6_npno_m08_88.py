import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("npno_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 -0.64421083
C 1.20030756 0.00000000 0.04782708
C -1.20030756 0.00000000 0.04782708
C 1.18000314 0.00000000 1.42139690
C -1.18000314 0.00000000 1.42139690
N 0.00000000 0.00000000 -2.09927042
N 0.00000000 0.00000000 2.11989049
O 0.00000000 0.00000000 3.38124092
O -1.08692023 0.00000000 -2.65878999
O 1.08692023 0.00000000 -2.65878999
H 2.13518725 0.00000000 -0.48122988
H -2.13518725 0.00000000 -0.48122988
H 2.05466020 0.00000000 2.04498743
H -2.05466020 0.00000000 2.04498743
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
 'sa_reks_configs': [['PPS1',
                      'OSS1',
                      'OSS85',
                      'OSS2',
                      'OSS22',
                      'OSS3',
                      'OSS7',
                      'OSS88',
                      'OSS24',
                      'OSS8',
                      'OSS4'],
                     [],
                     [],
                     [],
                     []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333,
                     0.08333333333333333],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("m08-so", restart_file="npno_reks88.wfn.npy", return_wfn=True)
wfn.to_file("npno_reks88.wfn")
