import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("bn_t88_xt_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 -1.97392739
C 0.00000000 0.00000000 -0.54357340
C 1.21054801 0.00000000 0.15130424
C -1.21054801 0.00000000 0.15130424
C 0.00000000 0.00000000 2.23456149
C 1.20683919 0.00000000 1.53983404
C -1.20683919 0.00000000 1.53983404
N 0.00000000 0.00000000 -3.13611602
H 2.13750797 0.00000000 -0.39729878
H -2.13750797 0.00000000 -0.39729878
H 2.14082120 0.00000000 2.07676673
H -2.14082120 0.00000000 2.07676673
H 0.00000000 0.00000000 3.31208077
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
 'e_convergence': 9,
 'd_convergence': 7,
 'level_shift': 0.5,
 'level_shift_cutoff': 0.0,
 'level_shift_adapt': True,
 'dft_grid_name': 'SG1',
 'guess': 'read',
 'diis': False,
 'soscf': False,
 'reks_gvb_diis': False,
 'reks_diis_formulation': 'ORBITAL',
 'reks_use_trah': True,
 'fail_on_maxiter': False,
 'molden_write': True,
 'reks_molden_for': [],
 'reference': 'reks',
 'reks_report_level': 3,
 'reks': [8, 8],
 'sa_reks_configs': [['PPS1', 'OSS22'], [], [], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.3333333333333333, 0.3333333333333333, 0.3333333333333333],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="bn_t_reks88.wfn.npy", return_wfn=True)
wfn.to_file("bn_t88_xt_reks88.wfn")
