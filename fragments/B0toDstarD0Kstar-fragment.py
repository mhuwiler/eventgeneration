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
    MinPt = cms.untracked.vdouble(8., 8.),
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

ProductionFilterSequence = cms.Sequence(generator*triggerfilter*decayfilter*D0daughterfilter*Dstardaughterfilter)
