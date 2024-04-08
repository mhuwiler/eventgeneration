#! /usr/bin/env python
# Author: Yuta Takahashi
# Description: converts GENSIM sample to a simplified format for generator-level analysis
# http://home.thep.lu.se/~torbjorn/pythia81html/ParticleProperties.html
# ./convertGENSIM.py /pnfs/psi.ch/cms/trivcat/store/user/ineuteli/samples/SLQ-s_M-1000_MGP_GENSIM/*GENSIM*.root -o checkGENSIM/SLQ-s_M-1000_MGP_LOPDF_CP2_GENSIM_simple2.root -n 100
# ./convertGENSIM.py /pnfs/psi.ch/cms/trivcat/store/user/ineuteli/samples/SLQ-s_M-1000_MGonly_GENSIM/*GENSIM*.root -o checkGENSIM/SLQ-s_M-1000_MGonly_LOPDF_CP2_GENSIM_simple2.root -n 100
import time
start = time.time()
import os, sys, glob, copy, math
from math import log, ceil, exp
import ROOT; ROOT.PyConfig.IgnoreCommandLineOptions = True
from ROOT import TFile, TH1F, TTree, gStyle, TH2F, TList, TObject, TObjArray
from DataFormats.FWLite import Events, Handle
import numpy as num
#from utils import *
from array import array
from math import sqrt

from argparse import ArgumentParser
usage = """Converts GENSIM sample to a simplified format for generator-level analysis."""
parser = ArgumentParser(prog="fragment_GS", description=usage, epilog="Success!")
parser.add_argument('infiles',         nargs='*',
                    metavar='INFILE',  help="signal to generate events for" )
parser.add_argument('-o', '--out',     dest='outfile', type=str, default=None, action='store',
                    metavar='OUTFILE', help="output file" )
parser.add_argument('-n', '--nmax',    dest='Nmax', type=int, default=-1, action='store',
                                       help="number of event to be generated in each job" )
parser.add_argument('-d','--dry', action = 'store_true', help = 'Run in dry mode (just displaying WP but not creating workspaces)')
parser.add_argument('-v', '--verbose', dest="verbose", type=int, action='store', default=0, help="Print out more messages.")
args = parser.parse_args()

gStyle.SetOptStat(11111)

# Setting verbosity levels
if args.verbose == 0:
  verbose2 = False
  verbose3 = False
  verbose = False
elif args.verbose == 1: 
  verbose2 = True
  verbose3 = False
  verbose = False
elif args.verbose == 2: 
  verbose2 = True
  verbose3 = True
  verbose = False
else: 
  verbose2 = True
  verbose3 = True
  verbose = True



def main():

  # SETTING
  director  = 'root://t3dcachedb.psi.ch:1094/'
  Nmax      = args.Nmax
  infileset = [ ]

  # USER FILES
  if args.infiles:
    infiles = [director+f if f.startswith('/pnfs/psi.ch/cms') else f for f in args.infiles]
    if args.outfile:
      outfile = args.outfile
    else:
      #print red('No outfile specified, abort.')
      print 'No outfile specified, abort.'
      raise ValueError()
    infileset.append(("User input",infiles,outfile))
  else:
    raise IOError("No input given to run on.")

  # CONVERT
  for title, infiles, outfile in infileset:
    print ">>> %s"%bold(title)
    print ">>>   input files:"
    for file in infiles:
      print ">>>     %s"%(file)
    print ">>>   output file: %s"%(outfile)
    convertGENSIM(infiles,outfile,Nmax=Nmax)
    print ">>> "

  print ">>>   done in in %s"%(formatTime(time.time()-start))


def convertGENSIM(infiles,outfilename,Nmax=-1):
  """Loop over GENSIM events and save custom trees."""
  start1 = time.time()

  B0 = [511]
  Dstar = [413]
  D0 = [421]
  K = [321, 211]

  particles = [511, 413, 421, 17, 18, 321, 211]


  print ">>>   loading files..."
  events  = Events(infiles)

  if (not args.dry): 
    outfile = TFile(outfilename, 'RECREATE')  

    print ">>>   creating trees and branches..."
    tree  = TTree('GenEvents',   'GenEvents') 

    # EVENT
    tree.addBranch('nBgen',          'i')
    tree.addBranch("B0_pt", 'd')
    tree.addBranch("B0_eta", 'd')
    tree.addBranch("B0_phi", 'd')
    tree.addBranch("B0_m", 'd')
    tree.addBranch("B0_q", 'd')
    tree.addBranch("Dstar_pt", 'd')
    tree.addBranch("Dstar_eta", 'd')
    tree.addBranch("Dstar_phi", 'd')
    tree.addBranch("Dstar_m", 'd')
    tree.addBranch("Dstar_q", 'd')
    tree.addBranch("D0_pt", 'd')
    tree.addBranch("D0_eta", 'd')
    tree.addBranch("D0_phi", 'd')
    tree.addBranch("D0_m", 'd')
    tree.addBranch("D0_q", 'd')
    tree.addBranch("K_pt", 'd')
    tree.addBranch("K_eta", 'd')
    tree.addBranch("K_phi", 'd')
    tree.addBranch("K_m", 'd')
    tree.addBranch("K_q", 'd')
    tree.addBranch("pi_pt", 'd')
    tree.addBranch("pi_eta", 'd')
    tree.addBranch("pi_phi", 'd')
    tree.addBranch("pi_m", 'd')
    tree.addBranch("pi_q", 'd')
    tree.addBranch("pis_pt", 'd')
    tree.addBranch("pis_eta", 'd')
    tree.addBranch("pis_phi", 'd')
    tree.addBranch("pis_m", 'd')
    tree.addBranch("pis_q", 'd')
    tree.addBranch("tau_pt", 'd')
    tree.addBranch("tau_eta", 'd')
    tree.addBranch("tau_phi", 'd')
    tree.addBranch("tau_m", 'd')
    tree.addBranch("tau_q", 'd')
    tree.addBranch("tauPi_pt", 'd')
    tree.addBranch("tauPi_eta", 'd')
    tree.addBranch("tauPi_phi", 'd')
    tree.addBranch("tauPi_m", 'd')
    tree.addBranch("tauPi_q", 'd')
    tree.addBranch("tauPi0_pt", 'd')
    tree.addBranch("tauPi0_eta", 'd')
    tree.addBranch("tauPi0_phi", 'd')
    tree.addBranch("tauPi0_m", 'd')
    tree.addBranch("tauPi0_q", 'd')
    tree.addBranch("nutau_pt", 'd')
    tree.addBranch("nutau_eta", 'd')
    tree.addBranch("nutau_phi", 'd')
    tree.addBranch("nutau_m", 'd')
    tree.addBranch("nutau_q", 'd')
    tree.addBranch("nutaubar_pt", 'd')
    tree.addBranch("nutaubar_eta", 'd')
    tree.addBranch("nutaubar_phi", 'd')
    tree.addBranch("nutaubar_m", 'd')
    tree.addBranch("nutaubar_q", 'd')
    tree.addBranch("D0_vz", 'd')
    tree.addBranch("D0_vx", 'd')
    tree.addBranch("D0_vy", 'd')
    tree.addBranch("Dstar_vx", 'd')
    tree.addBranch("Dstar_vy", 'd')
    tree.addBranch("Dstar_vz", 'd')
    tree.addBranch("mu_vz", 'd')
    tree.addBranch("mu_vx", 'd')
    tree.addBranch("mu_vy", 'd')
    tree.addBranch("D0_fl", 'd')
    tree.addBranch("Dstar_fl", 'd')
    tree.addBranch("D0Dstar_fl", 'd')
  

  handle_gps,    label_gps    = Handle('std::vector<reco::GenParticle>'), 'genParticles'
  handle_weight, label_weight = Handle('GenEventInfoProduct'), 'generator'

  evtid = 0
  sec_per_evt = 0.023 # seconds per event
  nevents = Nmax if (Nmax>0 and Nmax<events.size()) else events.size()

  print ">>>   start processing %d events, ETA %s..."%(nevents,formatTimeShort(sec_per_evt*nevents))
  step = stepsize(nevents)
  start_proc = time.time()

  count = 0
  moreThanOneMuon = 0

  # LOOP OVER EVENTS
  for event in events:
      # print ' --- NEW EVENT'
      # print '='*30
      # print evtid
      if (evtid >= nevents): break
      if ((evtid > 0) and (evtid%step == 0)): print ">>>     processed %4s/%d events, ETA %s"%(evtid,nevents,ETA(start_proc,evtid+1,nevents))
      evtid += 1

      event.getByLabel(label_gps,handle_gps)
      gps = handle_gps.product()

      event.getByLabel(label_weight,handle_weight)
      gweight = handle_weight.product()
      weight = gweight.weight()

      # GEN PARTICLES
      gps_B = [p for p in gps if isFinal(p) and abs(p.pdgId()) in particles]

      #printDecayChain(gps_B)

      gps_b0gen     = [p for p in gps if (abs(p.pdgId()) == 511) and isFinal(p)] #abs(p.pdgId())==513 or 
      gps_b0gen     .sort(key=lambda p: p.pt(), reverse=True)

      muons = [p for p in gps if (abs(p.pdgId()) == 13) and isFinal(p) and (abs(p.eta()) < 1.5) and (p.pt() > 6.)]
      muons.sort(key=lambda p: p.pt(), reverse=True)

      if (verbose): printDecayChain(gps_b0gen)

      if (not args.dry): tree.nBgen[0] = len(gps_b0gen)


      nSignalPerEvent = 0

      for i, B0 in enumerate(gps_b0gen): 
        if (verbose3): print "Found B0 candidate with PDG ID: {}.".format(B0.pdgId())
        # variables 
        matched = False
        nB0 = 1
        nDstar = 0 
        nD0 = 0
        nTaus = 0
        nPi = 0
        nK = 0
        nPis = 0
        nTauPis = 0
        nPi0 = 0
        nNu = 0
        nNubar = 0
        nOther = 0
        nOtherTau = 0
        tauPi = []
        tauPi0 = []
        Dstar = None
        D0 = None
        Kaon = None
        Pion = None
        slowPion = None
        daughters = [B0.daughter(i) for i in range(B0.numberOfDaughters())]

        for j, dau in enumerate(daughters): 
          pdgid = dau.pdgId()
          gdaus = [dau.daughter(j) for j in range(dau.numberOfDaughters())]
          if abs(pdgid) == 413: 
            nDstar += 1
            Dstar = dau
            if (verbose3): print "Found Dstar candidate with PDG ID: {}, as daugter of a B0".format(pdgid)
            if (not (dau.status() == 2) and verbose2): print "WARNING: particle not decayed. "
            for k, gdau in enumerate(gdaus): 
              pdgid = gdau.pdgId()
              ggdaus = [gdau.daughter(idx) for idx in range(gdau.numberOfDaughters())]
              if (abs(pdgid) == 421): 
                nD0 += 1 
                D0 = gdau
                if (verbose3): print "Found D0 candidate with PDG ID: {}, as daughter of a Dstar.".format(pdgid)
                if (not (gdau.status() == 2) and verbose2): print "WARNING: particle not decayed. "
                for l, ggdau in enumerate(ggdaus): 
                  pdgid = ggdau.pdgId()
                  if (abs(pdgid) == 321): 
                    nK += 1
                    Kaon = ggdau
                    if (verbose3): print "Found K candidate with PDG ID: {}, as daughter of a D0. ".format(pdgid)
                    #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                    if (ggdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
                  elif (abs(pdgid) == 211): 
                    nPi += 1
                    Pion = ggdau
                    if (verbose3): print "Found Pi candidate with PDG ID: {}, as daughter of a D0. ".format(pdgid)
                    #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                    if (ggdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
                  else: 
                    if (verbose2): print "WARNING: found additional daughter of D0, with PDG ID {} and {} daughters. ".format(pdgid, ggdau.numberOfDaughters())
                    nOther += 1
              elif (abs(pdgid) == 211): 
                nPis += 1
                slowPion = gdau
                if (verbose3): print "Found Pi candidate with PDG ID: {}, as daughter of a Dstar. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
              else: 
                if (verbose2): print "WARNING: found additional daughter of Dstar, with PDG ID {} and {} daughters. ".format(pdgid, gdau.numberOfDaughters())
                nOther += 1

          elif abs(pdgid) == 15: 
            nTaus += 1 
            tau = dau
            if (verbose3): print "Found tau candidate with PDG ID: {} as daughter of a B0.".format(pdgid)
            if (not (dau.status() == 2) and verbose2): print "WARNING: particle not decayed. "
            for k, gdau in enumerate(gdaus): 
              pdgid = gdau.pdgId()
              ggdaus = [gdau.daughter(idx) for idx in range(gdau.numberOfDaughters())]
              if (abs(pdgid) == 211): 
                nTauPis += 1
                tauPi.append(gdau)
                if (verbose3): print "Found Pi candidate with PDG ID: {}, as daughter of a tau. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
              elif (abs(pdgid) == 321): 
                nTauPis += 1
                tauPi.append(gdau)
                if (verbose3): print "Found K candidate with PDG ID: {}, as daughter of a tau. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
              elif (abs(pdgid) == 30113): 
                nTauPis += 2
                tauPi.append(gdau)
                if (verbose3): print "Found rho candidate with PDG ID: {}, as daughter of a tau. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "WARNING: has further daughters! "
              elif (abs(pdgid) == 111): 
                nPi0 += 1
                tauPi0.append(gdau)
                if (verbose3): print "Found Pi0 candidate with PDG ID: {}, as daughter of a tau. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "INFO: has further daughters! "
              elif (abs(pdgid) == 16): 
                nNubar += 1
                nuBar = gdau
                if (verbose3): print "Found nutaubar candidate with PDG ID: {}, as daughter of a tau. ".format(pdgid)
                #if (not (gdau.status() == 2)): print "WARNING: particle not decayed. " #TODO: put here the status of final particles
                if (gdau.numberOfDaughters() > 0 and verbose2): print "ERROR: has further daughters! "
              else: 
                if (verbose3): print "INFO: found additional daughter of tau, with PDG ID {} and {} daughters. ".format(pdgid, gdau.numberOfDaughters())
                nOtherTau += 1

          elif (abs(pdgid) == 16): 
            nNu += 1
            nu = dau
            if (verbose3): print "Found nutau candidate with PDG ID: {}".format(pdgid)
            #if (not (dau.status() == 2)): print "WARNING: particle not decayed. "
            if (dau.numberOfDaughters() > 0 and verbose2): print "ERROR: found additional daughter of nutau!"

          else: 
            if(verbose2): print "WARNING: found additional daughter of B0, with PDG ID {} and {} daughters. ".format(pdgid, dau.numberOfDaughters())
            nOther += 1

        DstarMatched = ((nB0 == 1) and (nDstar == 1) and (nD0 == 1) and (nK == 1) and (nPi == 1) and (nPis == 1))
        DecayMatched = DstarMatched and (nTaus == 1) and (nNu == 1) and (nNubar== 1)
        DstarMatchedStrict = DstarMatched and (nOther == 0)
        DecayMatchedStrict = DecayMatched and (nOther == 0)
        additional = (nOther >= 1)
        tauMatched = ((nTauPis == 3))
        tau3prong = ((nTauPis >= 3))
        trigmatched = (len(muons)>0)
        matched =  DstarMatched and trigmatched and tau3prong and tauMatched

        if (verbose2): print "Stats: Dstar {}, additional {}, DstarStrict {}, tauMatched {}, matched {}".format(DstarMatched, additional, DstarMatchedStrict, tauMatched, matched)

        if (matched): 
          count += 1
          nSignalPerEvent += 1
          sortedTauPis = sorted(tauPi, key=lambda obj: obj.pt())
          assert(len(sortedTauPis) == 3)
          tauPi = [ sortedTauPis[0] ] #picking the first one
          if (not args.dry): 
            tree.B0_pt[0] = B0.pt()
            tree.B0_eta[0] = B0.eta()
            tree.B0_phi[0] = B0.phi()
            tree.B0_m[0] = B0.mass()
            tree.B0_q[0] = B0.charge()
            tree.Dstar_pt[0] = Dstar.pt()
            tree.Dstar_eta[0] = Dstar.eta()
            tree.Dstar_phi[0] = Dstar.phi()
            tree.Dstar_m[0] = Dstar.mass()
            tree.Dstar_q[0] = Dstar.charge()
            tree.D0_pt[0] = D0.pt()
            tree.D0_eta[0] = D0.eta()
            tree.D0_phi[0] = D0.phi()
            tree.D0_m[0] = D0.mass()
            tree.D0_q[0] = D0.charge()
            tree.K_pt[0] = Kaon.pt()
            tree.K_eta[0] = Kaon.eta()
            tree.K_phi[0] = Kaon.phi()
            tree.K_m[0] = Kaon.mass()
            tree.K_q[0] = Kaon.charge()
            tree.pi_pt[0] = Pion.pt()
            tree.pi_eta[0] = Pion.eta()
            tree.pi_phi[0] = Pion.phi()
            tree.pi_m[0] = Pion.mass()
            tree.pi_q[0] = Pion.charge()
            tree.pis_pt[0] = slowPion.pt()
            tree.pis_eta[0] = slowPion.eta()
            tree.pis_phi[0] = slowPion.phi()
            tree.pis_m[0] = slowPion.mass()
            tree.pis_q[0] = slowPion.charge()
            tree.tau_pt[0] =tau.pt()
            tree.tau_eta[0] =tau.eta()
            tree.tau_phi[0] =tau.phi()
            tree.tau_m[0] =tau.mass()
            tree.tau_q[0] =tau.charge()
            for particle in tauPi: 
              tree.tauPi_pt[0] = particle.pt()
              tree.tauPi_eta[0] = particle.eta()
              tree.tauPi_phi[0] = particle.phi()
              tree.tauPi_m[0] = particle.mass()
              tree.tauPi_q[0] = particle.charge()
            for particle in tauPi0: 
              tree.tauPi0_pt[0] = particle.pt()
              tree.tauPi0_eta[0] = particle.eta()
              tree.tauPi0_phi[0] = particle.phi()
              tree.tauPi0_m[0] = particle.mass()
              tree.tauPi0_q[0] = particle.charge()
            tree.nutau_pt[0] = nu.pt()
            tree.nutau_eta[0] = nu.eta()
            tree.nutau_phi[0] = nu.phi()
            tree.nutau_m[0] = nu.mass()
            tree.nutau_q[0] = nu.charge()
            tree.nutaubar_pt[0] = nuBar.pt()
            tree.nutaubar_eta[0] = nuBar.eta()
            tree.nutaubar_phi[0] = nuBar.phi()
            tree.nutaubar_m[0] = nuBar.mass()
            tree.nutaubar_q[0] = nuBar.charge() 
            tree.D0_vz[0] = D0.vz()
            tree.D0_vx[0] = D0.vx()
            tree.D0_vy[0] = D0.vy()
            tree.Dstar_vx[0] = Dstar.vx()
            tree.Dstar_vy[0] = Dstar.vy()
            tree.Dstar_vz[0] = Dstar.vz()


            if (verbose):
              print "Next event in loop"
              print "Number of muons satisfying trigger: {}".format(len(muons))
            if trigmatched: 
              if (len(muons)>1): moreThanOneMuon+=1
              if (verbose):
                for muon in muons: 
                  print "Muon parent, grandparent: {}, {}".format(muon.mother().pdgId(), muon.mother().mother().pdgId())
                  content=""
                  content = printDecayLine(content, muon.mother().mother())
                  print content
              tree.mu_vz[0] = muons[0].vz()
              tree.mu_vx[0] = muons[0].vx()
              tree.mu_vy[0] = muons[0].vy()
              mu = muons[0]
              D0fl = sqrt((D0.vertex().x()-mu.vertex().x())**2 + (D0.vertex().y()-mu.vertex().y())**2 + (D0.vertex().z()-mu.vertex().z())**2)
              Dstarfl = sqrt((Dstar.vertex().x()-mu.vertex().x())**2 + (Dstar.vertex().y()-mu.vertex().y())**2 + (Dstar.vertex().z()-mu.vertex().z())**2)
              D0flDstar = sqrt((D0.vertex().x()-Dstar.vertex().x())**2 + (D0.vertex().y()-Dstar.vertex().y())**2 + (D0.vertex().z()-Dstar.vertex().z())**2)
              tree.D0_fl[0] = D0fl
              tree.Dstar_fl[0] = Dstarfl
              tree.D0Dstar_fl[0] = D0flDstar

            #Bmothers = [B0.mother(i) for i in range(B0.numberOfMothers())]
            #for m in Bmothers: print m.pdgId()
            #otherB = [p for p in gps if (([p.mother(i) for i in range(p.numberOfMothers())] == Bmothers) and (abs(p.pdgId()) in [511, 521, 513, 523, 531, 515, 525, 533, 535, 531, 545]) and (p != B0))]
            #if (len(otherB)==1): print "Other B: {}".format(otherB[0].pdgId())
            #print len(otherB)


            #print "vz diff: {} {} {} {} {} {} {}".format(D0.vertex().z(), Dstar.vertex().z(), mu.vertex().z(), D0fl, Dstarfl, B0.vertex().z(), B0.vertex().z()-Dstar.vertex().z())

  

            tree.Fill()
      
  eff = 0 if nevents ==0 else float(count)/float(nevents)
  print "Genmatched efficiency: {} ({}/{})".format(eff, count, nevents)
  print ">>>   processed %4s events in %s"%(nevents,formatTime(time.time()-start_proc))
  print "Number of events with more than one muon: {}".format(moreThanOneMuon)

  if (not args.dry): 
    print ">>>   writing to output file %s..."%(outfilename)
    outfile.Write()
    outfile.Close()

  print ">>>   done in in %s"%(formatTime(time.time()-start1))



root_dtype = {
  float: 'D',  int: 'I',  bool: 'O',
  'f':   'D',  'i': 'I',  '?':  'O',  'b': 'b', 'd':   'D'}

def printDecayLine(content, particle): 
  nDaughters = particle.numberOfDaughters()
  content+=bool(nDaughters)*"["+str(particle.pdgId())+" "+bool(nDaughters)*"=>"
  for i in range(0, nDaughters): 
    content = printDecayLine(content, particle.daughter(i))
  content+=bool(nDaughters)*"]"
  return content

def addBranch(self, name, dtype='f', default=None, standard=True):
   """Add branch with a given name, and create an array of the same name as address."""
   if hasattr(self,name):
     print "ERROR! TreeProducerCommon.addBranch: Branch of name '%s' already exists!"%(name)
     exit(1)
   if isinstance(dtype,str):
     if dtype.lower()=='f': # 'f' is only a 'float32', and 'F' is a 'complex64', which do not work for filling float branches
       dtype = float        # float is a 'float64' ('f8')
     elif dtype.lower()=='i': # 'i' is only a 'int32'
       dtype = int            # int is a 'int64' ('i8')
   if standard:
     setattr(self,name,num.zeros(1,dtype=dtype))
     self.Branch(name, getattr(self,name), '%s/%s'%(name,root_dtype[dtype]))
     if default!=None:
       getattr(self,name)[0] = default
   else:
     l = array('f', [0.])
     setattr(self,name,TObjArray(l))
     # self.Branch(name, getattr(self, name))
     print type(getattr(self, name))
     self.Branch(getattr(self, name))
TTree.addBranch = addBranch

def p4sumvis(particles):
  #import pdb; pdb.set_trace()
  visparticles = copy.deepcopy([p for p in particles if abs(p.pdgId()) not in [12, 14, 16]])
  p4 = visparticles[-1].p4() if particles else 0.
  visparticles.pop()
  for p in visparticles:
      p4 += p.p4()
  return p4

def finalDaughters(particle, daughters):
  """Fills daughters with all the daughters of particle recursively."""
  if particle.numberOfDaughters()==0:
    daughters.append(particle)
  else:
    foundDaughter = False
    for i in range( particle.numberOfDaughters() ):
      dau = particle.daughter(i)
      if dau.status()>=1:
        daughters = finalDaughters( dau, daughters )
        foundDaughter = True
    if not foundDaughter:
      daughters.append(particle)
  return daughters

def tauDecayMode(tau):
  unstable = True
  dm = 'tau'
  final_daughter = tau
  while unstable:
    nod = tau.numberOfDaughters()
    for i in range(nod):
      dau = tau.daughter(i)
      if abs(dau.pdgId())==11 and dau.status()==1:
        dm = 'ele'
        final_daughter = dau
        unstable = False
        break
      elif abs(dau.pdgId())==13 and dau.status()==1:
        dm = 'muon'
        final_daughter = dau
        unstable = False
        break
      elif abs(dau.pdgId())==15: #taus may do bremsstrahlung
        dm = 'tau'
        final_daughter = dau
        tau = dau # check its daughters
        break
      elif abs(dau.pdgId()) not in (12, 14, 16):
        unstable = False
        break
  return dm

def diTauDecayMode(decay1,decay2):
  if decay1=='ele' and decay2=='ele':
    return 5, 'ee'
  elif decay1=='muon' and decay2=='muon':
    return 3, 'mm'
  elif (decay1=='ele' and decay2=='muon') or (decay1=='muon' and decay2=='ele'):
    return 4, 'em'
  elif (decay1=='tau' and decay2=='ele') or (decay1=='ele' and decay2=='tau'):
    return 2, 'et'
  elif (decay1=='tau' and decay2=='muon') or (decay1=='muon' and decay2=='tau'):
    return 1, 'mt'
  elif decay1=='tau' and decay2=='tau':
    return 0, 'tt'
  else:
    return -1, 'anything'

def deltaR(eta1, phi1, eta2, phi2):
  deta = eta1 - eta2
  dphi = deltaPhi(phi1, phi2)
  return math.sqrt(deta*deta+dphi*dphi)

def deltaPhi(phi1, phi2):
  """Computes delta phi, handling periodic limit conditions."""
  res = phi1 - phi2
  while res > math.pi:
    res -= 2*math.pi
  while res<-math.pi:
    res += 2*math.pi
  return res

def cleanObjectCollection(objects, masks, dRmin, mfrac=-1.):
  """Masks objects using a deltaR cut."""
  if len(objects)==0 or len(masks)==0:
    return objects, []
  cleanObjects = [ ]
  dirtyObjects = [ ]
  for object in objects:
    overlap = False
    for mask in masks:
        dR = deltaR(object.eta(),object.phi(),mask.eta(),mask.phi())
        if dR<dRmin:
          if mfrac < 0:
            overlap = True
            break
          else:
            if object.mass() > (1.-mfrac)*mask.mass() and object.mass() <(1.+mfrac)*mask.mass():
              overlap = True
              break
    if overlap:
      dirtyObjects.append(object)
    else:
      cleanObjects.append(object)

  # print 'in cleaner: have %i cleaned objects and %i dirty objects.' % (len(cleanObjects), len(dirtyObjects))
  return cleanObjects, dirtyObjects

def isFinal(p):
  # check if one daughter is final and has same PID, then it's not final
  return not (p.numberOfDaughters()==1 and p.daughter(0).pdgId()==p.pdgId())

def isFinalM(p):
  #print p.numberOfDaughters(), p.daughter(0).pdgId(), p.pdgId(), p.status()
  #return p.numberOfDaughters()==3
  return not (p.numberOfDaughters()==3 and p.daughter(0).pdgId()==p.pdgId())

def printParticle(p):
  string = "Particle with pdId %9d: status=%2d, pt=%7.2f, eta=%5.2f, phi=%5.2f, final=%5s"%(p.pdgId(),p.status(),p.pt(),p.eta(),p.phi(),isFinal(p))
  if p.numberOfMothers()>=2:
    string += ", mothers %s, %s"%(p.mother(0).pdgId(),p.mother(1).pdgId())
  elif p.numberOfMothers()==1:
    string += ", mother %s"%(p.mother(0).pdgId())
  if p.numberOfDaughters()>=2:
    string += ", daughters %s, %s"%(p.daughter(0).pdgId(),p.daughter(1).pdgId())
  elif p.numberOfDaughters()==1:
    string += ", daughter %s"%(p.daughter(0).pdgId())
  print string

def printDecayChain(mothers):
  for m in mothers:
    daus   = []
    gdaus  = []
    ggdaus = []
    print '='*10 + ' New mother:'
    printParticle(m)
    for d_idx in range(m.numberOfDaughters()):
      d = m.daughter(d_idx)
      daus.append(d)
      # printParticle(d)
    print '-'*10 + ' Daughters:'
    for d in daus:
      printParticle(d)
      for g_idx in range(d.numberOfDaughters()):
        g = d.daughter(g_idx)
        gdaus.append(g) 
    print '-'*10 + ' Grand daughters:'
    for g in gdaus:
      printParticle(g)
      for gg_idx in range(g.numberOfDaughters()):
        gg = g.daughter(gg_idx)
        ggdaus.append(gg)
    print '-'*10 + ' Great grand daughters:'
    for gg in ggdaus:
      printParticle(gg)




  for g_idx in range(d.numberOfDaughters()):
    g = d.daughter(g_idx)
    printParticle(g)
    for gg_idx in range(d.numberOfDaughters()):
      gg = d.daughter(gg_idx)
      printParticle(gg)

def formatTime(seconds):
  minutes, seconds = divmod(seconds, 60)
  hours,   minutes = divmod(minutes, 60)
  if   hours:   return "%d hours, %d minutes and %.3g seconds"%(hours,minutes,seconds)
  elif minutes: return "%d minutes and %.3g seconds"%(minutes,seconds)
  return "%.3g seconds"%(seconds)

def formatTimeShort(seconds):
  minutes, seconds = divmod(seconds, 60)
  hours,   minutes = divmod(minutes, 60)
  return "%02d:%02d:%02d"%(hours,minutes,seconds)

def bold(string):
  return "\033[1m%s\033[0m"%(string)

def ETA(start,iJob,nJobs):
  return formatTimeShort((time.time()-start)*(nJobs-iJob)/iJob)

def stepsize(total):
  if (total <= 0): return 0
  return min(max(10**(ceil(log(total,10))-1),20),100)

def ensureDir(dir):
  if not os.path.exists(dir):
    os.makedirs(dir)
    print ">>> made directory %s\n>>>"%(dir)
  return dir

class Jet:
  """A simple jet information container class"""
  pt   = -1.
  eta  = -9.
  phi  = -9.
  mass = -1.
  def __init__(self, pt, eta, phi, mass):
    self.pt   = pt
    self.eta  = eta
    self.phi  = phi
    self.mass = mass



if __name__=='__main__':
  print ">>> "
  main()
  print ">>> done\n"
