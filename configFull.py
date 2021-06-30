#from WMCore.Configuration import Configuration
from CRABClient.UserUtilities import config
#config = Configuration()
config = config()

import datetime, time
ts = time.time()
st = datetime.datetime.fromtimestamp(ts).strftime('%Y%m%d_%H%M%S')

PRODNAME = 'Dstar_3Pi_nonres_100k_test'+'_'+st
#config.section_('General')
config.General.requestName = PRODNAME
config.General.transferOutputs = True
config.General.workArea = 'crab_projects'

ncores = 4
mempecore = 2000
#config.section_('JobType')
config.JobType.pluginName = 'PrivateMC'
config.JobType.psetName = 'BPH-RunIIFall18GS-BtoDstar3PiNonres_cfg.py'
config.JobType.inputFiles = ['BPH-RunIIFall18GS-BtoDstar3PiNonres_cfg.py', 'step2.py', 'step3.py', 'step4.py', 'mixdata.py']
config.JobType.outputFiles = ['GENSIM.root', 'DR.root', 'AOD.root', 'MINIAOD.root']
config.JobType.scriptExe = 'production.sh'
config.JobType.disableAutomaticOutputCollection = True
#config.JobType.maxJobRuntimeMin = 1200
config.JobType.eventsPerLumi = 5000
#config.JobType.numCores = ncores
#config.JobType.maxMemoryMB  = ncores*mempecore # that's total, i.e., 2500MB per core                                                                                                                                  
#config.JobType.maxJobRuntimeMin = 220 #int(float(EVTPERJOB)*2.5)
config.JobType.allowUndistributedCMSSW = True

#config.section_('Data')
config.Data.outputPrimaryDataset = 'BtoDstar3PiNonres'
config.Data.outputDatasetTag = PRODNAME #'ThirdTestGENSIM' #'FirstProduction'
config.Data.outLFNDirBase = '/store/user/mhuwiler/production/Analysis/' #'/store/user/mhuwiler/production/Analysis/Signal/FirstProd'
#config.Data.inputDataset = '/ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-pLHE/gkrintir-ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-DR-09004f09e31b60d3ff47e1198da54a30/USER'
#config.Data.inputDataset = '/ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-pLHE/ajofrehe-ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-DR-09004f09e31b60d3ff47e1198da54a30/USER'
config.Data.totalUnits = 20000000000
config.Data.publication = False
config.Data.unitsPerJob = 400000
config.Data.splitting = 'EventBased' #'FileBased 'LumiBased' 'Automatic'
config.Data.ignoreLocality = False
config.Data.publishDBS = 'phys03'
#config.Data.publishDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSWriter/'
##config.Data.inputDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSReader/'
#config.Data.outputDatasetTag = 'ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-AODSIM-v2'
#config.Data.allowNonValidInputDataset = True
#config.section_('Site')
config.Site.storageSite = 'T3_CH_PSI'
#config.Site.whitelist = ['T2_CH_CERN', 'T3_CH_PSI']
config.Site.blacklist = ["T2_BR_*","T2_IN_*","T2_CN_*"]
#config.Site.blacklist = ['T2_DE_RWTH', 'T2_IT_Legnaro']

