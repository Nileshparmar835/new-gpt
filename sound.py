import numpy as np,json,subprocess as sp
from scipy.io import wavfile as wav
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter,sosfilt
def mix(folder):
 from performance import direct
 beats=json.load(open(folder/'timeline.json',encoding='utf8'))
 sr,v=direct(folder,beats);N=len(v);rng=np.random.default_rng(43)
 env=np.sqrt((np.pad(v,(0,-N%1600)).reshape(-1,1600)**2).mean(1))
 json.dump(np.minimum(1,env*9).tolist(),open(folder/'env.json','w'))
 music=np.zeros(N);fx=music.copy();amb=sosfilt(butter(2,850,fs=sr,output='sos'),rng.normal(0,.025,N))
 def add(a,start,dur,hz,gain,style):
  i=int(start*sr);t=np.arange(min(N-i,int(sr*dur)))/sr
  if not len(t):return
  phase=2*np.pi*t*hz
  wave=np.sin(phase)+.32*np.sin(phase*2.002)+.13*np.sin(phase*3)
  shape=np.exp(-5*t/dur)*np.minimum(1,600*t)
  if style=='drop':wave=np.sin(phase*(1+2*t))
  if style=='swish':wave=gaussian_filter1d(rng.normal(size=len(t)),6)*3;shape=np.sin(np.pi*t/dur)**2
  if style=='pad':shape=np.sin(np.pi*t/dur)**2
  a[i:i+len(t)]+=gain*shape*wave
 for i,tm in enumerate(np.arange(.04,N/sr,.275)):
  base=[146.83,116.54,174.61,130.81][i//16%4]
  if i%8==0:add(music,tm,2.1,base,.022,'pad')
  if i%4==0:add(music,tm,.52,base/2,.058,'bass')
  if i%8 in (0,3,5,6):add(music,tm,.49,base*[2,3,4,3,2,2.3784,3,4][i%8],.036,'pluck')
  if i%4==2:add(music,tm,.075,0,.008,'swish')
 for b in beats:
  key=b['fx'];start=b['start']+.06
  if b['shot']=='fall':start=b['start']+.88*(b['until']-b['start'])
  if key=='pour':
   for j in range(14):add(fx,start+j*.057,.15,440+rng.random()*420,.038,'drop')
  elif key=='clink':
   for f in [1212,1822,2940]:add(fx,start,.42,f,.037,key)
  else:add(fx,start,.43,{'drop':690,'pluck':588,'swish':0}[key],.065,key)
  b['cue']=start
 json.dump(beats,open(folder/'timeline.json','w'),ensure_ascii=False,indent=2)
 duck=1-.43*np.interp(np.arange(N)/1600,np.arange(len(env)),np.clip(gaussian_filter1d(env,3)*15,0,1))
 for name,a in [('Music',music),('SFX',fx),('Ambience',amb),('bus',v+music*duck+fx+amb)]:
  if name=='bus':a=np.stack([a-.18*fx+.12*amb,a+.18*fx-.12*amb],axis=1)
  wav.write(folder/(name+'.wav'),sr,np.int16(np.clip(a,-1,1)*32767))
 sp.run(['ffmpeg','-loglevel','error','-y','-i',folder/'bus.wav','-af','highpass=f=55,acompressor=threshold=0.22:ratio=2.5:attack=4:release=120,loudnorm=I=-15:TP=-1.8:LRA=8','-ar','48000',folder/'Mix.wav'],check=True)
if __name__=='__main__':
 from pathlib import Path
 mix(Path('demo'))
