import FWCore.ParameterSet.Config as cms
from Configuration.Generator.Pythia8CommonSettings_cfi import *
from Configuration.Generator.MCTunes2017.PythiaCP5Settings_cfi import *
from GeneratorInterface.EvtGenInterface.EvtGenSetting_cff import *

generator = cms.EDFilter("Pythia8GeneratorFilter",
    pythiaPylistVerbosity = cms.untracked.int32(0),
    crossSection = cms.untracked.double(54000000000),
    filterEfficiency = cms.untracked.double(3.0e-4),                     
    pythiaHepMCVerbosity = cms.untracked.bool(False),
    maxEventsToPrint = cms.untracked.int32(0),
    comEnergy = cms.double(13000.0),
    ExternalDecays = cms.PSet(
        EvtGen130 = cms.untracked.PSet(
            decay_table = cms.string('GeneratorInterface/EvtGenInterface/data/DECAY_2014_NOLONGLIFE.DEC'),
            particle_property_file = cms.FileInPath('GeneratorInterface/EvtGenInterface/data/evt_2014.pdl'),
            list_forced_decays = cms.vstring('MyB_s0','MyAnti-B_s0'),        
            operates_on_particles = cms.vint32(),    
            convertPythiaCodes = cms.untracked.bool(False),
            user_decay_embedded= cms.vstring(
"""
#
# Particles updated from PDG2018 https://journals.aps.org/prd/abstract/10.1103/PhysRevD.98.030001
Particle   pi+         1.3957061e-01   0.0000000e+00
Particle   pi-         1.3957061e-01   0.0000000e+00
Particle   K_S0        4.9761100e-01   0.0000000e+00
Particle   B-          5.2793200e+00   0.0000000e+00
Particle   B+          5.2793200e+00   0.0000000e+00
Particle   B0          5.2796300e+00   0.0000000e+00
Particle   anti-B0     5.2796300e+00   0.0000000e+00
Particle   B_s0        5.3668900e+00   0.0000000e+00
Particle   anti-B_s0   5.3668900e+00   0.0000000e+00
Particle   phi         1.0194610e+00   4.2490000e-03
Particle   D+          1.8696500e+00   0.0000000e+00
Particle   D-          1.8696500e+00   0.0000000e+00
Particle   D0          1.8648300e+00   0.0000000e+00
Particle   D*+         2.0102600e+00   0.0000834e-05
Particle   D*-         2.0102600e+00   0.0000834e-05
Particle   K+          4.9367700e-01   0.0000000e+00
Particle   K-          4.9367700e-01   0.0000000e+00
# D_s*+ no need to update
#
Alias      MyB_s0        B_s0
Alias      MyAnti-B_s0   anti-B_s0
ChargeConj MyB_s0        MyAnti-B_s0 
#
Alias      MyDStar+    D*+
Alias      MyDStar-    D*-
ChargeConj MyDStar-    MyDStar+
#
Alias      MyD0        D0
Alias      MyAntiD0    anti-D0
ChargeConj MyAntiD0    MyD0
#
Alias      MyD_s+      D_s+
Alias      MyD_s-      D_s- 
ChargeConj MyD_s-      MyD_s+
#
Alias      phiR        phi
#
Alias f_2R        f_2
#
Decay MyDStar+
1.000  MyD0  pi+    VSS;
Enddecay
CDecay MyDStar-
#
Decay MyD0
1.000      K-  pi+                PHSP; #D_DALITZ
Enddecay
CDecay MyAntiD0
#
# Updated from Belle II dec file (Mar. 2023)
#############################################
#                                           #
#                     MyB_s0                  #
#                                           #
#############################################
Decay MyB_s0
#                                        b --> c  (l nu)
#                                        Sum = 24.5%
0.021000000   D_s-  e+  nu_e                               ISGW2;
0.049000000   D_s*-  e+  nu_e                              ISGW2;
0.004000000   D_s1-  e+  nu_e                              ISGW2;
0.004000000   D_s0*-  e+  nu_e                             ISGW2;
0.007000000   D'_s1-  e+  nu_e                             ISGW2;
0.007000000   D_s2*-  e+  nu_e                             ISGW2;
0.021000000   D_s-  mu+  nu_mu                             ISGW2;
0.049000000   D_s*-  mu+  nu_mu                            ISGW2;
0.004000000   D_s1-  mu+  nu_mu                            ISGW2;
0.004000000   D_s0*-  mu+  nu_mu                           ISGW2;
0.007000000   D'_s1-  mu+  nu_mu                           ISGW2;
0.007000000   D_s2*-  mu+  nu_mu                           ISGW2;
0.008000000   D_s-  tau+  nu_tau                           ISGW2;
0.016000000   D_s*-  tau+  nu_tau                          ISGW2;
0.001800000   D_s1-  tau+  nu_tau                          ISGW2;
0.001800000   D_s0*-  tau+  nu_tau                         ISGW2;
0.002800000   D'_s1-  tau+  nu_tau                         ISGW2;
0.002800000   D_s2*-  tau+  nu_tau                         ISGW2;

#fkw 5/04/01 changed these (above) to account for taking out non-res
#0.0070   D_s-     tau+   nu_tau              ISGW2;
#0.0150   D_s*-    tau+   nu_tau              ISGW2;
#0.0013   D_s1-    tau+   nu_tau              ISGW2;
#0.0013   D_s0*-   tau+   nu_tau              ISGW2;
#0.0023   D'_s1-   tau+   nu_tau              ISGW2;
#0.0023   D_s2*-   tau+   nu_tau              ISGW2;

# fkw 4/28/00 the next few are decays where a u\bar u or d\bar d is popped
#             between the charm quark and the spectator. I can thus not
#             just replace a D by a Ds as above when going from Bd to Bs.
#
# fkw 5/04/01 Had to take non-res out because it crashed EvtGen.
#0.0010      anti-D*0      K-         tau+    nu_tau           GOITY_ROBERTS;
#0.0010      D*-           anti-K0    tau+    nu_tau           GOITY_ROBERTS;
#0.0010      anti-D0       K-         tau+    nu_tau           GOITY_ROBERTS;
#0.0010      D-            anti-K0    tau+    nu_tau           GOITY_ROBERTS;

# fkw 4/28/00 B0 -> TAU D PI0 = 1/2 of TAU D PI- because of pi0 wave function
#             However, the same factor of 1/2 doesn't apply to BS0 !!!

# fkw 3/28/01 There seem to be no semi-leptonic B to baryon decays in nature.
#             I don't pretend to understand why. PDG 2000 has a limit of
#             < 3.2e-3 where one might naively expect
#             10% * BR(B->/\c) = 0.1 * (6.4+-1.1)%
#0.0050      nu_e        e+          B-Baryon
#0.0050      nu_mu       mu+         B-Baryon

# b --> c  (s c=)D
#                Sum = 11.44%
#                2-body = 4.72%
#                more-body = 6.72%
0.010400000   D_s-  D_s+                                   PHSP;
0.009900000   D_s*+  D_s-                                  SVS;
0.009900000   D_s*-  D_s+                                  SVS;
0.019700000   D_s*-  D_s*+                                 SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

# fkw 4/28/00 more states with popped q\bar q.
#             The one's here involve only popped and spectator.
#             Popping stuff in the cs from the W comes further below.
#             The same isospin comment applies here as above in the
#             semi-leptonic decays with tau and popped q\bar q.
0.009600000   D_s+  D-  anti-K0                            PHSP;
0.009600000   D_s+  D0  K-                                 PHSP;
0.009600000   D_s*+  D-  anti-K0                           PHSP;
0.009600000   D_s*+  anti-D0  K-                           PHSP;

0.002400000   D_s+  D-  pi0  anti-K0                       PHSP;
0.004800000   D_s+  anti-D0  pi-  anti-K0                  PHSP;
0.004800000   D_s+  D-  pi+  K-                            PHSP;
0.002400000   D_s+  anti-D0  pi0  K-                       PHSP;

0.002400000   D_s*+  D-  pi0  anti-K0                      PHSP;
0.004800000   D_s*+  anti-D0  pi-  anti-K0                 PHSP;
0.004800000   D_s*+  D-  pi+  K-                           PHSP;
0.002400000   D_s*+  anti-D0  pi0  K-                      PHSP;

# b --> (c ) (c ) (s )
#                     Sum = 8.0%
# DDK amplitudes  R.A.Briere 10/97
# fkw 4/28/00 these are q\bar q popping that don't involve the spectator
#             Bd->Bs just involves switching the c\bar d to c\bar s.
#
0.015000000   D_s*-  D*0  K+                               PHSP;
0.015000000   D_s*-  D*+  K0                               PHSP;
0.005000000   D_s*-  D0  K+                                PHSP;
0.005000000   D_s*-  D+  K0                                PHSP;
0.005000000   D_s-  D*0  K+                                PHSP;
0.005000000   D_s-  D*+  K0                                PHSP;
0.002000000   D_s-  D0  K+                                 PHSP;
0.002000000   D_s-  D+  K0                                 PHSP;
0.003000000   D_s*-  D*0  K*+                              PHSP;
0.003000000   D_s*-  D*+  K*0                              PHSP;
0.005000000   D_s*-  D0  K*+                               PHSP;
0.005000000   D_s*-  D+  K*0                               PHSP;
0.002500000   D_s-  D*0  K*+                               PHSP;
0.002500000   D_s-  D*+  K*0                               PHSP;
0.002500000   D_s-  D0  K*+                                PHSP;
0.002500000   D_s-  D+  K*0                                PHSP;

# b --> c  (d c=)
#                Sum = 1.36%
0.001700000   D_s+  D-                                     PHSP;
0.001700000   D*-  D_s+                                    SVS;
0.001700000   D_s*+  D-                                    SVS;
0.001700000   D_s*+  D*-                                   SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

# fkw 4/38/00 more popping at the lower vertex
#             but with upper vertex cabbibo suppressed.
0.000700000   D+  D-  anti-K0                              PHSP;
0.000700000   D+  D0  K-                                   PHSP;
0.000700000   D*+  D-  anti-K0                             PHSP;
0.000700000   D*+  anti-D0  K-                             PHSP;
0.000300000   D+  D-  pi0  anti-K0                         PHSP;
0.000700000   D+  anti-D0  pi-  anti-K0                    PHSP;
0.000300000   D+  D-  pi+  K-                              PHSP;
0.000700000   D+  anti-D0  pi0  K-                         PHSP;
0.000300000   D*+  D-  pi0  anti-K0                        PHSP;
0.000700000   D*+  anti-D0  pi-  anti-K0                   PHSP;
0.000300000   D*+  D-  pi+  K-                             PHSP;
0.000700000   D*+  anti-D0  pi0  K-                        PHSP;
Enddecay
CDecay MyAnti-B_s0
#
#############################################
#                                           #
#                     D_s+                  #
#                                           #
#############################################
Decay MyD_s+
###############################################################
# Semi-leptonic modes
###############################################################
# PDG2020: BF(X e+ nu_e) = (6.5 \pm 0.4)%
# sum of next 6 lines: 6.14%
0.023900000   phi  e+  nu_e                                PHOTOS ISGW2; # [PDG2019]
0.022900000   eta  e+  nu_e                                PHOTOS ISGW2; # [PDG2019]
0.007400000   eta'  e+  nu_e                               PHOTOS ISGW2; # [PDG2019]
0.001500000   omega  e+  nu_e                              PHOTOS PHSP;  # [New mode added 03/2020 - PDG2020 says < 2.0e-3, ISGW2 not in EvtGen for this mode]
0.003900000   K0  e+  nu_e                                 PHOTOS ISGW2; # [PDG2019] - moved up from bottom of decay table 03/2020
0.001800000   K*0  e+  nu_e                                PHOTOS ISGW2; # [PDG2019] - moved up from bottom of decay table 03/2020

# PDG2020: no BF given for X mu+ nu_mu inclusive
# sum of next 6 lines: 5.832%
0.019000000   phi  mu+  nu_mu                              PHOTOS ISGW2; # [PDG2019]
0.024000000   eta  mu+  nu_mu                              PHOTOS ISGW2; # [PDG2019]
0.011000000   eta'  mu+  nu_mu                             PHOTOS ISGW2; # [PDG2019]
0.001500000   omega  mu+  nu_mu                            PHOTOS PHSP;  # [New mode added - set equal to omega e+ nu_e, best estimate]
0.002058000   K0  mu+  nu_mu                               PHOTOS ISGW2; # Fixed wrong-sign kaon 03/2020
0.000762000   K*0  mu+  nu_mu                              PHOTOS ISGW2; # Fixed wrong-sign kaon 03/2020

###############################################################
# Leptonic modes
###############################################################
0.005500000   mu+  nu_mu                                   PHOTOS SLN; # [PDG2019]
0.054800000   tau+  nu_tau                                 SLN; # [PDG2019]

###############################################################
# Hadronic modes with a KKbar pair
###############################################################
0.015000000   K_S0  K+                                     PHSP; # [PDG2019]
0.015000000   K_L0  K+                                     PHSP; # [PDG2019]
#$ forbid_pythia()
0.000000000   anti-K0  K+                                  PHSP;

# the Dalitz model below includes anti-K*0 K+, anti-K_0*(1430)0 K+,
#  f_0 pi+, phi pi+, f_0(1370) pi+, and f_0(1780) pi+ (BaBar PRD 83, 052001 (2011))
0.053900000   K+  K-  pi+                                  D_DALITZ; # [PDG2021]

0.000000000   K+  K-  pi+  pi0                             PHSP;
0.002287000   anti-K0  K+  pi0                             PHSP;
0.000762000   anti-K0  K+  pi0  pi0                        PHSP;
0.000000000   K+  K-  pi+  pi+  pi-                        PHSP;

0.013059000   K*0R  K+                                     SVS; # K*0R is 'fake' resonance that forces K*0 -> K0 pi0 to prevent double counting of K+ K- pi+ Dalitz mode
0.054000000   K*+  anti-K0                                 SVS;
0.072000000   anti-K*0  K*+                                SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;
0.000915000   anti-K*0  K+  pi0                            PHSP;
0.000915000   K*+  anti-K0  pi0                            PHSP;
0.003049000   anti-K*0  K*+  pi0                           PHSP;

0.009600000   K_S0  K+  pi+  pi-                           PHSP;
0.009600000   K_L0  K+  pi+  pi-                           PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  K+  pi+  pi-                        PHSP;

0.000840000   K_S0  K_S0  pi+  pi+  pi-                    PHSP;
0.000840000   K_L0  K_L0  pi+  pi+  pi-                    PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  K0  pi+  pi+  pi-                   PHSP;

###############################################################
# Hadronic modes without K's
# Note: some resonances may decay to modes containing K's
###############################################################
0.000300000   pi+  pi0                                     PHSP; # [PDG2019 says < 3.5x10^-4]
0.000100000   rho+  pi0                                    SVS;

# the Dalitz model below includes rho0 pi+, f_0 pi+, f_2(1270) pi+,
#  f_0(1370) pi+, and rho(1450) pi+ (E791 PRL 86, 765 (2001))
0.010900000   pi+  pi+  pi-                                D_DALITZ; # [PDG2019 - Dalitz model added]
0.006500000   pi+  pi0  pi0                                PHSP;

0.008000000   pi+  pi+  pi+  pi-  pi-                      PHSP; # [PDG2019]
0.045440000   pi+  pi+  pi+  pi-  pi-  pi0                 PHSP; # Large error in PDG, adjusted down to account for resonances and to make everything sum to 1

0.022037000   phiR  pi+                                    SVS; # [PDG2019 - scaled down to remove modes included in Dalitz models] - phiR is 'fake' resonance to prevent double counting of K+ K- pi+ and pi+ pi+ pi-
0.084000000   phi  rho+                                    SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0; # [PDG2019]
0.007623000   phi  pi+  pi0                                PHSP;
0.012100000   phi  pi+  pi-  pi+                           PHSP; # [PDG2019]
0.003811000   phi  pi+  pi0  pi0                           PHSP;

0.017000000   eta  pi+                                     PHSP; # [PDG2019]
0.089000000   rho+  eta                                    SVS; # [PDG2019]
0.010000000   eta  pi+  pi+  pi-                           PHSP;
0.005000000   eta  pi+  pi0  pi0                           PHSP;
0.010000000   eta  pi+  pi+  pi-  pi0                      PHSP;
0.005000000   eta  pi+  pi0  pi0  pi0                      PHSP;
0.010000000   eta  pi+  pi+  pi+  pi-  pi-                 PHSP;
0.005000000   eta  pi+  pi+  pi-  pi0  pi0                 PHSP;
0.002500000   eta  pi+  pi0  pi0  pi0  pi0                 PHSP;

0.039400000   eta'  pi+                                    PHSP; # [PDG2019]
0.058000000   rho+  eta'                                   SVS; # [PDG2019]

0.002400000   omega  pi+                                   SVS; # [PDG2019]
0.028000000   omega  pi+  pi0                              PHSP; # [PDG2019]
0.016000000   omega  pi+  pi+  pi-                         PHSP; # [PDG2019]
0.008000000   omega  pi+  pi0  pi0                         PHSP; # [New mode added]
0.020000000   omega  eta  pi+                              PHSP; # [New mode added - PDG2019]

0.000538000   f_2R  pi+                                    PHSP; # f_2R is 'fake' resonance to prevent double counting of K+ K- pi+ and pi+ pi+ pi- Dalitz modes

###############################################################
# Hadronic modes with K or K Kbar K
###############################################################
0.000740000   K+  pi0                                      PHSP; # [PDG2021]

0.001220000   K_S0  pi+                                    PHSP; # [PDG2019]
0.001220000   K_L0  pi+                                    PHSP; # copied K_S0 pi+, best estimate
#$ forbid_pythia()
0.000000000   K0  pi+                                      PHSP;

# Should we replace these with K_S0 rho+, K_L0 rho+? (ERO 03/10/2020)
0.005000000   K_S0  pi+  pi0                               PHSP;
0.005000000   K_L0  pi+  pi0                               PHSP;
#$ forbid_pythia()
0.000000000   K0  pi+  pi0                                 PHSP;

0.000182000   phi  K+                                      SVS; # [PDG2019] - calculated to give correct K+ K+ K- contribution
0.001600000   eta  K+                                      PHSP; # [PDG2021]
0.000152000   eta  K+  pi0                                 PHSP;
0.000152000   eta  K+  pi+  pi-                            PHSP;

0.001800000   eta'  K+                                     PHSP; # [PDG2019]
0.000152000   eta'  K+  pi0                                PHSP;
0.000152000   eta'  K+  pi+  pi-                           PHSP;

0.000953000   a_1+  K_S0                                   SVS;
0.000953000   a_1+  K_L0                                   SVS;
#$ forbid_pythia()
0.000000000   a_1+  K0                                     SVS;

0.000710000   K*0R  pi+                                    SVS; # K*0R is 'fake' resonance that forces K*0 -> K0 pi0 to prevent double counting of K+ pi+ pi- Dalitz mode
0.003811000   K*0  rho+                                    SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;
0.003811000   K*0  pi+  pi0                                PHSP;

# the Dalitz model below includes rho(770)0 K+, K*0 pi+, K*(1410)0 pi+,
#  K_0*(1430)0 pi+, and rho(1450)0 K+ resonances (FOCUS PLB 601, 10 (2004))
0.006600000   K+  pi+  pi-                                 D_DALITZ; # [PDG2019 - Dalitz model added]

0.002900000   K_S0  pi+  pi-  pi+                          PHSP;
0.002900000   K_L0  pi+  pi-  pi+                          PHSP;
#$ forbid_pythia()
0.000000000   K0  pi+  pi-  pi+                            PHSP;

0.000209000   K+  K+  K-                                   PHSP; # [PDG2019] - subtract contribution from phi K+

###############################################################
# Baryon-antibaryon mode
###############################################################
0.001220000   p+  anti-n0                                  PHSP; # [PDG2019]

###############################################################
# Doubly Cabibbo suppressed modes
###############################################################
0.000127000   K+  K+  pi-                                  PHSP;
Enddecay
CDecay MyD_s-
#
# Remove K+ pi- channel to avoid double counting in D Dalitz models
Decay K*0R
0.992656000   K0  pi0                                      VSS;
0.007344000   K0  gamma                                    VSP_PWAVE;
Enddecay
CDecay K*BR
#
# Remove K+ K- and pi+ pi- channels to avoid double counting in D Dalitz models
Decay f_2R # Created by E. R. Oxford, 03/2020
0.686876000   pi0  pi0                                     TSS;
0.067956000   pi+  pi-  pi+  pi-                           PHSP;
0.172317000   pi+  pi-  pi0  pi0                           PHSP;
0.007281000   pi0  pi0  pi0  pi0                           PHSP;
0.027911000   K_S0  K_S0                                   TSS;
0.027911000   K_L0  K_L0                                   TSS;
0.009708000   eta  eta                                     TSS;
0.000040000   gamma  gamma                                 PHSP;
Enddecay
#
# Remove K+ K- and pi+ pi- channels to avoid double counting in D Dalitz models
Decay phiR # Created by E. R. Oxford, 03/2020
0.094374000   rho+  pi-                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho0  pi0                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho-  pi+                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.017049000   pi+  pi-  pi0                                PHSP;
0.670337000   K_L0  K_S0                                   VSS;
0.025651000   eta  gamma                                   VSP_PWAVE;
0.001347000   pi0  gamma                                   VSP_PWAVE;
0.000579000   e+  e-                                       VLL;
0.000562000   mu+  mu-                                     VLL;
0.000221000   pi0  pi0  gamma                              PHSP;
0.000631000   f_0  gamma                                   PHSP;
0.000092000   omega  pi0                                   PHSP;
0.000008000   pi+  pi-  pi+  pi-                           PHSP;
0.000142000   pi0  eta  gamma                              PHSP;
0.000012000   eta'  gamma                                  PHSP;
0.000225000   eta  e+  e-                                  PHSP;
0.000022000   pi0  e+  e-                                  PHSP;
Enddecay
#
End
"""
            )
        ),
        parameterSets = cms.vstring('EvtGen130')
    ),
    PythiaParameters = cms.PSet(
        pythia8CommonSettingsBlock,
        pythia8CP5SettingsBlock,
        processParameters = cms.vstring(#'HardQCD:hardbbbar = on',
                                        'SoftQCD:nonDiffractive = on',
                                        'PTFilter:filter = on', # this turn on the filter
                                        'PTFilter:quarkToFilter = 5', # PDG id of q quark
                                        'PTFilter:scaleToFilter = 5.0'
            ),
        parameterSets = cms.vstring('pythia8CommonSettings',
                                    'pythia8CP5Settings',
                                    'processParameters',
                                    )
    )
)
# gen, sim, digi-reco 

###### Filters ##########
decayfilter = cms.EDFilter(
    "PythiaDauVFilter",
    verbose         = cms.untracked.int32(1),
    NumberDaughters = cms.untracked.int32(2),
    ParticleID      = cms.untracked.int32(511),  
    ChargeConjugation  = cms.untracked.bool(True),
    DaughterIDs     = cms.untracked.vint32(-413, 431), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(0.5, 0.5), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble(2.8, 2.8) ## cuts based on data
)

triggerfilter = cms.EDFilter("MCSingleParticleFilter",
    ParticleID = cms.untracked.vint32(13, -13),
    MinPt = cms.untracked.vdouble(6.5, 6.5),
    MinEta = cms.untracked.vdouble(-1.6, -1.6), # put 1.5
    MaxEta = cms.untracked.vdouble(1.6, 1.6),  
    Status = cms.untracked.vint32(1, 1)
)

D0daughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(421), #413 421 # The D0bar 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([-321, 211]), # K+ pi-
    MinPt           = cms.untracked.double(0.5),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.5]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)

Dstardaughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(413), # Dstar 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([421, 211]), # D0bar pi+  
    MinPt           = cms.untracked.double(0.5),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.3]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter*triggerfilter*D0daughterfilter*Dstardaughterfilter)
