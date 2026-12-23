import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("88_T24_88_reks88.out", False)
psi4.geometry("""
0 1
C 0.22047002 1.09013818 0.00000000
C -0.80762172 -0.85908302 0.00000000
C 0.55119348 -1.02135132 0.00000000
N -1.00726640 0.50226832 0.00000000
N 1.18649703 0.20152884 0.00000000
H 0.34661972 2.15771096 0.00000000
H -1.89181141 0.97423200 0.00000000
H -1.62120791 -1.55873998 0.00000000
H 1.10425494 -1.94208619 0.00000000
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
                     ['T_PPS24', 'T_PPS88'],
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
E, wfn = psi4.energy("bhhlyp", restart_file="imidazole_reks88.wfn.npy", return_wfn=True)
wfn.to_file("88_T24_88_reks88.wfn")
