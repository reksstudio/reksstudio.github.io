import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("88_T4_3_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 1.12814594 0.69592552
C 0.00000000 -1.12814594 0.69592552
C 0.00000000 1.12814594 -0.69592552
C 0.00000000 -1.12814594 -0.69592552
N 0.00000000 0.00000000 1.41089287
N 0.00000000 0.00000000 -1.41089287
H 0.00000000 2.05718388 1.24480592
H 0.00000000 -2.05718388 1.24480592
H 0.00000000 2.05718388 -1.24480592
H 0.00000000 -2.05718388 -1.24480592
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS57', 'OSS2', 'OSS10', 'OSS3', 'OSS88', 'OSS24', 'OSS8', 'OSS4'],
                     ['T_PPS4', 'T_PPS3'],
                     [],
                     [],
                     []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693,
                     0.07692307692307693],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("m08so", restart_file="pyrazine_reks88.wfn.npy", return_wfn=True)
wfn.to_file("88_T4_3_reks88.wfn")
