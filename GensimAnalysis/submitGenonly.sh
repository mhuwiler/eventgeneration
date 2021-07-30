#! /bin/bash
# This is my batch script
#SBATCH --mem=24000
#SBATCH --account=t3
#SBATCH --cpus-per-task=8
#SBATCH --time=12:00:00
#SBATCH --partition=standard

# now start our executable

LOGFILE=./runGenOnlyTauola.log
FOLDER=/scratch/mhuwiler/Analysis/production/
FILENAME=GENSIMtauola.root
DESTINATION=/work/mhuwiler/software/Analysis/production/CMSSW_10_2_20_UL/src/eventgeneration/submission/

echo Starting job

mkdir -p $FOLDER

STARTTIME=$(date +%s.%N)
#cmsRun config_MCfull.py 2>&1 | tee runtest.log
cmsRun BPH-RunIIFall18GS-BtoDstarTauNuSigB0genonly_cfg.py nevents=1000000 outfilename=outfilename=${FOLDER}${FILENAME} &> $LOGFILE

ENDTIME=$(date +%s.%N)
echo "Execution time:" $(date -u -d "0 $ENDTIME sec - $STARTTIME sec" +"%H:%M:%S") >> $LOGFILE

cp ${FOLDER}${FILENAME} ${DESTINATION}${FILENAME}
cp ${LOGFILE} ${DESTINATION}/${LOGFILE}
rm -r ${FOLDER}

