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
            particle_property_file = cms.FileInPath('GeneratorInterface/EvtGenInterface/data/evt.pdl'),
            list_forced_decays = cms.vstring('MyB0','MyAnti-B0'),        
            operates_on_particles = cms.vint32(),    
            convertPythiaCodes = cms.untracked.bool(False),
            user_decay_embedded= cms.vstring(
"""
#
Particle  B+            5279.34e-3              0
Particle  B-            5279.34e-3              0
Particle  B0            5279.65e-3              0
Particle  anti-B0       5279.65e-3              0
Particle  B_s0          5366.88e-3              0
Particle  anti-B_s0     5366.88e-3              0
Particle  D+            1869.65e-3              0
Particle  D-            1869.65e-3              0
Particle  D0            1864.83e-3              0
Particle  anti-D0       1864.83e-3              0
Particle  D*+           2010.26e-3        83.4e-6
Particle  D*-           2010.26e-3        83.4e-6
Particle  D*0           2006.85e-3  6.5821023e-06
Particle  anti-D*0      2006.85e-3  6.5821023e-06
Particle  D_0*+            2349e-3         221e-3
Particle  D_0*-            2349e-3         221e-3
Particle  D_0*0            2300e-3         274e-3
Particle  anti-D_0*0       2300e-3         274e-3
Particle  D_1+           2423.2e-3          25e-3
Particle  D_1-           2423.2e-3          25e-3
Particle  D_10           2420.8e-3        31.7e-3
Particle  anti-D_10      2420.8e-3        31.7e-3
Particle  D'_1+            2427e-3         384e-3
Particle  D'_1-            2427e-3         384e-3
Particle  D'_10            2427e-3         384e-3
Particle  anti-D'_10       2427e-3         384e-3
Particle  D_2*+          2465.4e-3        46.7e-3
Particle  D_2*-          2465.4e-3        46.7e-3
Particle  D_2*0          2460.7e-3        47.5e-3
Particle  anti-D_2*0     2460.7e-3        47.5e-3
Particle  D(2S)+           2564e-3         135e-3
Particle  D(2S)-           2564e-3         135e-3
Particle  D(2S)0           2564e-3         135e-3
Particle  anti-D(2S)0      2564e-3         135e-3
Particle  D*(2S)+          2623e-3         139e-3
Particle  D*(2S)-          2623e-3         139e-3
Particle  D*(2S)0          2623e-3         139e-3
Particle  anti-D*(2S)0     2623e-3         139e-3
Particle  D_s+          1968.34e-3              0
Particle  D_s-          1968.34e-3              0
Particle  D_s*+          2112.2e-3  6.5821023e-06
Particle  D_s*-          2112.2e-3  6.5821023e-06
Particle  D_s0*+         2317.8e-3  1.0000033e-03
Particle  D_s0*-         2317.8e-3  1.0000033e-03
Particle  D_s1+          2457e-3    1.0000033e-03
Particle  D_s1-          2457e-3    1.0000033e-03
Particle  D'_s1+        2535.11e-3        0.92e-3
Particle  D'_s1-        2535.11e-3        0.92e-3
Particle  D_s2*+         2569.1e-3        16.9e-3
Particle  D_s2*-         2569.1e-3        16.9e-3
Particle  K+            493.677e-3              0
Particle  K-            493.677e-3              0
Particle  K0            497.611e-3              0
Particle  anti-K0       497.611e-3              0
Particle  K_S0          497.611e-3              0
Particle  K_L0          497.611e-3              0
Particle  K*+            891.66e-3        50.8e-3
Particle  K*-            891.66e-3        50.8e-3
Particle  K*0            895.55e-3        47.3e-3
Particle  anti-K*0       895.55e-3        47.3e-3
Particle  pi+           9.57039e-3              0
Particle  pi-           9.57039e-3              0
Particle  pi0          134.9768e-3  7.7254924e-09
Particle  eta           547.862e-3        1.31e-6
Particle  sigma_0           475e-3         550e-3
Particle  rho+           775.11e-3       149.1e-3
Particle  rho-           775.11e-3       149.1e-3
Particle  rho0           775.26e-3       147.8e-3
Particle  omega          782.65e-3        8.49e-3
Particle  eta'           957.78e-3       0.188e-3
Particle  f_0               990e-3          70e-3
Particle  a_0+              980e-3          75e-3
Particle  a_0-              980e-3          75e-3
Particle  a_00              980e-3          75e-3
Particle  phi           019.461e-3       4.249e-3
Particle  h_1              1166e-3         375e-3
Particle  b_1+           1229.5e-3         142e-3
Particle  b_1-           1229.5e-3         142e-3
Particle  b_10           1229.5e-3         142e-3
Particle  a_1+             1230e-3         425e-3
Particle  a_1-             1230e-3         425e-3
Particle  a_10             1230e-3         425e-3
Particle  f_2            1275.5e-3       186.7e-3
Particle  f_1            1281.9e-3        22.7e-3
Particle  eta(2S)          1294e-3          55e-3
Particle  pi(2S)+          1300e-3         400e-3
Particle  pi(2S)-          1300e-3         400e-3
Particle  pi(2S)0          1300e-3         400e-3
Particle  a_2+           1318.6e-3         105e-3
Particle  a_2-           1318.6e-3         105e-3
Particle  a_20           1318.6e-3         105e-3
Particle  f'_0             1350e-3         350e-3
Particle  eta(1405)      1408.8e-3        50.1e-3
Particle  h'_1             1414e-3          90e-3
Particle  f'_1           1426.3e-3        54.5e-3
Particle  omega(2S)        1410e-3         290e-3
Particle  rho(2S)+         1465e-3         400e-3
Particle  rho(2S)-         1465e-3         400e-3
Particle  rho(2S)0         1465e-3         400e-3
Particle  eta(1475)        1475e-3          90e-3
Particle  f_0(1500)        1506e-3         112e-3
Particle  f'_2           1517.4e-3          86e-3
Particle  eta(2)(1645)     1617e-3         181e-3
Particle  omega(1650)      1670e-3         315e-3
Particle  omega(3)(1670)   1667e-3         168e-3
Particle  phi(1680)        1680e-3         150e-3
Particle  rho(3S)+         1720e-3         250e-3
Particle  rho(3S)-         1720e-3         250e-3
Particle  rho(3S)0         1720e-3         250e-3
Particle  f(0)(1710)       1704e-3         123e-3
Particle  phi(3)(1850)     1854e-3          87e-3
Particle  f(2)(1950)       1936e-3         464e-3
Particle  f(2)(2010)       2011e-3         202e-3
Particle  f(4)(2050)       2018e-3         237e-3
Particle  f(2)(2300)       2297e-3         149e-3
Particle  f(2)(2340)       2345e-3         322e-3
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
Alias      phiR        phi
#
Alias f_2R        f_2
#
Decay MyB0
1.000   MyDStar-  MyD_s*+     SVV_HELAMP 0.4904 0.0 0.7204 0.0 0.4904 0.0; #PHOTOS   PHSP
Enddecay
CDecay MyAnti-B0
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
0.942000000   MyD_s+  gamma                                  VSP_PWAVE;
0.058000000   MyD_s+  pi0                                    VSS;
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
