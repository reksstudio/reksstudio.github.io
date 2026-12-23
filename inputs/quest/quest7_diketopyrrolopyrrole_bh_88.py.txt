import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("diketopyrrolopyrrole_reks88.out", False)
psi4.geometry("""
0 1
C -0.41326468 0.58555878 0.00000000
C 0.41326468 -0.58555878 0.00000000
C 0.40096119 1.67337462 0.00000000
C -0.40096119 -1.67337462 0.00000000
C -1.81404613 0.17722278 0.00000000
C 1.81404613 -0.17722278 0.00000000
N -1.71112044 -1.24062683 0.00000000
N 1.71112044 1.24062683 0.00000000
O -2.86099431 0.78929239 0.00000000
O 2.86099431 -0.78929239 0.00000000
H -2.52190721 -1.83154603 0.00000000
H 2.52190721 1.83154603 0.00000000
H 0.16320208 2.72156486 0.00000000
H -0.16320208 -2.72156486 0.00000000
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS25', 'OSS2', 'OSS11', 'OSS3', 'OSS88', 'OSS24', 'OSS8', 'OSS4'],
                     [],
                     [],
                     [],
                     []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091,
                     0.09090909090909091],
 'sa_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6, 8],
 'si_reks_store_states': [20, 20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="diketopyrrolopyrrole_reks88.wfn.npy", return_wfn=True)
wfn.to_file("diketopyrrolopyrrole_reks88.wfn")
