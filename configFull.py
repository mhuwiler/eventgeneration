#from WMCore.Configuration import Configuration
from CRABClient.UserUtilities import config
#config = Configuration()
config = config()

import datetime, time, os
ts = time.time()
st = datetime.datetime.fromtimestamp(ts).strftime('%Y%m%d_%H%M%S')

SAMPLE='BtoDstarDs1Incl'
PRODNAME = SAMPLE+'_firstprod'+'_'+st
NUMEVENTS=1000000
NUMJOBS=10000
STAGEGEN=True
GENONLY=False
FRAGMENT = 'Generation-'+SAMPLE+'_cfg.py' #'BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar_cfg.py'
#config.section_('General')
config.General.requestName = PRODNAME
config.General.transferOutputs = True
config.General.transferLogs = True 
config.General.workArea = 'crab_projects'

ncores = 4
mempecore = 2500 #3000 #2200
#config.section_('JobType')
config.JobType.pluginName = 'PrivateMC'
config.JobType.psetName = FRAGMENT
if GENONLY: 
	config.JobType.inputFiles = [FRAGMENT, "convertGENSIM.py", "stepdummy.py", "stepverydummy.py"]
else:
	config.JobType.inputFiles = [FRAGMENT, 'processhltstep.sh', 'simstep.py', 'hltstep.py', 'step2.py', 'step3.py', 'step4.py']
config.JobType.inputFiles += ['DECAY_BELLE2_ADAPTED.DEC', 'evt.pdl']
config.JobType.outputFiles = ['gensim.log', 'MINIAOD.root']
if GENONLY: 
	config.JobType.outputFiles += ["CONVERTEDGEN.root", "conversion.log"]
elif STAGEGEN: 
	config.JobType.outputFiles.append('GEN.root')
#print config.JobType.outputFiles
config.JobType.scriptExe = 'production.sh'
config.JobType.scriptArgs = ["config="+FRAGMENT, "nevents={}".format(NUMEVENTS)]
if GENONLY: 
	config.JobType.scriptArgs += ["genonly=1"]
config.JobType.disableAutomaticOutputCollection = True
config.JobType.maxJobRuntimeMin = 2700 # 45h 7200 5 days 
config.JobType.eventsPerLumi = NUMEVENTS # This is the number that determines the num of events per job
config.JobType.numCores = ncores
config.JobType.maxMemoryMB  = ncores*mempecore # that's total, i.e., 2500MB per core                                                                                                                                  
#config.JobType.maxJobRuntimeMin = 220 #int(float(EVTPERJOB)*2.5)
config.JobType.allowUndistributedCMSSW = True

#config.section_('Data')
config.Data.outputPrimaryDataset = SAMPLE
config.Data.outputDatasetTag = PRODNAME #'ThirdTestGENSIM' #'FirstProduction'
config.Data.outLFNDirBase = os.path.expandvars('/store/user/${USER}/production/Analysis/') #'/store/user/mhuwiler/production/Analysis/Signal/FirstProd'
#config.Data.inputDataset = '/ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-pLHE/gkrintir-ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-DR-09004f09e31b60d3ff47e1198da54a30/USER'
#config.Data.inputDataset = '/ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-pLHE/ajofrehe-ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-DR-09004f09e31b60d3ff47e1198da54a30/USER'
config.Data.totalUnits = NUMEVENTS*NUMJOBS
config.Data.publication = False
config.Data.unitsPerJob = NUMEVENTS
config.Data.splitting = 'EventBased' #'FileBased 'LumiBased' 'Automatic'
config.Data.ignoreLocality = False
config.Data.publishDBS = 'phys03'
#config.Data.publishDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSWriter/'
##config.Data.inputDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSReader/'
#config.Data.outputDatasetTag = 'ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-AODSIM-v2'
#config.Data.allowNonValidInputDataset = True
#config.section_('Site')
config.Site.storageSite = 'T2_CH_CSCS'
#config.Site.whitelist = ['T2_CH_CERN', 'T3_CH_PSI']
config.Site.blacklist = ["T2_BR_*","T2_IN_*","T2_CN_*"]
#config.Site.blacklist = ['T2_DE_RWTH', 'T2_IT_Legnaro']

