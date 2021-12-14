#from WMCore.Configuration import Configuration
from CRABClient.UserUtilities import config
#config = Configuration()
config = config()

#config.section_('General')
config.General.requestName = "SignalProdThird"
config.General.transferOutputs = True
config.General.workArea = 'crab_projects'

ncores = 4
mempecore = 2000
#config.section_('JobType')
config.JobType.pluginName = 'Analysis'
config.JobType.psetName = 'step2.py'
config.JobType.outputFiles = ['BPH-RunIIFall18GS-BtoDstarTauNuSig_DR_test.root']
#config.JobType.numCores = ncores
#config.JobType.maxMemoryMB  = ncores*mempecore # that's total, i.e., 2500MB per core                                                                                                                                  
config.JobType.allowUndistributedCMSSW = True

#config.section_('Data')
#config.Data.outputPrimaryDataset = 'testGenB0toDstarTauNu'
config.Data.outputDatasetTag = 'ThirdTestDR' #'FirstProduction'
config.Data.outLFNDirBase = '/store/user/mhuwiler/production/Analysis/Signal/DR/ThirdTest' #'/store/user/mhuwiler/production/Analysis/Signal/FirstProd'
config.Data.inputDataset = '/testGenB0toDstarTauNu/FirstTest/GENSIM' 
#config.Data.inputDBS = 'phys03'
#config.Data.inputDataset = '/ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-pLHE/ajofrehe-ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-DR-09004f09e31b60d3ff47e1198da54a30/USER'
#config.Data.totalUnits = 10000
config.Data.publication = False
config.Data.unitsPerJob = 10
config.Data.splitting = 'FileBased' #'EventBased' 'FileBased 'LumiBased' 'Automatic'
#config.Data.ignoreLocality = True
config.Data.publishDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSWriter/'
config.Data.inputDBS = 'https://cmsweb.cern.ch/dbs/prod/phys03/DBSReader/'
config.Data.publishDBS = 'phys03'
#config.Data.outputDatasetTag = 'ggTauTau_TuneCUEP_5p02TeV_MG5_aMCatNLO_pythia8-AODSIM-v2'
#config.Data.allowNonValidInputDataset = True
#config.section_('Site')
config.Site.storageSite = 'T3_CH_PSI'
config.Site.whitelist = ['T2_CH_CERN', 'T3_CH_PSI']
#config.Site.blacklist = ['T2_DE_RWTH', 'T2_IT_Legnaro']

