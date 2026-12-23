import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("propynal_reks44.out", False)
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
 'reks': [4, 4],
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS3', 'OSS4', 'OSS2'], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 0, 0, 0, 0]],
 'sa_reks_weights': [0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666,
                     0.16666666666666666],
 'sa_reks_2spin': [0, 2, 4],
 'si_reks_configs': [[['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4],
 'si_reks_store_states': [18, 11, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("m08-so", restart_file="propynal_reks44.wfn.npy", return_wfn=True)
wfn.to_file("propynal_reks44.wfn")
