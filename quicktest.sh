#!/bin/bash

CONFIG=${1}
MAXNUM=10000
if [[ $# -ge 2 ]]; then
	MAXNUM=${2}
fi
. makeCFG.sh config=$CONFIG --genonly; 
rm MINIAOD.root; 
. production.sh config=Generation-${CONFIG}_cfg.py nevents=10000 genonly=1; 
root -q MINIAOD.root -e "Events->GetEntries()"
