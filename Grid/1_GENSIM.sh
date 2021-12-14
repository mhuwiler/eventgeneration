RELEASE=CMSSW_10_2_21
GLOBALTAG=102X_upgrade2018_realistic_v11
FRAGMENT=https://mhuwiler.web.cern.ch/Analysis/genfragments/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py #https://gitlab.cern.ch/mhuwiler/eventgeneration/-/raw/master/BPH-RunIIFall18GS-BtoDstarTauNuSig-fragment.py
CFGFILENAME=GENCONFIG.py
NUMEVENTS=100
# For internal use only 
NAME=BPH-RunIIFall18GS-00170-fragment.py 


export SCRAM_ARCH=slc7_amd64_gcc700

source /cvmfs/cms.cern.ch/cmsset_default.sh

scram p CMSSW ${RELEASE}

cd ${RELEASE}/src

eval $(scram runtime -sh)

curl -s --insecure ${FRAGMENT} --retry 2 --create-dirs -o Configuration/GenProduction/python/${NAME}
[ -s Configuration/GenProduction/python/${NAME} ]

scram b

cmsDriver.py Configuration/GenProduction/python/${NAME} --fileout file:GENSIM.root --mc --eventcontent RAWSIM --datatier GEN-SIM --conditions ${GLOBALTAG} --beamspot Realistic25ns13TeVEarly2018Collision --step GEN,SIM --geometry DB:Extended --era Run2_2018 --python_filename ${CFGFILENAME} --customise Configuration/DataProcessing/Utils.addMonitoring --customise_commands process.source.numberEventsInLuminosityBlock="cms.untracked.uint32(1408450)" -n ${NUMEVENTS} --no_exec    


cmsRun ${CFGFILENAME}
