import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("PF_T_ref_reks66.out", False)
psi4.geometry("""
0 1
C      0.78329700    -0.42434900     0.00000000
C      0.00000000     0.76109100     0.00000000
C     -1.41419000     0.64213200     0.00000000
C     -2.00644400    -0.59697900     0.00000000
C     -1.21055300    -1.78779600     0.00000000
C      0.15251800    -1.69772000     0.00000000
H     -2.03893900     1.52737900     0.00000000
H      0.77807300    -2.58654900     0.00000000
C     -3.40091500    -0.98701000     0.00000000
C     -3.46290800    -2.40100400     0.00000000
C     -4.55912600    -3.28037300     0.00000000
C     -4.32447500    -4.64496000     0.00000000
C     -3.01657700    -5.14917600     0.00000000
C     -1.91628500    -4.29150700     0.00000000
C     -2.13209900    -2.92418400     0.00000000
H     -5.57358500    -2.89291000     0.00000000
H     -5.16176500    -5.33580900     0.00000000
H     -2.85856400    -6.22309000     0.00000000
H     -0.90851100    -4.69663400     0.00000000
C      0.66924100     2.05145000     0.00000000
C      2.19932200    -0.33201100     0.00000000
C      2.08704400     2.10185000     0.00000000
C      2.85937800     0.89113500     0.00000000
C     -0.03759200     3.26755400     0.00000000
C      2.76346100     3.35674000     0.00000000
C      4.27781600     0.97844900     0.00000000
H     -1.12028600     3.26793100     0.00000000
C      0.62384300     4.48939700     0.00000000
C      2.00581200     4.54289300     0.00000000
C      4.18231900     3.38378400     0.00000000
C      4.91714700     2.20696800     0.00000000
H      0.04608500     5.40849500     0.00000000
H      2.52118600     5.49884000     0.00000000
H      4.68514700     4.34605600     0.00000000
H      6.00201400     2.24937000     0.00000000
H      4.85428300     0.05828500     0.00000000
H      2.78062500    -1.24999700     0.00000000
H     -4.24595800    -0.30961200     0.00000000
units angstrom
symmetry c1
no_reorient
no_com
""")
psi4.set_options({'basis': 'cc-pvtz',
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
 'reference': 'reks',
 'reks_report_level': 3,
 'reks': [6, 6],
 'sa_reks_configs': [['PPS1', 'OSS1', 'OSS2', 'OSS3'], [], [], []],
 'sa_reks_extra': [[1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0]],
 'sa_reks_weights': [0.2, 0.2, 0.2, 0.2, 0.2],
 'sa_reks_2spin': [0, 2, 4, 6],
 'si_reks_configs': [[['full']], [['full']], [['full']], [['full']]],
 'si_reks_2spin': [0, 2, 4, 6],
 'si_reks_store_states': [20, 20, 20, 1],
 'si_reks_report_states': 20})
E, wfn = psi4.energy("bhhlyp", restart_file="PF_T_ref_reks66.npy", return_wfn=True)
wfn.to_file("PF_T_ref_reks66.wfn")
