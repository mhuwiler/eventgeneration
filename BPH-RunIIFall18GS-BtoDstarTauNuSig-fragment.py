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
            operates_on_particles = cms.vint32(511, -511),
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
Alias      MyTau-      tau-
Alias      MyTau+      tau+
ChargeConj MyTau+      MyTau-
#
Decay MyB0
1.000   MyDStar-  MyTau+  nu_tau     PHOTOS ISGW2; #PHOTOS   PHSP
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
Decay MyTau-
0.1082 TAUOLA 3;
0.2519 TAUOLA 4; # 0.2549 - 0.003
0.179 TAUOLA 5; 
0.00696 TAUOLA 6; 
0.012 TAUOLA 7; 
0.0449 TAUOLA 8; 
0.0104 TAUOLA 9; 
0.001 TAUOLA 10; 
0.000827 TAUOLA 11; 
0.000163 TAUOLA 12; 
0.000195 TAUOLA 13; 
0.001435 TAUOLA 14; 
0.00155 TAUOLA 15;
0.0015 TAUOLA 16; 
0.00065 TAUOLA 17; 
0.00345 TAUOLA 18; 
0.00382 TAUOLA 19; 
0.00139 TAUOLA 20; 
0.0013 TAUOLA 21; 
0.001486 TAUOLA 22; 
Enddecay
CDecay MyTau+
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
    NumberDaughters = cms.untracked.int32(3),
    ParticleID      = cms.untracked.int32(511),  
    ChargeConjugation  = cms.untracked.bool(True),
    DaughterIDs     = cms.untracked.vint32(-413, -15, 16), #Dstar tau and nu
    MinPt           = cms.untracked.vdouble(0.5, 0.5, 0.1), 
    MinEta          = cms.untracked.vdouble(-2.8, -2.8, -2.8), 
    MaxEta          = cms.untracked.vdouble(2.8, 2.8, 2.8) 
)

triggerfilter = cms.EDFilter("MCSingleParticleFilter",
    ParticleID = cms.untracked.vint32(13, -13),
    MinPt = cms.untracked.vdouble(6., 6.),
    MinEta = cms.untracked.vdouble(-1.5, -1.5), # put 1.5
    MaxEta = cms.untracked.vdouble(1.5, 1.5),  
    Status = cms.untracked.vint32(1, 1)
)

triggerMuFilter = cms.EDFilter("PythiaProbeFilter",
    ParticleID = cms.untracked.int32(-13),
    GandMomID = cms.untracked.int32(511), 
    MomID = cms.untracked.int32(-15), 
    NumberOfSisters = cms.untracked.int32(2), 
    MinPt = cms.untracked.double(6.),
    MinEta = cms.untracked.double(-1.5), # put 1.5
    MaxEta = cms.untracked.double(1.5),  
    Status = cms.untracked.int32(1), 
    ChargeConjugation = cms.untracked.bool(True)
)

taudaugtherfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(-15), 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([211, -211, 211]), 
    MinPt           = cms.untracked.double( 1.),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.5, 0.5]), # TODO: check
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    # TODO: check
    DaughterMinEtas = cms.untracked.vdouble([-2.52, -2.52, -2.52]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.52, 2.52, 2.52]),
)

kaonfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(421), #413 421 # The D0 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([321, -211]), # K pi pi 
    MinPt           = cms.untracked.double(0.5),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.5]), # TODO: check
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    # TODO: check
    DaughterMinEtas = cms.untracked.vdouble([-2.52, -2.52]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.52, 2.52]),
)

pionfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(413), #413 421 # The D0 
    MotherIDs       = cms.untracked.vint32([511]), 
    DaughterIDs     = cms.untracked.vint32([421, -211]), # D0 pi pi 
    MinPt           = cms.untracked.double(0.5),
    MinEta          = cms.untracked.double(-3.),
    MaxEta          = cms.untracked.double( 3.),
    DaughterMinPts  = cms.untracked.vdouble([0.5, 0.5]), # TODO: check
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    # TODO: check
    DaughterMinEtas = cms.untracked.vdouble([-2.52, -2.52]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.52, 2.52]),
)
    

ProductionFilterSequence = cms.Sequence(generator*decayfilter*triggerfilter*kaonfilter*pionfilter) #generator*decayfilter*triggerfilter*taudaugtherfilter*kaonfilter*pionfilter
