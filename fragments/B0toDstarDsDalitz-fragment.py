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
Alias           MyD_s+          D_s+
Alias           MyD_s-          D_s-
ChargeConj      MyD_s+          MyD_s-
#
Alias           Mya1+           a_1+
Alias           Mya1-           a_1-
ChargeConj      Mya1+           Mya1-
#
Alias           Myf0            f_0
ChargeConj      Myf0            Myf0
#
Alias phiR        phi
#
Decay MyB0
1.000   MyDStar-  MyD_s+     SVS; #PHOTOS   PHSP
Enddecay
CDecay MyAnti-B0
#
Decay MyD_s+
 0.053800000   K+  K-  pi+                                  D_DALITZ; # [PDG2021]
 0.006600000   K+  pi+  pi-                                 D_DALITZ;
 0.010900000   pi+  pi+  pi-                                D_DALITZ; 
 0.000209000   K+  K+  K-                                   PHSP; # [PDG2019] - subtract contribution from phi K-
 0.000127000   K+  K+  pi-                                  PHSP;

 0.022037000   phiR  pi+                                    SVS; # [PDG2019 - scaled down to remove modes included in Dalitz models] - phiR is "fake" resonance to prevent double counting of K+ K- pi+ and pi+ pi+ pi-
 0.084000000   phi  rho+                                    SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0; # [PDG2019]
 0.007623000   phi  pi+  pi0                                PHSP;
 0.012100000   phi  pi+  pi-  pi+                           PHSP; # [PDG2019]
 0.003811000   phi  pi+  pi0  pi0                           PHSP;
 0.017000000   eta  pi+                                     PHSP; # [PDG2019]
 0.089000000   rho+  eta                                    SVS; # [PDG2019]
Enddecay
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
Decay Mya1+
 1.00           rho0    pi+                     VVS_PWAVE 1.0 0.0 0.0 0.0 0.0 0.0;
Enddecay
CDecay Mya1-
#
Decay Myf0
 1.000          pi+     pi-                     PHSP;
Enddecay
#
Decay phiR # Created by E. R. Oxford, 03/2020
0.094374000   rho+  pi-                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho0  pi0                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho-  pi+                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.017049000   pi+  pi-  pi0                                PHSP;
0.670337000   K_L0  K_S0                                   VSS;
0.025651000   eta  gamma                                   VSP_PWAVE;
0.000631000   Myf0  gamma                                   PHSP;
0.000092000   omega  pi0                                   PHSP;
0.000008000   pi+  pi-  pi+  pi-                           PHSP;
0.000225000   eta  e+  e-                                  PHOTOS PHSP;
0.000022000   pi0  e+  e-                                  PHOTOS PHSP;
Enddecay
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
    DaughterIDs     = cms.untracked.vint32(-413, 431), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(4.5, 1.), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble(2.8, 2.8) ## cuts based on data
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
    

ProductionFilterSequence = cms.Sequence(generator*triggerfilter*decayfilter*D0daughterfilter*Dstardaughterfilter)
