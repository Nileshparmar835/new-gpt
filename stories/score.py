import json,subprocess as sp,parselmouth as pm,numpy as np
from parselmouth.praat import call
from scipy.signal import butter,sosfilt
from scipy.io import wavfile as wav
from pathlib import Path
d=Path('film');B=json.load(open(d/'timeline.json'));sr,v=wav.read(d/'Hindi.wav');v=v.astype(float)/32768;N=len(v)
def band(a,lo,hi):return sosfilt(butter(2,[lo,hi],fs=sr,output='sos',btype='bandpass'),a)
story=json.load(open(d/'Story.json',encoding='utf8'))['brief']
assert [b['text'] for b in B]==[b['line'] for b in story['beats']], 'Recompile and synthesize after editing script'
contours={'hook':[.5,1.8,-.6],'setup':[.7,.2,-.2],'clue':[.3,-.5,1,-.3],'escalation':[.4,1.4,.3],'choice':[1.1,.7,-.4],'reveal':[.2,-.6,-1],'payoff':[.4,-.4,-1.5]}
curves=[beat.get('pitch',contours[beat['stage']]) for beat in story['beats']]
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
 if story['beats'][n-1].get('phone'):a=band(a,255,3810)*1.06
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
cues={
 'bell':(.55,815,.058,'glass'),'keys':(.27,1783,.035,'glass'),
 'click':(.11,388,.086,'knock'),'hum':(1.2,91,.04,'tone'),
 'beep':(.11,993,.045,'ring'),'metal':(.49,1725,.035,'glass'),
 'wind':(1.2,355,.044,'inhale'),'tick':(.18,488,.062,'knock'),
 'breath':(.63,430,.028,'inhale'),'pulse':(.46,65,.10,'sub'),
 'knock':(.33,145,.15,'knock'),'footstep':(.34,96,.12,'knock'),
 'sigh':(.61,364,.04,'inhale'),'thud':(1.05,49,.18,'sub'),
 'rise':(.88,595,.034,'riser'),'scrape':(.63,475,.022,'scrape')}
for beat,plan in zip(B,story['beats']):
 s=beat['start'];dur=beat['end']-s
 cue=s+plan.get('cue_fraction',.03)*dur
 beat['cue']=cue
 if beat['fx']!='silence':
  event(cue,*cues[beat['fx']])
 if beat['fx'] in ('pulse','footstep','tick'):
  for j in np.arange(.52,dur,.52):event(s+j,*cues[beat['fx']])
 if plan['stage']=='escalation':event(s,.8,165,.025,'glass')
 if plan['stage']=='reveal':M*=np.interp(T,[s-.08,s,s+dur,s+dur+.1],[1,.25,.25,1])
M+=.009*band(rng.normal(size=N),80,1300)
master=v+M+F
st=np.stack([master+.12*F-.15*M,master-.12*F+.15*M],axis=1)*np.clip((T[-1]-.18-T[:,None])*18,0,1)
for name,z in [('Foley',F),('Score',M),('Bus',st)]:put(name,z)
sp.run(['ffmpeg','-loglevel','error','-y','-i',d/'Bus.wav','-af','highpass=f=42,acompressor=threshold=0.22:ratio=2.2:attack=7:release=100,loudnorm=I=-15:TP=-1.7:LRA=9','-ar','48000',d/'Mix.wav'],check=True)
json.dump(B,open(d/'timeline.json','w'),ensure_ascii=False,indent=2)
from board import board
board(d)
