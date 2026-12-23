import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("nitrodimethylaniline_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 -1.43350797
C 1.20804219 0.00000000 -0.70539471
C -1.20804219 0.00000000 -0.70539471
C 0.00000000 0.00000000 1.36107752
C 1.20557908 0.00000000 0.67628100
C -1.20557908 0.00000000 0.67628100
C 1.25152635 0.00000000 -3.51873760
C -1.25152635 0.00000000 -3.51873760
N 0.00000000 0.00000000 -2.79572246
N 0.00000000 0.00000000 2.81443952
O 1.08458905 0.00000000 3.38335219
O -1.08458905 0.00000000 3.38335219
H 2.15207548 0.00000000 -1.21907713
H -2.15207548 0.00000000 -1.21907713
H 2.12679902 0.00000000 1.23060782
H -2.12679902 0.00000000 1.23060782
H 1.04101752 0.00000000 -4.58274442
H -1.04101752 0.00000000 -4.58274442
H 1.84946540 -0.88435072 -3.29010255
H 1.84946540 0.88435072 -3.29010255
H -1.84946540 0.88435072 -3.29010255
H -1.84946540 -0.88435072 -3.29010255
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS26', 'OSS2', 'OSS59', 'OSS3', 'OSS88', 'OSS24', 'OSS8', 'OSS4'],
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
E, wfn = psi4.energy("bhhlyp", restart_file="nitrodimethylaniline_reks88.wfn.npy", return_wfn=True)
wfn.to_file("nitrodimethylaniline_reks88.wfn")
