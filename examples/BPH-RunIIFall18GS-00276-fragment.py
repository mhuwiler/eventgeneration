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
Alias      MyPhi phi
ChargeConj MyPhi MyPhi
#
Decay MyB0
0.292    MyDStar-  mu+  nu_mu          PHOTOS HQET2 1.207 0.920 1.406 0.853; # 0.0493
0.292    MyDStar-  e+   nu_e           PHOTOS HQET2 1.207 0.920 1.406 0.853; # 0.0493
0.09     MyDStar-  tau+ nu_tau         ISGW2; # 0.015
0.02     MyDStar-  pi+                 SVS; # 0.00276
0.05     MyDStar-  pi+  pi0            PHSP; # 0.0082
0.003    MyDStar-  pi+  pi+  pi-       PHSP; # 0.0005
0.101    MyDStar-  pi+  pi+  pi-  pi0  PHSP; # 0.176
0.102    MyDStar-  D_s*+               SVV_HELAMP 0.4904 0.0 0.7204 0.0 0.4904 0.0; # 0.0177
0.05     MyDStar-  D_s+                SVS; # 0.0080
Enddecay
CDecay MyAnti-B0
#
Decay MyDStar+
1.000  MyD0  pi+    VSS;
Enddecay
CDecay MyDStar-
#
Decay MyD0
0.60  K_S0  pi+  pi-    PHSP;
0.30  K_S0  K_S0        PHSP;
0.05  pi+   pi-         PHSP;
0.05  MyPhi  K_S0       SVS;
Enddecay
CDecay MyAntiD0
#
Decay MyPhi
1.000   K+   K-   VSS;
Enddecay
CDecay MyPhi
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
        processParameters = cms.vstring('SoftQCD:nonDiffractive = on',
					                    'PTFilter:filter = on', # this turn on the filter
                                        'PTFilter:quarkToFilter = 5', # PDG id of q quark
                                        'PTFilter:scaleToFilter = 1.0'
            ),
        parameterSets = cms.vstring('pythia8CommonSettings',
                                    'pythia8CP5Settings',
                                    'processParameters',
                                    )
    )
)

###### Filters ##########
decayfilter = cms.EDFilter(
    "PythiaDauVFilter",
    verbose         = cms.untracked.int32(1),
    NumberDaughters = cms.untracked.int32(2),
    ParticleID      = cms.untracked.int32(413),  ## DStar+
    DaughterIDs     = cms.untracked.vint32(421,211), ## D0 and pi+
    MinPt           = cms.untracked.vdouble( 1. ,  0.2), ## cuts based on data  cms.untracked.vdouble( 1. ,  0.05)
    MinEta          = cms.untracked.vdouble(-2.5, -2.5), ## cuts based on data  cms.untracked.vdouble(-2.8, -2.8)
    MaxEta          = cms.untracked.vdouble( 2.5,  2.5) ## cuts based on data  cms.untracked.vdouble( 2.8,  2.8)
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter)
