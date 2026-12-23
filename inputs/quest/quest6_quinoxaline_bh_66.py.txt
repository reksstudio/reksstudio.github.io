import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("quinoxaline_reks66.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.70821660 0.02446929
C 0.00000000 -0.70821660 0.02446929
C 0.00000000 1.40400848 -1.20521415
C 0.00000000 -1.40400848 -1.20521415
C 0.00000000 0.70760487 -2.38697805
C 0.00000000 -0.70760487 -2.38697805
C 0.00000000 0.70876240 2.29011437
C 0.00000000 -0.70876240 2.29011437
N 0.00000000 1.42036382 1.18651665
N 0.00000000 -1.42036382 1.18651665
H 0.00000000 2.48139632 -1.17651215
H 0.00000000 -2.48139632 -1.17651215
H 0.00000000 1.23813120 -3.32517722
H 0.00000000 -1.23813120 -3.32517722
H 0.00000000 1.24552354 3.22807736
H 0.00000000 -1.24552354 3.22807736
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
E, wfn = psi4.energy("bhhlyp", restart_file="quinoxaline_reks66.wfn.npy", return_wfn=True)
wfn.to_file("quinoxaline_reks66.wfn")
