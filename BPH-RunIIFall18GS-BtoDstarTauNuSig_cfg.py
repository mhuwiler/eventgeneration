# Auto generated configuration file
# using: 
# Revision: 1.19 
# Source: /local/reps/CMSSW/CMSSW/Configuration/Applications/python/ConfigBuilder.py,v 
# with command line options: Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py --python_filename BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py --eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM --fileout file:GENSIM.root --conditions 102X_upgrade2018_realistic_v15 --beamspot Realistic25ns13TeVEarly2018Collision --customise_commands process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1) --step GEN,SIM --geometry DB:Extended --era Run2_2018 --no_exec --mc -n 10000 --nThreads 4
import FWCore.ParameterSet.Config as cms

from Configuration.StandardSequences.Eras import eras
from FWCore.ParameterSet.VarParsing import VarParsing
import os
from Configuration.Eras.Era_Run2_2017_cff import Run2_2017

from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper


gridpack    = ''
outfilename = ''
nevents     = -99
nThreads    = -1


# USER OPTIONS
options = VarParsing('analysis')
options.register('gridpack',    gridpack,    mytype=VarParsing.varType.string)
options.register('outfilename', outfilename, mytype=VarParsing.varType.string)
options.register('nevents',     nevents,     mytype=VarParsing.varType.int)
options.register('nThreads',    nThreads,    mytype=VarParsing.varType.int)
options.parseArguments()
gridpack    = os.path.abspath(options.gridpack)
nevents     = options.nevents
nThreads    = options.nThreads
outfilename = 'file:' + os.path.abspath(options.outfilename)
outfile_LHE = outfilename.replace('.root', '_LHE.root')


if gridpack is '' or outfilename is '' or nevents is -99 or nThreads is -1:
    raise ValueError('At least one of the 4 mandatory options is not set, please give all 4 options.')


print ">>> gridpack    = '%s'"%gridpack
print ">>> nevents     = %s"%nevents
print ">>> nThreads    = %s"%nThreads
print ">>> outfilename = '%s'"%outfilename
print ">>> outfile_LHE = '%s'"%outfile_LHE


process = cms.Process('SIM',eras.Run2_2018)

# import of standard configurations
process.load('Configuration.StandardSequences.Services_cff')
process.load('SimGeneral.HepPDTESSource.pythiapdt_cfi')
process.load('FWCore.MessageService.MessageLogger_cfi')
process.load('Configuration.EventContent.EventContent_cff')
process.load('SimGeneral.MixingModule.mixNoPU_cfi')
process.load('Configuration.StandardSequences.GeometryRecoDB_cff')
process.load('Configuration.StandardSequences.GeometrySimDB_cff')
process.load('Configuration.StandardSequences.MagneticField_cff')
process.load('Configuration.StandardSequences.Generator_cff')
process.load('IOMC.EventVertexGenerators.VtxSmearedRealistic25ns13TeVEarly2018Collision_cfi')
process.load('GeneratorInterface.Core.genFilterSummary_cff')
process.load('Configuration.StandardSequences.SimIdeal_cff')
process.load('Configuration.StandardSequences.EndOfProcess_cff')
process.load('Configuration.StandardSequences.FrontierConditions_GlobalTag_cff')

process.MessageLogger.cerr.FwkReport.reportEvery = cms.untracked.int32(1000)

process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(nevents)
)

# Input source
process.source = cms.Source("EmptySource")

process.options = cms.untracked.PSet(

)

# Production Info
process.configurationMetadata = cms.untracked.PSet(
    annotation = cms.untracked.string('Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py nevts:10000'),
    name = cms.untracked.string('Applications'),
    version = cms.untracked.string('$Revision: 1.19 $')
)

# Output definition

process.RAWSIMoutput = cms.OutputModule("PoolOutputModule",
    SelectEvents = cms.untracked.PSet(
        SelectEvents = cms.vstring('generation_step')
    ),
    compressionAlgorithm = cms.untracked.string('LZMA'),
    compressionLevel = cms.untracked.int32(1),
    dataset = cms.untracked.PSet(
        dataTier = cms.untracked.string('GEN-SIM'),
        filterName = cms.untracked.string('')
    ),
    eventAutoFlushCompressedSize = cms.untracked.int32(20971520),
    fileName = cms.untracked.string(outfilename),
    outputCommands = process.RAWSIMEventContent.outputCommands,
    splitLevel = cms.untracked.int32(0)
)

# Additional output definition

# Other statements
process.XMLFromDBSource.label = cms.string("Extended")
process.genstepfilter.triggerConditions=cms.vstring("generation_step")
from Configuration.AlCa.GlobalTag import GlobalTag
process.GlobalTag = GlobalTag(process.GlobalTag, '102X_upgrade2018_realistic_v15', '')

process.decayfilter_test2 = cms.EDFilter("PythiaDauVFilter",
    DaughterIDs = cms.untracked.vint32(413, 15, -16),
    MaxEta = cms.untracked.vdouble(9999, 9999, 9999),
    MinEta = cms.untracked.vdouble(-9999, -9999, -9999),
    MinPt = cms.untracked.vdouble(0.2, 0.2, 0.2),
    NumberDaughters = cms.untracked.int32(3),
    ParticleID = cms.untracked.int32(-511),
    verbose = cms.untracked.int32(1)
)


process.decayfilter = cms.EDFilter("PythiaDauVFilter",
    DaughterIDs = cms.untracked.vint32(421, 211),
    MaxEta = cms.untracked.vdouble(2.8, 2.8),
    MinEta = cms.untracked.vdouble(-2.8, -2.8),
    MinPt = cms.untracked.vdouble(1.0, 0.05),
    NumberDaughters = cms.untracked.int32(2),
    ParticleID = cms.untracked.int32(413),
    verbose = cms.untracked.int32(1)
)


process.filter2 = cms.EDFilter("MCSingleParticleFilter",
    ChargeConjugation = cms.untracked.bool(True),
    MaxEta = cms.untracked.vdouble(2.5),
    MinEta = cms.untracked.vdouble(-2.5),
    MinPt = cms.untracked.vdouble(5.0),
    ParticleID = cms.untracked.vint32(13),
    Status = cms.untracked.vint32(1)
)


process.generator = cms.EDFilter("Pythia8GeneratorFilter",
    ExternalDecays = cms.PSet(
        EvtGen130 = cms.untracked.PSet(
            convertPythiaCodes = cms.untracked.bool(False),
            decay_table = cms.string('GeneratorInterface/EvtGenInterface/data/DECAY_2014_NOLONGLIFE.DEC'),
            list_forced_decays = cms.vstring(
                'MyB0', 
            ),
            operates_on_particles = cms.vint32(),
            particle_property_file = cms.FileInPath('GeneratorInterface/EvtGenInterface/data/evt_2014.pdl'),
            user_decay_embedded = cms.vstring('\n#\n# Particles updated from PDG2018 https://journals.aps.org/prd/abstract/10.1103/PhysRevD.98.030001\nParticle   pi+         1.3957061e-01   0.0000000e+00\nParticle   pi-         1.3957061e-01   0.0000000e+00\nParticle   K_S0        4.9761100e-01   0.0000000e+00\nParticle   B-          5.2793200e+00   0.0000000e+00\nParticle   B+          5.2793200e+00   0.0000000e+00\nParticle   B0          5.2796300e+00   0.0000000e+00\nParticle   anti-B0     5.2796300e+00   0.0000000e+00\nParticle   B_s0        5.3668900e+00   0.0000000e+00\nParticle   anti-B_s0   5.3668900e+00   0.0000000e+00\nParticle   phi         1.0194610e+00   4.2490000e-03\nParticle   D+          1.8696500e+00   0.0000000e+00\nParticle   D-          1.8696500e+00   0.0000000e+00\nParticle   D0          1.8648300e+00   0.0000000e+00\nParticle   D*+         2.0102600e+00   0.0000834e-05\nParticle   D*-         2.0102600e+00   0.0000834e-05\nParticle   K+          4.9367700e-01   0.0000000e+00\nParticle   K-          4.9367700e-01   0.0000000e+00\n# D_s*+ no need to update\n#\nAlias      MyB0        B0\nAlias      MyAnti-B0   anti-B0\nChargeConj MyB0        MyAnti-B0 \n#\nAlias      MyDStar+    D*+\nAlias      MyDStar-    D*-\nChargeConj MyDStar-    MyDStar+\n#\nAlias      MyD0        D0\nAlias      MyAntiD0    anti-D0\nChargeConj MyAntiD0    MyD0\n#\nAlias      MyPhi phi\nChargeConj MyPhi MyPhi\n#\nAlias      MyTau-      tau-\nAlias      MyTau+      tau+\nChargeConj MyTau+      MyTau-\n#\nDecay MyB0\n1.000   MyDStar-  MyTau+  nu_tau     ISGW2; #PHOTOS   PHSP\nEnddecay\n#\nDecay MyDStar+\n1.000  MyD0  pi+    VSS;\nEnddecay\nCDecay MyDStar-\n#\nDecay MyD0\n1.000      K-  pi+                PHSP;\nEnddecay\nCDecay MyAntiD0\n#\nDecay MyTau-\n1.000  pi- pi+ pi- nu_tau  PHSP;\nEnddecay\nCDecay MyTau+\n#\nDecay MyPhi\n1.000   K+   K-   VSS;\nEnddecay\nCDecay MyPhi\n#\nEnd\n')
        ),
        parameterSets = cms.vstring('EvtGen130')
    ),
    PythiaParameters = cms.PSet(
        parameterSets = cms.vstring(
            'pythia8CommonSettings', 
            'pythia8CP5Settings', 
            'processParameters'
        ),
        processParameters = cms.vstring(
            'HardQCD:hardbbbar = on', 
            'PTFilter:filter = on', 
            'PTFilter:quarkToFilter = 5', 
            'PTFilter:scaleToFilter = 1.0'
        ),
        pythia8CP5Settings = cms.vstring(
            'Tune:pp 14', 
            'Tune:ee 7', 
            'MultipartonInteractions:ecmPow=0.03344', 
            'PDF:pSet=20', 
            'MultipartonInteractions:bProfile=2', 
            'MultipartonInteractions:pT0Ref=1.41', 
            'MultipartonInteractions:coreRadius=0.7634', 
            'MultipartonInteractions:coreFraction=0.63', 
            'ColourReconnection:range=5.176', 
            'SigmaTotal:zeroAXB=off', 
            'SpaceShower:alphaSorder=2', 
            'SpaceShower:alphaSvalue=0.118', 
            'SigmaProcess:alphaSvalue=0.118', 
            'SigmaProcess:alphaSorder=2', 
            'MultipartonInteractions:alphaSvalue=0.118', 
            'MultipartonInteractions:alphaSorder=2', 
            'TimeShower:alphaSorder=2', 
            'TimeShower:alphaSvalue=0.118'
        ),
        pythia8CommonSettings = cms.vstring(
            'Tune:preferLHAPDF = 2', 
            'Main:timesAllowErrors = 10000', 
            'Check:epTolErr = 0.01', 
            'Beams:setProductionScalesFromLHEF = off', 
            'SLHA:keepSM = on', 
            'SLHA:minMassSM = 1000.', 
            'ParticleDecays:limitTau0 = on', 
            'ParticleDecays:tau0Max = 10', 
            'ParticleDecays:allowPhotonRadiation = on'
        )
    ),
    comEnergy = cms.double(13000.0),
    crossSection = cms.untracked.double(54000000000),
    filterEfficiency = cms.untracked.double(0.0003),
    maxEventsToPrint = cms.untracked.int32(0),
    pythiaHepMCVerbosity = cms.untracked.bool(False),
    pythiaPylistVerbosity = cms.untracked.int32(0)
)


process.decayfilter_test1 = cms.EDFilter("PythiaDauVFilter",
    ChargeConjugation = cms.untracked.bool(True),
    DaughterIDs = cms.untracked.vint32(-413, -15, 16),
    MaxEta = cms.untracked.vdouble(9999, 9999, 9999),
    MinEta = cms.untracked.vdouble(-9999, -9999, -9999),
    MinPt = cms.untracked.vdouble(0.2, 0.2, 0.2),
    NumberDaughters = cms.untracked.int32(3),
    ParticleID = cms.untracked.int32(511),
    verbose = cms.untracked.int32(1)
)


process.ProductionFilterSequence = cms.Sequence(process.generator+process.decayfilter_test1+process.filter2)

# Path and EndPath definitions
process.generation_step = cms.Path(process.pgen)
process.simulation_step = cms.Path(process.psim)
process.genfiltersummary_step = cms.EndPath(process.genFilterSummary)
process.endjob_step = cms.EndPath(process.endOfProcess)
process.RAWSIMoutput_step = cms.EndPath(process.RAWSIMoutput)

# Schedule definition
process.schedule = cms.Schedule(process.generation_step,process.genfiltersummary_step,process.simulation_step,process.endjob_step,process.RAWSIMoutput_step)
from PhysicsTools.PatAlgos.tools.helpers import associatePatAlgosToolsTask
associatePatAlgosToolsTask(process)

#Setup FWK for multithreaded
process.options.numberOfThreads=cms.untracked.uint32(nThreads)
process.options.numberOfStreams=cms.untracked.uint32(0)
# filter all path with the production filter sequence
for path in process.paths:
	getattr(process,path)._seq = process.ProductionFilterSequence * getattr(process,path)._seq 

# customisation of the process.

# Automatic addition of the customisation function from Configuration.DataProcessing.Utils
from Configuration.DataProcessing.Utils import addMonitoring 

#call to customisation function addMonitoring imported from Configuration.DataProcessing.Utils
process = addMonitoring(process)

# End of customisation functions

# Customisation from command line

process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1)
# Add early deletion of temporary data products to reduce peak memory need
from Configuration.StandardSequences.earlyDeleteSettings_cff import customiseEarlyDelete
process = customiseEarlyDelete(process)
# End adding early deletion
