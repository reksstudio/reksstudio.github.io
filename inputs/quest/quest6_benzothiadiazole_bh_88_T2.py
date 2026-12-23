import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("88_T7_8_reks88.out", False)
psi4.geometry("""
0 1
S 0.00000000 0.00000000 2.18435019
N 0.00000000 1.25941513 1.14722924
N 0.00000000 -1.25941513 1.14722924
C 0.00000000 0.71684770 -0.07985743
C 0.00000000 -0.71684770 -0.07985743
C 0.00000000 1.43200021 -1.30495026
C 0.00000000 -1.43200021 -1.30495026
C 0.00000000 0.71420165 -2.46823996
C 0.00000000 -0.71420165 -2.46823996
H 0.00000000 2.50857126 -1.29635924
H 0.00000000 -2.50857126 -1.29635924
H 0.00000000 1.23108256 -3.41404520
H 0.00000000 -1.23108256 -3.41404520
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
                     ['T_PPS7', 'T_PPS8'],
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
E, wfn = psi4.energy("bhhlyp", restart_file="benzothiadiazole_reks88.wfn.npy", return_wfn=True)
wfn.to_file("88_T7_8_reks88.wfn")
