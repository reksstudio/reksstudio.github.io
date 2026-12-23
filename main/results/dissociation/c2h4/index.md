# C₂H₄: SSR(4,4) dissociation — REKS Studio

HTML: <https://reksstudio.github.io/main/results/dissociation/c2h4/>

Psi4 builds of these outputs: d651cd634 (kk/reks.v42) H₂, H₄, H₆, H₈, C₂H₄, N₂, C₂H₂, C₂; 0f8741657 (kk/reks.v22) H₁₀. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# C<sub>2</sub>H<sub>4</sub>: SSR(4,4) dissociation

S0 runs smoothly from equilibrium to two <sup>3</sup>B<sub>1</sub> methylenes; S0 minus their energy at 5.00 Å: +4.3 mE<sub>h</sub>. KS DFT stays close to it near equilibrium (−11.7 mE<sub>h</sub> at 1.3 Å) and fails at long R, where it rises 5.9 eV above the limit (3.9 Å).

BH\&HLYP/aug-cc-pVTZ · 18SI-4SA-REKS(4,4) · R 0.80–5.00 Å · 43 points

[Curves](#curves) · [Numbers](#numbers) · [Active orbitals](#orbitals) · [Twist](#twist) · [Calculations](#calculations)

![C₂H₄: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/c2h4.svg)

Geometry at R<sub>e</sub> of S0.

* C
* H

## Curves

C₂H₄ SSR(4,4): S0 energy along R(C–C) from 0.8 to 5 Å, states A¹B2g, B¹B1u, C¹Ag, D¹Ag; natural occupations below

C₂H₄ SSR(4,4): S0 energy along R(C–C) from 0.8 to 5 Å, states A¹B2g, B¹B1u, C¹Ag, D¹Ag; natural occupations below

CH<sub>2</sub> limits: <sup>3</sup>B<sub>1</sub> ROKS −78.278 · <sup>1</sup>A<sub>1</sub> SSR(2,2) −78.236 · <sup>1</sup>B<sub>1</sub> SSR(2,2) −78.189 E<sub>h</sub>

SSR(4,4) singlet states of C<sub>2</sub>H<sub>4</sub> along the C=C stretch, CH<sub>2</sub> groups fixed at the experimental geometry \[[Craig et al. 2006](https://reksstudio.github.io/manual/reference/index.md#craig2006-ethylene)]. Named states: <sup>1</sup>A<sub>g</sub> (blue), <sup>1</sup>B<sub>1u</sub> (red), <sup>1</sup>B<sub>2g</sub> (green); KS DFT (dashed grey). Short dashed segments: energies of two CH<sub>2</sub> fragments (<sup>3</sup>B<sub>1</sub>, <sup>1</sup>A<sub>1</sub>, <sup>1</sup>B<sub>1</sub>). Grey arrow: vertical B<sup>1</sup>B<sub>1u</sub> ← X<sup>1</sup>A<sub>g</sub> excitation at R<sub>e</sub>, with the theoretical best estimate (TBE) \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)].

The vertical excitation to B<sup>1</sup>B<sub>1u</sub> is 7.87 eV, the TBE 7.93 eV \[[Véril et al. 2021](https://reksstudio.github.io/manual/reference/index.md#veril2021-questdb)]. Near equilibrium A<sup>1</sup>B<sub>2g</sub> has Rydberg character; at 1.80 Å it passes an avoided crossing with a valence state of the same symmetry, 8.7 mE<sub>h</sub> apart. C<sup>1</sup>A<sub>g</sub> goes to two <sup>1</sup>A<sub>1</sub> methylenes and D<sup>1</sup>A<sub>g</sub> to two <sup>1</sup>B<sub>1</sub> methylenes, −5.6 mE<sub>h</sub> and +2.2 mE<sub>h</sub> from these limits at 5.00 Å. By symmetry A<sup>1</sup>B<sub>2g</sub> correlates with <sup>1</sup>A<sub>1</sub> + <sup>1</sup>B<sub>1</sub> and B<sup>1</sup>B<sub>1u</sub> with two different <sup>1</sup>A<sub>1</sub> states; A<sup>1</sup>B<sub>2g</sub> is −18.1 mE<sub>h</sub> from its limit. The fragments were computed with other state averages.

## Numbers

R<sub>e</sub> 1.333 Å (rigid R<sub>CC</sub> scan) · exp. 1.3305 Å (r<sub>e</sub>)

Table: S0, named states and n<sub>i</sub> of S0 at every R

| R / Å | E(S0) / E<sub>h</sub> | E(A<sup>1</sup>B<sub>2g</sub>) / E<sub>h</sub> | E(B<sup>1</sup>B<sub>1u</sub>) / E<sub>h</sub> | E(C<sup>1</sup>A<sub>g</sub>) / E<sub>h</sub> | E(D<sup>1</sup>A<sub>g</sub>) / E<sub>h</sub> | n<sub>1</sub> | n<sub>2</sub> | n<sub>3</sub> | n<sub>4</sub> |
| - | - | - | - | - | - | - | - | - | - |
| 0.800 | -77.54459897 | -77.12147632 | -77.11508862 | -76.51696889 | -76.50563511 | 1.99996 | 1.99958 | 0.00045 | 0.00001 |
| 0.900 | -78.03698091 | -77.65226471 | -77.60288183 | -77.12483577 | -77.09138698 | 1.99995 | 1.99898 | 0.00106 | 0.00000 |
| 1.000 | -78.31338726 | -77.96034216 | -77.91503153 | -77.53472650 | -77.44898347 | 1.99995 | 1.99786 | 0.00218 | 0.00001 |
| 1.100 | -78.46016131 | -78.13384418 | -78.09842337 | -77.79456342 | -77.67025670 | 1.99994 | 1.99587 | 0.00419 | 0.00001 |
| 1.200 | -78.52931721 | -78.22565744 | -78.20145826 | -77.95917662 | -77.80638694 | 1.99995 | 1.99220 | 0.00784 | 0.00001 |
| 1.300 | -78.55248471 | -78.26768599 | -78.25460874 | -78.06248013 | -77.88933082 | 1.99995 | 1.98482 | 0.01521 | 0.00001 |
| 1.400 | -78.54976514 | -78.27943880 | -78.27662930 | -78.12616252 | -77.93948335 | 1.99997 | 1.96606 | 0.03396 | 0.00001 |
| 1.500 | -78.53466695 | -78.27303303 | -78.27884056 | -78.16612994 | -77.97084535 | 1.99993 | 1.91612 | 0.08388 | 0.00007 |
| 1.600 | -78.51219431 | -78.25674540 | -78.27235686 | -78.18942862 | -77.99150356 | 1.99966 | 1.85846 | 0.14153 | 0.00035 |
| 1.700 | -78.48649241 | -78.23862354 | -78.26693714 | -78.20524709 | -78.00997854 | 1.99870 | 1.80707 | 0.19292 | 0.00132 |
| 1.800 | -78.45980411 | -78.22710658 | -78.26394968 | -78.21798270 | -78.03465119 | 1.99637 | 1.76169 | 0.23827 | 0.00367 |
| 1.900 | -78.43297127 | -78.22443066 | -78.26003498 | -78.22595202 | -78.06417254 | 1.99203 | 1.72033 | 0.27961 | 0.00803 |
| 2.000 | -78.40710796 | -78.22592920 | -78.25343732 | -78.22850669 | -78.09226198 | 1.98515 | 1.68135 | 0.31855 | 0.01494 |
| 2.100 | -78.38314909 | -78.22809861 | -78.24435768 | -78.22708638 | -78.11603567 | 1.97460 | 1.64415 | 0.35570 | 0.02555 |
| 2.200 | -78.36190114 | -78.22963469 | -78.23345755 | -78.22365461 | -78.13533299 | 1.95584 | 1.60813 | 0.39165 | 0.04438 |
| 2.300 | -78.34479650 | -78.23059273 | -78.22378455 | -78.22214953 | -78.15084424 | 1.90970 | 1.56786 | 0.43185 | 0.09059 |
| 2.400 | -78.33048231 | -78.23072503 | -78.21903795 | -78.22395486 | -78.16250808 | 1.84542 | 1.51491 | 0.48449 | 0.15519 |
| 2.500 | -78.31781225 | -78.23023958 | -78.21456086 | -78.22634424 | -78.17095788 | 1.78255 | 1.45701 | 0.53923 | 0.22121 |
| 2.600 | -78.30759227 | -78.22954546 | -78.21005663 | -78.22684059 | -78.17704976 | 1.71836 | 1.39515 | 0.60135 | 0.28514 |
| 2.700 | -78.29963095 | -78.22866704 | -78.20585065 | -78.22641398 | -78.18093233 | 1.65339 | 1.33604 | 0.66192 | 0.34863 |
| 2.800 | -78.29345784 | -78.22789986 | -78.20207522 | -78.22654236 | -78.18326507 | 1.58900 | 1.28257 | 0.71589 | 0.41253 |
| 2.900 | -78.28862626 | -78.22733449 | -78.19882680 | -78.22705034 | -78.18465274 | 1.52675 | 1.23467 | 0.76407 | 0.47451 |
| 3.000 | -78.28461387 | -78.22693983 | -78.19618162 | -78.22827205 | -78.18605491 | 1.46515 | 1.18636 | 0.81362 | 0.53487 |
| 3.100 | -78.28168743 | -78.22662615 | -78.19408820 | -78.22918986 | -78.18715283 | 1.40910 | 1.14144 | 0.85662 | 0.59284 |
| 3.200 | -78.27954812 | -78.22637632 | -78.19254996 | -78.23021507 | -78.18727670 | 1.36127 | 1.10920 | 0.88580 | 0.64373 |
| 3.300 | -78.27793504 | -78.22619191 | -78.19144210 | -78.23132306 | -78.18707579 | 1.31933 | 1.08452 | 0.90765 | 0.68849 |
| 3.400 | -78.27672606 | -78.22609627 | -78.19070998 | -78.23239669 | -78.18678037 | 1.28246 | 1.06517 | 0.92435 | 0.72802 |
| 3.500 | -78.27581960 | -78.22615458 | -78.19030957 | -78.23340156 | -78.18648600 | 1.25000 | 1.04986 | 0.93716 | 0.76298 |
| 3.600 | -78.27514130 | -78.22642517 | -78.19015992 | -78.23432565 | -78.18622536 | 1.22146 | 1.03769 | 0.94700 | 0.79384 |
| 3.700 | -78.27463617 | -78.22679559 | -78.19021898 | -78.23517911 | -78.18601948 | 1.19633 | 1.02793 | 0.95460 | 0.82114 |
| 3.800 | -78.27426671 | -78.22715618 | -78.19043947 | -78.23596119 | -78.18586755 | 1.17416 | 1.02005 | 0.96047 | 0.84532 |
| 3.900 | -78.27399845 | -78.22748750 | -78.19076209 | -78.23666376 | -78.18575705 | 1.15464 | 1.01368 | 0.96501 | 0.86667 |
| 4.000 | -78.27380384 | -78.22779448 | -78.19115903 | -78.23729299 | -78.18568134 | 1.13745 | 1.00850 | 0.96853 | 0.88551 |
| 4.100 | -78.27366403 | -78.22808616 | -78.19161557 | -78.23786229 | -78.18563956 | 1.12233 | 1.00426 | 0.97127 | 0.90214 |
| 4.200 | -78.27356506 | -78.22836689 | -78.19211552 | -78.23838307 | -78.18562809 | 1.10904 | 1.00076 | 0.97340 | 0.91680 |
| 4.300 | -78.27349700 | -78.22863514 | -78.19262793 | -78.23886001 | -78.18564078 | 1.09744 | 0.99785 | 0.97506 | 0.92966 |
| 4.400 | -78.27345290 | -78.22889665 | -78.19315770 | -78.23930150 | -78.18568150 | 1.08728 | 0.99540 | 0.97635 | 0.94098 |
| 4.500 | -78.27342540 | -78.22914753 | -78.19369157 | -78.23970750 | -78.18574470 | 1.07841 | 0.99332 | 0.97735 | 0.95092 |
| 4.600 | -78.27340709 | -78.22938512 | -78.19422326 | -78.24007892 | -78.18582752 | 1.07070 | 0.99155 | 0.97813 | 0.95962 |
| 4.700 | -78.27339489 | -78.22960880 | -78.19474637 | -78.24041870 | -78.18592914 | 1.06401 | 0.99003 | 0.97873 | 0.96723 |
| 4.800 | -78.27338860 | -78.22982096 | -78.19525844 | -78.24073214 | -78.18605159 | 1.05820 | 0.98873 | 0.97918 | 0.97389 |
| 4.900 | -78.27338796 | -78.23002676 | -78.19576935 | -78.24102651 | -78.18620016 | 1.05314 | 0.98760 | 0.97952 | 0.97974 |
| 5.000 | -78.27339086 | -78.23022458 | -78.19626976 | -78.24130202 | -78.18637226 | 1.04874 | 0.98661 | 0.97977 | 0.98488 |

## Active orbitals

Active orbitals and fractional occupations of C<sub>2</sub>H<sub>4</sub> at 4.000 Å.

One column per GVB pair, weakly occupied above strongly occupied; under each orbital its SA-REKS FON and orbital energy / E<sub>h</sub>. Contours ±0.03, ±0.06, ±0.12 a.u. in a plane 0.6 Å above the molecular plane; blue +, copper −.

R = 4.000 Å

(a, d)

![C₂H₄ R 4.000 Å, orbital d](https://reksstudio.github.io/figures/dissociation/orb/c2h4/R4.000_8A.svg)**d** · 0.8189\
−0.307121

![C₂H₄ R 4.000 Å, orbital a](https://reksstudio.github.io/figures/dissociation/orb/c2h4/R4.000_7A.svg)**a** · 1.1811\
−0.320778

(b, c)

![C₂H₄ R 4.000 Å, orbital c](https://reksstudio.github.io/figures/dissociation/orb/c2h4/R4.000_10A.svg)**c** · 0.9592\
−0.247036

![C₂H₄ R 4.000 Å, orbital b](https://reksstudio.github.io/figures/dissociation/orb/c2h4/R4.000_9A.svg)**b** · 1.0408\
−0.250236

## Twist

One CH<sub>2</sub> turns rigidly about the C–C axis. States: N π<sup>2</sup> (S0 above), T <sup>3</sup>ππ\*, V <sup>1</sup>ππ\* (B<sup>1</sup>B<sub>1u</sub> above), Z π\*<sup>2</sup>. At 90° π and π\* become degenerate, and N and Z reach one electron in each, the occupation T and V keep at every angle.

BH\&HLYP/def2-TZVP · 18SI/11SI-4SA-REKS(4,4) · θ 0–90° · 30 points

C₂H₄ rigid twist, θ 0–90°: SSR(4,4) energies of N, T, V, Z from N at 0° with MRCI+Q points and the KS DFT ground state; orbital energies of b (π) and c (π\*); occupations of b and c in N with MRCI natural occupations. Values in the table below.

Twist angle

\[x] 0° \[ ] \[ ] \[ ] 15° \[ ] \[ ] \[ ] 30° \[ ] \[ ] \[ ] 45° \[ ] \[ ] \[ ] 60° \[ ] \[ ] \[ ] 75° \[ ] \[ ] \[ ] 90°

Lines SSR(4,4); circles MRCI+Q, squares EOM-SF-CCSD: energies and natural occupations of N; energies from each method's N at 0°. Up to 45° the SSR occupations of N stay nearer 2 and 0 than MRCI (0°: 1.98/0.02 against 1.91/0.07): dynamic correlation enters SSR through the functional, not the occupations.

orbitals: φ 0

Isosurface ±0.05 a.u., blue +, copper −; grey H: the CH<sub>2</sub> that turns. The φ slider turns only the pictures. Bars: b from below, c from above, as SA-REKS FON and in N, T, V, Z; dashed: one electron in each. σ and σ\* stay within 0.01 of 2 and 0. [ε](https://reksstudio.github.io/manual/concepts/index.md#orbitals-scf): SA-REKS orbital energy.

Barrier E<sub>N</sub>(90°) − E<sub>N</sub>(0°): SSR(4,4) 71.3 · MRCI+Q 74.7 · EOM-SF-CCSD 74.8 · KS DFT 102.0 kcal/mol

SSR(4,4) − MRCI+Q at the MRCI+Q angles (circles), mean/max |Δ|: N 0.08/0.17 · T 0.22/0.31 · V 0.24/0.52 · Z 0.13/0.23 eV

E<sub>T</sub> − E<sub>N</sub> at 90°: SSR(4,4) −0.116 · MRCI+Q +0.016 · EOM-SF-CCSD +0.072 eV

V and Z at 90°: SSR(4,4) V 5.770 \< Z 5.876 · MRCI+Q Z 5.708 \< V 5.766 · EOM-SF-CCSD Z 5.814 \< V 5.900 eV

| Method | Program | Time / s | Time / RKS |
| - | - | - | - |
| KS DFT (RKS) | Psi4 | 3.4 | 1.00 |
| SSR(4,4), energies | Psi4 | 4.1 | 1.19 |
| MRCI+Q, CAS(2,2) reference | ORCA 6.0.0 | 24.3 | 7.06 |
| EOM-SF-CCSD, 10 roots | Q-Chem 6.4 | 188.2 | 54.68 |

Wall time per geometry, def2-TZVP, median at θ = 60° and 85°; one machine, the same number of cores. Mean over the full turn, 149 angles: SSR(4,4) 5.0 s, KS DFT 3.5 s, ratio 1.45. One small molecule: the ratios do not carry over to larger systems.

Table: energies, FON, orbital energies and occupations at every angle

| θ / ° | SSR N / eV | SSR T / eV | SSR V / eV | SSR Z / eV | MRCI+Q N / eV | MRCI+Q T / eV | MRCI+Q V / eV | MRCI+Q Z / eV | EOM-SF-CCSD N / eV | EOM-SF-CCSD T / eV | EOM-SF-CCSD V / eV | EOM-SF-CCSD Z / eV | KS DFT / eV | FON b | ε<sub>b</sub> / eV | ε<sub>c</sub> / eV | n<sub>b</sub> (N) | n<sub>c</sub> (N) | MRCI HONO (N) | MRCI LUNO (N) | EOM-SF HONO (N) | EOM-SF LUNO (N) |
| - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - | - |
| 0 | 0.000 | 4.235 | 7.866 | 12.788 | 0.000 | 4.549 | 8.384 | | 0.000 | 4.596 | 8.398 | | 0.000 | 1.995 | −10.271 | −3.999 | 1.982 | 0.018 | 1.908 | 0.075 | 1.910 | 0.075 |
| 5 | 0.014 | 4.250 | 7.814 | 12.712 | | | | | | | | | 0.014 | 1.996 | −10.250 | −4.020 | 1.982 | 0.018 | | | | |
| 10 | 0.056 | 4.272 | 7.677 | 12.501 | | | | | | | | | 0.056 | 1.997 | −10.187 | −4.078 | 1.984 | 0.016 | | | | |
| 15 | 0.123 | 4.265 | 7.494 | 12.189 | 0.121 | 4.444 | 7.958 | 12.365 | 0.123 | 4.489 | 7.927 | | 0.127 | 1.997 | −10.084 | −4.166 | 1.985 | 0.015 | 1.906 | 0.076 | 1.908 | 0.078 |
| 20 | 0.216 | 4.222 | 7.290 | 11.799 | | | | | | | | | 0.226 | 1.997 | −9.950 | −4.278 | 1.986 | 0.014 | | | | |
| 25 | 0.336 | 4.146 | 7.079 | 11.352 | | | | | | | | | 0.352 | 1.997 | −9.790 | −4.410 | 1.986 | 0.015 | | | | |
| 30 | 0.482 | 4.048 | 6.869 | 10.863 | 0.481 | 4.172 | 7.241 | 10.904 | 0.485 | 4.218 | 7.321 | | 0.507 | 1.997 | −9.612 | −4.560 | 1.985 | 0.015 | 1.900 | 0.083 | 1.900 | 0.086 |
| 35 | 0.654 | 3.937 | 6.666 | 10.344 | | | | | | | | | 0.690 | 1.996 | −9.421 | −4.728 | 1.983 | 0.017 | | | | |
| 36 | 0.691 | 3.913 | 6.626 | 10.238 | | | | | | | | | 0.730 | 1.996 | −9.382 | −4.763 | 1.982 | 0.018 | | | | |
| 37 | 0.729 | 3.890 | 6.587 | 10.131 | | | | | | | | | 0.771 | 1.995 | −9.342 | −4.799 | 1.981 | 0.019 | | | | |
| 38 | 0.769 | 3.866 | 6.549 | 10.023 | | | | | | | | | 0.813 | 1.995 | −9.302 | −4.836 | 1.981 | 0.019 | | | | |
| 39 | 0.809 | 3.842 | 6.511 | 9.915 | | | | | | | | | 0.856 | 1.994 | −9.262 | −4.873 | 1.980 | 0.020 | | | | |
| 40 | 0.850 | 3.818 | 6.474 | 9.806 | | | | | | | | | 0.900 | 1.994 | −9.221 | −4.911 | 1.979 | 0.021 | | | | |
| 41 | 0.891 | 3.793 | 6.437 | 9.697 | | | | | | | | | 0.945 | 1.993 | −9.180 | −4.950 | 1.978 | 0.022 | | | | |
| 42 | 0.934 | 3.769 | 6.401 | 9.587 | | | | | | | | | 0.992 | 1.992 | −9.139 | −4.990 | 1.977 | 0.023 | | | | |
| 43 | 0.977 | 3.745 | 6.365 | 9.477 | | | | | | | | | 1.039 | 1.991 | −9.098 | −5.030 | 1.976 | 0.024 | | | | |
| 44 | 1.021 | 3.720 | 6.331 | 9.366 | | | | | | | | | 1.088 | 1.990 | −9.057 | −5.071 | 1.974 | 0.026 | | | | |
| 45 | 1.066 | 3.696 | 6.297 | 9.256 | 1.066 | 3.834 | 6.621 | 9.351 | 1.073 | 3.886 | 6.741 | 9.373 | 1.138 | 1.988 | −9.016 | −5.114 | 1.973 | 0.028 | 1.882 | 0.102 | 1.882 | 0.105 |
| 50 | 1.294 | 3.572 | 6.143 | 8.693 | | | | | | | | | 1.402 | 1.973 | −8.814 | −5.346 | 1.958 | 0.042 | | | | |
| 55 | 1.520 | 3.440 | 6.032 | 8.112 | | | | | | | | | 1.693 | 1.927 | −8.634 | −5.650 | 1.925 | 0.075 | | | | |
| 60 | 1.755 | 3.313 | 5.963 | 7.564 | 1.847 | 3.531 | 6.157 | 7.796 | 1.854 | 3.587 | 6.284 | 7.867 | 2.010 | 1.855 | −8.477 | −6.024 | 1.877 | 0.123 | 1.832 | 0.152 | 1.835 | 0.153 |
| 65 | 2.012 | 3.210 | 5.902 | 7.087 | | | | | | | | | 2.352 | 1.779 | −8.321 | −6.373 | 1.820 | 0.180 | | | | |
| 70 | 2.282 | 3.128 | 5.851 | 6.679 | | | | | | | | | 2.720 | 1.697 | −8.164 | −6.690 | 1.749 | 0.251 | | | | |
| 75 | 2.552 | 3.064 | 5.811 | 6.347 | 2.724 | 3.327 | 5.871 | 6.419 | 2.728 | 3.385 | 5.997 | 6.501 | 3.111 | 1.600 | −8.006 | −6.979 | 1.653 | 0.347 | 1.656 | 0.327 | 1.672 | 0.317 |
| 80 | 2.806 | 3.018 | 5.785 | 6.097 | | | | | | | | | 3.526 | 1.477 | −7.854 | −7.238 | 1.515 | 0.485 | | | | |
| 85 | 3.010 | 2.988 | 5.772 | 5.938 | 3.172 | 3.263 | 5.785 | 5.815 | 3.172 | 3.322 | 5.911 | 5.905 | 3.964 | 1.298 | −7.714 | −7.455 | 1.309 | 0.691 | 1.287 | 0.697 | 1.307 | 0.682 |
| 87 | 3.064 | 2.981 | 5.771 | 5.901 | | | | | | | | | 4.145 | 1.196 | −7.666 | −7.524 | 1.198 | 0.802 | | | | |
| 88 | 3.081 | 2.979 | 5.770 | 5.887 | | | | | | | | | 4.237 | 1.136 | −7.644 | −7.553 | 1.135 | 0.865 | | | | |
| 89 | 3.091 | 2.978 | 5.770 | 5.879 | | | | | | | | | 4.330 | 1.070 | −7.622 | −7.579 | 1.068 | 0.932 | | | | |
| 90 | 3.094 | 2.978 | 5.770 | 5.876 | 3.239 | 3.255 | 5.766 | 5.708 | 3.243 | 3.314 | 5.900 | 5.814 | 4.424 | 1.000 | −7.601 | −7.601 | 0.998 | 1.003 | 0.992 | 0.992 | 0.995 | 0.995 |

## Calculations

### Stretch

SA ensemble of four: PPS1, OSS1, OSS2 and the high-spin quintet determinant, which keeps the SCF stable. The SI holds the 18 configurations of the two pairing schemes of the (4,4) space. CH<sub>2</sub> fragments: singlets with SSR(2,2) over PPS1 and OSS1, the triplet with ROKS. BH\&HLYP/aug-cc-pVTZ throughout. Starting orbitals: KS DFT with the same functional and basis set. Scan at an increment of 0.1 Å.

Method: SI-SA-REKS(4,4) = SSR(4,4); 18SI-4SA-REKS(4,4)

SA pool: PPS1 0.250000, OSS1 0.250000, OSS2 0.250000, all-α determinant 0.250000

SI: catalog configuration set full; 2S = 0: 18 configurations. Configurations of different pairing schemes overlap; the SI has one state per linearly independent configuration: 18 configurations, 16 states

Functional, basis: BH\&HLYP/aug-cc-pVTZ

SCF: DF, energy/density thresholds 1.00e-07/1.00e-05, grid SG1

Orbital solver: GVB-DIIS

Coordinate: R(C–C); planar D<sub>2h</sub>, CH<sub>2</sub> fixed at r(C–H) 1.0805 Å, ∠HCH 117.1° \[[Craig et al. 2006](https://reksstudio.github.io/manual/reference/index.md#craig2006-ethylene)]

R window: R 0.800–5.000 Å, 43 points

Psi4: d651cd634 (kk/reks.v42)

### Twist

Method: SI-SA-REKS(4,4) = SSR(4,4); 18SI-4SA-REKS(4,4) (N, V, Z); 11SI-4SA-REKS(4,4) (T)

SA pool: PPS1 0.250000, OSS1 0.250000, OSS2 0.250000, all-α determinant 0.250000

SI: catalog configuration set full; 2S = 0: 18 configurations; 2S = 2: 11 configurations; 2S = 4: 1 configuration

Functional, basis: BH\&HLYP/def2-TZVP

SCF: DF, energy/density thresholds 1.00e-10/1.00e-08, grid SG1

Orbital solver: GVB-DIIS

Coordinate: θ, rigid twist of one CH<sub>2</sub> about C–C; r(C–C) 1.3305 Å, r(C–H) 1.0805 Å, ∠HCH 117.1° \[[Craig et al. 2006](https://reksstudio.github.io/manual/reference/index.md#craig2006-ethylene)]

Angles: θ 0–90°, 30 points

Reference: MRCI+Q/def2-TZVP, ORCA 6.0.0; SA-CASSCF(2,2) reference, Davidson correction · EOM-SF-CCSD/def2-TZVP, Q-Chem 6.4; ROHF triplet reference · C 1s frozen in both · def2-TZVP has no diffuse functions: V at 0° 8.38 eV in MRCI+Q, TBE 7.93 eV

Psi4: d651cd634 (kk/reks.v42)

[← H<sub>10</sub>](https://reksstudio.github.io/main/results/dissociation/h10/index.md) · [Back to the curves](https://reksstudio.github.io/main/results/dissociation/index.md#c2h4) · [N<sub>2</sub> →](https://reksstudio.github.io/main/results/dissociation/n2/index.md)

[Install](https://reksstudio.github.io/docs/index.md#install) · [Manual: first calculation](https://reksstudio.github.io/manual/first-calculation/index.md#first-calculation) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
