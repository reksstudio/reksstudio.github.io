import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("88_T85_7_reks88.out", False)
psi4.geometry("""
0 1
C -0.41302871 0.00000000 -0.73502918
C -0.09458282 0.00000000 0.67642536
C 0.12575216 0.00000000 1.86611591
O 0.42410376 0.00000000 -1.61202369
H -1.48546959 0.00000000 -0.96717057
H 0.33881211 0.00000000 2.90440602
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
                     ['T_PPS85', 'T_PPS7'],
                     [],
                     [],
                     []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142,
                     0.07142857142857142],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="propynal_reks88.wfn.npy", return_wfn=True)
wfn.to_file("88_T85_7_reks88.wfn")
