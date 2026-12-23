import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("octatetraene_reks66.out", False)
psi4.geometry("""
0 1
C 0.63315647 0.34288002 0.00000000
C -0.63315647 -0.34288002 0.00000000
C 1.82960447 -0.28027717 0.00000000
C -1.82960447 0.28027717 0.00000000
C 3.09941759 0.41077696 0.00000000
C -3.09941759 -0.41077696 0.00000000
C 4.28911826 -0.21008686 0.00000000
C -4.28911826 0.21008686 0.00000000
H 0.60756424 1.42510016 0.00000000
H -0.60756424 -1.42510016 0.00000000
H 1.85721281 -1.36229600 0.00000000
H -1.85721281 1.36229600 0.00000000
H 3.06377334 1.49139201 0.00000000
H -3.06377334 -1.49139201 0.00000000
H 4.35256837 -1.28854704 0.00000000
H -4.35256837 1.28854704 0.00000000
H 5.21370282 0.34408654 0.00000000
H -5.21370282 -0.34408654 0.00000000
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
E, wfn = psi4.energy("m08-so", restart_file="octatetraene_reks66.wfn.npy", return_wfn=True)
wfn.to_file("octatetraene_reks66.wfn")
