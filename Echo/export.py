from pathlib import Path
import numpy as np,cv2 as c,subprocess as sp,json,math,re
def render(d,preset='high'):
 cfg=json.load(open(d/'config.json'));land=cfg.get('landscape',False)
 w=[270,720,1080,1440,540][['fast','standard','high','cinematic','cpu'].index(preset)]
 h=w*16//9
 if land:w,h=h,w
 N=math.ceil(json.load(open(d/'timeline.json'))[-1]['until']*30)
 out=d/'Film.mp4'
 proc=sp.Popen(['node','render.mjs',d,'final',str(w),'0',str(N)],stdout=sp.PIPE)
 try:sp.run(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgba','-s',f'{w}x{h}','-r','30','-i','-','-i',d/'Mix.wav','-vf','scale='+('1920:1080' if land else '1080:1920')+':flags=lanczos,format=yuv420p','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-c:a','aac','-ar','48000','-b:a','192k','-movflags','+faststart',out],stdin=proc.stdout,check=True)
 finally:proc.stdout.close()
 if proc.wait():raise RuntimeError('stage failed')
 return qa(d)
def qa(d):
 out=d/'Film.mp4';v=c.VideoCapture(str(out));N=math.ceil(json.load(open(d/'timeline.json'))[-1]['until']*30)
 j=0;bad=[];dup=[];prev=None;changes=[];stills=[]
 while True:
  ok,a=v.read()
  if not ok:break
  x=c.resize(a,(108,192),interpolation=c.INTER_AREA)
  if x.mean()<8 or x.mean()>249:bad.append(j)
  if prev is not None:
   delta=c.absdiff(x,prev).mean();changes.append(delta)
   if delta<.02:dup.append(j)
  if j%30==12:stills.append(x)
  prev=x;j+=1
 if stills:
  while len(stills)%8:stills.append(np.zeros_like(x))
  c.imwrite(str(d/'Review.jpg'),np.vstack([np.hstack(stills[i:i+8]) for i in range(0,len(stills),8)]))
 info=json.loads(sp.check_output(['ffprobe','-loglevel','error','-show_streams','-of','json',out]))['streams']
 lv=sp.run(['ffmpeg','-i',out,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1]
 report=dict(expected=N,decoded=j,darkOrWhite=bad,nearDuplicate=dup,medianDelta=float(np.median(changes)),streams=[{k:s.get(k) for k in ['codec_name','width','height','pix_fmt','avg_frame_rate','duration','sample_rate','bit_rate'] if s.get(k)} for s in info],levels=lv)
 (d/'QA.json').write_text(json.dumps(report,indent=2));print(report)
 if j!=N or abs(float(info[0]["duration"])-float(info[1]["duration"]))>.05 or any(i<N-15 for i in bad) or len(info)!=2:raise RuntimeError('QC failed')
 return report
if __name__=='__main__':render(Path('film'))
