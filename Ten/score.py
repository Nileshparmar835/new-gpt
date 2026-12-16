import numpy as np, json, subprocess as sp
from scipy.io import wavfile as wav
from scipy.signal import butter,sosfilt
from pathlib import Path
from board import board
d=Path('film')
sr,v=wav.read(d/'Hindi.wav');v=v.astype(float)/32768
N=len(v); T=np.arange(N)/sr;r=np.random.default_rng(28);beats=json.load(open(d/'timeline.json'))
env=np.sqrt((np.pad(v,(0,-N%1600)).reshape(-1,1600)**2).mean(1))
json.dump(np.minimum(1,env*10).tolist(),open(d/'env.json','w'))
M=np.zeros(N);F=M.copy();echo=F.copy()
def fx(dest,s,l,f,g,kind='tone'):
 i=int(s*sr);x=np.arange(min(int(l*sr),N-i))/sr
 if not len(x):return
 u=x/l;p=2*np.pi*f*x
 y=np.sin(p)+.32*np.sin(2.004*p)+.18*np.sin(3.01*p)
 E=np.minimum(1,180*x)*np.exp(-4*u)
 if kind=='bell':y+=.26*np.sin(4.2*p)+.08*np.sin(7.5*p)
 if kind=='impact':y=np.sin(p+18*(1-np.exp(-40*x)))+.35*np.sin(p*1.5)+r.normal(size=len(x))*.12*np.exp(-40*x)
 if kind in ['wind','rise','wood']:
  y=sosfilt(butter(2,[f,f*4],fs=sr,btype='band',output='sos'),r.normal(size=len(x)))*4
  if kind=='wood':y+=np.sin(p)*.8
  else:E=np.sin(np.pi*u)**2 if kind=='wind' else u**3
 if kind in ['creak','scream','siren']:
  z=p*(1+.08*u)+np.sin(x*38)*1.6+np.sin(x*97)*.4
  if kind=='siren':z=p+25*np.sin(x*7)
  y=np.sin(z)+.63*np.sin(z*2.01)+.28*np.sin(z*3.01)+.13*np.sin(z*4)
  E=np.sin(u*np.pi)**1.2
  if kind=='creak':E*=.55+.45*np.sin(x*71)
 dest[i:i+len(x)]+=g*y*E
def time(n):return beats[n-1]['start']
for n,b in enumerate(beats,1):
 s=b['start'];b['cue']=s
 if n in [1,9,11,14,17,24]:fx(F,s,1.45,51,.18,'impact')
 if n in [5,6,8,14,20,22]:
  z=v[int(s*sr):int(b['end']*sr)]
  for j in range(1,10):
   i=int((s+.093*j)*sr);echo[i:i+len(z)]+=z*(.39 if n in [14,22] else .18)*.78**j
for f in [48.9,49.15,73.41,98.17,146.73]:
 M+=.013*np.sin(T*2*np.pi*f+np.cos(T*1.44))*(.8+.24*np.sin(T*2.7+f))
M+=.011*np.sin(2*np.pi*196*T+1.8*np.sin(T*3.2))
for n in [2,13]:
 for k in [0,.27,.82]:fx(F,time(n)+.12+k,.38,139,.116,'wood')
for k,f in enumerate([587,523,440,392,415,440,293,277,294,0,440]):
 if f:fx(M,time(3)+k*1.03,2.3,f,.035,'bell')
for n in [4,7,12]:
 for k in range(3):fx(F,time(n)+k*.64,.37,85,.058,'wood')
for n in [6,16]:fx(F,time(n),1.56,248,.05,'creak')
fx(F,time(8)+.44,.68,692,.047,'scream');
for freq in [474,560,621,870]:fx(F,time(8)+.46,.65,freq,.022,'scream')
fx(F,time(8)+.55,.75,95,.2,'impact')
fx(F,time(10),2.95,584,.019,'siren')
fx(F,time(12),3.35,510,.015,'wind')
for k in np.arange(time(13),time(19),.763):
 fx(F,k,.34,56,.116,'impact');fx(F,k+.18,.2,71,.07,'impact')
for k in [.1,.27,.49]:fx(F,time(14)+k,.26,1434,.053,'bell')
fx(F,time(21)-.28,2.88,271,.032,'wind')
fx(F,time(22),time(24)-time(22),390,.057,'rise')
fx(F,time(24),1.34,376,.06,'scream')
for k in range(23):fx(F,time(24)+1.19+r.uniform(0,.29),.56,r.uniform(1500,3290),.021,'bell')
fx(F,time(24)+1.19,1,59,.21,'impact')
A=sosfilt(butter(2,[80,1500],btype='band',fs=sr,output='sos'),r.normal(size=N))*.022
for n,m in [(9,10),(19,21)]:
 M*=np.interp(T,[time(n)-.24,time(n),time(m)-.05,time(m)+.2],[1,0,0,1])
M*=np.interp(T,[0,3,time(13),time(14),time(22),time(24),T[-1]],[.7,1,.69,1.35,1.14,1.7,0])
end=T[-1]-.39
out=v+echo+M+F+A
stereo=np.stack([out+A*.45-F*.12,out-A*.45+F*.12],axis=1)*np.clip((end-T[:,None])*90,0,1)
start=int(time(6)*sr);loop=v[start:start+int(.425*sr)];stereo[-len(loop):]+=loop[:,None]*np.linspace(.75,.62,len(loop))[:,None];stereo[-600:]*=np.linspace(1,0,600)[:,None]
for name,a in [('Atmosphere',M+A),('Foley',F+echo),('Bus',stereo)]:
 wav.write(d/(name+'.wav'),sr,np.int16(32767*np.clip(a,-1,1)))
sp.run(['ffmpeg','-y','-loglevel','error','-i',d/'Bus.wav','-af','highpass=f=39,acompressor=threshold=0.2:ratio=2.3:attack=5:release=100,loudnorm=I=-15:TP=-1.8:LRA=9','-ar','48000',d/'Mix.wav'],check=True)
json.dump(beats,open(d/'timeline.json','w'),ensure_ascii=False,indent=1)
board(d)
