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
            decay_table = cms.string('DECAY_BELLE2_ADAPTED.DEC'),
            particle_property_file = cms.FileInPath('evt.pdl'),
            list_forced_decays = cms.vstring('MyB_s0','MyAnti-B_s0'),        
            operates_on_particles = cms.vint32(),    
            convertPythiaCodes = cms.untracked.bool(False),
            user_decay_embedded= cms.vstring(
"""
#
Alias      MyB_s0        B_s0
Alias      MyAnti-B_s0   anti-B_s0
ChargeConj MyB_s0        MyAnti-B_s0 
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
Alias           MyD_1-          D_1-
Alias           MyD_1+          D_1+
ChargeConj      MyD_1-          MyD_1+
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
# Updated from Belle II dec file (Mar. 2023)
Decay MyB_s0
0.015000000   D_s*-  MyDstar+  anti-K0                               PHSP; # LHCb uses K0bar 
0.005000000   D_s-  MyDstar+  anti-K0                                PHSP;
0.003000000   D_s*-  MyDstar+  anti-K*0                              PHSP;
0.002500000   D_s-  MyDstar+  anti-K*0                               PHSP;

# b --> c  (d c=)
#                Sum = 1.36%
0.001700000   MyDstar-  D_s+                                    SVS; # check from where it comes
0.001700000   D_s*+  MyDstar-                                   SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

# fkw 4/38/00 more popping at the lower vertex
#             but with upper vertex cabbibo suppressed.
0.000700000   MyDstar+  D-  anti-K0                             PHSP;
0.000700000   MyDstar+  anti-D0  K-                             PHSP;
0.000300000   MyDstar+  D-  pi0  anti-K0                        PHSP;
0.000700000   MyDstar+  anti-D0  pi-  anti-K0                   PHSP;
0.000300000   MyDstar+  D-  pi+  K-                             PHSP;
0.000700000   MyDstar+  anti-D0  pi0  K-                        PHSP;
#Added from LHCb fragment Bs_DstDsX,Ds2Xa1=TightCut.dec
0.005           D_s0*+   MyDstar-       anti-K0         PHSP;
0.005           D_s1+    MyDstar-       anti-K0         PHSP;
0.001           D'_s+    MyDstar-       anti-K0         PHSP;
0.002           D_s0*+   MyDstar-       Myanti-K*0      PHSP;
0.002           D_s1+    MyDstar-       Myanti-K*0      PHSP;
0.0005          D'_s+    MyDstar-       Myanti-K*0      PHSP;
0.006           D_s+          MyD_1-          anti-K0         PHSP;
0.003           D_s+          MyD_1-          Myanti-K*0      PHSP;
0.015           D_s*+         MyD_1-          anti-K0         PHSP;
0.004           D_s*+         MyD_1-          Myanti-K*0      PHSP;
Enddecay
CDecay MyAnti-B_s0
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
ecay MyD_1-
 1.000          MyDstar-       pi0             VVS_PWAVE  0.0 0.0 0.0 0.0 1.0 0.0;
Enddecay
CDecay MyD_1+
#
End
"""
            )
        ),
        parameterSets = cms.vstring('EvtGen2') #EvtGen130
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
