import numpy as np,cv2,json,os
from scipy.signal import find_peaks
from pathlib import Path
os.chdir('analysis')
def save(name,x):json.dump(x,open(name+'.json','w'),ensure_ascii=False,indent=1)
notes=[
'depot rear view|broadside yellow tanker|mountain hairpin|banked tilt|lean and recovery|driver on road|tanker profile|tank interior|liquid movement|rear view|sunset highway|sunset exit',
'roll across road|lane centre|work crew|night windscreen|cones in beam|driver reaction|passenger glance|side pass|road sign|lane insert|sunset crew|hold',
'village walk|stall|street|night cyclist|lamp and cart|approaching car|ray diagram|reflected ray|earth graphic|headlights|lit rear strip|callback',
'field at dusk|door|farmers|cold night|aerial crops|frost|rising arrows|leaf insert|bar chart|gauges|crop rows|farmer',
'window|room|warm interior|night sweep|heater glow|bowl overhead|door cutaway|air streaks|seated figure|street|heater|return',
'tunnel|convoy|hotel|town sweep|pass|snow road|rooftop|sky|road sign|pass|mountains|arrival',
'cook portrait|wedding bustle|counter|argument|hall|service|crew|mixers|hot pot|temperature|jar|return',
'window|coals|group|crowd|exterior|night rescue|carry|sunrise|airflow section|wall section|doorway|room',
'diary|customers|cafe|turban portrait|party|brain|road|counter|counter|diary|closing|closing']
# Anchors roughly every six seconds except diary. Nearest sampled view only.
frames={};shots={};scenes={};cams={};chars={};lights={};motion={};sound={};palette=[];r=['# Nine shorts • measured profile','720 × 1280 • 9:16 • 30 fps. Frame indices start at zero. Intervals exclude the end.','|Clip|Frames|s|Cuts + first|Mean / min / max s|Changes/s|ASR wpm|Quiet s|','|---|---:|---:|---:|---|---:|---:|---:|']
for i in range(9):
 a=json.load(open(f'{i}.json'));k=a['file'];x=np.array(a['frames']);N=len(x);frames[k]=a['frames'];db=np.array(a['db50']);w=json.load(open(f'asr{i}.json')) if Path(f'asr{i}.json').exists() else []
 score=x[:,0]+np.minimum(20,x[:,3])*.55
 cuts=[0]+[int(p) for p in find_peaks(score,height=max(26,np.percentile(score,96)),distance=21,prominence=14)[0] if 13<p<N-12]+[N]
 dur=np.diff(cuts)/30;D=N/30;quiet=round((db<-40).sum()*.05,2)
 r.append(f'|{k}|{N}|{D:.2f}|{len(dur)}|{dur.mean():.2f} / {dur.min():.2f} / {dur.max():.2f}|{(len(dur)-1)/D:.2f}|{round(len(w)*60/D) if w else "—"}|{quiet}|')
 shots[k]=[];cams[k]=[];chars[k]=[];lights[k]=[];palette.append([]);scenes[k]=[]
 for j,s in enumerate(notes[i].split('|')):
  t=j*(6 if i!=8 else 4)
  if t<D: scenes[k].append([t,min(D,t+(6 if i!=8 else 4)),s]);palette[-1].append(x[int(t*30):int((t+2)*30),6:].mean(0).astype(int))
 motion[k]={'global_px_over_0.4_fraction':float((np.linalg.norm(x[:,1:3],axis=1)>.4).mean()),'local_residual_over_0.5_fraction':float((x[:,4]>.5).mean()),'median_flow':np.median(x[:,3])}
 sound[k]=dict(words=w,rms_db_50ms=a['db50'],quiet_seconds=quiet,transient_candidates_s=(find_peaks(np.diff(db),height=10,distance=8)[0]/20).tolist(),bed_proxy_db_per_5s=[round(np.percentile(db[j:j+100],15),1) for j in range(0,len(db),100)])
 for f,g in zip(cuts,cuts[1:]):
  m=x[f:g];u,v=m[:,1:3].sum(0);rgb=m[:,6:].mean(0).astype(int).tolist();t=f/30;e=g/30
  cam='hold / drift' if max(abs(u),abs(v))<5 else ('right' if u>0 else 'left') if abs(u)>abs(v) else 'down' if v>0 else 'up'
  z=dict(frames=[f,g],seconds=[round(t,3),round(e,3)],anchor=next(q[2] for q in scenes[k] if q[0]<=t<q[1]),image_drift=cam,local_motion_px=round(np.median(m[:,4]),3),mean_rgb=rgb,luma=round(m[:,5].mean(),1),speech=''.join(y[2] for y in w if t<=y[0]<e),transients=[s for s in sound[k]['transient_candidates_s'] if t<=s<e],entry='opening' if not f else 'sweep candidate' if x[f,3]>3 else 'cut candidate',function='question' if t<3 else 'callback' if e>D-5 else 'demonstration / escalation')
  shots[k].append(z);cams[k].append([f,g,cam,round(u,2),round(v,2)]);chars[k].append([f,g,z['local_motion_px']]);lights[k].append([f,g,rgb,z['luma']])
for s,y in zip('frame-analysis shot-breakdown scene-timeline camera-analysis character-analysis lighting-analysis motion-analysis audio-analysis'.split(),[frames,shots,scenes,cams,chars,lights,motion,sound]):save(s,y)
Path('reference-report.md').write_text('\n'.join(r)+"""

## Reading these results
Every decoded frame sampled at 108 × 192. Rows in frame-analysis contain mean absolute grey difference, median tracked x and y displacement, median flow magnitude, median residual, luma and mean RGB. Lucas–Kanade on up to 45 corners per pair. Motion fractions are activity proxies. Local motion includes parallax and global drift can come from a moving subject. Shot candidates use adaptive peaks in change plus clipped flow with 0.7 s spacing. Whips may split twice and similar angles can merge. Camera arrays give bounds, image drift and summed dx/dy. Character arrays give bounds and residual only. Lighting arrays give bounds, RGB and luma.
 
Scene timeline is a rough visual index based on sampled stills. Shot anchors point to the nearby sample and can differ from the actual shot. Narrative functions are editorial hypotheses. Mixed-track quiet means below −40 dBFS. Bed is the 15th percentile and transients include speech onsets. Whisper small Hindi words are estimates for pacing, not a verified transcript. No isolated music, Foley, precise hook boundaries, per-shot facial labels, focal lengths, shadow directions or actor tracks inferred. See the sheets for visual evidence.
""")
cv2.imwrite('colour-palette.png',cv2.resize(np.array([list(q)+[q[-1]]*(12-len(q)) for q in palette],np.uint8)[:,:,::-1],(960,450),interpolation=0))
