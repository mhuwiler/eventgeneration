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

if [ ${DORUN} = true ] 
then
		cmsRun BPH-RunIIFall18GS-BtoDstarTauNuSig_cfg.py
		python convertGENSIM.py GENSIM.root -o converted.root 2>&1 | tee runConvert.log
fi
