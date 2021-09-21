#! /bin/bash
# This is my batch script
#SBATCH --mem=24000
#SBATCH --account=t3
#SBATCH --cpus-per-task=4
#SBATCH --time=48:00:00
#SBATCH --partition=long

# now start our executable
RANDOMSTRING=$(echo $RANDOM | md5sum | head -c 20; echo;)

EXECUTABLE=${1}
NAME="${EXECUTABLE%%_*}"
LOGFILE=./${NAME}.log
FOLDER=/scratch/mhuwiler/Analysis/production/${RANDOMSTRING}/
FILENAME=${2} #GENSIM_${NAME}.root
DESTINATION=/pnfs/psi.ch/cms/trivcat/store/user/mhuwiler/Analysis/submit/GenStudyQCD/ #/work/mhuwiler/software/Analysis/CMSSW_10_6_8/src/EXOVVNtuplizerRunII/Ntuplizer/submit/production${3}/

LOGFILENAME=$LOGFILE
LOGFILE=$FOLDER$LOGFILE

RETRY=3

echo Starting job

mkdir -p ${FOLDER}

#mkdir -p ${DESTINATION}
xrdfs t3dcachedb03.psi.ch mkdir -p /${DESTINATION}/

echo "Arguments: ${1} ${2} ${3}"

STARTTIME=$(date +%s.%N)
#cmsRun config_MCfull.py 2>&1 | tee runtest.log
cmsRun ${EXECUTABLE} outfilename=${FOLDER}${FILENAME} numEvents=${3} nThreads=1 &> $LOGFILE

ENDTIME=$(date +%s.%N)
echo "Execution time:" $(date -u -d "0 $ENDTIME sec - $STARTTIME sec" +"%H:%M:%S") >> $LOGFILE

root -l -q ${FOLDER}${FILENAME} &>> $LOGFILE
#cp ${FOLDER}${FILENAME} ${DESTINATION}${FILENAME}
#cp ${LOGFILE} ${DESTINATION}/${LOGFILE}
xrdcp -f -C adler32 ${FOLDER}${FILENAME} root://t3dcachedb03.psi.ch/${DESTINATION}
STATUS=$?
COUNT=0
while [ $STATUS -ne 0 ] && [ $COUNT -le $RETRY ]
do
	xrdcp -f -C adler32 ${FOLDER}${FILENAME} root://t3dcachedb03.psi.ch/${DESTINATION}
	STATUS=$?
	sleep 30s
	((COUNT++))
done
xrdcp -f -C adler32 ${LOGFILE} root://t3dcachedb03.psi.ch/${DESTINATION}${LOGFILENAME}
STATUS=$?
COUNT=0
while [ $STATUS -ne 0 ] && [ $COUNT -le $RETRY ]
do
	xrdcp -f -C adler32 ${LOGFILE} root://t3dcachedb03.psi.ch/${DESTINATION}${LOGFILENAME}
	STATUS=$?
	sleep 30s
	((COUNT++))
done
#sleep 180s
rm -r ${FOLDER}

