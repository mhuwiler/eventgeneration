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
Alias      MyD+      D+
Alias      MyD-      D- 
ChargeConj MyD-      MyD+
#
Alias      phiR        phi
#
Alias f_2R        f_2
#
Decay MyB0
0.000305000   MyDStar-  MyD+                                      SSD_CP dm 0.0 1.0 minusTwoBeta 1.0 0.0 1.0 0.0; #[w/CPV - BO 09/2017] # BR (6.1 +/- 1.5)e-4
0.000305000   MyDStar+  MyD-                                      SSD_CP dm 0.0 1.0 minusTwoBeta 1.0 0.0 1.0 0.0; #[w/CPV - BO 09/2017] # Split in two 
0.000795530   MyDStar-  D*+                                     SVV_CP beta dm 1 0.56 0.0 0.96 0.0 0.47 0.0;    #[BF update - PG 09/2020] # Br (8.0 +/- 0.6)e-4
Enddecay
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
# Updated from Belle II dec file (Jul. 2023)
#############################################
#                                           #
#                      D-                   #
#                                           #
#############################################
Decay MyD-
###############################################################
# Semi-leptonic modes
###############################################################
# PDG2020: BF(X e- anti-nu_e) = (16.07 \pm 0.30)%
# sum of next 11 lines: 16.250%
0.054000000   K*0  e-  anti-nu_e                           PHOTOS ISGW2; # [PDG2019]
0.087300000   K0   e-  anti-nu_e                           PHOTOS ISGW2; # [PDG2019]
0.000000000   K_10  e-  anti-nu_e                          PHOTOS ISGW2; # Removed 02/2020
0.000000000   K_2*0  e-  anti-nu_e                         PHOTOS ISGW2; # Removed 02/2020
0.003720000   pi0  e-  anti-nu_e                           PHOTOS ISGW2; # [PDG2019]
0.001110000   eta  e-  anti-nu_e                           PHOTOS ISGW2; # [PDG2019]
0.000200000   eta'  e-  anti-nu_e                          PHOTOS ISGW2; # [PDG2019]
0.002180000   rho0  e-  anti-nu_e                          PHOTOS ISGW2; # [PDG2019]
0.001690000   omega  e-  anti-nu_e                         PHOTOS ISGW2; # [PDG2019]
0.007000000   K+  pi-  e-  anti-nu_e                       PHOTOS PHSP; # [PDG2019]
0.003500000   K0  pi0  e-  anti-nu_e                       PHOTOS PHSP; # half of K+ pi- e- anti-nu_e, best estimate

# PDG2020: BF(X mu- anti-nu_mu) = (17.6 \pm 3.2)%
# sum of next 11 lines: 15.385%
0.052700000   K*0  mu-  anti-nu_mu                         PHOTOS ISGW2; # [PDG2019]
0.087600000   K0   mu-  anti-nu_mu                         PHOTOS ISGW2; # [PDG2019]
0.000000000   K_10  mu-  anti-nu_mu                        PHOTOS ISGW2; # Removed 02/2020
0.000000000   K_2*0  mu-  anti-nu_mu                       PHOTOS ISGW2; # Removed 02/2020
0.003500000   pi0  mu-  anti-nu_mu                         PHOTOS ISGW2; # [PDG2019]
0.001110000   eta  mu-  anti-nu_mu                         PHOTOS ISGW2; # set equal to eta e- anti-nu_e, best estimate
0.000200000   eta'  mu-  anti-nu_mu                        PHOTOS ISGW2; # set equal to eta' e+ nu_e, best estimate
0.002400000   rho0  mu-  anti-nu_mu                        PHOTOS ISGW2; # [PDG2019]
0.001690000   omega  mu-  anti-nu_mu                       PHOTOS ISGW2; # set equal to omega e- anti-nu_e, best estimate
0.001900000   K+  pi-  mu-  anti-nu_mu                     PHOTOS PHSP; # [PDG2019]
0.000950000   K0  pi0  mu-  anti-nu_mu                     PHOTOS PHSP; # half of K+ pi- mu- anti-nu_e, best estimate

###############################################################
# Leptonic modes
###############################################################
0.000374000   mu-  anti-nu_mu                              PHOTOS SLN; # [PDG2019]
0.001000000   tau-  anti-nu_tau                            PHOTOS SLN; # [PDG2019, < 0.0012; theory: 2.76*BF_(D -> mu nu_mu) = 2.67*0.00374=0.001]

###############################################################
# Hadronic modes with K or K Kbar K
###############################################################
0.015620000   K_S0  pi-                                    PHSP; # [PDG2019]
0.014600000   K_L0  pi-                                    PHSP; # [PDG2019]
#$ forbid_pythia()
0.000000000   K0  pi-                                      PHSP;

0.025951000   a_1-  K_S0                                   SVS;
0.025951000   a_1-  K_L0                                   SVS;
#$ forbid_pythia()
0.000000000   a_1-  K0                                     SVS;

0.027091000   K'_10  pi-                                   SVS;
0.013388000   K*0  rho-                                    SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0;

# the Dalitz mode below includes K*(892)0 pi-, K*(1430)0 pi-, and K*(1680)0 pi- resonances.
0.093800000   K+  pi-  pi-                                 D_DALITZ; # [PDG2019]

# the Dalitz mode below includes K0 rho-, and K*(892)0 pi- resonances.
0.073600000   K_S0  pi-  pi0                               D_DALITZ; # [PDG2019]
0.073600000   K_L0  pi-  pi0                               D_DALITZ; # copied K_S0 pi- pi0, best estimate
#$ forbid_pythia()
0.000000000   K0  pi-  pi0                                 D_DALITZ;

0.001248000   K_S0  rho0  pi-                              PHSP;
0.001248000   K_L0  rho0  pi-                              PHSP;
#$ forbid_pythia()
0.000000000   K0  rho0  pi-                                PHSP;

0.001925500   K_S0  omega  pi-                             PHSP;
0.001925500   K_L0  omega  pi-                             PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  omega  pi-                          PHSP;

0.008018000   K+  rho-  pi-                                PHSP; # Not included in PDG, adjusted to balance other changes 06/2021
0.009274000   K*+  pi-  pi-                                PHSP;
0.047188000   K*0  pi-  pi0                                PHSP;

0.001102000   K*0  rho0  pi-                               PHSP;
0.003851000   K*0  omega  pi-                              PHSP;

0.000000000   K+  pi-  pi-  pi0                            PHSP; # Zeroed out 06/2021 - all coming from resonances

0.002473000   K_S0  pi+  pi-  pi-                          PHSP;
0.002473000   K_L0  pi+  pi-  pi-                          PHSP; # copied K_S0 pi+ pi- pi-, best estimate
#$ forbid_pythia()
0.000000000   K0  pi+  pi-  pi-                            PHSP;

0.013100000   K_S0  eta  pi-                               PHSP; # [New mode added - PDG2021]
0.013100000   K_L0  eta  pi-                               PHSP; # [New mode added] - copied K_S0 eta' pi+, best estimate
#$ forbid_pythia()
0.000000000   K0  eta  pi-                                 PHSP;

0.001900000   K_S0  eta'  pi-                              PHSP; # [New mode added - PDG2019]
0.001900000   K_L0  eta'  pi-                              PHSP; # [New mode added] - copied K_S0 eta' pi-, best estimate
#$ forbid_pythia()
0.000000000   K0  eta'  pi-                                PHSP;

# Modes not in PDG, commented out for now [EO 06/2021]
#0.0100   K*0 eta  pi-                    PHSP;
#0.0100   K*+ rho-  pi-                   PHSP;
#0.0188   K0  pi-  pi0   pi0              PHSP;

0.000400000   K+  pi+  pi-  pi-  pi-                       PHSP; # [PDG2019 - note error on non-resonant mode is relatively large, +/- 0.00029]
0.001720000   K+  rho0  pi-  pi-                           PHSP; # [PDG2019]
0.003851000   K+  pi-  pi-  pi0  pi0                       PHSP;
0.006701000   K0  pi+  pi-  pi-  pi0                       PHSP;
0.002696000   K0  pi-  pi0  pi0  pi0                       PHSP;

0.002540000   K_S0  K_S0  K-                               PHSP; # [PDG2019]
0.002540000   K_L0  K_L0  K-                               PHSP; # copied K_S0 K_S0 K-, best estimate
#$ forbid_pythia()
0.000000000   K0  K0  K-                                   PHSP;

0.000240000   K_S0  K+  K-  pi-                            PHSP; # [PDG2019]
0.000240000   K_L0  K+  K-  pi-                            PHSP; # copied K_S0 K+ K- pi-, best estimate
#$ forbid_pythia()
0.000000000   K0  K+  K-  pi-                              PHSP;

0.009300000   K*0  a_1-                                    SVV_HELAMP  1.0 0.0 1.0 0.0 1.0 0.0; # TODO: fix 

###############################################################
# Hadronic modes without K's
# Note: some resonances may decay to modes containing K's
###############################################################
0.001247000   pi-  pi0                                     PHSP; # [PDG2019]

# the Dalitz model below includes rho pi, sigma(500) pi, f_0 pi, f_2(1270) pi,
#  f_0(1370) pi, and rho(1450) pi resonances (PRL 86, 770 (2001))
0.003270000   pi+  pi-  pi-                                D_DALITZ; # [PDG2019 - Dalitz model added]
0.004700000   pi-  pi0  pi0                                PHSP; # [PDG2019]
0.011600000   pi+  pi-  pi-  pi0                           PHSP; # [PDG2019]
0.003851000   pi-  pi0  pi0  pi0                           PHSP;
0.001660000   pi+  pi+  pi-  pi-  pi-                      PHSP; # [PDG2019]

0.003770000   eta  pi-                                     PHSP; # [PDG2019]
0.002050000   eta  pi-  pi0                                PHSP; # [PDG2021]
0.020000000   eta  pi+  pi-  pi-                           PHSP;
0.010000000   eta  pi-  pi0  pi0                           PHSP;
0.020000000   eta  pi+  pi-  pi-  pi0                      PHSP;
0.010000000   eta  pi-  pi0  pi0  pi0                      PHSP;
0.004000000   eta  pi+  pi+  pi-  pi-  pi-                 PHSP;
0.002000000   eta  pi+  pi-  pi-  pi0  pi0                 PHSP;
0.002000000   eta  pi-  pi0  pi0  pi0  pi0                 PHSP;

0.004970000   eta'  pi-                                    PHSP; # [PDG2019]
0.001600000   eta'  pi-  pi0                               PHSP; # [PDG2019]

0.002760000   phiR  pi-                                    SVS; # phiR is 'fake' resonance to prevent double counting of K+ K- pi+ and pi+ pi+ pi-

0.000280000   omega  pi-                                   SVS; # [New mode added - PDG2019]
0.003900000   omega  pi-  pi0                              PHSP; # [New mode added - PDG2021]

###############################################################
# Hadronic modes with a KKbar pair
###############################################################
0.003040000   K_S0  K-                                     PHSP; # [PDG2021]
0.003120000   K_L0  K-                                     PHSP; # [PDG2021]
#$ forbid_pythia()
0.000000000   K0  K-                                       PHSP;

0.001273000   K*0R  K-                                     SVS; # K*0R is 'fake' resonance that forces K*0 -> K0 pi0 to avoid doubling counting of K+ K- pi+ Dalitz mode

# the Dalitz model below includes anti-K*0 K-, anti-K_0*(1430)0 K-, phi pi-, a_0(1450)0 pi-,
#  phi(1680)0 pi-, and K_2*(1430)0 K- resonances (PRD 78, e072003 (2008))
0.009930000   K+  K-  pi-                                  D_DALITZ; # [PDG2019 - Dalitz model added]
0.006620000   K+  K-  pi-  pi0                             PHSP; # [PDG2021] - moved up from section of Poorly measured BFs below

0.005070000   K_S0  K-  pi0                                PHSP; # [New mode added - PDG2021]
0.005240000   K_L0  K-  pi0                                PHSP; # [New mode added - PDG2021]
#$ forbid_pythia()
0.000000000   K0  K-  pi0                                  PHSP; # Removed 06/2021, split into preceding two lines

0.000000000   K_S0  K_S0  pi-                              PHSP; # Entire BF for this mode is coming from K*- K0 listed below
0.000000000   K_L0  K_L0  pi-                              PHSP;
#$ forbid_pythia()
0.000000000   anti-K0  K0  pi-                             PHSP;

0.000770000   K*-  K+  pi-                                 PHSP;
0.000770000   K*+  K-  pi-                                 PHSP;

0.000385000   K*-  K_S0  pi0                               PHSP;
0.000385000   K*-  K_L0  pi0                               PHSP;
#$ forbid_pythia()
0.000000000   K*-  K0  pi0                                 PHSP;

0.000770000   K*0  K-  pi0                                 PHSP;

0.000385000   K*0  K_S0  pi-                               PHSP;
0.000385000   K*0  K_L0  pi-                               PHSP;
#$ forbid_pythia()
0.000000000   K*0  anti-K0  pi-                            PHSP;

0.000385000   anti-K*0  K_S0  pi-                          PHSP;
0.000385000   anti-K*0  K_L0  pi-                          PHSP;
#$ forbid_pythia()
0.000000000   anti-K*0  K0  pi-                            PHSP;

0.001740000   K_S0  K-  pi+  pi-                           PHSP; # [PDG2019]
0.001740000   K_L0  K-  pi+  pi-                           PHSP; # copied K_S0 K- pi+ pi-, best estimate
#$ forbid_pythia()
0.000000000   K0  K-  pi+  pi-                             PHSP;

0.002380000   K_S0  K+  pi-  pi-                           PHSP; # [PDG2019]
0.002380000   K_L0  K+  pi-  pi-                           PHSP; # copied K_S0 K+ pi- pi-, best estimate
#$ forbid_pythia()
0.000000000   anti-K0  K+  pi-  pi-                        PHSP;

0.000230000   K+  K-  pi+  pi-  pi-                        PHSP; # [PDG2019]

###############################################################
# Poorly measured branching fractions as of PDG2021
###############################################################
0.000000000   phi  pi-  pi0                                PHSP; # Zeroed out 06/2021 - better measurement for K+ K- pi+ pi0 in PDG2021

0.009000000   K*-  K_S0                                    SVS; # (1.7+/-0.8)% - calculated to give correct 2K_S0 pi+
0.009000000   K*-  K_L0                                    SVS; # copied K*+ K_S0, best estimate
#$ forbid_pythia()
0.000000000   K*-  K0                                      SVS;

###############################################################
# Doubly Cabibbo suppressed modes
###############################################################
0.000208000   K-  pi0                                      PHSP; # [PDG2019]
0.000125000   K-  eta                                      PHSP; # [New mode added - PDG2019]
0.000185000   K-  eta'                                     PHSP; # [New mode added - PDG2019]
0.000491000   K-  pi+  pi-                                 D_DALITZ; # [PDG2021]
0.001210000   K-  pi+  pi-  pi0                            PHSP; # [New mode added - PDG2021]
0.000061000   K+  K-  K-                                   PHSP; # [PDG2020]
Enddecay
CDecay MyD+
#
# Remove K+ K- and pi+ pi- channels to avoid double counting in D Dalitz models
Decay f_2R # Created by E. R. Oxford, 03/2020
0.686876000   pi0  pi0                                     TSS;
0.067956000   pi+  pi-  pi+  pi-                           PHSP;
0.172317000   pi+  pi-  pi0  pi0                           PHSP;
0.007281000   pi0  pi0  pi0  pi0                           PHSP;
0.027911000   K_S0  K_S0                                   TSS;
0.027911000   K_L0  K_L0                                   TSS;
0.009708000   eta  eta                                     TSS;
0.000040000   gamma  gamma                                 PHSP;
Enddecay
#
# Remove K+ K- and pi+ pi- channels to avoid double counting in D Dalitz models
Decay phiR # Created by E. R. Oxford, 03/2020
0.094374000   rho+  pi-                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho0  pi0                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.094374000   rho-  pi+                                    PARTWAVE 0.0 0.0 1.0 0.0 0.0 0.0;
0.017049000   pi+  pi-  pi0                                PHSP;
0.670337000   K_L0  K_S0                                   VSS;
0.025651000   eta  gamma                                   VSP_PWAVE;
0.001347000   pi0  gamma                                   VSP_PWAVE;
0.000579000   e+  e-                                       VLL;
0.000562000   mu+  mu-                                     VLL;
0.000221000   pi0  pi0  gamma                              PHSP;
0.000631000   f_0  gamma                                   PHSP;
0.000092000   omega  pi0                                   PHSP;
0.000008000   pi+  pi-  pi+  pi-                           PHSP;
0.000142000   pi0  eta  gamma                              PHSP;
0.000012000   eta'  gamma                                  PHSP;
0.000225000   eta  e+  e-                                  PHSP;
0.000022000   pi0  e+  e-                                  PHSP;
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
    ParticleID      = cms.untracked.int32(511),  # TODO find a way to have both charges 
    ChargeConjugation  = cms.untracked.bool(True),
    DaughterIDs     = cms.untracked.vint32(-413, 411), ## D0 and pi+
    MinPt           = cms.untracked.vdouble(4.5, 2.), ## cuts based on data
    MinEta          = cms.untracked.vdouble(-2.8, -2.8), ## cuts based on data
    MaxEta          = cms.untracked.vdouble(2.8, 2.8) ## cuts based on data
)

D0daughterfilter = cms.EDFilter("PythiaFilterMultiAncestor", 
    ParticleID      = cms.untracked.int32(421), #413 421 # The D0bar 
    MotherIDs       = cms.untracked.vint32([511, -511]), 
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
    MotherIDs       = cms.untracked.vint32([511, -511]), 
    DaughterIDs     = cms.untracked.vint32([421, 211]), # D0bar pi+  
    MinPt           = cms.untracked.double(4.5),
    MinEta          = cms.untracked.double(-2.5),
    MaxEta          = cms.untracked.double( 2.5),
    DaughterMinPts  = cms.untracked.vdouble([4., 0.3]), 
    DaughterMaxPts  = cms.untracked.vdouble([ 1.e6,  1.e6]),    
    DaughterMinEtas = cms.untracked.vdouble([-2.6, -2.6]),
    DaughterMaxEtas = cms.untracked.vdouble([ 2.6, 2.6]),
)


# Froced Br: "B0toDstarDIncl": [14.1-4, 1.6e-4], 

ProductionFilterSequence = cms.Sequence(generator*triggerfilter*D0daughterfilter*Dstardaughterfilter)
