import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.io.wavfile import write,read
from scipy.signal import resample_poly
from supertonic import TTS
from performance import direction,retime,direct
def build(cfg,out):
 cache=Path('cache');cache.mkdir(exist_ok=True);t=None
 track=np.zeros(2400);beats=[]
 for j,(text,mood,speed,gap,shot,fx) in enumerate(cfg['beats']):
  said=text;style=cfg.get('cast',{}).get(shot,cfg['voice'])
  d=direction(mood,text,cfg.get('delivery',{}).get(shot))
  speed=round(float(np.clip(speed*(1+(d['pace']-1)*d['strength']),.75,1.32)),3)
  said=cfg.get('pronunciation',{}).get(shot,said)
  for k,v in json.load(open('dictionary.json',encoding='utf8')).items():said=said.replace(k,v)
  key=hashlib.md5(str((said,speed,style,cfg.get('take',{}).get(str(j),0))).encode()).hexdigest()
  p=cache/(key+'.wav')
  if not p.exists():
   if not t:t=TTS(model_dir=str(Path('../models') if Path('../models/onnx/tts.json').exists() else Path('models')),auto_download=False,intra_op_num_threads=4)
   a,_=t.synthesize(said,voice_style=t.get_voice_style(style),lang='hi',speed=speed,total_steps=14)
   a=resample_poly(a.flatten(),48000,t.sample_rate);ix=np.where(abs(a)>0.003)[0];a=a[max(0,ix[0]-3200):ix[-1]+4500];a*=min(.85/abs(a).max(),.15/np.std(a));write(p,48000,a.astype('float32'))
  a=retime(read(p)[1],48000,1+(d['pause_scale']-1)*min(1,d['strength']))
  start=len(track)/48000;end=start+len(a)/48000
  words=text.split();length=np.array([len(w)**.75 for w in words]);times=np.r_[0,length.cumsum()/length.sum()]*(end-start)+start
  beats.append(dict(n=j+1,cue=start,text=text,emotion=mood,speed=speed,pauseAfter=gap,shot=shot,fx=fx,start=start,end=end,until=end+gap/1000,words=list(zip(words,times,times[1:])),emphasis=d['emphasis'],delivery=d,voice=style,take=cfg.get('take',{}).get(str(j),0)))
  track=np.r_[track,a,np.zeros(gap*48)];print(j,round(len(track)/48000,2),flush=True)
 write(out/'Hindi.wav',48000,(track*32767).astype('int16'));json.dump(beats,open(out/'timeline.json','w',encoding='utf8'),ensure_ascii=False,indent=2)
 direct(out,beats)
if __name__=='__main__':build(json.load(open(sys.argv[1],encoding='utf8')),Path(sys.argv[2]))
