import json,subprocess as sp,parselmouth as pm,numpy as np
from parselmouth.praat import call
from scipy.signal import butter,sosfilt
from scipy.io import wavfile as wav
from pathlib import Path
d=Path('film');B=json.load(open(d/'timeline.json'));sr,v=wav.read(d/'Hindi.wav');v=v.astype(float)/32768;N=len(v)
def band(a,lo,hi):return sosfilt(butter(2,[lo,hi],fs=sr,output='sos',btype='bandpass'),a)
curves=[
[.5,1,.4,2.4,1,-.6],[1,.5,1.5,-1],[1.6,.3,2.1,-.9],[1,1.3,.3,.9,-.3],[.8,.1,.8,.1,-.8],[0,1.2,.4,.6,-.8],
[-.5,-1,.4,-.8],[0,1.3,.8,.3,-.7],[-2,-1.5,0,-1],[1.6,.3,1.4,-.3],[1,2,.6,-1],[-.5,-1,.4,-.8],[2.5,1,2.3,.8,-.2],
[1,2,.7,.1,-.6],[1.2,.4,1.1,2,1.3],[2,1.1,.6,1],[4,2.6,2,2,4.3,2.4,1.7,3,1],[2.1,1,.2,1.4,2.3,1.2,-.7],[-.5,.8,0,-.9],[0,.2,-.3,-.9],
[-1,-2,-.5,-1.7],[.8,.1,.7,-.6],[2.4,.6,-.6],[.1,.6,0,-1.4],[.8,.1,.7,-.6]]
def perform(a,curve):
 m=call(pm.Sound(a,sr),'To Manipulation',.008,68,410)
 tier=call(m,'Extract pitch tier')
 n=call(tier,'Get number of points')
 for j in range(1,n+1):
  sec=call(tier,'Get time from index',j)
  value=call(tier,'Get value at index',j)
  delta=np.interp(sec*sr/len(a),np.linspace(0,1,len(curve)),curve)
  call(tier,'Remove point',j)
  call(tier,'Add point',sec,value*2**(delta/12))
 call([tier,m],'Replace pitch tier')
 return call(m,'Get resynthesis (overlap-add)').values[0][:len(a)]
def stamp(n):return B[n-1]['start']
def put(name,x):wav.write(d/(name+'.wav'),sr,np.int16(np.clip(x,-.99,.99)*32767))
for b,curve in zip(B,curves):
 n=b['n'];i=int(b['start']*sr);j=int(b['end']*sr)
 a=perform(v[i:j],curve);q=np.linspace(0,1,len(a))
 a*=np.interp(q,np.linspace(0,1,len(curve)),np.clip(1+np.array(curve)*.085,.7,1.24))
 if n in [18,21,22]:a=band(a,255,3810)*1.06
 if n in [7,9,12]:a=band(a,154,5400)*.91
 if n in [19,20,24]:a*=.86
 if n==25:a=.93*band(a,130,5200)
 a[:300]*=np.linspace(0,1,300);a[-600:]*=np.linspace(1,0,600)
 v[i:j]=.93*np.tanh(a*1.15)
 b['cue']=b['start']
put('Performance',v)
env=np.sqrt((np.pad(v,(0,-N%1600)).reshape(-1,1600)**2).mean(1));json.dump(np.minimum(1,env*8).tolist(),open(d/'env.json','w'))
T=np.arange(N)/sr;M=np.zeros(N);F=M.copy();rng=np.random.default_rng(122)
def event(s,duration,f,g,kind='tap'):
 i=int(sr*s);x=np.arange(min(int(duration*sr),N-i))/sr
 if not len(x):return
 u=x/duration;ph=2*np.pi*f*x
 y=np.sin(ph)+.46*np.sin(ph*1.99)
 E=np.exp(-5*u)*np.minimum(1,390*x)
 if kind=='knock':
  y+=.42*np.sin(ph*2.46)+band(rng.normal(size=len(x)),160,1800)*1.7
 if kind=='sub':y=np.sin(ph+9*(1-np.exp(-69*x)))+.33*np.sin(ph*1.5)
 if kind=='glass':y+=.42*np.sin(ph*3.92)
 if kind=='ring':y=np.sin(ph)+.6*np.sin(ph*1.09);E=np.minimum(1,110*x)*np.minimum(1,(1-u)*19)
 if kind in ('inhale','scrape','riser'):
  noise=rng.normal(size=len(x));y=band(noise,f,4*f)*2.4+band(noise,100,420)*1.7
  E=np.sin(np.pi*u)**1.6*(.45+.65*u) if kind!='riser' else u**3
  if kind=='scrape':y+=.19*np.sin(ph+6*np.sin(x*37))
 F[i:i+len(x)]+=y*g*E
for f in [55,55.28,82.4,110.1,164.91]:
 M+=.009*np.sin(T*2*np.pi*f+1.47*np.sin(T*.47))*(1+.37*np.sin(T*1.8+f))
for s,f in [(0,330),(3,311),(6,246.94),(8,220),(11,164),(16,155),(22,146),(26,155),(37,155),(40,164),(47,146),(53,138)]:
 x=T-s;M+=.021*np.exp(-np.maximum(x,0)*.9)*np.clip(x*10,0,1)*(np.sin(x*6.283*f)+.24*np.sin(x*6.283*f*2.005))
for n in [3,8,12,18,23]:event(stamp(n),1.3,49,.17,'sub')
for n in [2,5,11,16,23]:event(stamp(n)+.06,.19,524,.06)
for n in [14,24]:
 s=B[n-1]['end']-.26
 for j in range(3):event(s+.212*j,.22,141-j*5,.168,'knock')
 B[n-1]['cue']=s
event(stamp(4)+1.3,.5,1232,.02,'glass')
event(stamp(8)+.48,1.3,485,.035,'scrape')
event(stamp(11)+.36,.7,902,.02,'scrape')
event(stamp(17)-.36,.27,441,.038,'ring')
for s in np.arange(stamp(13),stamp(18),.84):
 event(s,.35,63,.085,'sub');event(s+.17,.18,77,.055,'sub')
for n in [2,3,6,8,10,12,13,17,20,23,24]:
 s=stamp(n);event(s-.24,.23,590,.006,'inhale')
for off in [.06,1.12,2.16]:event(stamp(19)+off,.84,483,.058,'inhale')
event(stamp(21)-.47,.41,283,.05,'scrape')
event(stamp(23),.12,721,.06,'ring')
event(stamp(25)+.97,1.01,670,.035,'riser')
event(B[-1]['end']+.035,.69,58,.22,'sub')
event(B[-1]['end']+.04,.58,174,.055,'glass')
for n in [9,15,25]:
 b=B[n-1];start=int(b['start']*sr);a=v[start:int(b['end']*sr)]
 for k in range(1,7):
  i=start+int(.051*k*sr);F[i:i+len(a)]+=.14*.68**k*a
for n,m in [(7,8),(11,13),(18,21),(22,25)]:
 M*=np.interp(T,[stamp(n)-.2,stamp(n),stamp(m)-.1,stamp(m)+.15],[1,.075,.075,1])
M+=.009*band(rng.normal(size=N),80,1300)
master=v+M+F
st=np.stack([master+.12*F-.15*M,master-.12*F+.15*M],axis=1)*np.clip((T[-1]-.18-T[:,None])*18,0,1)
for name,z in [('Foley',F),('Score',M),('Bus',st)]:put(name,z)
sp.run(['ffmpeg','-loglevel','error','-y','-i',d/'Bus.wav','-af','highpass=f=42,acompressor=threshold=0.22:ratio=2.2:attack=7:release=100,loudnorm=I=-15:TP=-1.7:LRA=9','-ar','48000',d/'Mix.wav'],check=True)
json.dump(B,open(d/'timeline.json','w'),ensure_ascii=False,indent=2)
from board import board
board(d)
