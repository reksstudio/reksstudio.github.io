# C₂H₂: SSR(6,6) dissociation — REKS Studio

HTML: <https://reksstudio.github.io/main/results/dissociation/c2h2/>

Psi4 builds of these outputs: d651cd634 (kk/reks.v42) H₂, H₄, H₆, H₈, C₂H₄, N₂, C₂H₂, C₂; 0f8741657 (kk/reks.v22) H₁₀. Install: branch kk/reks.studio of <https://github.com/ConstLike/psi4>.

Site index: <https://reksstudio.github.io/llms.txt>. Every page: `https://reksstudio.github.io/<page>/index.md` (markdown). Option cards: `https://reksstudio.github.io/options/<NAME>.md`. Raw files: file URL + `.txt` (text/plain), e.g. `https://reksstudio.github.io/inputs/<file>.txt`.

# C<sub>2</sub>H<sub>2</sub>: SSR(6,6) dissociation

The pathway that keeps the triple C≡C character dissociates into two CH radicals in the <sup>4</sup>Σ<sup>−</sup> state \[[Siegbahn 1981](https://reksstudio.github.io/manual/reference/index.md#siegbahn1981-acetylene)], while the ground state of CH is <sup>2</sup>Π. The pathways to (<sup>4</sup>Σ<sup>−</sup>)CH + (<sup>4</sup>Σ<sup>−</sup>)CH and (<sup>2</sup>Π)CH + (<sup>2</sup>Π)CH therefore meet in an avoided crossing \[[Siegbahn 1981](https://reksstudio.github.io/manual/reference/index.md#siegbahn1981-acetylene)]: the two lowest <sup>1</sup>Σ<sub>g</sub><sup>+</sup> states come within 5.9 mE<sub>h</sub> at 2.50 Å. At 5.00 Å the lower one minus the <sup>2</sup>Π limit is +7.2 mE<sub>h</sub>, the upper one minus the <sup>4</sup>Σ<sup>−</sup> limit +9.2 mE<sub>h</sub>. S0 is <sup>1</sup>Σ<sub>g</sub><sup>+</sup> up to 2.50 Å; at longer R other singlet states of two <sup>2</sup>Π radicals lie lower: S0 minus the <sup>2</sup>Π limit is −5.4 mE<sub>h</sub> at 5.00 Å.

BH\&HLYP/aug-cc-pVTZ · 161SI-5SA-REKS(6,6) · R 0.80–5.00 Å · 85 points

[Curves](#curves) · [Numbers](#numbers) · [Active orbitals](#orbitals) · [Calculations](#calculations)

![C₂H₂: drawing at R_e of S0](https://reksstudio.github.io/figures/dissociation/c2h2.svg)

Geometry at R<sub>e</sub> of S0.

* C
* H

## Curves

C₂H₂ SSR(6,6): S0 energy along R(C–C) from 0.8 to 5 Å, states S1; natural occupations below

C₂H₂ SSR(6,6): S0 energy along R(C–C) from 0.8 to 5 Å, states S1; natural occupations below

SSR(6,6) singlet states of acetylene along the C≡C stretch, C–H bonds fixed at the experimental length \[[Kuchitsu 1998](https://reksstudio.github.io/manual/reference/index.md#kuchitsu1998-structures)]. Short dashed segments: energies of two CH fragments in the ground (<sup>2</sup>Π) and the lowest excited (<sup>4</sup>Σ<sup>−</sup>) state. Lower panel: natural occupations of S0 (solid) and S1 (dashed). Thin vertical lines: S0 changes state; dashed ticks: S1.

## Numbers

R<sub>e</sub> 1.205 Å (rigid R<sub>CC</sub> scan)

Table: S0, named states and n<sub>i</sub> of S0 at every R

| R / Å | E(S0) / E<sub>h</sub> | E(S1) / E<sub>h</sub> | n(σ<sub>g</sub>) | n(π<sub>u</sub>) | n(π<sub>u</sub>) | n(π<sub>g</sub>) | n(π<sub>g</sub>) | n(σ<sub>u</sub>) |
| - | - | - | - | - | - | - | - | - |
| 0.800 | -76.55685967 | -76.14948614 | 1.99961 | 1.99814 | 1.99814 | 0.00202 | 0.00202 | 0.00007 |
| 0.850 | -76.79860069 | -76.40816980 | 1.99958 | 1.99731 | 1.99731 | 0.00287 | 0.00287 | 0.00007 |
| 0.900 | -76.97590416 | -76.59985599 | 1.99956 | 1.99622 | 1.99622 | 0.00396 | 0.00396 | 0.00007 |
| 0.950 | -77.10329218 | -76.74916239 | 1.99955 | 1.99483 | 1.99483 | 0.00535 | 0.00535 | 0.00008 |
| 1.000 | -77.19215500 | -76.86199200 | 1.99955 | 1.99310 | 1.99310 | 0.00708 | 0.00708 | 0.00009 |
| 1.050 | -77.25139392 | -76.94382385 | 1.99955 | 1.99097 | 1.99097 | 0.00921 | 0.00921 | 0.00010 |
| 1.100 | -77.28795583 | -77.00168197 | 1.99956 | 1.98833 | 1.98833 | 0.01183 | 0.01183 | 0.00012 |
| 1.150 | -77.30730658 | -77.04175095 | 1.99957 | 1.98508 | 1.98508 | 0.01506 | 0.01506 | 0.00015 |
| 1.200 | -77.31364902 | -77.06836360 | 1.99958 | 1.98106 | 1.98106 | 0.01904 | 0.01904 | 0.00021 |
| 1.250 | -77.31032088 | -77.08387566 | 1.99958 | 1.97611 | 1.97611 | 0.02395 | 0.02395 | 0.00029 |
| 1.300 | -77.29995154 | -77.09079039 | 1.99957 | 1.96997 | 1.96997 | 0.03002 | 0.03002 | 0.00043 |
| 1.350 | -77.28462262 | -77.09105390 | 1.99954 | 1.96224 | 1.96224 | 0.03767 | 0.03767 | 0.00065 |
| 1.400 | -77.26610424 | -77.08620923 | 1.99946 | 1.95199 | 1.95199 | 0.04780 | 0.04780 | 0.00097 |
| 1.450 | -77.24559095 | -77.07751307 | 1.99929 | 1.93845 | 1.93845 | 0.06119 | 0.06120 | 0.00143 |
| 1.500 | -77.22323066 | -77.06602603 | 1.99898 | 1.92331 | 1.92331 | 0.07616 | 0.07617 | 0.00208 |
| 1.550 | -77.19952283 | -77.05257573 | 1.99843 | 1.90771 | 1.90772 | 0.09156 | 0.09157 | 0.00301 |
| 1.600 | -77.17524136 | -77.03777834 | 1.99754 | 1.89149 | 1.89150 | 0.10756 | 0.10756 | 0.00434 |
| 1.650 | -77.15100896 | -77.02212919 | 1.99620 | 1.87430 | 1.87431 | 0.12450 | 0.12451 | 0.00618 |
| 1.700 | -77.12728749 | -77.00602741 | 1.99426 | 1.85579 | 1.85580 | 0.14272 | 0.14272 | 0.00870 |
| 1.750 | -77.10440410 | -76.99000297 | 1.99158 | 1.83561 | 1.83562 | 0.16254 | 0.16255 | 0.01210 |
| 1.800 | -77.08257580 | -76.97542506 | 1.98797 | 1.81342 | 1.81342 | 0.18429 | 0.18429 | 0.01661 |
| 1.850 | -77.06193747 | -76.96098764 | 1.98324 | 1.78894 | 1.78894 | 0.20818 | 0.20818 | 0.02253 |
| 1.900 | -77.04256951 | -76.94675326 | 1.97714 | 1.76198 | 1.76198 | 0.23428 | 0.23428 | 0.03033 |
| 1.950 | -77.02452127 | -76.93268757 | 1.96939 | 1.73261 | 1.73262 | 0.26219 | 0.26220 | 0.04099 |
| 2.000 | -77.00778846 | -76.91899087 | 1.95966 | 1.70111 | 1.70112 | 0.29008 | 0.29009 | 0.05795 |
| 2.050 | -76.99223790 | -76.90633387 | 1.94740 | 1.66751 | 1.66751 | 0.31974 | 0.31974 | 0.07810 |
| 2.100 | -76.97805513 | -76.89685259 | 1.93192 | 1.63302 | 1.63302 | 0.35122 | 0.35122 | 0.09960 |
| 2.150 | -76.96534216 | -76.89048948 | 1.91162 | 1.59861 | 1.59861 | 0.38245 | 0.38245 | 0.12626 |
| 2.200 | -76.95420227 | -76.88868825 | 1.88422 | 1.56242 | 1.56242 | 0.41418 | 0.41418 | 0.16259 |
| 2.250 | -76.94474497 | -76.89218214 | 1.85333 | 1.51932 | 1.51931 | 0.45171 | 0.45174 | 0.20458 |
| 2.300 | -76.93634373 | -76.89575156 | 1.82182 | 1.47230 | 1.47232 | 0.49023 | 0.49024 | 0.25309 |
| 2.350 | -76.92882867 | -76.89977641 | 1.79015 | 1.42344 | 1.42347 | 0.52660 | 0.52667 | 0.30967 |
| 2.400 | -76.92200761 | -76.90410432 | 1.75859 | 1.37384 | 1.37389 | 0.55931 | 0.55939 | 0.37499 |
| 2.450 | -76.91620749 | -76.90786991 | 1.73550 | 1.31725 | 1.31740 | 0.57554 | 0.57552 | 0.47879 |
| 2.500 | -76.91209488 | -76.91102107 | 1.78503 | 1.16232 | 1.16484 | 0.50225 | 0.50043 | 0.88512 |
| 2.550 | -76.91382269 | -76.91382107 | 1.97070 | 0.66733 | 0.66860 | 0.38748 | 0.38673 | 1.91917 |
| 2.600 | -76.91812340 | -76.91632883 | 1.99906 | 0.50304 | 0.50304 | 0.50238 | 0.50238 | 1.99009 |
| 2.650 | -76.92176052 | -76.91855343 | 1.99900 | 0.50269 | 0.50269 | 0.50225 | 0.50225 | 1.99112 |
| 2.700 | -76.92489919 | -76.92049080 | 1.99894 | 0.50242 | 0.50242 | 0.50213 | 0.50213 | 1.99196 |
| 2.750 | -76.92764740 | -76.92213700 | 1.99889 | 0.50220 | 0.50220 | 0.50203 | 0.50203 | 1.99266 |
| 2.800 | -76.93006704 | -76.92356164 | 1.99884 | 0.50203 | 0.50203 | 0.50193 | 0.50193 | 1.99324 |
| 2.850 | -76.93220204 | -76.92522357 | 1.99880 | 0.50190 | 0.50190 | 0.50184 | 0.50184 | 1.99374 |
| 2.900 | -76.93408886 | -76.92681911 | 1.99875 | 0.50178 | 0.50178 | 0.50176 | 0.50176 | 1.99416 |
| 2.950 | -76.93576122 | -76.92819935 | 1.99871 | 0.50169 | 0.50169 | 0.50168 | 0.50168 | 1.99454 |
| 3.000 | -76.93725046 | -76.92940500 | 1.99867 | 0.50161 | 0.50161 | 0.50162 | 0.50162 | 1.99487 |
| 3.050 | -76.93858708 | -76.93046960 | 1.99863 | 0.50155 | 0.50155 | 0.50155 | 0.50155 | 1.99516 |
| 3.100 | -76.93979542 | -76.93142061 | 1.99860 | 0.50149 | 0.50149 | 0.50150 | 0.50150 | 1.99542 |
| 3.150 | -76.94089335 | -76.93227697 | 1.99856 | 0.50144 | 0.50144 | 0.50145 | 0.50145 | 1.99565 |
| 3.200 | -76.94189233 | -76.93304893 | 1.99853 | 0.50140 | 0.50140 | 0.50141 | 0.50141 | 1.99586 |
| 3.250 | -76.94279892 | -76.93374258 | 1.99850 | 0.50136 | 0.50136 | 0.50137 | 0.50137 | 1.99604 |
| 3.300 | -76.94361890 | -76.93436303 | 1.99847 | 0.50133 | 0.50133 | 0.50134 | 0.50133 | 1.99621 |
| 3.350 | -76.94435863 | -76.93491567 | 1.99844 | 0.50130 | 0.50130 | 0.50131 | 0.50130 | 1.99636 |
| 3.400 | -76.94502560 | -76.93540713 | 1.99841 | 0.50127 | 0.50127 | 0.50128 | 0.50128 | 1.99650 |
| 3.450 | -76.94562890 | -76.93584547 | 1.99838 | 0.50125 | 0.50125 | 0.50125 | 0.50125 | 1.99662 |
| 3.500 | -76.94617855 | -76.93624014 | 1.99836 | 0.50122 | 0.50123 | 0.50123 | 0.50123 | 1.99673 |
| 3.550 | -76.94668459 | -76.93659969 | 1.99834 | 0.50120 | 0.50121 | 0.50121 | 0.50121 | 1.99684 |
| 3.600 | -76.94715919 | -76.93693381 | 1.99832 | 0.50119 | 0.50119 | 0.50119 | 0.50119 | 1.99693 |
| 3.650 | -76.94759794 | -76.93723945 | 1.99829 | 0.50117 | 0.50117 | 0.50118 | 0.50117 | 1.99701 |
| 3.700 | -76.94801082 | -76.93752574 | 1.99827 | 0.50116 | 0.50116 | 0.50116 | 0.50115 | 1.99709 |
| 3.750 | -76.94840016 | -76.93779416 | 1.99825 | 0.50115 | 0.50115 | 0.50115 | 0.50114 | 1.99716 |
| 3.800 | -76.94876669 | -76.93804509 | 1.99823 | 0.50113 | 0.50114 | 0.50114 | 0.50113 | 1.99722 |
| 3.850 | -76.94912952 | -76.93830209 | 1.99824 | 0.50111 | 0.50111 | 0.50111 | 0.50111 | 1.99731 |
| 3.900 | -76.94945218 | -76.93851901 | 1.99823 | 0.50110 | 0.50110 | 0.50110 | 0.50110 | 1.99737 |
| 3.950 | -76.94975439 | -76.93871947 | 1.99822 | 0.50109 | 0.50109 | 0.50109 | 0.50109 | 1.99742 |
| 4.000 | -76.95003690 | -76.93890393 | 1.99821 | 0.50108 | 0.50108 | 0.50108 | 0.50108 | 1.99747 |
| 4.050 | -76.95030170 | -76.93907412 | 1.99820 | 0.50107 | 0.50107 | 0.50107 | 0.50107 | 1.99752 |
| 4.100 | -76.95055082 | -76.93923166 | 1.99819 | 0.50106 | 0.50106 | 0.50106 | 0.50106 | 1.99756 |
| 4.150 | -76.95078620 | -76.93937856 | 1.99819 | 0.50105 | 0.50105 | 0.50105 | 0.50105 | 1.99760 |
| 4.200 | -76.95100970 | -76.93951616 | 1.99818 | 0.50104 | 0.50104 | 0.50104 | 0.50104 | 1.99764 |
| 4.250 | -76.95121588 | -76.93963971 | 1.99817 | 0.50104 | 0.50104 | 0.50104 | 0.50104 | 1.99768 |
| 4.300 | -76.95142791 | -76.93976930 | 1.99817 | 0.50103 | 0.50103 | 0.50103 | 0.50103 | 1.99771 |
| 4.350 | -76.95160219 | -76.93986638 | 1.99817 | 0.50102 | 0.50102 | 0.50102 | 0.50102 | 1.99774 |
| 4.400 | -76.95181691 | -76.94000144 | 1.99816 | 0.50102 | 0.50102 | 0.50102 | 0.50102 | 1.99777 |
| 4.450 | -76.95198070 | -76.94009139 | 1.99816 | 0.50101 | 0.50101 | 0.50101 | 0.50101 | 1.99779 |
| 4.500 | -76.95218162 | -76.94021615 | 1.99816 | 0.50101 | 0.50101 | 0.50101 | 0.50101 | 1.99782 |
| 4.550 | -76.95233498 | -76.94029880 | 1.99816 | 0.50100 | 0.50100 | 0.50100 | 0.50100 | 1.99784 |
| 4.600 | -76.95252190 | -76.94041275 | 1.99816 | 0.50099 | 0.50099 | 0.50099 | 0.50099 | 1.99787 |
| 4.650 | -76.95266547 | -76.94048848 | 1.99816 | 0.50099 | 0.50099 | 0.50099 | 0.50099 | 1.99789 |
| 4.700 | -76.95283931 | -76.94059234 | 1.99816 | 0.50098 | 0.50098 | 0.50098 | 0.50098 | 1.99791 |
| 4.750 | -76.95297379 | -76.94066162 | 1.99816 | 0.50098 | 0.50098 | 0.50098 | 0.50098 | 1.99793 |
| 4.800 | -76.95313542 | -76.94075605 | 1.99816 | 0.50097 | 0.50097 | 0.50097 | 0.50097 | 1.99795 |
| 4.850 | -76.95326072 | -76.94081866 | 1.99816 | 0.50097 | 0.50097 | 0.50097 | 0.50097 | 1.99796 |
| 4.900 | -76.95338273 | -76.94087917 | 1.99816 | 0.50096 | 0.50096 | 0.50096 | 0.50097 | 1.99798 |
| 4.950 | -76.95353995 | -76.94097176 | 1.99816 | 0.50096 | 0.50096 | 0.50096 | 0.50096 | 1.99800 |
| 5.000 | -76.95364953 | -76.94102219 | 1.99816 | 0.50096 | 0.50096 | 0.50096 | 0.50096 | 1.99801 |

## Active orbitals

Active orbitals and fractional occupations of acetylene at 1.200 Å (equilibrium), 2.500 Å (avoided crossing) and 4.000 Å (dissociation).

One column per GVB pair, weakly occupied above strongly occupied; under each orbital its SA-REKS FON and orbital energy / E<sub>h</sub>. Contours ±0.03, ±0.06, ±0.12 a.u. in a plane through the bond axis; blue +, copper −.

R = 1.200 Å

(a, f)

![C₂H₂ R 1.200 Å, orbital σu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_10A.svg)**f** σ<sub>u</sub> · 0.0000\
−0.095041

![C₂H₂ R 1.200 Å, orbital σg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_5A.svg)**a** σ<sub>g</sub> · 2.0000\
−0.626662

(b, e)

![C₂H₂ R 1.200 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_8A.svg)**e** π<sub>g</sub> · 0.0009\
−0.167419

![C₂H₂ R 1.200 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_6A.svg)**b** π<sub>u</sub> · 1.9991\
−0.413905

(c, d)

![C₂H₂ R 1.200 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_9A.svg)**d** π<sub>g</sub> · 0.0009\
−0.167419

![C₂H₂ R 1.200 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R1.200_7A.svg)**c** π<sub>u</sub> · 1.9991\
−0.413905

R = 2.500 Å

(a, f)

![C₂H₂ R 2.500 Å, orbital σu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_6A.svg)**f** σ<sub>u</sub> · 0.2912\
−0.365440

![C₂H₂ R 2.500 Å, orbital σg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_5A.svg)**a** σ<sub>g</sub> · 1.7088\
−0.456064

(b, e)

![C₂H₂ R 2.500 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_9A.svg)**e** π<sub>g</sub> · 0.6852\
−0.269885

![C₂H₂ R 2.500 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_7A.svg)**b** π<sub>u</sub> · 1.3148\
−0.288800

(c, d)

![C₂H₂ R 2.500 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_10A.svg)**d** π<sub>g</sub> · 0.6852\
−0.269885

![C₂H₂ R 2.500 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R2.500_8A.svg)**c** π<sub>u</sub> · 1.3148\
−0.288800

R = 4.000 Å

(a, f)

![C₂H₂ R 4.000 Å, orbital σu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_6A.svg)**f** σ<sub>u</sub> · 0.8842\
−0.414537

![C₂H₂ R 4.000 Å, orbital σg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_5A.svg)**a** σ<sub>g</sub> · 1.1158\
−0.420566

(b, e)

![C₂H₂ R 4.000 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_10A.svg)**e** π<sub>g</sub> · 0.9643\
−0.272508

![C₂H₂ R 4.000 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_8A.svg)**b** π<sub>u</sub> · 1.0357\
−0.274928

(c, d)

![C₂H₂ R 4.000 Å, orbital πg](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_9A.svg)**d** π<sub>g</sub> · 0.9643\
−0.272508

![C₂H₂ R 4.000 Å, orbital πu](https://reksstudio.github.io/figures/dissociation/orb/c2h2/R4.000_7A.svg)**c** π<sub>u</sub> · 1.0357\
−0.274928

## Calculations

SA ensemble of five: PPS1, OSS1, OSS2, OSS3 and the high-spin determinant; the SI holds the complete configuration set. CH fragments: high-spin ROKS in a development build of Psi4 that has a ROKS reference (released Psi4 has none). BH\&HLYP/aug-cc-pVTZ throughout. Scan at an increment of 0.05 Å.

Method: SI-SA-REKS(6,6) = SSR(6,6); 161SI-5SA-REKS(6,6)

SA pool: PPS1 0.200000, OSS1 0.200000, OSS2 0.200000, OSS3 0.200000, all-α determinant 0.200000

SI: catalog configuration set full; 2S = 0: 161 configurations; 2S = 2: 153 configurations; 2S = 4: 41 configurations; 2S = 6: 1 configuration. Configurations of different pairing schemes overlap; the SI has one state per linearly independent configuration: 356 configurations, 256 states

Functional, basis: BH\&HLYP/aug-cc-pVTZ

SCF: DF, energy/density thresholds 1.00e-07/1.00e-05, grid SG1

Orbital solver: GVB-DIIS

Coordinate: R(C–C); linear H–C–C–H, R(C–H) 1.0605 Å fixed

R window: R 0.800–5.000 Å, 85 points

Psi4: d651cd634 (kk/reks.v42)

[← N<sub>2</sub>](https://reksstudio.github.io/main/results/dissociation/n2/index.md) · [Back to the curves](https://reksstudio.github.io/main/results/dissociation/index.md#c2h2) · [C<sub>2</sub> →](https://reksstudio.github.io/main/results/dissociation/c2/index.md)

[Install](https://reksstudio.github.io/docs/index.md#install) · [Manual: first calculation](https://reksstudio.github.io/manual/first-calculation/index.md#first-calculation) · [Contact](https://reksstudio.github.io/docs/index.md#contact)
