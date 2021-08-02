#!/usr/bin/env python

import os


debug = False

def customiseConfig(config): 
	print "Applying customisations"
	if (debug): print config

	stringtoreplace = """
process.FEVTDEBUGHLToutput = cms.OutputModule("PoolOutputModule",
    dataset = cms.untracked.PSet(
        dataTier = cms.untracked.string('GEN-SIM-DIGI-RAW'),
        filterName = cms.untracked.string('')
    ),
    fileName = cms.untracked.string('file:DR.root'),
    outputCommands = process.FEVTDEBUGHLTEventContent.outputCommands,
    splitLevel = cms.untracked.int32(0)
)
"""

	if config.find(stringtoreplace) == -1: 
		print "ERROR (customizeGenerationStep2.py): Unable to find the code to replace:\n{}".format(stringtoreplace)

	config = config.replace(stringtoreplace, """
process.FEVTDEBUGHLToutput = cms.OutputModule("PoolOutputModule",
    dataset = cms.untracked.PSet(
        dataTier = cms.untracked.string('GEN-SIM-DIGI-RAW'),
        filterName = cms.untracked.string('')
    ),
    eventAutoFlushCompressedSize = cms.untracked.int32(20971520),
    fileName = cms.untracked.string('file:DR.root'),
    outputCommands = process.FEVTDEBUGHLTEventContent.outputCommands,
    splitLevel = cms.untracked.int32(0)
)
""")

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

	print "Copying file 'step2.py' to 'step2_original.py' ..."
	os.system("cp step2.py step2_original.py")

	inputFile = "step2_original.py"
	outputFile = "step2.py"

	copyFile(inputFile, outputFile)

