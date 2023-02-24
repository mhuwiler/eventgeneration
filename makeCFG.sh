#!/bin/bash
DORUN=false
while getopts ":r" flags
do
	case "${flags}" in 
		r) DORUN=true;;
	esac
done
GENONLY=false


# Things to change according to release 
GLOBALTAG=106X_upgrade2018_realistic_v4 #102X_upgrade2018_realistic_v15 #106X_mcRun2_asymptotic_v13 #102X_upgrade2018_realistic_v11
PILEUP="dbs:/MinBias_TuneCP5_13TeV-pythia8/RunIISummer20UL18SIM-106X_upgrade2018_realistic_v11_L1v1-v2/GEN-SIM" #dbs:/MinBias_TuneCP5_13TeV-pythia8/RunIIFall18GS-102X_upgrade2018_realistic_v9-v1/GEN-SIM #/MinBias_TuneCP5_13TeV-pythia8/RunIISummer20UL18SIM-106X_upgrade2018_realistic_v11_L1v1-v2/GEN-SIM
NEVENTS=100000
NCORES=4
FRAGPATH=fragments/


# Parsing options
CONFIGFILE="" #"BPH-RunIIFall18GS-BtoDstarTauNuSigB0_cfg.py"

while [ "$1" != "" ]; do # Looping over all arguments, see shift
	if [[ $1 =~ "config=" ]]; then # If the argument contains 'config='
		IFS='=' tokens=( $1 ) # Separate the string according to '=' 
		if [[ ${#tokens[@]} -ne 2 ]]; then # If the array does not contain 2 elements 
			echo "ERROR: please specify the config file as follows 'config=CONFIGFILENAME'"
			#exit 1
		fi
		CONFIGS="${tokens[1]}" # Setting CONFIGFILE as the second element of the array
		IFS="," CONFIGFILE=( $CONFIGS )
	elif [[ $1 == "--genonly" ]]; then # If the argument contains 'config='
		GENONLY=true # Hack, here we ignore the second argument. As long as option genonly is provided we do gen only
	else 
		echo "WARNING: Unknown argument: $1"
	fi

	shift # Shifting down all command line arguments by 1 entry

done


echo $DORUN
mkdir -p $CMSSW_BASE/src/Configuration/GenProduction/python/
cp $FRAGPATH/* $CMSSW_BASE/src/Configuration/GenProduction/python/
CURRDIR=${PWD}
cd $CMSSW_BASE/src 
scram build -j4 #eval $(scram runtime -sh)
cd $CURRDIR
. ./cleanup.sh


ExtractFragment()
{
	item=${1}
	echo $GENONLY
	FRAGMENT=$(basename -- $item)
	SUBSTRING=$(echo $FRAGMENT| cut -d'-' -f 1)
	CONFIGFILE=Generation-${SUBSTRING}_cfg.py
	echo "Config file: $CONFIGFILE"
	cmsDriver.py Configuration/GenProduction/python/$FRAGMENT \
		--python_filename $CONFIGFILE \
		--eventcontent RAWSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN \
		--fileout file:MINIAOD.root --conditions $GLOBALTAG --beamspot Realistic25ns13TeVEarly2018Collision \
		--customise_commands "process.source.numberEventsInLuminosityBlock=cms.untracked.uint32(336000); process.generator.maxEventsToPrint=cms.untracked.int32(1); process.generator.pythiaPylistVerbosity=cms.untracked.int32(1); process.MessageLogger.cerr.FwkReport.reportEvery = cms.untracked.int32(1000); from GeneratorInterface.Core.ExternalGeneratorFilter import ExternalGeneratorFilter; process.generator = ExternalGeneratorFilter(process.generator); from IOMC.RandomEngine.RandomServiceHelper import RandomNumberServiceHelper; randSvc = RandomNumberServiceHelper(process.RandomNumberGeneratorService); randSvc.populate() # set random number each cmsRun" \
		--step GEN --geometry DB:Extended --era Run2_2018 \
		--no_exec --mc -n $NEVENTS --nThreads $NCORES 


	if [ "$GENONLY" = true ]; then
		python customizeGenerationStep1.py $CONFIGFILE -N $NEVENTS --genonly
	else
		python customizeGenerationStep1.py $CONFIGFILE -N $NEVENTS
	fi

	
}

if [ "$CONFIGFILE" != "" ]; then
	for item in ${CONFIGFILE[@]}
	do
		ExtractFragment "$FRAGPATH/${item}-fragment.py"
	done
else
	for item in "$FRAGPATH"/*
	do
		ExtractFragment $item
	done
fi


if [ "$GENONLY" != true ]; then 

	cmsDriver.py  --python_filename simstep.py --eventcontent RAWSIM \
		--customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM \
		--fileout file:SIM.root --conditions 106X_upgrade2018_realistic_v11_L1v1 \
		--beamspot Realistic25ns13TeVEarly2018Collision --step SIM --geometry DB:Extended \
		--filein file:GEN.root --era Run2_2018 --runUnscheduled --mc -n -1 --no_exec --nThreads $NCORES

	cmsDriver.py --python_filename step2.py --eventcontent RAWSIM --pileup Flat_0_50_25ns \
		--customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM-RAW \
		--fileout file:DIGI.root --pileup_input $PILEUP \
		--conditions 106X_upgrade2018_realistic_v16_L1v1 --step DIGI,L1,DIGI2RAW --geometry DB:Extended \
		--filein file:SIM.root \
		--era Run2_2018,bParking --runUnscheduled --no_exec --mc -n -1 --nThreads $NCORES \
		--customise_commands "process.mix.input.nbPileupEvents.probFunctionVariable = cms.vint32(0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99) \n process.mix.input.nbPileupEvents.probValue = cms.vdouble(1.286e-05,4.360e-05,1.258e-04,2.721e-04,4.548e-04,7.077e-04,1.074e-03,1.582e-03,2.286e-03,3.264e-03,4.607e-03,6.389e-03,8.650e-03,1.139e-02,1.456e-02,1.809e-02,2.190e-02,2.589e-02,2.987e-02,3.362e-02,3.686e-02,3.938e-02,4.100e-02,4.173e-02,4.178e-02,4.183e-02,4.189e-02,4.194e-02,4.199e-02,4.205e-02,4.210e-02,4.178e-02,4.098e-02,3.960e-02,3.761e-02,3.504e-02,3.193e-02,2.840e-02,2.458e-02,2.066e-02,1.680e-02,1.320e-02,9.997e-03,7.299e-03,5.139e-03,3.496e-03,2.305e-03,1.479e-03,9.280e-04,5.729e-04,3.498e-04,2.120e-04,1.280e-04,7.702e-05,4.618e-05,2.758e-05,1.641e-05,9.741e-06,5.783e-06,3.446e-06,2.066e-06,1.248e-06,7.594e-07,4.643e-07,2.842e-07,1.734e-07,1.051e-07,6.304e-08,3.733e-08,2.179e-08,1.251e-08,7.064e-09,3.920e-09,2.137e-09,1.144e-09,6.020e-10,3.111e-10,1.579e-10,7.880e-11,3.866e-11,1.866e-11,8.864e-12,4.148e-12,1.914e-12,8.721e-13,3.928e-13,1.753e-13,7.757e-14,3.413e-14,1.496e-14,6.545e-15,2.862e-15,1.253e-15,5.493e-16,2.412e-16,1.060e-16,4.658e-17,2.045e-17,8.949e-18,3.899e-18)"
	#--customise_commands "process.FEVTDEBUGHLToutput.eventAutoFlushCompressedSize=cms.untracked.int32(20971520);"

	# The HLT step needs to be performed in a CMSSW 10_2 release 
	env -i HOME="$HOME" LC_CTYPE="${LC_ALL:-${LC_CTYPE:-$LANG}}" USER="$USER" ./makeHLTconfig.sh $NCORES

	cmsDriver.py --python_filename step3.py --eventcontent AODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier AODSIM \
		--fileout file:AOD.root \
		--conditions 106X_upgrade2018_realistic_v16_L1v1 --step RAW2DIGI,L1Reco,RECO,RECOSIM,EI \
		--filein file:HLT.root \
		--geometry DB:Extended --era Run2_2018,bParking --runUnscheduled --no_exec --mc -n -1 --nThreads $NCORES

	cmsDriver.py --python_filename step4.py --eventcontent MINIAODSIM --customise Configuration/DataProcessing/Utils.addMonitoring --datatier MINIAODSIM \
		--fileout file:MINIAOD.root \
		--conditions 106X_upgrade2018_realistic_v16_L1v1 --step PAT --geometry DB:Extended \
		--filein file:AOD.root \
		--era Run2_2018,bParking --procModifiers run2_miniAOD_UL --runUnscheduled --no_exec --mc -n -1 --nThreads $NCORES

	python customizeGenerationStep2.py

fi


if [ ${DORUN} = true ] 
then
		#cmsRun $CONFIGFILE
		. production.sh
		#python convertGENSIM.py GENSIM.root -o converted.root 2>&1 | tee runConvert.log
fi
