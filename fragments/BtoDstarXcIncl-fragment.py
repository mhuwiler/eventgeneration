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
        EvtGen2 = cms.untracked.PSet(
            decay_table = cms.string('DECAY_BELLE2_ADAPTED.DEC'),
            particle_property_file = cms.FileInPath('evt.pdl'),
            list_forced_decays = cms.vstring('MyB0','MyAnti-B0'),        
            operates_on_particles = cms.vint32(),    
            convertPythiaCodes = cms.untracked.bool(False),
            user_decay_embedded= cms.vstring(
"""
#
# Particles updated from PDG2018 https://journals.aps.org/prd/abstract/10.1103/PhysRevD.98.030001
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
Decay MyB0
0.0015           MyDstar-       D_s*(2317)+   SVS;                                                           
0.0071           MyDstar-       D_s*(2457)+   SVV_HELAMP 0.620 -0.046 0.760 0.0 0.195 0.108;                 
0.0005           MyDstar-       D_s*(2536)+   SVV_HELAMP 0.620 -0.046 0.760 0.0 0.195 0.108;     
0.000316         MyD'_1-         MyD_s+          SVS;                                                        
0.000484         D'_1-         D_s*+         SVV_HELAMP 0.48 0.0 0.734 0.0 0.48 0.0;               
0.000010         D'_1-         D_s*(2317)+   SVS;                                                        
0.000047         D'_1-         D_s*(2457)+   SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;                         
0.000003         D'_1-         D_s*(2536)+   SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;        
0.001            D_1-          D_s+          SVS;                                    
0.000847         D_1-          D_s*+         SVV_HELAMP 0.48 0.0 0.734 0.0 0.48 0.0;                
0.00003          D_1-          D_s*(2317)+   SVS;                                                        
0.000148         D_1-          D_s*(2457)+   SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;                         
0.000010         D_1-          D_s*(2536)+   SVV_HELAMP 1.0 0.0 1.0 0.0 1.0 0.0;           
0.000051         D_2*-         D_s+          STS;                                                        
0.000083         D_2*-         D_s*+         PHSP;                                                       
0.000002         D_2*-         D_s*(2317)+   STS;                                                        
0.000007         D_2*-         D_s*(2457)+   PHSP;                                                       
0.000001         D_2*-         D_s*(2536)+   PHSP;          
0.000126         MyDstar-     pi0         D_s+           PHSP;                                            
0.000094         MyDstar-     pi0         D_s*+          PHSP;
0.000004         MyDstar-     pi0         D_s*(2317)+    PHSP;
0.000019         MyDstar-     pi0         D_s*(2457)+    PHSP;
0.000001         MyDstar-     pi0         D_s*(2536)+    PHSP;
nddecay
CDecay MyAnti-B0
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
End
"""
            )
        ),
        parameterSets = cms.vstring('EvtGen2') #EvtGen2 #EvtGen130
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
    MotherIDs       = cms.untracked.vint32([511]), 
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
    MotherIDs       = cms.untracked.vint32([511]), 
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
