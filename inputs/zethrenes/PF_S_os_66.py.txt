import os

import psi4

psi4.set_num_threads(int(os.environ.get("OMP_NUM_THREADS", "8")))
psi4.set_memory(os.environ.get("PSI4_MEMORY", "10 GB"))
psi4.core.set_output_file("PF_S_os_ref_reks66.out", False)
psi4.geometry("""
0 1
C      0.76266500    -0.45190000     0.00000000
C      0.00000000     0.78503600     0.00000000
C     -1.37762600     0.71702600     0.00000000
C     -2.04812900    -0.52800300     0.00000000
C     -1.27635200    -1.76072300     0.00000000
C      0.07373400    -1.71797600     0.00000000
H     -1.97726100     1.62044300     0.00000000
H      0.67362100    -2.62454600     0.00000000
C     -3.39512000    -0.84622900     0.00000000
C     -3.53383300    -2.28908200     0.00000000
C     -4.66121300    -3.10554900     0.00000000
C     -4.48991100    -4.48736300     0.00000000
C     -3.21471200    -5.05136100     0.00000000
C     -2.07830400    -4.24089000     0.00000000
C     -2.23936300    -2.86704400     0.00000000
H     -5.65805200    -2.67440500     0.00000000
H     -5.36110900    -5.13533600     0.00000000
H     -3.10457600    -6.13121800     0.00000000
H     -1.08798300    -4.68760300     0.00000000
C      0.73869700     2.05448800     0.00000000
C      2.13766500    -0.41997200     0.00000000
C      2.16376400     2.03623600     0.00000000
C      2.87749700     0.79755100     0.00000000
C      0.10262500     3.29249200     0.00000000
C      2.89851000     3.25357700     0.00000000
C      4.27069300     0.80325300     0.00000000
H     -0.97940500     3.34785000     0.00000000
C      0.82531200     4.49056500     0.00000000
C      2.19994500     4.48009500     0.00000000
C      4.31683500     3.20803300     0.00000000
C      4.98562300     2.00656300     0.00000000
H      0.28777100     5.43368100     0.00000000
H      2.76278700     5.40884900     0.00000000
H      4.86664000     4.14464800     0.00000000
H      6.07085800     1.98704600     0.00000000
H      4.80175000    -0.14420800     0.00000000
H      2.68924800    -1.35662600     0.00000000
H     -4.21830900    -0.14151300     0.00000000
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
E, wfn = psi4.energy("bhhlyp", restart_file="PF_S_os_ref_reks66.npy", return_wfn=True)
wfn.to_file("PF_S_os_ref_reks66.wfn")
