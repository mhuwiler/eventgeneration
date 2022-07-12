#! /bin/bash
# This is my batch script
#SBATCH --mem=2400
#SBATCH --account=t3
#SBATCH --cpus-per-task=1
#SBATCH --time=12:00:00
#SBATCH --partition=standard

# run multiple times: 
# for i in {1..100}; do sbatch submitlocalprod.sh 100000 ; done;

# now start our executable
RANDOMSTRING=$(echo $RANDOM | md5sum | head -c 20; echo;)

PRODNAME=GENEVENTS_$RANDOMSTRING
LOGFILE=/work/mhuwiler/software/Analysis/production/CMSSW_10_6_30_patch1/src/eventgeneration/localprod/log${PRODNAME}.log
FOLDER=/scratch/mhuwiler/Analysis/production/${RANDOMSTRING}/
FILENAME=${PRODNAME}.root
DESTINATION=/work/mhuwiler/software/Analysis/production/CMSSW_10_6_30_patch1/src/eventgeneration/localprod/

echo Starting job

mkdir -p $FOLDER

STARTTIME=$(date +%s.%N)
#cmsRun config_MCfull.py 2>&1 | tee runtest.log
cmsRun Generation-BtoDstarTauNuSig_cfg.py numEvents=${1} outfilename=${FOLDER}${FILENAME} 2>&1 | tee $LOGFILE
#. production.sh config=${1} nevents=${2} genonly=1 2>&1 | tee $LOGFILE
sleep 2


python convertGENSIM.py ${FOLDER}${FOLDER} -o ${FOLDER}CONVERTEDGEN_${RANDOMSTRING}.root 2>&1 >> $LOGFILE

ls -lhrt ${FOLDER}

echo "Working node: "$(hostname) >> $LOGFILE
ENDTIME=$(date +%s.%N)
echo "Execution time:" $(date -u -d "0 $ENDTIME sec - $STARTTIME sec" +"%H:%M:%S") >> $LOGFILE

cp ${FOLDER}${FILENAME} ${DESTINATION}
cp ${LOGFILE} ${DESTINATION}
cp ${FOLDER}CONVERTEDGEN_${RANDOMSTRING}.root ${DESTINATION}
rm -r ${FOLDER}

