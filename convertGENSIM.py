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
from utils import *
from array import array

from argparse import ArgumentParser
usage = """Converts GENSIM sample to a simplified format for generator-level analysis."""
parser = ArgumentParser(prog="fragment_GS", description=usage, epilog="Success!")
parser.add_argument('infiles',         nargs='*',
                    metavar='INFILE',  help="signal to generate events for" )
parser.add_argument('-o', '--out',     dest='outfile', type=str, default=None, action='store',
                    metavar='OUTFILE', help="output file" )
parser.add_argument('-n', '--nmax',    dest='Nmax', type=int, default=-1, action='store',
                                       help="number of event to be generated in each job" )
args      = parser.parse_args()

gStyle.SetOptStat(11111)
decaydict = { 'ele': 0, 'muon': 1, 'tau': 2 }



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

  lqids = [9000008, 9000009]
  xids  = [9000006, 9000007]
  dmids = [9000005]

  B0 = [511]
  Dstar = [413]
  D0 = [421]
  K = [321, 211]

  particles = [511, 413, 421, 17, 18, 321, 211]


  print ">>>   loading files..."
  events  = Events(infiles)
  outfile = TFile(outfilename, 'RECREATE')

  print ">>>   creating trees and branches..."
  tree_event  = TTree('event',   'event')

  # EVENT
  tree_event.addBranch('nbgen',          'i')
  tree_event.addBranch('nbcut',          'i')
  tree_event.addBranch('nbcut50',        'i')
  tree_event.addBranch('njet',           'i')
  tree_event.addBranch('ntau',           'i')
  

  handle_gps,    label_gps    = Handle('std::vector<reco::GenParticle>'), 'genParticles'
  handle_jets,   label_jets   = Handle('std::vector<reco::GenJet>'), 'ak4GenJets'
  handle_met,    label_met    = Handle('vector<reco::GenMET>'), 'genMetTrue'
  handle_weight, label_weight = Handle('GenEventInfoProduct'), 'generator'

  evtid = 0
  sec_per_evt = 0.023 # seconds per event
  Ntot = Nmax if Nmax>0 else events.size()
  print ">>>   start processing %d events, ETA %s..."%(Ntot,formatTimeShort(sec_per_evt*Ntot))
  step = stepsize(Ntot)
  start_proc = time.time()

  # LOOP OVER EVENTS
  for event in events:
      # print ' --- NEW EVENT'
      # print '='*30
      # print evtid
      if Nmax>0 and evtid>=Nmax: break
      if evtid>0 and evtid%step==0: print ">>>     processed %4s/%d events, ETA %s"%(evtid,Ntot,ETA(start_proc,evtid+1,Ntot))
      evtid += 1
      #tree_event.event_id[0] = evtid

      event.getByLabel(label_gps,handle_gps)
      gps = handle_gps.product()

      event.getByLabel(label_met,handle_met)
      met = handle_met.product()

      event.getByLabel(label_weight,handle_weight)
      gweight = handle_weight.product()
      weight = gweight.weight()

      # GEN PARTICLES
      gps_final    = [p for p in gps if isFinal(p) and abs(p.pdgId()) in [5,6,15,16]+lqids + dmids + xids]
      gps_mother   = [p for p in gps_final if abs(p.pdgId()) in lqids and p.status()>60]
      gps_mother   .sort(key=lambda p: p.pt(), reverse=True)

      
      gps_tau      = [p for p in gps_final if abs(p.pdgId())==15 and p.status()==2]
      gps_tau      .sort(key=lambda p: p.pt(), reverse=True)

      gps_B = [p for p in gps if isFinal(p) and abs(p.pdgId()) in particles]

      #printDecayChain(gps_B)

      gps_b0gen     = [p for p in gps if (abs(p.pdgId())==513 or abs(p.pdgId()) == 511) and isFinal(p)]
      gps_b0gen     .sort(key=lambda p: p.pt(), reverse=True)
      printDecayChain(gps_b0gen)



root_dtype = {
  float: 'D',  int: 'I',  bool: 'O',
  'f':   'D',  'i': 'I',  '?':  'O',  'b': 'b', }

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
