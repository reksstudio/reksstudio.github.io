import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("tdmabn_reks88.out", False)
psi4.geometry("""
0 1
C 0.00000000 0.00000000 -1.01934887
C 1.20242386 0.00000000 -0.30860536
C -1.20242386 0.00000000 -0.30860536
C 0.00000000 0.00000000 1.77571050
C 1.20827167 0.00000000 1.07821424
C -1.20827167 0.00000000 1.07821424
C 0.00000000 0.00000000 3.20575088
C 0.00000000 1.26574810 -3.11297688
C 0.00000000 -1.26574810 -3.11297688
N 0.00000000 0.00000000 -2.42593161
N 0.00000000 0.00000000 4.36683775
H 2.13140864 0.00000000 -0.85554472
H -2.13140864 0.00000000 -0.85554472
H 2.13684006 0.00000000 1.62436878
H -2.13684006 0.00000000 1.62436878
H 0.00000000 1.08617907 -4.18527979
H 0.00000000 -1.08617907 -4.18527979
H 0.88297409 1.86756840 -2.87668759
H -0.88297409 1.86756840 -2.87668759
H -0.88297409 -1.86756840 -2.87668759
H 0.88297409 -1.86756840 -2.87668759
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
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS57', 'OSS2', 'OSS10', 'OSS3', 'OSS88', 'OSS24', 'OSS8', 'OSS4'],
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
E, wfn = psi4.energy("bhhlyp", restart_file="tdmabn_reks88.wfn.npy", return_wfn=True)
wfn.to_file("tdmabn_reks88.wfn")
