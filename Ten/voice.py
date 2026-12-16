import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write,read
from scipy.signal import resample_poly
from supertonic import TTS
def build(cfg,out):
 cache=Path('cache');cache.mkdir(exist_ok=True);t=None
 track=np.zeros(2400);beats=[]
 for j,(text,mood,speed,gap,shot,fx) in enumerate(cfg['beats']):
  said=text;style=cfg.get('cast',{}).get(shot,cfg['voice'])
  for k,v in json.load(open('dictionary.json')).items():said=said.replace(k,v)
  key=hashlib.md5(str((said,speed,style,cfg.get('take',{}).get(str(j),0))).encode()).hexdigest()
  p=cache/(key+'.wav')
  if not p.exists():
   if not t:t=TTS(model_dir=str(Path('../models') if Path('../models/onnx/tts.json').exists() else Path('models')),auto_download=False,intra_op_num_threads=4)
   a,d=t.synthesize(said,voice_style=t.get_voice_style(style),lang='hi',speed=speed,total_steps=8)
   a=resample_poly(a.flatten(),48000,t.sample_rate);ix=np.where(abs(a)>0.006)[0];a=a[max(0,ix[0]-2200):ix[-1]+3300];a*=min(.85/abs(a).max(),.15/np.std(a));write(p,48000,a.astype('float32'))
  a=read(p)[1]
  if shot in ["count","nine","ten","truth","hide"]:a=resample_poly(a,110 if shot!="truth" else 115,100)
  if shot=="boy":a=resample_poly(a,94,100)
  start=len(track)/48000;end=start+len(a)/48000
  words=text.split();length=np.array([len(w)**.75 for w in words]);times=np.r_[0,length.cumsum()/length.sum()]*(end-start)+start
  beats.append(dict(n=j+1,text=text,emotion=mood,speed=speed,pauseAfter=gap,shot=shot,fx=fx,start=start,end=end,until=end+gap/1000,words=list(zip(words,times,times[1:])),emphasis=max(words,key=len)))
  track=np.r_[track,a,np.zeros(gap*48)];print(j,round(len(track)/48000,2),flush=True)
 write(out/'Hindi.wav',48000,(track*32767).astype('int16'));json.dump(beats,open(out/'timeline.json','w'),ensure_ascii=False,indent=2)
if __name__=='__main__':build(json.load(open(sys.argv[1])),Path(sys.argv[2]))
