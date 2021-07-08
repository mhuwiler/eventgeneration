import FWCore.ParameterSet.Config as cms
from Configuration.Generator.Pythia8CommonSettings_cfi import *
from Configuration.Generator.MCTunes2017.PythiaCP5Settings_cfi import *
from GeneratorInterface.EvtGenInterface.EvtGenSetting_cff import *

mygenerator = cms.EDFilter("Pythia8GeneratorFilter",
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
Alias      MyTau-      tau-
Alias      MyTau+      tau+
ChargeConj MyTau+      MyTau-
#
Decay MyB0
1.000   MyDStar-  MyTau+  nu_tau     ISGW2; #PHOTOS   PHSP
Enddecay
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
Decay MyTau-
1.000  pi- pi+ pi- nu_tau  PHSP;
Enddecay
CDecay MyTau+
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
        processParameters = cms.vstring('HardQCD:hardbbbar = on',
                                        #'SoftQCD:nonDiffractive = on',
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
# gen, sim, digi-reco 
from GeneratorInterface.Core.ExternalGeneratorFilter import ExternalGeneratorFilter
generator = ExternalGeneratorFilter(mygenerator)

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

decayfilter_test1 = cms.EDFilter(
    "PythiaDauVFilter",
    verbose         = cms.untracked.int32(1),
    NumberDaughters = cms.untracked.int32(3),
    ParticleID      = cms.untracked.int32(511),  
    ChargeConjugation  = cms.untracked.bool(True),
    DaughterIDs     = cms.untracked.vint32(-413, -15, 16), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(0.2, 0.2, 0.2), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-9999, -9999, -9999), ## cuts based on data
    MaxEta          = cms.untracked.vdouble( 9999,  9999,  9999) ## cuts based on data
)

decayfilter_test2 = cms.EDFilter(
    "PythiaDauVFilter",
    verbose         = cms.untracked.int32(1),
    NumberDaughters = cms.untracked.int32(3),
    ParticleID      = cms.untracked.int32(-511),  
    DaughterIDs     = cms.untracked.vint32(413, 15, -16), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(0.2, 0.2, 0.2), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-9999, -9999, -9999), ## cuts based on data
    MaxEta          = cms.untracked.vdouble( 9999,  9999, 9999) ## cuts based on data
)

filter2 = cms.EDFilter("MCSingleParticleFilter",
    MaxEta = cms.untracked.vdouble(2.5),
    Status = cms.untracked.vint32(1),
    MinEta = cms.untracked.vdouble(-2.5),
    MinPt = cms.untracked.vdouble(5.),
    ParticleID = cms.untracked.vint32(13),
    ChargeConjugation  = cms.untracked.bool(True),
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter_test1*filter2)
