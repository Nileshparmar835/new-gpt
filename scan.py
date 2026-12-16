import cv2 as c,numpy as n,glob,json,sys,subprocess as sp
from pathlib import Path
c.setNumThreads(1)
def scan(z):
 i,p=z;v=c.VideoCapture(p);v.set(c.CAP_PROP_N_THREADS,1);fps=v.get(5);rows=[];prev=None;imgs=[]
 while True:
  ok,x=v.read()
  if not ok:break
  j=len(rows);a=c.resize(x,(108,192));g=c.cvtColor(a,c.COLOR_BGR2GRAY)
  if j%180==30:imgs.append(a)
  if j%12==0:c.imwrite(f'/tmp/{i}_{j}.jpg',a)
  d=u=w=m=r=0
  if prev is not None:
   d=c.absdiff(g,prev).mean();pts=c.goodFeaturesToTrack(prev,45,.012,6)
   if pts is not None:
    b,s,_=c.calcOpticalFlowPyrLK(prev,g,pts,None,winSize=(11,11),maxLevel=1);f=(b-pts)[s==1]
    if len(f):
     u,w=n.median(f,0);m=n.median(n.linalg.norm(f,axis=1));r=n.median(n.linalg.norm(f-[u,w],axis=1))
  rows.append([round(float(k),3) for k in [d,u,w,m,r,g.mean(),*a.mean((0,1))[::-1]]]);prev=g
 v.release();c.imwrite(f'/tmp/r{i}.jpg',n.hstack((imgs+[a]*12)[:12]))
 y=n.frombuffer(sp.check_output(['ffmpeg','-loglevel','error','-i',p,'-ar','16000','-ac','1','-f','s16le','-']),'<i2').astype(float)/32768
 y=y[:len(y)//800*800].reshape(-1,800);db=20*n.log10(n.maximum(1e-6,n.sqrt((y*y).mean(1))))
 json.dump(dict(file=Path(p).name,fps=fps,frames=rows,db50=db.round(2).tolist()),open(f'analysis/{i}.json','w'));print(i,len(rows),flush=True)
if __name__=='__main__':
 from multiprocessing import Pool
 with Pool(3) as pool:pool.map(scan,enumerate(sorted(glob.glob(sys.argv[1]+'/*.mp4'))))
 c.imwrite('/tmp/grid.jpg',n.vstack([c.imread(f'/tmp/r{i}.jpg') for i in range(9)]))
