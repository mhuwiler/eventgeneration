#!/usr/bin/env python

import os
import re
from argparse import ArgumentParser


debug = False

parser = ArgumentParser(description="customizeGenerationStep1")
parser.add_argument("file", action="store", type=str, help="The default filename (if none provided)")
parser.add_argument("-N", "--numEvents", dest="N", action="store", type=int, default=100000, help="Default number of events to be generated")
parser.add_argument("-g", "--genonly", dest="genonly", action="store_true", default=False, help="Launch generation only (no sim)")
#parser.add_argument("--outfilename", dest="outfilename", action="store", type=str, default="GENSIM.root", help="The default filename (if none provided)")

options = parser.parse_args()


def customiseConfig(config): 
	print "Applying customisations"
	if (debug): print config

	stringtoreplace = """process.maxEvents = cms.untracked.PSet\(
    input = cms.untracked.int32\(.*\),
    output = cms.optional.untracked.allowed\(cms.int32,cms.PSet\)
\)"""
	replacementstring = """
from FWCore.ParameterSet.VarParsing import VarParsing

options = VarParsing ('analysis')

options.register('outfilename', default="GENSIM.root", mult=VarParsing.multiplicity.singleton, mytype=VarParsing.varType.string)
options.register('numEvents', default={}, mult=VarParsing.multiplicity.singleton, mytype=VarParsing.varType.int)


options.parseArguments()


process.maxEvents = cms.untracked.PSet(
    input = cms.untracked.int32(options.numEvents),
    output = cms.optional.untracked.allowed(cms.int32,cms.PSet)
)
""".format(options.N) # options.register('nThreads', default=1, mult=VarParsing.multiplicity.singleton, mytype=VarParsing.varType.int)

	if config.find("from FWCore.ParameterSet.VarParsing import VarParsing") != -1: 
		print "ERROR (customizeGenerationStep1.py): File {} already contains argument parsing! Was it already customized?".format(options.file)

	config = re.sub(stringtoreplace, replacementstring, config)

	config = config.replace("fileName = cms.untracked.string('file:GENSIM.root'),", "fileName = cms.untracked.string('file:'+options.outfilename),")

	if (options.genonly): 
		config = config.replace("process.simulation_step = cms.Path(process.psim)", "")
		config = config.replace("process.simulation_step,", "")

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

	originalfile = options.file
	bkpcopy = options.file.replace(".py", "_original.py")

	print "Copying file '{}' to '{}' ...".format(originalfile, bkpcopy)
	os.system("cp {} {}".format(originalfile, bkpcopy))


	copyFile(bkpcopy, originalfile)

