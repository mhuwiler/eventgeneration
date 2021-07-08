#!/bin/bash
DORUN=false
while getopts ":r" flags
do
	case "${flags}" in 
		r) DORUN=true;;
	esac
done
echo $DORUN
mkdir -p $CMSSW_BASE/src/Configuration/GenProduction/python/
cp BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py $CMSSW_BASE/src/Configuration/GenProduction/python/
. ./cleanup.sh
cmsDriver.py Configuration/GenProduction/python/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py \
	--python_filename BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py \
	--eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM \
	--fileout file:GENSIM.root --conditions 102X_upgrade2018_realistic_v11 --beamspot Realistic25ns13TeVEarly2018Collision \
	--customise_commands "process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(215); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1)" --step GEN,SIM --geometry DB:Extended --era Run2_2018 \
	--no_exec --mc -n 10000 --nThreads 4 

cmsDriver.py --python_filename step2.py --eventcontent FEVTDEBUGHLT --pileup "AVE_25_BX_25ns,{'N': 20}" \
	--customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM-DIGI-RAW \
	--fileout file:DR.root --pileup_input dbs:/MinBias_TuneCP5_13TeV-pythia8/RunIIFall18GS-102X_upgrade2018_realistic_v9-v1/GEN-SIM \
	--conditions 102X_upgrade2018_realistic_v15 --step DIGI,L1,DIGI2RAW,HLT:@relval2018 --geometry DB:Extended \
	--filein file:GENSIM.root \
	--era Run2_2018 --no_exec --mc --nThreads 4

cmsDriver.py --python_filename step3.py --eventcontent AODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier AODSIM \
	--fileout file:AOD.root \
	--conditions 102X_upgrade2018_realistic_v15 --step RAW2DIGI,L1Reco,RECO,RECOSIM,EI \
	--filein file:DR.root \
	--era Run2_2018,bParking --no_exec --mc --nThreads 4

cmsDriver.py --python_filename BPH-RunIIAutumn18MiniAOD-00327_1_cfg.py --eventcontent MINIAODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier MINIAODSIM \
	--fileout file:MINIAOD.root \
	--conditions 102X_upgrade2018_realistic_v15 --step PAT --geometry DB:Extended \
	--filein file:AOD.root \
	--era Run2_2018,bParking --runUnscheduled --no_exec --mc --nThreads 4


if [ ${DORUN} = true ] 
then
		cmsRun BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py
		python convertGENSIM.py GENSIM.root -o converted.root 2>&1 | tee runConvert.log
fi
