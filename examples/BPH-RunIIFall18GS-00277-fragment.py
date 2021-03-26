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
            list_forced_decays = cms.vstring('MyB+','MyB-'),        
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
#
Alias      MyB+   B+
Alias      MyB-   B-
ChargeConj MyB-   MyB+ 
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
Decay MyB+
0.07 MyDStar-  pi+  pi+  pi0         PHSP; # 0.00150 
0.12 MyDStar-  pi+  pi+  pi+  pi-    PHSP; # 0.00260
0.06 MyDStar-  pi+  pi+              PHSP; # 0.00135
0.30 MyDStar-  pi+  mu+   nu_mu      PHOTOS   GOITY_ROBERTS; # 0.00610
0.15 MyDStar-  pi+  tau+  nu_tau     PHOTOS   PHSP; # re-did to 0.00300 and ISGW2 
0.30 MyDStar-  pi+  e+    nu_e       PHOTOS   GOITY_ROBERTS; # 0.00610
Enddecay
CDecay MyB-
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
0.05  MyPhi K_S0        SVS;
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
    MinPt           = cms.untracked.vdouble( 1. ,  0.05), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble( 2.8,  2.8) ## cuts based on data
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter)
