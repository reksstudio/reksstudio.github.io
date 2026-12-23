import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("dimethylaniline_reks66.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 2.59131130
C 1.19437570 0.00000000 1.87931183
C -1.19437570 0.00000000 1.87931183
C 1.20341586 0.00000000 0.49129817
C -1.20341586 0.00000000 0.49129817
C 0.00000000 0.00000000 -0.23598784
C 1.24959519 0.00000000 -2.32665996
C -1.24959519 0.00000000 -2.32665996
N 0.00000000 0.00000000 -1.60825836
H 2.14804803 0.00000000 -0.02298998
H -2.14804803 0.00000000 -0.02298998
H 2.13613345 0.00000000 2.40538502
H -2.13613345 0.00000000 2.40538502
H 0.00000000 0.00000000 3.66801827
H 1.04258710 0.00000000 -3.39201062
H -1.04258710 0.00000000 -3.39201062
H 1.85106452 -0.88348965 -2.09853161
H 1.85106452 0.88348965 -2.09853161
H -1.85106452 0.88348965 -2.09853161
H -1.85106452 -0.88348965 -2.09853161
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS7', 'OSS2', 'OSS18', 'OSS6', 'OSS3'], [], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125, 0.125],
 'sa_reks_2spin': [0, 2, 4, 6],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6],
 'si_reks_store_states': [20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="dimethylaniline_reks66.wfn.npy", return_wfn=True)
wfn.to_file("dimethylaniline_reks66.wfn")
