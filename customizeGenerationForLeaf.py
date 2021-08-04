#!/usr/bin/env python

import os


debug = False 

def customiseConfig(config): 
	print "Applying customisations"
	if (debug): print config

	config = config.replace("from Configuration.StandardSequences.Eras import eras", ''' 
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
	''')

	#config = config.replace("input = cms.untracked.int32(10000)", "input = cms.untracked.int32(nevents)") # TODO: use wildcard: https://stackoverflow.com/questions/20462834/python-using-str-replace-with-a-wildcard

	import re 
	config = re.sub("input = cms.untracked.int32(.*)", "input = cms.untracked.int32(nevents)", config)

	config = config.replace("fileName = cms.untracked.string('file:GENSIM.root'),", "fileName = cms.untracked.string(outfilename),")

	config = config.replace("from PhysicsTools.PatAlgos.tools.helpers import associatePatAlgosToolsTaskassociatePatAlgosToolsTask(process)", '''
from PhysicsTools.PatAlgos.tools.helpers import associatePatAlgosToolsTaskassociatePatAlgosToolsTask(process)

#Setup FWK for multithreaded
process.options.numberOfThreads=cms.untracked.uint32(nThreads)
process.options.numberOfStreams=cms.untracked.uint32(0)
	''')

	return config

def copyFile(src, dest): 
	if (debug): print "\tcopying file: {} to: {}".format(src, dest)
	destinationfile = open(dest, "w")
	with open(src, "r") as infile:
		print infile
		content = infile.read() #content = infile.readlines()
		
		# Here we add the customisations
		content = customiseConfig(content)
		
		for line in content: 
			destinationfile.write(line)

	destinationfile.close()

	return


if __name__ == "__main__":

	configfiles = {
		"BPH-RunIIFall18GS-BtoDstarTauNuSigB0_cfg.py": "BPH-RunIIFall18GS-BtoDstarTauNuSigB0_original_cfg.py", 
		"BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar_cfg.py": "BPH-RunIIFall18GS-BtoDstarTauNuSigB0bar_original_cfg.py"
	}

	for config, bkp in configfiles.items(): 
		os.system("cp "+config+" "+bkp)

		copyFile(bkp, config)
