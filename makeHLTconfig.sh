#!/bin/bash

NCORES=1
if [ ! -z "$1" ]; then
	NCORES=$1
fi
# For the HLT step we need another release
echo $CMSSW_BASE
CURRDIR=${PWD}
export SCRAM_ARCH=slc7_amd64_gcc700
source /cvmfs/cms.cern.ch/cmsset_default.sh
if [ -r CMSSW_10_2_16_UL2/src ] ; then
  echo release CMSSW_10_2_16_UL2 already exists
else
  scram p CMSSW CMSSW_10_2_16_UL2
fi

cd CMSSW_10_2_16_UL2/src
HLTRELEASE=${PWD}

#env -i HOME="$HOME" LC_CTYPE="${LC_ALL:-${LC_CTYPE:-$LANG}}" USER="$USER" "export SCRAM_ARCH=slc7_amd64_gcc700; source /cvmfs/cms.cern.ch/cmsset_default.sh; eval `scram runtime -sh`; cd "$CURRDIR"; cmsRun -j ${JOB_NAME}_hltstep.log -p hltstep.py"
export SCRAM_ARCH=slc7_amd64_gcc700
source /cvmfs/cms.cern.ch/cmsset_default.sh
eval `scram runtime -sh`
cd $CURRDIR
echo "Directory: "${PWD}
echo "Release: "$CMSSW_BASE

cmsDriver.py --python_filename hltstep.py --eventcontent RAWSIM \
		--customise Configuration/DataProcessing/Utils.addMonitoring --datatier GEN-SIM-RAW \
		--fileout file:HLT.root --conditions 102X_upgrade2018_realistic_v15 \
		--customise_commands 'process.source.bypassVersionCheck = cms.untracked.bool(True)'\
		--step HLT:2018v32 --geometry DB:Extended --filein file:DIGI.root \
		--era Run2_2018,bParking --no_exec --mc -n -1 --nThreads $NCORES

