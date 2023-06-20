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
#
Alias           Myf0            f_0
ChargeConj      Myf0            Myf0
#
Alias           Mya1+           a_1+
Alias           Mya1-           a_1-
ChargeConj      Mya1+           Mya1-
#
Alias           MyD_s+          D_s+
Alias           MyD_s-          D_s-
ChargeConj      MyD_s+          MyD_s-
#
Alias           MyD_s*(2317)+   D_s0*+
Alias           MyD_s*(2317)-   D_s0*-
ChargeConj      MyD_s*(2317)+   MyD_s*(2317)-
#
Alias           MyD_s*+         D_s*+
Alias           MyD_s*-         D_s*-
ChargeConj      MyD_s*+         MyD_s*-
#
#
Alias           MyD_s*(2457)+   D_s1+
Alias           MyD_s*(2457)-   D_s1-
ChargeConj      MyD_s*(2457)+   MyD_s*(2457)-
#
Alias           MyD_s*(2536)+   D'_s1+
Alias           MyD_s*(2536)-   D'_s1-
ChargeConj      MyD_s*(2536)+   MyD_s*(2536)-
#
Alias           MyMainD*+       D*+
Alias           MyMainD*-       D*-
ChargeConj      MyMainD*+       MyMainD*-
#
Alias           MyD0            D0
Alias           anti-MyD0       anti-D0
ChargeConj      MyD0            anti-MyD0
#
Alias           MyK*0           K*0
Alias           Myanti-K*0      anti-K*0
ChargeConj      MyK*0           Myanti-K*0
#
Alias           MyD_1-          D_1-
Alias           MyD_1+          D_1+
ChargeConj      MyD_1-          MyD_1+
#
Alias      MyB_s0        B_s0
Alias      MyAnti-B_s0   anti-B_s0
ChargeConj MyB_s0        MyAnti-B_s0 
#
Alias      phiR        phi
#
Alias f_2R        f_2
#
#
Decay MyB_s0
  # DsD modes
  0.1786    MyD-    MyD_s+                  PHSP;
  0.00039   MyD*-   MyD_s+                  SVS;
  0.1835    MyD_s*+ MyD-                    SVS;
  0.4390    MyD_s*+ MyD*-                   SVV_HELAMP 0.4904 0.0 0.7204 0.0 0.4904 0.0;

  # DsDs modes
  0.0044      MyD_s-          MyD_s+          PHSP;
  0.0070    MyD_s*+         MyD_s-          SVS;
  0.0070    MyD_s*-         MyD_s+          SVS;
  0.0144    MyD_s*-         MyD_s*+         SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0; 

  0.010400000   D_s-  D_s+                                   PHSP;
0.009900000   D_s*+  D_s-                                  SVS;
0.009900000   D_s*-  D_s+                                  SVS;
0.019700000   D_s*-  D_s*+                                 SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

0.001700000   D_s+  D-                                     PHSP;
0.001700000   D*-  D_s+                                    SVS;
0.001700000   D_s*+  D-                                    SVS;
0.001700000   D_s*+  D*-                                   SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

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
#
CDecay MyD_s-
#
Decay MyD_s*+
 0.942          MyD_s+  gamma                   VSP_PWAVE;
 0.058          MyD_s+  pi0                     PHSP;
Enddecay
CDecay MyD_s*-
#
Decay MyD_s*(2317)+
 1.000          MyD_s+  pi0                     PHSP;
Enddecay
CDecay MyD_s*(2317)-
#
Decay MyD_s*(2457)+
 0.18           MyD_s+          gamma           VSP_PWAVE;
 0.48           MyD_s*+         pi0             PHSP;
 0.043          MyD_s+          pi+     pi-     PHSP;
 0.022          MyD_s+          pi0     pi0     PHSP;
 0.04           MyD_s*(2317)+   gamma           VSP_PWAVE;
Enddecay
CDecay MyD_s*(2457)-
#
Decay MyD_s*(2536)+
 0.25           MyD_s+          pi+     pi-     PHSP;
 0.125          MyD_s+          pi0     pi0     PHSP;
 0.1            MyD_s*+         gamma           PHSP;
Enddecay
CDecay MyD_s*(2536)-
#
Decay MyMainD*+
 1.000          MyD0    pi+                     VSS;
Enddecay
CDecay MyMainD*-
#
Decay MyD0
 1.000          K-      pi+                     PHSP;
Enddecay
CDecay anti-MyD0
#
Decay MyK*0
 0.6657         K+      pi-                     VSS;
Enddecay
CDecay Myanti-K*0
#
Decay Mya1+
 1.00           rho0    pi+                     VVS_PWAVE 1.0 0.0 0.0 0.0 0.0 0.0;
Enddecay
CDecay Mya1-
#
Decay Myf0
 1.000          pi+     pi-                     PHSP;
Enddecay
#
Decay MyD_1-
 1.000          MyMainD*-       pi0             VVS_PWAVE  0.0 0.0 0.0 0.0 1.0 0.0;
Enddecay
CDecay MyD_1+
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
0.000579000   e+  e-                                       PHOTOS VLL;
0.000562000   mu+  mu-                                     PHOTOS VLL;
0.000221000   pi0  pi0  gamma                              PHSP;
0.000631000   f_0  gamma                                   PHSP;
0.000092000   omega  pi0                                   PHSP;
0.000008000   pi+  pi-  pi+  pi-                           PHSP;
0.000142000   pi0  eta  gamma                              PHSP;
0.000012000   eta'  gamma                                  PHSP;
0.000225000   eta  e+  e-                                  PHOTOS PHSP;
0.000022000   pi0  e+  e-                                  PHOTOS PHSP;
Enddecay
#
End
"""
            )
        ),
        parameterSets = cms.vstring('EvtGen130') #EvtGen130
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
triggerfilter = cms.EDFilter("MCSingleParticleFilter",
    ParticleID = cms.untracked.vint32(13, -13),
    MinPt = cms.untracked.vdouble(6.5, 6.5),
    MinEta = cms.untracked.vdouble(-1.6, -1.6), # put 1.5
    MaxEta = cms.untracked.vdouble(1.6, 1.6),  
    Status = cms.untracked.vint32(1, 1)
)

D0daughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(421), #413 421 # The D0bar 
    MotherIDs       = cms.untracked.vint32([531, -531]), 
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
    MotherIDs       = cms.untracked.vint32([531, -531]), 
    DaughterIDs     = cms.untracked.vint32([421, 211]), # D0bar pi+  
    MinPt           = cms.untracked.double(0.5),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.3]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)
    

ProductionFilterSequence = cms.Sequence(generator*triggerfilter*D0daughterfilter*Dstardaughterfilter)
