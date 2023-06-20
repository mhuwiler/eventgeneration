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
            list_forced_decays = cms.vstring('MyB0','MyAnti-B0'),        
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
Alias      MyB0        B0
Alias      MyAnti-B0   anti-B0
ChargeConj MyB0        MyAnti-B0 
#
Alias      MyDStar+    D*+
Alias      MyDStar-    D*-
ChargeConj MyDStar-    MyDStar+
#
Alias      MyD0        D0
Alias      MyAntiD0    anti-D0
ChargeConj MyAntiD0    MyD0
#
Alias      MyD_s*+     D_s*+
Alias      MyD_s*-     D_s*-
ChargeConj MyD_s*+     MyD_s*-
#
Alias      MyD_s+      D_s+
Alias      MyD_s-      D_s- 
ChargeConj MyD_s-      MyD_s+
#
Alias       MyD+       D+
Alias       MyD-       D-
ChargeConj  MyD-    MyD+
#
Alias       MyD_1-       D_1-
Alias       MyD_1+       D_1+
ChargeConj       MyD_1-       MyD_1+
#
Alias       MyD_0*+      D_0*+
Alias       MyD_0*-      D_0*-
ChargeConj       MyD_0*+     MyD_0*-
#
Alias       MyD*0       D*0
Alias       MyAnti-D*0       anti-D*0
ChargeConj       MyD*0      MyAnti-D*0
#
Alias      MyD_0*0       D_0*0
Alias      MyAnti-D_0*0       anti-D_0*0
ChargeConj      MyD_0*0      MyAnti-D_0*0
#
#
#
Alias      phiR        phi
#
Alias f_2R        f_2
#
Decay MyB0
1.000   MyD_1-   MyD_s*+     SVV_HELAMP 0.48   0.0   0.734   0.0   0.48   0.0; #PHOTOS   PHSP
Enddecay
CDecay MyAnti-B0
#
# D_1(2420)+
# Updated on March 2018 with the measured D_1->Dpi+pi- modes from  PHYSICAL REVIEW D 84, 092001 (2011).
# The modes with neutral pions are inferred from assuming isospin invariance. The latter may strongly
# vary if intermediate resonances are present, which is unknown up to now.
Decay MyD_1+
0.199700000   D*+  pi0                                     PHOTOS VVS_PWAVE  0.0 0.0 0.0 0.0 1.0 0.0;
0.399400000   MyD*0  pi+                                     PHOTOS VVS_PWAVE  0.0 0.0 0.0 0.0 1.0 0.0;
0.171900000   MyD+  pi+  pi-                                 PHSP;
0.114500000   MyD+  pi0  pi0                                 PHSP;
0.114500000   D0  pi+  pi0                                 PHSP;
0.0208        MyD_0*0 pi+                                    PHOTOS PHSP;
0.0156        MyD_0*+ pi0                                    PHOTOS PHSP;
Enddecay
CDecay MyD_1-
#
# D*0
Decay MyD*0
0.647000000   D0  pi0                                      VSS; #[PDG2020]
0.353000000   D0  gamma                                    VSP_PWAVE; #[PDG2020]
Enddecay
CDecay MyAnti-D*0
#
# MyD_0*(2300)+
Decay MyD_0*+
0.333300000   D+  pi0                                      PHSP;
0.666700000   D0  pi+                                      PHSP;
0.04          D*+ pi0 pi0                                  PHOTOS PHSP;
0.08          D*+ pi+ pi-                                  PHOTOS PHSP;
Enddecay
CDecay MyD_0*-
#
# D_0*(2300)0
Decay MyD_0*0
0.333300000   D0  pi0                                      PHSP;
0.666700000   MyD+  pi-                                      PHSP;
0.08          D*+ pi- pi0                                  PHOTOS PHSP;
Enddecay
CDecay MyAnti-D_0*0
#
Decay MyDStar+
1.000  MyD0  pi+    VSS;
Enddecay
CDecay MyDStar-
#
Decay MyD0
1.000      K-  pi+                PHSP;
Enddecay
CDecay MyAntiD0
#
Decay MyD_s*+
0.942000000   D_s+  gamma                                  VSP_PWAVE;
0.058000000   D_s+  pi0                                    VSS;
Enddecay
CDecay MyD_s*-
#
# Updated from Belle II dec file (Mar. 2023)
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
CDecay MyD_s-
#
#############################################
#                                           #
#                      D+                   #
#                                           #
#############################################
Decay MyD+
###############################################################
# Semi-leptonic modes
###############################################################
# PDG2020: BF(X e+ nu_e) = (16.07 \pm 0.30)%
# sum of next 11 lines: 16.250%
0.054000000   anti-K*0  e+  nu_e                           PHOTOS ISGW2; # [PDG2019]
0.087300000   anti-K0  e+  nu_e                            PHOTOS ISGW2; # [PDG2019]
0.000000000   anti-K_10  e+  nu_e                          PHOTOS ISGW2; # Removed 02/2020
0.000000000   anti-K_2*0  e+  nu_e                         PHOTOS ISGW2; # Removed 02/2020
0.003720000   pi0  e+  nu_e                                PHOTOS ISGW2; # [PDG2019]
0.001110000   eta  e+  nu_e                                PHOTOS ISGW2; # [PDG2019]
0.000200000   eta'  e+  nu_e                               PHOTOS ISGW2; # [PDG2019]
0.002180000   rho0  e+  nu_e                               PHOTOS ISGW2; # [PDG2019]
0.001690000   omega  e+  nu_e                              PHOTOS ISGW2; # [PDG2019]
0.007000000   K-  pi+  e+  nu_e                            PHOTOS PHSP; # [PDG2019]
0.003500000   anti-K0  pi0  e+  nu_e                       PHOTOS PHSP; # half of K- pi+ e+ nu_e, best estimate

# PDG2020: BF(X mu+ nu_mu) = (17.6 \pm 3.2)%
# sum of next 11 lines: 15.385%
0.052700000   anti-K*0  mu+  nu_mu                         PHOTOS ISGW2; # [PDG2019]
0.087600000   anti-K0  mu+  nu_mu                          PHOTOS ISGW2; # [PDG2019]
0.000000000   anti-K_10  mu+  nu_mu                        PHOTOS ISGW2; # Removed 02/2020
0.000000000   anti-K_2*0  mu+  nu_mu                       PHOTOS ISGW2; # Removed 02/2020
0.003500000   pi0  mu+  nu_mu                              PHOTOS ISGW2; # [PDG2019]
0.001110000   eta  mu+  nu_mu                              PHOTOS ISGW2; # set equal to eta e+ nu_e, best estimate
0.000200000   eta'  mu+  nu_mu                             PHOTOS ISGW2; # set equal to eta' e+ nu_e, best estimate
0.002400000   rho0  mu+  nu_mu                             PHOTOS ISGW2; # [PDG2019]
0.001690000   omega  mu+  nu_mu                            PHOTOS ISGW2; # set equal to omega e+ nu_e, best estimate
0.001900000   K-  pi+  mu+  nu_mu                          PHOTOS PHSP; # [PDG2019]
0.000950000   anti-K0  pi0  mu+  nu_mu                     PHOTOS PHSP; # half of K- pi+ mu+ nu_mu, best estimate

###############################################################
# Leptonic modes
###############################################################
0.000374000   mu+  nu_mu                                   PHOTOS SLN; # [PDG2019]
0.001000000   tau+  nu_tau                                 PHOTOS SLN; # [PDG2019, < 0.0012; theory: 2.76*BF_(D -> mu nu_mu) = 2.67*0.00374=0.001]

###############################################################
# Hadronic modes with Kbar or Kbar K Kbar
###############################################################
0.015620000   K_S0  pi+                                    PHSP; # [PDG2019]
0.014600000   K_L0  pi+                                    PHSP; # [PDG2019]
#$ forbid_pythia()
0.000000000   anti-K0  pi+                                 PHSP;

0.025951000   a_1+  K_S0                                   SVS;
0.025951000   a_1+  K_L0                                   SVS;
#$ forbid_pythia()
0.000000000   a_1+  anti-K0                                SVS;

0.027091000   anti-K'_10  pi+                              SVS;
0.013388000   anti-K*0  rho+                               SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

# the Dalitz mode below includes K*bar(892)0 pi+, K*bar(1430)0 pi+, and K*bar(1680)0 pi+ resonances.
0.093800000   K-  pi+  pi+                                 D_DALITZ; # [PDG2019]

# the Dalitz mode below includes K0bar rho+, and K*bar(892)0 pi+ resonances
0.073600000   K_S0  pi+  pi0                               D_DALITZ; # [PDG2019]
0.073600000   K_L0  pi+  pi0                               D_DALITZ; # copied K_S0 pi+ pi0, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  pi+  pi0                            D_DALITZ;

0.001248000   K_S0  rho0  pi+                              PHSP;
0.001248000   K_L0  rho0  pi+                              PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  rho0  pi+                           PHSP;

0.001925500   K_S0  omega  pi+                             PHSP;
0.001925500   K_L0  omega  pi+                             PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  omega  pi+                          PHSP;

0.008018000   K-  rho+  pi+                                PHSP; # Not included in PDG, adjusted to balance other changes 06/2021
0.009274000   K*-  pi+  pi+                                PHSP;
0.047188000   anti-K*0  pi+  pi0                           PHSP;

0.001102000   anti-K*0  rho0  pi+                          PHSP;
0.003851000   anti-K*0  omega  pi+                         PHSP;

0.000000000   K-  pi+  pi+  pi0                            PHSP; # Zeroed out 06/2021 - all coming from resonances

0.002473000   K_S0  pi+  pi+  pi-                          PHSP;
0.002473000   K_L0  pi+  pi+  pi-                          PHSP; # copied K_S0 pi+ pi+ pi-, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  pi+  pi+  pi-                       PHSP;

0.013100000   K_S0  eta  pi+                               PHSP; # [New mode added - PDG2021]
0.013100000   K_L0  eta  pi+                               PHSP; # [New mode added] - copied K_S0 eta' pi+, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  eta  pi+                            PHSP;

0.001900000   K_S0  eta'  pi+                              PHSP; # [New mode added - PDG2019]
0.001900000   K_L0  eta'  pi+                              PHSP; # [New mode added] - copied K_S0 eta' pi+, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  eta'  pi+                           PHSP;

# Modes not in PDG, commented out for now [EO 06/2021]
#0.0100   anti-K*0 eta  pi+                     PHSP;
#0.0100   K*- rho+  pi+                         PHSP;
#0.0188   anti-K0   pi+  pi0   pi0              PHSP;

0.000400000   K-  pi+  pi+  pi+  pi-                       PHSP; # [PDG2019 - note error on non-resonant mode is relatively large, +/- 0.00029]
0.001720000   K-  rho0  pi+  pi+                           PHSP; # [PDG2019]
0.003851000   K-  pi+  pi+  pi0  pi0                       PHSP;
0.006701000   anti-K0  pi+  pi+  pi-  pi0                  PHSP;
0.002696000   anti-K0  pi+  pi0  pi0  pi0                  PHSP;

0.002540000   K_S0  K_S0  K+                               PHSP; # [PDG2019]
0.002540000   K_L0  K_L0  K+                               PHSP; # copied K_S0 K_S0 K+, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  anti-K0  K+                         PHSP;

0.000240000   K_S0  K+  K-  pi+                            PHSP; # [PDG2019]
0.000240000   K_L0  K+  K-  pi+                            PHSP; # copied K_S0 K+ K- pi+, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  K+  K-  pi+                         PHSP;

0.009300000   anti-K*0  a_1+                               PHSP; # [PDG2019]

###############################################################
# Hadronic modes without K's
# Note: some resonances may decay to modes containing K's
###############################################################
0.001247000   pi+  pi0                                     PHSP; # [PDG2019]

# the Dalitz model below includes rho pi, sigma(500) pi, f_0 pi, f_2(1270) pi,
#  f_0(1370) pi, and rho(1450) pi resonances (PRL 86, 770 (2001))
0.003270000   pi+  pi+  pi-                                D_DALITZ; # [PDG2019 - Dalitz model added]
0.004700000   pi+  pi0  pi0                                PHSP; # [PDG2019]
0.011600000   pi+  pi+  pi-  pi0                           PHSP; # [PDG2019]
0.003851000   pi+  pi0  pi0  pi0                           PHSP;
0.001660000   pi+  pi+  pi+  pi-  pi-                      PHSP; # [PDG2019]

0.003770000   eta  pi+                                     PHSP; # [PDG2019]
0.002050000   eta  pi+  pi0                                PHSP; # [PDG2021]
0.020000000   eta  pi+  pi+  pi-                           PHSP;
0.010000000   eta  pi+  pi0  pi0                           PHSP;
0.020000000   eta  pi+  pi+  pi-  pi0                      PHSP;
0.010000000   eta  pi+  pi0  pi0  pi0                      PHSP;
0.004000000   eta  pi+  pi+  pi+  pi-  pi-                 PHSP;
0.002000000   eta  pi+  pi+  pi-  pi0  pi0                 PHSP;
0.002000000   eta  pi+  pi0  pi0  pi0  pi0                 PHSP;

0.004970000   eta'  pi+                                    PHSP; # [PDG2019]
0.001600000   eta'  pi+  pi0                               PHSP; # [PDG2019]

0.002760000   phiR  pi+                                    SVS; # phiR is 'fake' resonance to prevent double counting of K+ K- pi+ and pi+ pi+ pi-

0.000280000   omega  pi+                                   SVS; # [New mode added - PDG2019]
0.003900000   omega  pi+  pi0                              PHSP; # [New mode added - PDG2021]

###############################################################
# Hadronic modes with a KKbar pair
###############################################################
0.003040000   K_S0  K+                                     PHSP; # [PDG2021]
0.003120000   K_L0  K+                                     PHSP; # [PDG2021]
#$ forbid_pythia()
0.000000000   anti-K0  K+                                  PHSP;

0.001273000   K*BR  K+                                     SVS; # K*BR is 'fake' resonance that forces anti-K*0 -> anti-K0 pi0 to avoid doubling counting of K+ K- pi+ Dalitz mode

# the Dalitz model below includes K*0 K+, K_0*(1430)0 K+ phi, pi+, a_0(1450)0 pi+,
#  phi(1680)0 pi+, and K_2*(1430)0 K+ resonances (PRD 78, e072003 (2008))
0.009930000   K+  K-  pi+                                  D_DALITZ; # [PDG2019 - Dalitz model added]
0.006620000   K+  K-  pi+  pi0                             PHSP; # [PDG2021] - moved up from section of Poorly measured BFs below

0.005070000   K_S0  K+  pi0                                PHSP; # [New mode added - PDG2021]
0.005240000   K_L0  K+  pi0                                PHSP; # [New mode added - PDG2021]
#$ forbid_pythia()
0.000000000   anti-K0  K+  pi0                             PHSP; # Removed 06/2021, split into preceding two lines

0.000000000   K_S0  K_S0  pi+                              PHSP; # Entire BF for this mode is coming from K*+ anti-K0 listed below
0.000000000   K_L0  K_L0  pi+                              PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  K0  pi+                             PHSP;

0.000770000   K*+  K-  pi+                                 PHSP;
0.000770000   K*-  K+  pi+                                 PHSP;

0.000385000   K*+  K_S0  pi0                               PHSP;
0.000385000   K*+  K_L0  pi0                               PHSP;
#$ forbid_pythia()
0.000000000   K*+  anti-K0  pi0                            PHSP;

0.000770000   anti-K*0  K+  pi0                            PHSP;

0.000385000   anti-K*0  K_S0  pi+                          PHSP;
0.000385000   anti-K*0  K_L0  pi+                          PHSP;
#$ forbid_pythia()
0.000000000   anti-K*0  K0  pi+                            PHSP;

0.000385000   K*0  K_S0  pi+                               PHSP;
0.000385000   K*0  K_L0  pi+                               PHSP;
#$ forbid_pythia()
0.000000000   K*0  anti-K0  pi+                            PHSP;

0.001740000   K_S0  K+  pi+  pi-                           PHSP; # [PDG2019]
0.001740000   K_L0  K+  pi+  pi-                           PHSP; # copied K_S0 K+ pi+ pi-, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  K+  pi+  pi-                        PHSP;

0.002380000   K_S0  K-  pi+  pi+                           PHSP; # [PDG2019]
0.002380000   K_L0  K-  pi+  pi+                           PHSP; # copied K_S0 K- pi+ pi+, best estimate
#$ forbid_pythia()
0.000000000   K0  K-  pi+  pi+                             PHSP;

0.000230000   K+  K-  pi+  pi+  pi-                        PHSP; # [PDG2019]

###############################################################
# Poorly measured branching fractions as of PDG2021
###############################################################
0.000000000   phi  pi+  pi0                                PHSP; # Zeroed out 06/2021 - better measurement for K+ K- pi+ pi0 in PDG2021

0.009000000   K*+  K_S0                                    SVS; # (1.7+/-0.8)% - calculated to give correct 2K_S0 pi+
0.009000000   K*+  K_L0                                    SVS; # copied K*+ K_S0, best estimate
#$ forbid_pythia()
0.000000000   K*+  anti-K0                                 SVS;

###############################################################
# Doubly Cabibbo suppressed modes
###############################################################
0.000208000   K+  pi0                                      PHSP; # [PDG2019]
0.000125000   K+  eta                                      PHSP; # [New mode added - PDG2019]
0.000185000   K+  eta'                                     PHSP; # [New mode added - PDG2019]
0.000491000   K+  pi+  pi-                                 D_DALITZ; # [PDG2021]
0.001210000   K+  pi+  pi-  pi0                            PHSP; # [New mode added - PDG2021]
0.000061000   K+  K+  K-                                   PHSP; # [PDG2021]
Enddecay
CDecay MyD-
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
    DaughterIDs     = cms.untracked.vint32(-413, 433), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(4.5, 1.), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble(2.8, 2.8) ## cuts based on data
)

triggerfilter = cms.EDFilter("MCSingleParticleFilter",
    ParticleID = cms.untracked.vint32(13, -13),
    MinPt = cms.untracked.vdouble(8., 8.),
    MinEta = cms.untracked.vdouble(-1.6, -1.6), # put 1.5
    MaxEta = cms.untracked.vdouble(1.6, 1.6),  
    Status = cms.untracked.vint32(1, 1)
)

D0daughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(421), #413 421 # The D0bar 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([-321, 211]), # K+ pi-
    MinPt           = cms.untracked.double(4.),
    MinEta          = cms.untracked.double(-2.5),
    MaxEta          = cms.untracked.double( 2.5),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.5]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)

Dstardaughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(413), # Dstar 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([421, 211]), # D0bar pi+  
    MinPt           = cms.untracked.double(4.5),
    MinEta          = cms.untracked.double(-2.5),
    MaxEta          = cms.untracked.double( 2.5),
    DaughterMinPts  = cms.untracked.vdouble([4., 0.3]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter*triggerfilter*D0daughterfilter*Dstardaughterfilter)
