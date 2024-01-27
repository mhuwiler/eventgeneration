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
Alias      MyD_s+      D_s+
Alias      MyD_s-      D_s- 
ChargeConj MyD_s-      MyD_s+
#
Alias      OtherD0        D0
Alias      OtherAntiD0    anti-D0
ChargeConj OtherAntiD0    OtherD0
#
Alias       MyK*-       K*-
Alias       MyK*+       K*+
ChargeConj       MyK*-       MyK*+
#
Alias       MyK_S0       K_S0
Alias       MyK_L0       K_L0
#
Alias       MyAnti-K0       anti-K0
Alias       MyK0       K0
ChargeConj       MyAnti-K0       MyK0
#
Alias      phiR        phi
#
Alias f_2R        f_2
#
Alias       myK_S0       K_S0
#
Alias       myeta       eta
#
Alias       myeta'       eta'
#
Alias       myrho0       rho0
#
Alias       myomega       omega
#
Alias       mya_1+       a_1+
Alias       mya_1-       a_1-
ChargeConj       mya_1+       mya_1-
#
Alias       myrho+       rho+
Alias       myrho-       rho-
ChargeConj       myrho+       myrho-
#
Alias       myanti-K*0       anti-K*0
Alias       myK*0       K*0
ChargeConj       myanti-K*0       myK*0
#
Alias       myanti-K0       anti-K0
Alias       myK0       K0
ChargeConj       myanti-K0       myK0
#
Alias       myK_L0       K_L0
#
Alias       myK_1-       K_1-
Alias       myK_1+       K_1+
ChargeConj       myK_1-       myK_1+
#
Alias       myK*-       K*-
Alias       myK*+       K*+
ChargeConj       myK*-       myK*+
#
Alias       myanti-K_10       anti-K_10
Alias       myK_10       K_10
ChargeConj       myanti-K_10       myK_10
#
Alias       myphi       phi
#
Decay MyB0
0.002500000   MyDStar-  OtherD0   MyK*+     PHOTOS PHSP; # Br: (2.5 +/- 0.2)e-3
0.010600000   MyDStar-  D*0  K+       PHOTOS PHSP; #[BF update - PG 09/2020]   PHOTOS PHSP; # Br: (1.06 +/- 0.09)e-2
Enddecay
CDecay MyAnti-B0
#
Decay MyK*-
0.6657    MyAnti-K0  pi-     VSS   ;
0.3323   K-  pi0     VSS   ;
Enddecay
CDecay MyK*+
#
Decay MyAnti-K0
0.5    myK_L0     PHSP   ;
0.5    myK_S0     PHSP   ;
Enddecay
CDecay MyK0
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
Decay OtherD0
0.0389   K-  pi+     PHSP   ;
0.00429    myK_S0   myeta     PHSP   ;
0.0093    myK_S0   myeta'     PHSP   ;
0.0111    myomega   myK_S0     SVS   ;
0.078    mya_1+  K-     SVS   ;
0.0158    myanti-K*0   myrho0     SVV_HELAMP   1.0   0.0   1.0   0.0   1.0   0.0;
0.011    myanti-K*0   myomega     SVV_HELAMP   1.0   0.0   1.0   0.0   1.0   0.0;
0.139   K-  pi+  pi0     D_DALITZ   ;
0.016    myK_1-  pi+     SVS   ;
0.006505987    myanti-K_10  pi0     SVS   ;
0.0294    myK_S0  pi+  pi-     D_DALITZ   ;
0.024    myanti-K*0  pi+  pi-     PHSP   ;
0.005305586   K-  pi+   myrho0     PHSP   ;
0.019   K-  pi+   myomega     PHSP   ;
0.009163361   K-  pi+   myeta     PHSP   ;
0.0075   K-  pi+   myeta'     PHSP   ;
0.0133   K-  pi+  pi+  pi-     PHSP   ;
0.054    myK_S0  pi+  pi-  pi0     PHSP   ;
0.0028    myK_S0  pi+  pi-  pi+  pi-     PHSP   ;
0.002034266    myphi   myK_S0     SVS   ;
0.00243   K+  K-  pi+  pi-     PHSP   ;
0.00562   pi+  pi+  pi-  pi-     PHSP   ;
0.019    myanti-K*0  pi+  pi-  pi0     PHSP   ;
0.0031   K+  K-  pi+  pi-  pi0     PHSP   ;
0.0056    myK_S0   myeta  pi0     PHSP   ;
0.0026    myK_S0  K+  pi-     PHSP   ;
0.0035    myK_S0  K-  pi+     PHSP   ;
Enddecay
CDecay OtherAntiD0
#
End
"""
            )
        ),
        parameterSets = cms.vstring('EvtGen130') #EvtGen2 #EvtGen130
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

decayfilter = cms.EDFilter(
    "PythiaDauVFilter",
    verbose         = cms.untracked.int32(1),
    NumberDaughters = cms.untracked.int32(2),
    ParticleID      = cms.untracked.int32(511),  
    ChargeConjugation  = cms.untracked.bool(True),
    DaughterIDs     = cms.untracked.vint32(-413, -421, 323), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(4.5, 1., 0.5), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble(2.8, 2.8, 2.8) ## cuts based on data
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
    

# Froced Br: "ButoDstarDKstar": [1.31e-2, 0.9e-3]

ProductionFilterSequence = cms.Sequence(generator*triggerfilter*D0daughterfilter*Dstardaughterfilter)
