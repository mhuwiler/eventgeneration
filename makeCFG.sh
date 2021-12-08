#!/bin/bash
DORUN=false
while getopts ":r" flags
do
	case "${flags}" in 
		r) DORUN=true;;
	esac
done

# Things to change according to release 
GLOBALTAG=102X_upgrade2018_realistic_v15 #106X_mcRun2_asymptotic_v13
PILEUP=dbs:/MinBias_TuneCP5_13TeV-pythia8/RunIIFall18GS-102X_upgrade2018_realistic_v9-v1/GEN-SIM #/MinBias_TuneCP5_13TeV-pythia8/RunIISummer20UL18SIM-106X_upgrade2018_realistic_v11_L1v1-v2/GEN-SIM
NEVENTS=100000
NCORES=1

echo $DORUN
mkdir -p $CMSSW_BASE/src/Configuration/GenProduction/python/
cp BPH-RunIIFall18GS-BtoDstarTauNuSigB0-fragment.py $CMSSW_BASE/src/Configuration/GenProduction/python/
cp BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar-fragment.py $CMSSW_BASE/src/Configuration/GenProduction/python/
cp BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py $CMSSW_BASE/src/Configuration/GenProduction/python/
CURRDIR=${PWD}
cd $CMSSW_BASE/src 
scram build -j4 #eval $(scram runtime -sh)
cd $CURRDIR
. ./cleanup.sh
cmsDriver.py Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSigB0-fragment.py \
	--python_filename BPH-RunIIFall18GS-BtoDstarTauNuSigB0_cfg.py \
	--eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM \
	--fileout file:GENSIM.root --conditions $GLOBALTAG --beamspot Realistic25ns13TeVEarly2018Collision \
	--customise_commands "process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1); process.MessageLogger.cerr.FwkReport.reportEvery = cms.untracked.int32(1000); from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper; randSvc = RandomNumberServiceHelper(process.RandomNumberGeneratorService); randSvc.populate() # set random number each cmsRun" \
	--step GEN,SIM --geometry DB:Extended --era Run2_2018 \
	--no_exec --mc -n $NEVENTS --nThreads $NCORES 

cmsDriver.py Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar-fragment.py \
	--python_filename BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar_cfg.py \
	--eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM \
	--fileout file:GENSIM.root --conditions $GLOBALTAG --beamspot Realistic25ns13TeVEarly2018Collision \
	--customise_commands "process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1); process.MessageLogger.cerr.FwkReport.reportEvery = cms.untracked.int32(1000); from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper; randSvc = RandomNumberServiceHelper(process.RandomNumberGeneratorService); randSvc.populate() # set random number each cmsRun" \
	--step GEN,SIM --geometry DB:Extended --era Run2_2018 \
	--no_exec --mc -n $NEVENTS --nThreads $NCORES 

cmsDriver.py Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py \
	--python_filename BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py \
	--eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM \
	--fileout file:GENSIM.root --conditions $GLOBALTAG --beamspot Realistic25ns13TeVEarly2018Collision \
	--customise_commands "process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1); process.MessageLogger.cerr.FwkReport.reportEvery = cms.untracked.int32(1000); from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper; randSvc = RandomNumberServiceHelper(process.RandomNumberGeneratorService); randSvc.populate() # set random number each cmsRun" \
	--step GEN,SIM --geometry DB:Extended --era Run2_2018 \
	--no_exec --mc -n $NEVENTS --nThreads $NCORES 

cmsDriver.py --python_filename step2.py --eventcontent FEVTDEBUGHLT --pileup "AVE_25_BX_25ns,{'N': 20}" \
	--customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM-DIGI-RAW \
	--fileout file:DR.root --pileup_input $PILEUP \
	--conditions $GLOBALTAG --step DIGI,L1,DIGI2RAW,HLT:@relval2018 --geometry DB:Extended \
	--filein file:GENSIM.root \
	--era Run2_2018 --no_exec --mc -n -1 --nThreads $NCORES
#--customise_commands "process.FEVTDEBUGHLToutput.eventAutoFlushCompressedSize=cms.untracked.int32(20971520);"

cmsDriver.py --python_filename step3.py --eventcontent AODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier AODSIM \
	--fileout file:AOD.root \
	--conditions $GLOBALTAG --step RAW2DIGI,L1Reco,RECO,RECOSIM,EI \
	--filein file:DR.root \
	--era Run2_2018,bParking --no_exec --mc -n -1 --nThreads $NCORES

cmsDriver.py --python_filename step4.py --eventcontent MINIAODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier MINIAODSIM \
	--fileout file:MINIAOD.root \
	--conditions $GLOBALTAG --step PAT --geometry DB:Extended \
	--filein file:AOD.root \
	--era Run2_2018,bParking --runUnscheduled --no_exec --mc -n -1 --nThreads $NCORES

python customizeGenerationStep2.py

python customizeGenerationStep1.py BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py -N $NEVENTS


if [ ${DORUN} = true ] 
then
		#cmsRun BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py
		. production.sh
		#python convertGENSIM.py GENSIM.root -o converted.root 2>&1 | tee runConvert.log
fi
