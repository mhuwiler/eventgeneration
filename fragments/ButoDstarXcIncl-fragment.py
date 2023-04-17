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
            list_forced_decays = cms.vstring('MyB0','MyAnti-B0'),        
            operates_on_particles = cms.vint32(),    
            convertPythiaCodes = cms.untracked.bool(False),
            user_decay_embedded= cms.vstring(
"""
Alias             MyD*-       D*-
Alias             MyD*+       D*+
ChargeConj        MyD*+       MyD*-


Alias             Myanti-D0   anti-D0
Alias             MyD0        D0
ChargeConj        MyD0        Myanti-D0


Alias             MyD_s+      D_s+
Alias             MyD_s-      D_s-
ChargeConj        MyD_s+      MyD_s-

Alias             MyD_s*+      D_s*+
Alias             MyD_s*-      D_s*-
ChargeConj        MyD_s*+      MyD_s*-


Alias      MyD_0*+         D_0*+
Alias      MyD_0*-         D_0*-
ChargeConj MyD_0*+         MyD_0*-

Alias      MyD_0*0         D_0*0
Alias      MyAntiD_0*0     anti-D_0*0
ChargeConj MyD_0*0         MyAntiD_0*0



Alias      MyD'_10         D'_10
Alias      MyAntiD'_10     anti-D'_10
ChargeConj MyD'_10         MyAntiD'_10

Alias      MyD_10         D_10
Alias      MyAntiD_10     anti-D_10
ChargeConj MyD_10         MyAntiD_10

Alias      MyD_2*0         D_2*0
Alias      MyAntiD_2*0     anti-D_2*0
ChargeConj MyD_2*0         MyAntiD_2*0


Alias      Mytau+         tau+
Alias      Mytau-         tau-
ChargeConj Mytau+         Mytau-

# ---------------
# DECAY OF THE B+
# ---------------
Decay B+sig
0.0006   MyAntiD'_10  MyD_s+                     SVS;
0.0012   MyAntiD'_10  MyD_s*+                    SVV_HELAMP 0.48 0.0 0.734 0.0 0.48 0.0;
0.0012   MyAntiD_10   MyD_s+                     SVS;
0.0024   MyAntiD_10   MyD_s*+                    SVV_HELAMP 0.48 0.0 0.734 0.0 0.48 0.0;
0.0042   MyAntiD_2*0  MyD_s+                     STS;
0.0040   MyAntiD_2*0  MyD_s*+                    PHSP;
Enddecay
CDecay B-sig

# ---------------
# DECAY OF THE D*-
# ---------------
Decay MyD*-
1.000        Myanti-D0 pi-                    VSS;
Enddecay
CDecay MyD*+
#
Decay Myanti-D0
1.000        K+        pi-                    PHSP;
Enddecay
CDecay MyD0


# -----------------
# DECAY OF THE DS+-
# -----------------

Decay MyD_s+
 1 Mytau+      nu_tau                              PHOTOS   SLN; 
Enddecay
CDecay MyD_s-


Decay MyD_s*+
0.942000000 MyD_s+    gamma                                   VSP_PWAVE; #[Reconstructed PDG2011]
0.058000000 MyD_s+    pi0                                     VSS; #[Reconstructed PDG2011]
Enddecay
CDecay MyD_s*-

Decay MyD_0*+ 
0.04     MyD*+ pi0 pi0                     PHOTOS PHSP;
0.08     MyD*+ pi+ pi-                     PHOTOS PHSP;
Enddecay
CDecay MyD_0*-

Decay MyD_0*0
0.08    MyD*+ pi- pi0                      PHOTOS PHSP;
Enddecay
CDecay MyAntiD_0*0

Decay MyD'_10
0.500    MyD*+ pi-                         PHOTOS VVS_PWAVE  1.0 0.0 0.0 0.0 0.0 0.0;
Enddecay
CDecay MyAntiD'_10

Decay MyD_10
0.400    MyD*+ pi-                         PHOTOS VVS_PWAVE  0.0 0.0 0.0 0.0 1.0 0.0;
0.0312    MyD_0*+ pi-                      PHOTOS PHSP;
0.0104    MyD_0*0 pi0                      PHSP;
Enddecay
CDecay MyAntiD_10

Decay MyD_2*0
0.173    MyD*+ pi-                         PHOTOS TVS_PWAVE  0.0 0.0 1.0 0.0 0.0 0.0;
0.0176    MyD_0*+ pi-                      PHOTOS PHSP;
0.0059    MyD_0*0 pi0                      PHSP;
0.008     MyD*+ pi- pi0                    PHOTOS PHSP;
Enddecay
CDecay MyAntiD_2*0


Decay Mytau-
  1.00      mu-    anti-nu_mu nu_tau        PHOTOS TAULNUNU;
Enddecay
CDecay Mytau+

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
    MotherIDs       = cms.untracked.vint32([521, -521]), 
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
    MotherIDs       = cms.untracked.vint32([521, -521]), 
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
