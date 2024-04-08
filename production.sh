
JOB_NAME='new_miniaod'    # "${2#*=}"

#ConfigReleaseReco=CMSSW_11_2_0

echo "=================  Starting cmssw environment prepration ====================" >> job.log

#cat /proc/cpuinfo

#export SCRAM_ARCH=slc7_amd64_gcc900
#export VO_CMS_SW_DIR=/cvmfs/cms.cern.sh
#source $VO_CMS_SW_DIR/cmsset_default.sh


#tar -xvf release.tar

#cd ${ConfigReleaseReco}/src
#scramv1 b ProjectRename
#scram b 
#eval `scram runtime -sh`
#cd ../../

# Parsing options
CONFIGFILE="somefile" #"BPH-RunIIFall18GS-BtoDstarTauNuSigB0_cfg.py"
NEVENTS="notanumber"
GERNONLY=false

while [ "$1" != "" ]; do # Looping over all arguments, see shift
	if [[ $1 =~ "config=" ]]; then # If the argument contains 'config='
		IFS='=' tokens=( $1 ) # Separate the string according to '=' 
		if [[ ${#tokens[@]} -ne 2 ]]; then # If the array does not contain 2 elements 
			echo "ERROR: please specify the config file as follows 'config=CONFIGFILENAME'"
			#exit 1
		fi
		CONFIGFILE="${tokens[1]}" # Setting CONFIGFILE as the second element of the array
	elif [[ $1 =~ "nevents=" ]]; then # If the argument contains 'config='
		IFS='=' tokens=( $1 ) # Separate the string according to '=' 
		if [[ ${#tokens[@]} -ne 2 ]]; then # If the array does not contain 2 elements 
			echo "ERROR: please specify the config file as follows 'nevents=XXXX'"
			#exit 1
		fi
		NEVENTS="${tokens[1]}" # Setting CONFIGFILE as the second element of the array
	elif [[ $1 =~ "genonly" ]]; then # If the argument contains 'config='
		IFS='=' tokens=( $1 ) # Separate the string according to '=' 
		if [[ ${#tokens[@]} -ne 2 ]]; then # If the array does not contain 2 elements 
			echo "ERROR: You must provide the option as 'genonly=1' (the part after the '=' is ignored but it must be provided under this format)"
			#exit 1
		fi
		GENONLY=true # Hack, here we ignore the second argument. As long as option genonly is provided we do gen only
	else 
		echo "WARNING: Unknown argument: $1"
	fi

	shift # Shifting down all command line arguments by 1 entry

done


echo "================= PB: Input Paramateres ========================================">> job.log
#echo $JOB_NAME
#echo $NEVENTS
#echo $NCORES
echo $(pwd -P)

cp DECAY_BELLE2_ADAPTED.DEC $CMSSW_BASE/src
cp evt.pdl $CMSSW_BASE/src
sleep 2


echo "================= PB: CMSRUN starting Step 1 ====================" >> job.log

cmsRun -j ${JOB_NAME}_step1.log ${CONFIGFILE} numEvents=${NEVENTS} &> gensim.log #BPH-RunIIFall18GS-BtoDstarTauNuSigB0_cfg.py
#cmsRun -j step1.log -p step1.py
sleep 2

if [ "$GENONLY" = true ]; then
	echo "Doing GEN step and converting only"
	#pip install --user numpy array #python -m pip install --user os sys glob copy math time numpy utils array
	#python convertGENSIM.py MINIAOD.root -o CONVERTEDGEN.root &> conversion.log
	#cmsRun stepdummy.py input=MINIAOD.root output=CONVERTEDGEN.root &> conversion.log
	cmsRun -e -j FrameworkJobReport.xml -p stepverydummy.py
	sleep 2

else

	mv MINIAOD.root GEN.root #Hack to have only MINIAOD.root staged to output 	

	cmsRun -j ${JOB_NAME}_simstep.log -p simstep.py
	sleep 2	

	echo "================= PB: CMSRUN starting Step 2 ====================" >> job.log	

	cmsRun -j ${JOB_NAME}_step2.log -p step2.py
	sleep 2	

	#cmsRun -j ${JOB_NAME}_hltstep.log -p hltstep.py
	#sleep 2
	env -i HOME="$HOME" LC_CTYPE="${LC_ALL:-${LC_CTYPE:-$LANG}}" USER="$USER" ./processhltstep.sh 	

	echo "================= PB: CMSRUN starting Step 2 ====================" >> job.log	

	cmsRun -j ${JOB_NAME}_step3.log -p step3.py
	sleep 2	

	echo "================= PB: CMSRUN starting MiniAODs  ====================" >> job.log	

	#cmsRun -j ${JOB_NAME}_mini0.log -p miniaod_0.py
	#cmsRun -j ${JOB_NAME}_mini1.log -p miniaod_1.py
	#cmsRun -j ${JOB_NAME}_mini1.log -p miniaod_2.py
	cmsRun -e -j FrameworkJobReport.xml -p step4.py	

	echo "================= PB: End ====================" >> job.log

fi

ls -lhrt

echo $CMSSW_BASE

echo "done"








